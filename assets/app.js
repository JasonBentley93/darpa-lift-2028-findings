/* The site is a shell: every page is fetched from /content and /data when it is opened,
   so a commit to those folders shows up on the next load. Nothing is built. */
(function () {
  'use strict';
  const $ = s => document.querySelector(s);
  const BUNDLE = window.__BUNDLE__ || null;   // used only by the offline preview file
  let SITE = null;
  let current = '';            // "page" or "source/alias" now on screen
  let currentText = '';
  let redraws = [];

  const esc = s => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
  const slug = s => s.toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-+|-+$/g, '');

  async function load(path) {
    if (BUNDLE) {
      if (BUNDLE[path] === undefined) throw new Error(path + ' is not in this preview file');
      return BUNDLE[path];
    }
    const res = await fetch(path + '?v=' + Date.now(), { cache: 'no-store' });
    if (!res.ok) throw new Error(path + ' returned ' + res.status);
    return res.text();
  }

  /* ---------- tags: {{log#2}}  {{!fm}}  {{superseded 2026-11-27}} ---------- */
  function tag(body) {
    body = body.trim();
    if (body[0] === '!') {
      const a = SITE.assumptions[body.slice(1)];
      return a ? `<a class="assume" href="#/home/assumptions" title="${esc(a.text)}">${esc(a.label)}</a>` : esc(body);
    }
    if (body.startsWith('superseded')) {
      const date = body.slice('superseded'.length).trim();
      return `<span class="sup">superseded${date ? ' ' + esc(date) : ''}</span>`;
    }
    const [target, label] = body.split('=');      // alias#section=extra words
    const [alias, ref] = target.split('#');
    const s = SITE.sources[alias];
    if (!s) return esc('{{' + body + '}}');
    const sec = ref && s.numbered && /^\d+$/.test(ref.split('-')[0]) ? ' §' + ref.split('-')[0] : '';
    const where = ref ? ', section "' + ref.replace(/-/g, ' ') + '"' : '';
    return `<a class="src" href="#/source/${alias}${ref ? '/' + ref : ''}" title="${esc('Source: ' + s.title + where)}">${esc(s.short + sec + (label ? ', ' + label : ''))}</a>`;
  }
  const expandTags = html => html.replace(/\{\{([^{}]+)\}\}/g, (_, b) => tag(b));

  /* ---------- Markdown ---------- */
  marked.use({
    gfm: true,
    tokenizer: {
      // only ~~double~~ tildes strike through; a single "~" means "about"
      del(src) {
        const m = /^~~(?=[^\s~])([\s\S]*?[^\s~])~~(?!~)/.exec(src);
        if (m) return { type: 'del', raw: m[0], text: m[1], tokens: this.lexer.inlineTokens(m[1]) };
        return undefined;
      }
    }
  });

  function renderMarkdown(text, route) {
    const box = document.createElement('div');
    box.innerHTML = marked.parse(text);
    // tags are expanded in text nodes only, never inside code
    const walker = document.createTreeWalker(box, NodeFilter.SHOW_TEXT);
    const nodes = [];
    while (walker.nextNode()) if (walker.currentNode.nodeValue.includes('{{') && !walker.currentNode.parentElement.closest('code,pre')) nodes.push(walker.currentNode);
    nodes.forEach(n => {
      const t = document.createElement('template');
      t.innerHTML = expandTags(esc(n.nodeValue));
      n.replaceWith(t.content);
    });
    decorate(box, route);
    return box;
  }

  function headingText(h) {
    const c = h.cloneNode(true);
    c.querySelectorAll('.assume,.src,.sup,.anchor').forEach(n => n.remove());
    return c.textContent.trim();
  }

  function decorate(box, route) {
    const seen = {};
    box.querySelectorAll('h1,h2,h3,h4,h5').forEach(h => {
      let id = slug(headingText(h)) || 'section';
      seen[id] = (seen[id] || 0) + 1;
      if (seen[id] > 1) id += '-' + seen[id];
      h.id = id;
      if (h.tagName !== 'H1') {
        const a = document.createElement('a');
        a.className = 'anchor'; a.href = `#/${route}/${id}`; a.textContent = '#';
        a.setAttribute('aria-label', 'Link to this section');
        h.appendChild(a);
      }
    });
    box.querySelectorAll('blockquote').forEach(q => {
      const p = q.querySelector('p');
      if (p && p.textContent.trim().startsWith('[conflict]')) {
        q.classList.add('conflict');
        p.innerHTML = p.innerHTML.replace('[conflict]', '<span class="conflict-label">Conflict</span>');
      }
    });
    box.querySelectorAll('p').forEach(p => { if (/^Source:/.test(p.textContent)) p.classList.add('source'); });
    box.querySelectorAll('em').forEach(e => { if (/^Superseded/.test(e.textContent)) e.classList.add('was'); });
    box.querySelectorAll('table').forEach(t => {
      const head = [...t.querySelectorAll('thead th')].map(c => c.textContent.trim());
      const old = head.indexOf('Superseded value');
      if (old >= 0) t.querySelectorAll('tbody tr').forEach(tr => tr.children[old] && tr.children[old].classList.add('struck'));
      const wrap = document.createElement('div');
      wrap.className = 'tw' + (head.length > 7 ? ' wide' : '') + (head.length <= 3 ? ' fits' : '');
      if (old >= 0 || head.includes('One side')) {   // one block per row on a phone
        wrap.classList.add('stack');
        t.querySelectorAll('tbody tr').forEach(tr => [...tr.children].forEach((td, i) => { td.dataset.label = head[i] || ''; }));
      }
      t.replaceWith(wrap);
      wrap.appendChild(t);
    });
    box.querySelectorAll('a[href^="http"]').forEach(a => { a.rel = 'noopener'; });
    if (BUNDLE) noDownloads(box);
    monoNumbers(box);
  }

  /* the single-file preview carries no files to download, so those links become text */
  function noDownloads(root) {
    root.querySelectorAll('a[href^="sources/"], a[href^="data/"]').forEach(a => a.replaceWith(...a.childNodes));
  }

  /* numbers and their units are set in the monospaced face */
  const UNIT = '(?:kWh|kW|Wh/kg|W/kg|kg/m³|kg|lbf|lb/ft²|lb|N·m/kg|N·m|rpm|RPM|nm|ft/s|ft²|ft|in|mm|m/s²|m/s|m²|MPa|mph|min|m|g|N|V|A|W|s|h|%|°C|°|×)';
  const NUM = new RegExp(`(?<![A-Za-z0-9_])[≈±+−\\-Φ<>≤≥]?\\d(?:[\\d,]*\\d)?(?:\\.\\d+)?(?:\\s?[–/×]\\s?[+−\\-]?\\d(?:[\\d,]*\\d)?(?:\\.\\d+)?)*(?:[ \\u00a0]?${UNIT}(?![A-Za-z]))?(?![A-Za-z0-9])`, 'g');
  function monoNumbers(root) {
    const walker = document.createTreeWalker(root, NodeFilter.SHOW_TEXT);
    const nodes = [];
    while (walker.nextNode()) {
      const n = walker.currentNode;
      if (/\d/.test(n.nodeValue) && !n.parentElement.closest('code,pre,a.src,.assume,.sup,h1,h2,h3,h4,.num,svg')) nodes.push(n);
    }
    nodes.forEach(n => {
      const s = n.nodeValue;
      NUM.lastIndex = 0;
      let m, last = 0;
      const frag = document.createDocumentFragment();
      while ((m = NUM.exec(s))) {
        frag.appendChild(document.createTextNode(s.slice(last, m.index)));
        const span = document.createElement('span');
        span.className = 'num'; span.textContent = m[0];
        frag.appendChild(span);
        last = m.index + m[0].length;
      }
      if (!last) return;
      frag.appendChild(document.createTextNode(s.slice(last)));
      n.replaceWith(frag);
    });
  }

  /* ---------- charts declared in Markdown ---------- */
  async function mountCharts(root) {
    for (const code of [...root.querySelectorAll('pre > code.language-chart, pre > code.language-cases')]) {
      const pre = code.parentElement;
      const host = document.createElement(code.classList.contains('language-cases') ? 'div' : 'figure');
      try {
        const spec = JSON.parse(code.textContent);
        pre.replaceWith(host);
        if (code.classList.contains('language-cases')) {
          redraws.push(Charts.casesView(host, spec, await load(spec.file)));
        } else {
          const after = [...root.querySelectorAll('table')].find(t => host.compareDocumentPosition(t) & Node.DOCUMENT_POSITION_FOLLOWING);
          if (after) redraws.push(Charts.lineChart(host, spec, after));
        }
      } catch (e) {
        host.textContent = 'Chart could not be drawn: ' + e.message;
        if (pre.isConnected) pre.replaceWith(host);
      }
    }
  }

  /* ---------- GitHub: last-updated dates and changelog ---------- */
  function repo() {
    if (SITE.repo) return SITE.repo;
    const host = location.hostname;
    if (host.endsWith('.github.io')) {
      const name = location.pathname.split('/').filter(Boolean)[0];
      return host.split('.')[0] + '/' + (name && !name.includes('.') ? name : host);
    }
    return '';
  }

  async function commits(path, count) {
    const url = `https://api.github.com/repos/${repo()}/commits?sha=${SITE.branch || 'main'}&path=${encodeURIComponent(path)}&per_page=${count}`;
    const key = 'gh:' + url;
    let cached = null;
    try { cached = JSON.parse(sessionStorage.getItem(key)); } catch (e) { /* storage unavailable */ }
    if (cached && Date.now() - cached.t < 120000) return cached.d;
    const res = await fetch(url, { headers: { Accept: 'application/vnd.github+json' } });
    if (!res.ok) {
      if (cached) return cached.d;
      throw new Error(res.status === 403 || res.status === 429 ? 'GitHub request limit reached; try again within an hour' : 'GitHub returned ' + res.status);
    }
    const d = (await res.json()).map(c => ({ sha: c.sha, date: c.commit.committer.date, message: c.commit.message, url: c.html_url }));
    try { sessionStorage.setItem(key, JSON.stringify({ t: Date.now(), d })); } catch (e) { /* ignore */ }
    return d;
  }

  const day = iso => new Date(iso).toLocaleDateString('en-US', { year: 'numeric', month: 'short', day: 'numeric' });
  const stamp = iso => new Date(iso).toLocaleString('en-US', { year: 'numeric', month: 'short', day: 'numeric', hour: 'numeric', minute: '2-digit' });

  function lastUpdated(file, slot) {
    if (!repo()) { slot.textContent = 'Preview copy. The live site shows the date of the latest commit here.'; return; }
    slot.textContent = 'Checking the latest commit…';
    commits(file, 1).then(list => {
      if (!list.length) { slot.textContent = 'No commit found for ' + file + '.'; return; }
      slot.innerHTML = `Last updated ${esc(stamp(list[0].date))} (<a href="${esc(list[0].url)}">commit ${esc(list[0].sha.slice(0, 7))}</a>)`;
    }).catch(e => { slot.textContent = 'Last-updated date unavailable: ' + e.message + '.'; });
  }

  async function changelog(root) {
    root.innerHTML = '<h1>Changelog</h1><p class="meta">Commits that changed /content or /data, newest first.</p>';
    const out = document.createElement('div');
    root.appendChild(out);
    if (!repo()) { out.innerHTML = '<p>This preview copy has no commit history. On the live site this page lists every finding, decision and superseded value from the commit messages.</p>'; return; }
    out.textContent = 'Reading commit history…';
    try {
      const both = (await Promise.all([commits('content', 100), commits('data', 100)])).flat();
      const list = [...new Map(both.map(c => [c.sha, c])).values()].sort((a, b) => b.date.localeCompare(a.date));
      const rows = list.map(c => {
        const lines = c.message.split('\n').filter(l => !/^(co-authored-by|claude-session|signed-off-by):/i.test(l.trim()) && !l.includes('Generated with ['));
        const m = lines[0].match(/^(finding|decision|supersede):\s*(.*)$/i);
        const type = m ? m[1].toLowerCase() : '';
        const body = lines.slice(1).join('\n').trim();
        return `<tr><td class="num">${esc(day(c.date))}</td><td>${type === 'supersede' ? '<span class="sup">supersede</span>' : esc(type || 'other')}</td>` +
          `<td>${esc(m ? m[2] : lines[0])}${body ? '<span class="rownote">' + esc(body) + '</span>' : ''}</td>` +
          `<td><a class="src" href="${esc(c.url)}">${esc(c.sha.slice(0, 7))}</a></td></tr>`;
      }).join('');
      out.innerHTML = list.length
        ? `<div class="tw"><table><thead><tr><th>Date</th><th>Type</th><th>Change</th><th>Commit</th></tr></thead><tbody>${rows}</tbody></table></div>`
        : '<p>No commits yet. See UPDATING.md in the repository.</p>';
    } catch (e) {
      out.innerHTML = `<p class="error">The history could not be read: ${esc(e.message)}.</p>`;
    }
  }

  /* ---------- home ---------- */
  function refsCell(item) { return (item.src || []).map(s => tag(s)).join(' '); }
  const assumeTags = item => (item.assume || []).map(a => tag('!' + a)).join('');

  async function home(root, texts) {
    const [json, assumptions] = texts;
    const d = JSON.parse(json);
    let html = `<h1>Current baseline</h1><p class="meta">Baseline as of ${esc(d.as_of)}. <span id="updated"></span></p>`;
    html += `<p class="status">${esc(d.status.text)} ${refsCell(d.status)} ${assumeTags(d.status)}</p>`;
    d.groups.forEach(g => {
      html += `<h2 id="${slug(g.title)}"><a href="#/${esc(g.link)}">${esc(g.title)}</a></h2>`;
      if (g.note) html += `<p>${esc(g.note)} ${assumeTags(g)}</p>`;
      html += '<div class="tw fits"><table><thead><tr>' + g.columns.map(c => `<th>${esc(c)}</th>`).join('') + '<th>Source</th></tr></thead><tbody>';
      g.rows.forEach(r => {
        const last = r.cells.length - 1;
        const at = r.at !== undefined ? r.at : last;   // which cell carries the assumption tags
        html += '<tr>' + r.cells.map((c, i) => i === 0 ? `<td>${esc(c)}</td>`
          : `<td class="val">${esc(c)}${i === at ? ' ' + assumeTags(r) : ''}${i === last && r.note ? `<span class="rownote">${esc(r.note)}</span>` : ''}</td>`).join('')
          + `<td class="refs">${refsCell(r)}</td></tr>`;
      });
      html += '</tbody></table></div>';
    });
    if (d.next && d.next.length) {
      html += '<h2 id="next">Next</h2><ul>' + d.next.map(n => `<li><a href="#/${esc(n.link)}">${esc(n.text)}</a> ${refsCell(n)}</li>`).join('') + '</ul>';
    }
    const box = document.createElement('div');
    box.className = 'sheet';
    box.innerHTML = html;
    monoNumbers(box);
    box.appendChild(renderMarkdown(assumptions, 'home'));
    root.appendChild(box);
    lastUpdated('data/baseline.json', box.querySelector('#updated'));
  }

  /* ---------- sources ---------- */
  function sourcesIndex(root) {
    const rows = Object.entries(SITE.sources).map(([k, s]) => `<tr><td><a href="#/source/${k}">${esc(s.title)}</a></td><td><a class="src" href="${esc(s.file)}" download>${esc(s.file)}</a></td></tr>`).join('');
    root.innerHTML = `<h1>Sources</h1><p>Every source tag on the site opens the passage it points to. These are public copies: private links, local file paths and personal handles are removed.</p>
      <div class="tw"><table><thead><tr><th>Document</th><th>File</th></tr></thead><tbody>${rows}<tr><td>DARPA rules, original PDF</td><td><a class="src" href="sources/darpa-dlc-1-rules.pdf">sources/darpa-dlc-1-rules.pdf</a></td></tr></tbody></table></div>`;
    if (BUNDLE) noDownloads(root);
  }

  async function sourceView(root, alias) {
    const s = SITE.sources[alias];
    if (!s) throw new Error('unknown source ' + alias);
    const text = await load(s.file);
    currentText = text;
    const head = document.createElement('p');
    head.className = 'meta';
    head.innerHTML = `Source document. <a href="#/sources">All sources</a>. <a href="${esc(s.file)}" download>Download ${esc(s.file.split('/').pop())}</a>`;
    if (BUNDLE) noDownloads(head);
    root.appendChild(head);
    if (s.code) {
      const h = document.createElement('h1'); h.textContent = s.title;
      const pre = document.createElement('pre'); pre.textContent = text;
      root.append(h, pre);
    } else {
      const box = renderMarkdown(text, 'source/' + alias);
      root.append(...box.childNodes);
    }
  }

  /* ---------- navigation ---------- */
  function buildNav() {
    $('#nav').innerHTML = SITE.pages.map(p => `<li data-id="${p.id}"><a href="#/${p.id}">${esc(p.title)}</a></li>`).join('');
  }
  function markNav(id, base) {
    document.querySelectorAll('#nav li').forEach(li => {
      const a = li.querySelector('a');
      li.querySelector('ul')?.remove();
      if (li.dataset.id !== id) { a.removeAttribute('aria-current'); return; }
      a.setAttribute('aria-current', 'page');
      const heads = [...document.querySelectorAll('#page h2')];
      if (heads.length > 1) {
        const ul = document.createElement('ul');
        ul.innerHTML = heads.map(h => `<li><a href="#/${base || id}/${h.id}">${esc(headingText(h))}</a></li>`).join('');
        li.appendChild(ul);
      }
    });
  }

  function parseRoute() {
    const parts = location.hash.replace(/^#\/?/, '').split('/').filter(Boolean).map(decodeURIComponent);
    if (parts[0] === 'source') return { key: 'source/' + parts[1], page: 'source', alias: parts[1], anchor: parts[2] || '' };
    const page = parts[0] || 'home';
    return { key: page, page, anchor: parts[1] || '' };
  }

  function scrollToAnchor(anchor) {
    if (!anchor) { window.scrollTo(0, 0); return; }
    const all = [...document.querySelectorAll('#page [id]')];
    const el = all.find(n => n.id === anchor) || all.find(n => n.id.startsWith(anchor + '-'));
    if (el) el.scrollIntoView();
  }

  let token = 0;
  async function route(force) {
    if (location.hash === '#main') return;
    const r = parseRoute();
    closeMenu();
    Charts.hideTip();
    if (!force && r.key === current) { scrollToAnchor(r.anchor); return; }
    const my = ++token;
    const root = document.createElement('div');
    root.id = 'page';
    redraws = [];
    const page = SITE.pages.find(p => p.id === r.page);
    try {
      let title = page ? page.title : '';
      if (r.page === 'source') { await sourceView(root, r.alias); title = SITE.sources[r.alias].title; }
      else if (!page) { root.innerHTML = '<h1>No such page</h1><p><a href="#/home">Go to the baseline</a></p>'; }
      else if (r.page === 'home') {
        const texts = await Promise.all([load(page.file), load('content/assumptions.md')]);
        currentText = texts.join('\n');
        await home(root, texts);
        title = 'Current baseline';
      }
      else if (r.page === 'changelog') await changelog(root);
      else if (r.page === 'sources') sourcesIndex(root);
      else {
        currentText = await load(page.file);
        const box = renderMarkdown(currentText, r.page);
        const meta = document.createElement('p');
        meta.className = 'meta';
        const h1 = box.querySelector('h1');
        if (h1) h1.after(meta); else box.prepend(meta);
        root.append(...box.childNodes);
        lastUpdated(page.file, meta);
      }
      if (my !== token) return;
      $('#page').replaceWith(root);
      current = r.key;
      document.title = title + ' | DARPA Lift 2028 findings';
      await mountCharts(root);
      markNav(r.page === 'source' ? 'sources' : r.page, r.key);
      scrollToAnchor(r.anchor);
      if (r.anchor && document.fonts) document.fonts.ready.then(() => scrollToAnchor(r.anchor));
    } catch (e) {
      if (my !== token) return;
      root.innerHTML = `<h1>This page did not load</h1><p class="error">${esc(e.message)}. Reload to try again.</p>`;
      $('#page').replaceWith(root);
      current = '';
    }
  }

  /* when the tab is looked at again, reload the page if its file changed */
  async function refreshIfChanged() {
    if (BUNDLE || document.visibilityState !== 'visible') return;
    const r = parseRoute();
    const page = SITE.pages.find(p => p.id === r.page);
    if (!page || !page.file) return;
    try {
      let text = await load(page.file);
      if (r.page === 'home') text = [text, await load('content/assumptions.md')].join('\n');
      if (text !== currentText) {
        const y = window.scrollY;
        await route(true);
        window.scrollTo(0, y);
      }
    } catch (e) { /* offline: keep what is on screen */ }
  }

  /* ---------- search ---------- */
  let index = null;
  function plain(s) {
    return s.replace(/\{\{[^}]*\}\}/g, '').replace(/\[([^\]]*)\]\([^)]*\)/g, '$1').replace(/[*`|>]/g, ' ').replace(/\\~/g, '~').replace(/-{3,}/g, ' ').replace(/\s+/g, ' ').trim();
  }
  function indexMarkdown(text, route, title, rank) {
    const out = [];
    const seen = {};
    let head = title, id = '', buf = [], fence = false;
    const push = () => { const t = plain(buf.join(' ')); if (t || id) out.push({ route, title, head, id, text: t, rank }); buf = []; };
    text.split('\n').forEach(line => {
      if (line.startsWith('```')) { fence = !fence; return; }
      const m = !fence && line.match(/^(#{1,5})\s+(.*)$/);
      if (m) {
        push();
        head = plain(m[2]);
        let s = slug(head) || 'section';
        seen[s] = (seen[s] || 0) + 1;
        id = seen[s] > 1 ? s + '-' + seen[s] : s;
        if (m[1] === '#') id = '';
      } else if (!fence) buf.push(line);
    });
    push();
    return out;
  }
  async function buildIndex() {
    const jobs = [];
    SITE.pages.filter(p => p.file && p.id !== 'home').forEach(p => jobs.push(load(p.file).then(t => indexMarkdown(t, p.id, p.title, 0))));
    jobs.push(load('data/baseline.json').then(t => {
      const d = JSON.parse(t);
      return d.groups.map(g => ({ route: 'home', title: 'Home', head: g.title, id: slug(g.title), rank: 0, text: [g.note || ''].concat(g.rows.map(r => r.cells.join(' '))).join(' · ') }));
    }));
    jobs.push(load('content/assumptions.md').then(t => indexMarkdown(t, 'home', 'Home', 0)));
    Object.entries(SITE.sources).filter(([, s]) => !s.code).forEach(([k, s]) => jobs.push(load(s.file).then(t => indexMarkdown(t, 'source/' + k, s.short, 1))));
    const parts = await Promise.all(jobs.map(j => j.catch(() => [])));
    return parts.flat();
  }
  function highlight(text, terms) {
    let out = esc(text);
    terms.forEach(t => { out = out.replace(new RegExp(esc(t).replace(/[.*+?^${}()|[\]\\]/g, '\\$&'), 'gi'), '\u0001$&\u0002'); });
    return out.replace(/\u0001/g, '<mark>').replace(/\u0002/g, '</mark>');
  }
  async function search() {
    const q = $('#q').value.trim().toLowerCase();
    const box = $('#results');
    if (q.length < 2) { box.hidden = true; $('#nav').hidden = false; return; }
    if (!index) index = buildIndex();
    const entries = await index;
    if (q !== $('#q').value.trim().toLowerCase()) return;
    const terms = q.split(/\s+/);
    const hits = entries.map(e => {
      const hay = (e.head + ' ' + e.text).toLowerCase();
      if (!terms.every(t => hay.includes(t))) return null;
      const inHead = terms.every(t => e.head.toLowerCase().includes(t));
      return { e, score: e.rank * 10 + (inHead ? 0 : 5) };
    }).filter(Boolean).sort((a, b) => a.score - b.score).slice(0, 40);
    box.innerHTML = hits.length ? hits.map(({ e }) => {
      const at = Math.max(0, e.text.toLowerCase().indexOf(terms[0]) - 40);
      const snip = (at ? '…' : '') + e.text.slice(at, at + 130);
      return `<a href="#/${e.route}${e.id ? '/' + e.id : ''}"><b>${highlight(e.head, terms)}</b><span>${e.rank ? 'Source: ' : ''}${esc(e.title)}</span><span>${highlight(snip, terms)}</span></a>`;
    }).join('') : '<p>Nothing matches. Try one word, or a number with its unit.</p>';
    box.hidden = false;
    $('#nav').hidden = true;
  }

  function closeMenu() {
    $('#sidebar').classList.remove('open');
    $('#menu').setAttribute('aria-expanded', 'false');
  }

  async function start() {
    try {
      SITE = JSON.parse(await load('data/site.json'));
    } catch (e) {
      $('#page').innerHTML = `<h1>The site did not load</h1><p class="error">${esc(e.message)}. Opened from a file? Serve the folder instead: python3 -m http.server</p>`;
      return;
    }
    buildNav();
    $('#menu').addEventListener('click', () => {
      const open = $('#sidebar').classList.toggle('open');
      $('#menu').setAttribute('aria-expanded', String(open));
    });
    let timer;
    $('#q').addEventListener('input', () => { clearTimeout(timer); timer = setTimeout(search, 120); });
    $('#q').addEventListener('focus', () => { if (!index) index = buildIndex(); });
    $('#q').addEventListener('keydown', e => {
      if (e.key === 'Enter') { const a = $('#results a'); if (a) { location.hash = a.getAttribute('href'); closeMenu(); } }
      if (e.key === 'Escape') { $('#q').value = ''; search(); }
    });
    $('#results').addEventListener('click', e => { if (e.target.closest('a')) closeMenu(); });
    $('#sidebar').addEventListener('click', e => { if (e.target.closest('#nav a')) closeMenu(); });
    document.querySelector('.skip').addEventListener('click', e => { e.preventDefault(); $('#main').focus(); });
    document.addEventListener('keydown', e => { if (e.key === 'Escape') closeMenu(); });
    window.addEventListener('hashchange', () => route(false));
    window.addEventListener('scroll', () => Charts.hideTip(), { passive: true });
    let rz;
    let width = window.innerWidth;
    window.addEventListener('resize', () => {
      if (window.innerWidth === width) return;
      width = window.innerWidth;
      clearTimeout(rz); rz = setTimeout(() => redraws.forEach(f => f && f()), 150);
    });
    document.addEventListener('visibilitychange', refreshIfChanged);
    setInterval(refreshIfChanged, 180000);
    route(true);
  }
  start();
})();
