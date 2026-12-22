/* Leonida Guide – inoffizieller Fan-Guide. Logik: Daten laden, Suche, Checkliste, Spoiler, Karte, Online-Update */
(function () {
  'use strict';
  const LS = {
    get(k, d) { try { const v = localStorage.getItem(k); return v === null ? d : JSON.parse(v); } catch (e) { return d; } },
    set(k, v) { localStorage.setItem(k, JSON.stringify(v)); }
  };
  const DEFAULT_URL = (window.GUIDE_DATA && window.GUIDE_DATA.updateUrl) || '';

  let D = window.GUIDE_DATA;
  const cached = LS.get('data', null);
  if (cached && cached.version > D.version) D = cached;

  const done = LS.get('done', {});
  const settings = Object.assign({ chapter: 1, spoilers: true, url: DEFAULT_URL, hideDone: false }, LS.get('settings', {}));
  const revealed = new Set();
  const $ = s => document.querySelector(s);
  const view = $('#view'), q = $('#q'), chips = $('#chips');
  const stack = [];
  let filterCat = null;

  const esc = s => String(s == null ? '' : s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  const norm = s => String(s || '').toLowerCase().replace(/ä/g, 'ae').replace(/ö/g, 'oe').replace(/ü/g, 'ue').replace(/ß/g, 'ss')
    .normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/[^a-z0-9 ]+/g, ' ');

  function catOf(id) { return D.categories.find(c => c.id === id) || { name: id, icon: '•' }; }
  function entries(cat) { return D.entries.filter(e => e.cat === cat); }
  function isSpoiler(e) { return settings.spoilers && e.chapter && e.chapter > settings.chapter && !revealed.has(e.id) && !done[e.id]; }
  function progress(list) {
    const c = list.filter(e => e.check !== false);
    const n = c.filter(e => done[e.id]).length;
    return { n, t: c.length, p: c.length ? Math.round(100 * n / c.length) : 0 };
  }

  /* ---------- Suche ---------- */
  const SYN = D.synonyms || {};
  let index = null;
  function buildIndex() {
    index = D.entries.map(e => {
      const cat = catOf(e.cat);
      const hay = norm([e.title, e.sub, (e.tags || []).join(' '), (e.aliases || []).join(' '), e.text, (e.steps || []).join(' '), e.where, cat.name, e.region].join(' '));
      return { e, hay, title: norm(e.title), tags: norm((e.tags || []).join(' ') + ' ' + (e.aliases || []).join(' ')) };
    });
  }
  const stem = w => w.length > 5 ? w.replace(/(sten|ster|stes|ste|en|er|es|em|e|n|s)$/, '') : w;
  function expand(tok) {
    const out = [tok];
    const st = stem(tok); if (st !== tok && st.length > 3) out.push(st);
    for (const k in SYN) {
      const group = [k].concat(SYN[k]).map(norm);
      if (group.some(g => g === tok || stem(g) === st || (tok.length > 3 && g.startsWith(tok)))) out.push(...group);
    }
    return Array.from(new Set(out));
  }
  function search(str) {
    if (!index) buildIndex();
    const toks = norm(str).split(' ').filter(Boolean);
    if (!toks.length) return [];
    const res = [];
    for (const it of index) {
      let score = 0, ok = true;
      for (const t of toks) {
        const alts = expand(t);
        let best = 0;
        for (const a of alts) {
          if (it.title === a) best = Math.max(best, 100);
          else if (it.title.startsWith(a)) best = Math.max(best, 60);
          else if (it.title.includes(a)) best = Math.max(best, 40);
          else if (it.tags.includes(a)) best = Math.max(best, 30);
          else if (it.hay.includes(a)) best = Math.max(best, 10);
        }
        if (!best) { ok = false; break; }
        score += best;
      }
      if (ok && (!filterCat || it.e.cat === filterCat)) res.push({ e: it.e, score });
    }
    return res.sort((a, b) => b.score - a.score).map(r => r.e);
  }
  function hl(text, str) {
    let h = esc(text);
    const toks = String(str || '').trim().split(/\s+/).filter(t => t.length > 1);
    toks.forEach(t => { h = h.replace(new RegExp('(' + t.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + ')', 'ig'), '<span class="hl">$1</span>'); });
    return h;
  }

  /* ---------- Rendering ---------- */
  function setTitle(t) { $('#title').textContent = t; $('#backBtn').hidden = stack.length <= 1; }
  function go(fn, arg, push = true) {
    if (push && stack.length) { const top = stack[stack.length - 1]; top.y = window.scrollY; if (fn === detail) top.last = arg; }
    if (push) stack.push([fn, arg]);
    fn(arg);
    window.scrollTo(0, 0);
  }
  function restore(top) {
    top[0](top[1]);
    place(top);
    // nochmal nach dem Neuzeichnen, falls die WebView die Position zurücksetzt
    const again = () => { if (stack[stack.length - 1] === top && !q.value) place(top); };
    requestAnimationFrame(again); setTimeout(again, 120);
  }
  function place(top) {
    const el = top.last && view.querySelector(`.item[data-id="${CSS.escape(top.last)}"]`);
    if (el) {
      el.classList.add('lastseen');
      const r = el.getBoundingClientRect();
      if (top.y != null && r.top + window.scrollY >= top.y && r.bottom + window.scrollY <= top.y + window.innerHeight) window.scrollTo(0, top.y);
      else el.scrollIntoView({ block: 'center' });
    } else window.scrollTo(0, top.y || 0);
  }
  window.goBack = function () {
    if (q.value) { q.value = ''; renderChips(); if (stack.length) { const [f, a] = stack[stack.length - 1]; f(a); } return true; }
    if (stack.length > 1) { stack.pop(); restore(stack[stack.length - 1]); return true; }
    return false;
  };

  function itemHTML(e, str) {
    const sp = isSpoiler(e);
    const c = e.check !== false;
    const badges = (e.status === 'unbestaetigt' ? '<span class="badge b-warn">unbestätigt</span>' : '') +
      (e.status === 'widerspruch' ? '<span class="badge b-warn">Quellen uneinig</span>' : '');
    return `<div class="item ${done[e.id] ? 'done' : ''} ${sp ? 'spoil' : ''}" data-id="${esc(e.id)}">
      ${e.num != null ? `<span class="num">${esc(e.num)}</span>` : ''}
      <div class="main"><div class="t">${str ? hl(e.title, str) : esc(e.title)}${badges}</div>
      <div class="s">${sp ? 'Spoiler – antippen zum Aufdecken' : esc(e.sub || catOf(e.cat).name)}</div>
      ${!sp && e.short ? `<div class="d">${esc(e.short)}</div>` : ''}
      ${sp ? `<div class="spoilnote">Kapitel ${e.chapter}</div>` : ''}</div>
      ${c ? `<button class="chk ${done[e.id] ? 'on' : ''}" data-chk="${esc(e.id)}">${done[e.id] ? '✓' : ''}</button>` : ''}
    </div>`;
  }
  function listHTML(list, str) {
    if (settings.hideDone) list = list.filter(e => !done[e.id]);
    return list.length ? `<div class="list">${list.map(e => itemHTML(e, str)).join('')}</div>` : '<div class="empty">Keine Einträge.</div>';
  }

  function home() {
    setTitle('Leonida Guide');
    const all = progress(D.entries.filter(e => e.hundred));
    let h = `<div class="hero"><small>100&nbsp;%-Fortschritt (Checkliste)</small><div class="big">${all.p}&nbsp;%</div>
      <div class="pbar"><i style="width:${all.p}%"></i></div><p>${all.n} von ${all.t} Punkten abgehakt · Spoiler-Schutz bis Kapitel ${settings.chapter}</p></div>
      <div class="grid">`;
    D.categories.forEach(c => {
      const list = entries(c.id), p = progress(list);
      h += `<button class="tile" data-cat="${c.id}"><span class="em">${c.icon}</span><b>${esc(c.name)}</b>
        <small>${list.length} Einträge${p.t ? ' · ' + p.p + ' %' : ''}</small>${p.t ? `<div class="pbar"><i style="width:${p.p}%"></i></div>` : ''}</button>`;
    });
    h += `<button class="tile" data-map="1"><span class="em">🗺️</span><b>Karte</b><small>Schematische Übersicht</small></button></div>`;
    if (D.notice) h += `<div class="box warnbox" style="margin-top:14px">${D.notice}</div>`;
    h += `<div class="foot">App-Version 1.1 · Datenstand ${esc(D.updated)} · Datenversion ${D.version}<br>Inoffizieller Fan-Guide, nicht verbunden mit Rockstar Games oder Take-Two.</div>`;
    view.innerHTML = h;
  }

  function category(id) {
    const c = catOf(id);
    setTitle(c.name);
    let list = entries(id);
    let h = '';
    if (c.intro) h += `<div class="box">${c.intro}</div>`;
    const p = progress(list);
    if (p.t) h += `<div class="box"><small>${p.n}/${p.t} erledigt</small><div class="pbar" style="margin-top:6px"><i style="width:${p.p}%"></i></div></div>`;
    const groups = {};
    list.forEach(e => { const g = e.group || ''; (groups[g] = groups[g] || []).push(e); });
    Object.keys(groups).forEach(g => {
      if (g) h += `<h2>${esc(g)}</h2>`;
      const ch = id === 'missionen' && D.chapters && groups[g][0] && D.chapters[groups[g][0].chapter];
      if (ch && ch.text) h += (settings.spoilers && groups[g][0].chapter > settings.chapter) ? `<div class="chapsub">Kapitelbeschreibung ist spoilergeschützt.</div>` : `<div class="chapsub">${esc(ch.text)}</div>`;
      h += listHTML(groups[g]);
    });
    view.innerHTML = h;
  }

  function mapSVG(markers) {
    const R = D.map || { regions: [] };
    let s = `<svg viewBox="0 0 100 120" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif">
      <defs><linearGradient id="sea" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0b2140"/><stop offset="1" stop-color="#062033"/></linearGradient></defs>
      <rect width="100" height="120" fill="url(#sea)"/>
      <path d="${R.land || ''}" fill="#1f3b2f" stroke="#2f6b4f" stroke-width=".6"/>`;
    (R.islands || []).forEach(p => { s += `<path d="${p}" fill="#1f3b2f" stroke="#2f6b4f" stroke-width=".5"/>`; });
    (R.lakes || []).forEach(p => { s += `<path d="${p}" fill="#0b2a4a" stroke="#29e3ff" stroke-opacity=".4" stroke-width=".4"/>`; });
    (R.regions || []).forEach(r => {
      s += `<circle cx="${r.x}" cy="${r.y}" r="${r.r || 6}" fill="${r.color || '#ff3db4'}" fill-opacity=".14" stroke="${r.color || '#ff3db4'}" stroke-opacity=".5" stroke-width=".4"/>
        <text x="${r.x}" y="${r.y + (r.r || 6) + 3}" fill="#cfc8ff" font-size="3" text-anchor="middle">${esc(r.name)}</text>`;
    });
    (markers || []).forEach((m, i) => {
      s += `<g><circle cx="${m.x}" cy="${m.y}" r="2.2" fill="#ffb347" stroke="#fff" stroke-width=".5"/>
        <text x="${m.x}" y="${m.y + .9}" fill="#1a1030" font-size="2.4" font-weight="700" text-anchor="middle">${m.label || i + 1}</text></g>`;
    });
    s += `<text x="96" y="6" fill="#9d96c4" font-size="3" text-anchor="end">N ↑</text>
      <text x="98" y="118" text-anchor="end" fill="#9d96c4" font-size="2.4">Schematische Skizze, nicht maßstabsgetreu</text></svg>`;
    return s;
  }

  function mapView() {
    setTitle('Karte von Leonida');
    const regs = (D.map && D.map.regions) || [];
    let h = `<div class="mapbox">${mapSVG([])}</div><h2>Regionen</h2><div class="list">`;
    regs.forEach(r => { h += `<div class="item" data-q="${esc(r.name)}"><div class="main"><div class="t">${esc(r.name)}</div><div class="s">${esc(r.desc || '')}</div></div></div>`; });
    h += '</div>';
    view.innerHTML = h;
  }

  function detail(id) {
    const e = D.entries.find(x => x.id === id);
    if (!e) return home();
    const c = catOf(e.cat);
    setTitle(c.name);
    let h = `<div class="detail"><div class="head"><div class="meta">${c.icon} ${esc(c.name)}${e.group ? ' · ' + esc(e.group) : ''}${e.chapter && e.group !== 'Kapitel ' + e.chapter ? ' · Kapitel ' + e.chapter : ''}</div>
      <h3>${e.num != null ? esc(e.num) + '. ' : ''}${esc(e.title)}</h3>${e.sub ? `<div class="meta">${esc(e.sub)}</div>` : ''}`;
    if (e.check !== false) h += `<button class="btn ${done[e.id] ? 'alt' : ''}" data-chk="${esc(e.id)}">${done[e.id] ? '✓ Erledigt – rückgängig' : 'Als erledigt abhaken'}</button>`;
    h += '</div>';
    if (e.short) h += `<div class="box shortbox"><b>Worum es geht:</b> ${esc(e.short)}</div>`;
    if (e.status === 'unbestaetigt' || e.status === 'widerspruch')
      h += `<div class="box warnbox">⚠️ ${e.status === 'widerspruch' ? 'Die Quellen widersprechen sich' : 'Unbestätigte Angabe'}${e.note ? ': ' + esc(e.note) : '.'} Bitte im Spiel prüfen.</div>`;
    else if (e.note) h += `<div class="box">${esc(e.note)}</div>`;
    if (e.facts) h += `<div class="box">${Object.keys(e.facts).map(k => `<div><b>${esc(k)}:</b> ${esc(e.facts[k])}</div>`).join('')}</div>`;
    const txt = e.short && e.text && e.text.startsWith(e.short) ? e.text.slice(e.short.length).trim() : e.text;
    if (txt) h += `<p>${esc(txt)}</p>`;
    if (e.where) h += `<div class="box"><b>📍 Fundort / Ort:</b> ${esc(e.where)}</div>`;
    if (e.steps && e.steps.length) h += `<h2>Lösungsweg</h2><ol>${e.steps.map(s => `<li>${esc(s)}</li>`).join('')}</ol>`;
    if (e.tips && e.tips.length) h += `<h2>Tipps</h2><ul>${e.tips.map(s => `<li>${esc(s)}</li>`).join('')}</ul>`;
    if (e.pos) h += `<h2>Kartenskizze</h2><div class="mapbox">${mapSVG([Object.assign({ label: '★' }, e.pos)])}</div>`;
    if (e.tags && e.tags.length) h += `<div class="tags">${e.tags.map(t => `<span class="tag" data-q="${esc(t)}">#${esc(t)}</span>`).join('')}</div>`;
    const src = (e.src || []).concat(e.cat === 'missionen' && D.missionGuideLinks ? D.missionGuideLinks : []);
    if (src.length) h += `<h2>Quellen, Bilder &amp; Videos</h2><div class="box src">${src.map(u => `<a href="${esc(u.url || u)}">${esc(u.name || u.url || u)}</a>`).join('')}</div>`;
    if (e.video !== false) {
      const yq = encodeURIComponent('GTA 6 ' + e.title + ' guide');
      h += `<div class="box src"><a href="https://www.youtube.com/results?search_query=${yq}">▶ Video-Anleitungen auf YouTube suchen</a>
        <a href="https://www.google.com/search?tbm=isch&q=${yq}">🖼 Bilder zu „${esc(e.title)}“ suchen</a></div>`;
    }
    view.innerHTML = h + '</div>';
  }

  function results(str) {
    setTitle('Suche');
    const r = search(str);
    view.innerHTML = `<div class="meta" style="color:var(--mut);margin:0 2px 8px">${r.length} Treffer für „${esc(str)}“${filterCat ? ' in ' + esc(catOf(filterCat).name) : ''}</div>` + listHTML(r.slice(0, 200), str);
  }

  function settingsView() {
    setTitle('Einstellungen');
    const maxCh = Math.max(1, ...D.entries.map(e => e.chapter || 1));
    let opts = ''; for (let i = 1; i <= maxCh; i++) opts += `<option value="${i}" ${settings.chapter == i ? 'selected' : ''}>Kapitel ${i}</option>`;
    view.innerHTML = `<div class="box">
      <label class="row">Spoiler-Schutz<input type="checkbox" id="sSp" ${settings.spoilers ? 'checked' : ''}></label>
      <label class="row">Ich bin in<select id="sCh">${opts}</select></label>
      <label class="row">Erledigte ausblenden<input type="checkbox" id="sHd" ${settings.hideDone ? 'checked' : ''}></label></div>
      <div class="box"><b>Online-Update der Daten</b><div style="color:var(--mut);font-size:13px">Lädt eine neuere Datei <code>guide-data.json</code>. Dein Fortschritt bleibt erhalten.</div>
      <input type="url" id="sUrl" value="${esc(settings.url)}" placeholder="https://…/guide-data.json">
      <button class="btn" id="upd">Jetzt nach Updates suchen</button><div id="updMsg" style="margin-top:8px;font-size:13px"></div></div>
      <div class="box"><b>Fortschritt</b><br><button class="btn alt" id="exp">Sichern (kopieren)</button> <button class="btn alt" id="rst">Alles zurücksetzen</button><div id="expMsg" style="font-size:12px;word-break:break-all;margin-top:8px"></div></div>
      <div class="box" style="font-size:13px;color:var(--mut)">Inoffizieller, nicht-kommerzieller Fan-Guide. „Grand Theft Auto“ und „GTA“ sind Marken von Take-Two Interactive. Alle Texte sind eigene Zusammenfassungen. Bilder, Karten und Videos der Quellseiten sind über Links erreichbar und gehören ihren Urhebern.</div>
      <div class="box"><b>Quellen</b><div class="src">${(D.sources || []).map(s => `<a href="${esc(s.url)}">${esc(s.name)}</a>`).join('')}</div></div>`;
    $('#sSp').onchange = ev => { settings.spoilers = ev.target.checked; saveS(); };
    $('#sCh').onchange = ev => { settings.chapter = +ev.target.value; saveS(); };
    $('#sHd').onchange = ev => { settings.hideDone = ev.target.checked; saveS(); };
    $('#sUrl').onchange = ev => { settings.url = ev.target.value.trim(); saveS(); };
    $('#upd').onclick = () => update(true);
    $('#exp').onclick = () => { const t = btoa(unescape(encodeURIComponent(JSON.stringify(done)))); $('#expMsg').textContent = t; try { navigator.clipboard.writeText(t); } catch (e) { } };
    $('#rst').onclick = () => { if (confirm('Wirklich den gesamten Fortschritt löschen?')) { Object.keys(done).forEach(k => delete done[k]); LS.set('done', done); $('#expMsg').textContent = 'Zurückgesetzt.'; } };
  }
  function saveS() { LS.set('settings', settings); }

  async function update(manual) {
    const msg = $('#updMsg');
    if (!settings.url) { if (msg) msg.textContent = 'Keine Update-Adresse eingetragen.'; return; }
    try {
      if (msg) msg.textContent = 'Lade …';
      const r = await fetch(settings.url + (settings.url.includes('?') ? '&' : '?') + 't=' + Date.now(), { cache: 'no-store' });
      if (!r.ok) throw new Error('HTTP ' + r.status);
      const nd = await r.json();
      if (!nd.entries || !nd.categories) throw new Error('Ungültige Datei');
      if (nd.version > D.version) { D = nd; LS.set('data', nd); index = null; if (msg) msg.textContent = 'Aktualisiert auf Version ' + nd.version + ' (' + nd.updated + ').'; }
      else if (msg) msg.textContent = 'Du hast bereits die neueste Version (' + D.version + ').';
    } catch (err) { if (msg && manual) msg.textContent = 'Update fehlgeschlagen: ' + err.message; }
  }

  function renderChips() {
    chips.innerHTML = `<button class="chip ${!filterCat ? 'on' : ''}" data-f="">Alle</button>` +
      D.categories.map(c => `<button class="chip ${filterCat === c.id ? 'on' : ''}" data-f="${c.id}">${c.icon} ${esc(c.name)}</button>`).join('');
  }

  /* ---------- Events ---------- */
  document.addEventListener('click', ev => {
    const t = ev.target.closest('[data-chk],[data-cat],[data-id],[data-q],[data-f],[data-map]');
    if (!t) return;
    if (t.dataset.chk) {
      ev.stopPropagation();
      const id = t.dataset.chk;
      if (done[id]) delete done[id]; else done[id] = Date.now();
      LS.set('done', done);
      const [f, a] = stack[stack.length - 1]; if (q.value) results(q.value); else f(a);
      return;
    }
    if (t.dataset.cat) return go(category, t.dataset.cat);
    if (t.dataset.map) return go(mapView);
    if (t.dataset.f !== undefined) { filterCat = t.dataset.f || null; renderChips(); if (q.value) results(q.value); else if (filterCat) go(category, filterCat); else { stack.length = 0; go(home); } return; }
    if (t.dataset.q) { q.value = t.dataset.q; return results(q.value); }
    if (t.dataset.id) {
      const e = D.entries.find(x => x.id === t.dataset.id);
      if (e && isSpoiler(e)) { revealed.add(e.id); t.classList.remove('spoil'); t.querySelector('.s').textContent = e.sub || ''; const n = t.querySelector('.spoilnote'); if (n) n.remove(); return; }
      q.value = ''; return go(detail, t.dataset.id);
    }
  });
  let tmr;
  q.addEventListener('input', () => { clearTimeout(tmr); tmr = setTimeout(() => { if (q.value.trim()) results(q.value); else { const [f, a] = stack[stack.length - 1]; f(a); } }, 120); });
  $('#backBtn').onclick = () => window.goBack();
  $('#setBtn').onclick = () => go(settingsView);
  $('#title').onclick = () => { stack.length = 0; q.value = ''; filterCat = null; renderChips(); go(home); };

  renderChips();
  go(home);
  update(false);
})();
