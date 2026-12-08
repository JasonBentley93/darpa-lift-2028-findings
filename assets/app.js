/* The site is a shell: every page is fetched from /content and /data when it is opened,
   so a commit to those folders shows up on the next load. Nothing is built.
   Pages render as encyclopedia articles: source tags become numbered footnotes, collected
   under "References" at the bottom of each page and linked to the passage that justifies them. */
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
  const fileCache = {};

  async function load(path) {
    if (BUNDLE) {
      if (BUNDLE[path] === undefined) throw new Error(path + ' is not in this preview file');
      return BUNDLE[path];
    }
    const res = await fetch(path + '?v=' + Date.now(), { cache: 'no-store' });
    if (!res.ok) throw new Error(path + ' returned ' + res.status);
    return res.text();
  }
  function loadCached(path) {
    if (!fileCache[path]) fileCache[path] = load(path).catch(e => { delete fileCache[path]; throw e; });
    return fileCache[path];
  }

  /* ---------- citations ---------- */
  // {{log#2}} {{trade#validation}}  source document passages
  // {{>rotor-trade#cfd-check}}       a section of another page on this site
  // {{!fm}}                          an assumption, listed under "Notes"
  // {{superseded 2026-11-27}}        inline marker
  function newCites() { return { refs: new Map(), notes: new Map() }; }
  const letters = i => { let s = ''; i++; while (i > 0) { const r = (i - 1) % 26; s = String.fromCharCode(97 + r) + s; i = Math.floor((i - 1) / 26); } return s; };

  function citeHTML(body, ctx, route) {
    body = body.trim();
    if (body.startsWith('superseded')) {
      const date = body.slice('superseded'.length).trim();
      return `<sup class="inline-tmpl">[<i>superseded${date ? ' ' + esc(date) : ''}</i>]</sup>`;
    }
    if (body[0] === '!') {
      const key = body.slice(1);
      const a = SITE.assumptions[key];
      if (!a) return '';
      let n = ctx.notes.get(key);
      if (!n) { n = { i: ctx.notes.size, text: a.text, uses: 0 }; ctx.notes.set(key, n); }
      const k = n.uses++;
      const id = `cite-ref-note-${key}-${k}`;
      return `<sup class="reference" id="${id}"><a href="#/${route}/cite-note-note-${esc(key)}">[${letters(n.i)}]</a></sup>`;
    }
    const [target, extra] = body.split('=');
    let key, href, kind, page = null, src = null, anchor;
    if (target[0] === '>') {
      const [pid, a] = target.slice(1).split('#');
      page = SITE.pages.find(p => p.id === pid);
      if (!page) return '';
      anchor = a || ''; kind = 'page';
      key = 'p:' + pid + '#' + anchor;
      href = '#/' + pid + (anchor ? '/' + anchor : '');
    } else {
      const [alias, a] = target.split('#');
      src = SITE.sources[alias];
      if (!src) return '';
      anchor = a || ''; kind = 'src';
      key = 's:' + alias + '#' + anchor;
      href = '#/source/' + alias + (anchor ? '/' + anchor : '');
    }
    let r = ctx.refs.get(key);
    if (!r) { r = { n: ctx.refs.size + 1, kind, page, src, anchor, href, extra: extra || '', uses: 0 }; ctx.refs.set(key, r); }
    const k = r.uses++;
    return `<sup class="reference" id="cite-ref-${r.n}-${k}"><a href="#/${route}/cite-note-${r.n}">[${r.n}]</a></sup>`;
  }

  /* expand tags in the text nodes of a rendered block; tags in headings are dropped */
  function expandTags(root, ctx, route) {
    const walker = document.createTreeWalker(root, NodeFilter.SHOW_TEXT);
    const nodes = [];
    while (walker.nextNode()) {
      const n = walker.currentNode;
      if (n.nodeValue.includes('{{') && !n.parentElement.closest('code,pre')) nodes.push(n);
    }
    nodes.forEach(n => {
      const inHead = n.parentElement.closest('h1,h2,h3,h4,h5,h6');
      const v = n.nodeValue, re = /\s*\{\{([^{}]+)\}\}/g;
      let html = '', last = 0, m;
      while ((m = re.exec(v))) { html += esc(v.slice(last, m.index)) + (inHead ? '' : citeHTML(m[1], ctx, route)); last = m.index + m[0].length; }
      html += esc(v.slice(last));
      const t = document.createElement('template');
      t.innerHTML = html;
      n.replaceWith(t.content);
    });
  }

  /* heading texts of a Markdown file, by slug, for reference labels */
  const headCache = {};
  function plainHead(s) { return s.replace(/\{\{[^}]*\}\}/g, '').replace(/\[([^\]]*)\]\([^)]*\)/g, '$1').replace(/[*`]/g, '').trim(); }
  async function headings(file) {
    if (!headCache[file]) headCache[file] = loadCached(file).then(t => {
      const map = [];
      let fence = false;
      t.split('\n').forEach(line => {
        if (line.startsWith('```')) { fence = !fence; return; }
        const m = !fence && line.match(/^(#{1,5})\s+(.*)$/);
        if (m) map.push({ level: m[1].length, text: plainHead(m[2]), slug: slug(plainHead(m[2])) });
      });
      return map;
    }).catch(() => []);
    return headCache[file];
  }
  function findHead(list, anchor) {
    if (!anchor) return null;
    return list.find(h => h.slug === anchor) || list.find(h => h.slug.startsWith(anchor + '-')) || list.find(h => h.slug.startsWith(anchor)) ||
      (/^\d+$/.test(anchor) ? list.find(h => h.slug.startsWith(anchor + '-') || h.text.startsWith(anchor + '.')) : null);
  }
  async function refLabel(r) {
    if (r.kind === 'page') {
      const title = r.page.title;
      if (!r.anchor || !/\.md$/.test(r.page.file || '')) return `<a href="${esc(r.href)}">${esc(title)}</a>.`;
      const h = findHead(await headings(r.page.file), r.anchor);
      return h ? `<a href="${esc(r.href)}">"${esc(h.text)}"</a>. <i>${esc(title)}</i>.` : `<a href="${esc(r.href)}">${esc(title)}</a>.`;
    }
    const s = r.src;
    if (s.code) return `<a href="${esc(r.href)}"><code>${esc(s.title)}</code></a> (source code).`;
    if (!r.anchor) return `<a href="${esc(r.href)}"><i>${esc(s.title)}</i></a>.`;
    const h = findHead(await headings(s.file), r.anchor);
    const sec = h ? `"${esc(h.text)}"` : esc(r.anchor.replace(/-/g, ' '));
    return `<a href="${esc(r.href)}">${sec}</a>. <i>${esc(s.title)}</i>.`;
  }

  function referencesHTML(ctx, route) {
    let html = '';
    if (ctx.notes.size) {
      html += '<h2>Notes</h2><div class="reflist"><ol class="notes">';
      [...ctx.notes.entries()].sort((a, b) => a[1].i - b[1].i).forEach(([key, n]) => {
        const backs = n.uses > 1
          ? '^ ' + [...Array(n.uses)].map((_, k) => `<sup><a href="#/${route}/cite-ref-note-${esc(key)}-${k}">${letters(k)}</a></sup>`).join(' ')
          : `<a href="#/${route}/cite-ref-note-${esc(key)}-0">^</a>`;
        html += `<li id="cite-note-note-${esc(key)}"><span class="backs">${backs}</span> ${esc(n.text)} <a href="#/disclaimers">See disclaimers.</a></li>`;
      });
      html += '</ol></div>';
    }
    if (ctx.refs.size) {
      html += '<h2>References</h2><div class="reflist"><ol>';
      [...ctx.refs.values()].forEach(r => {
        const backs = r.uses > 1
          ? '^ ' + [...Array(r.uses)].map((_, k) => `<sup><a href="#/${route}/cite-ref-${r.n}-${k}">${letters(k)}</a></sup>`).join(' ')
          : `<a href="#/${route}/cite-ref-${r.n}-0">^</a>`;
        html += `<li id="cite-note-${r.n}"><span class="backs">${backs}</span> <span class="ref-text" data-n="${r.n}"><a href="${esc(r.href)}">${esc(r.kind === 'page' ? r.page.title : r.src.title)}</a>.</span></li>`;
      });
      html += '</ol></div>';
    }
    return html;
  }
  async function fillLabels(root, ctx) {
    await Promise.all([...ctx.refs.values()].map(async r => {
      const el = root.querySelector(`.ref-text[data-n="${r.n}"]`);
      if (el) el.innerHTML = await refLabel(r);
    }));
  }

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

  function infobox(spec) {
    let h = `<table class="infobox"><caption>${esc(spec.title || '')}</caption><tbody>`;
    if (spec.image) h += `<tr><td colspan="2" class="ib-image"><a href="${esc(spec.image)}"><img src="${esc(spec.image)}" alt="${esc(spec.caption || '')}"></a></td></tr>`;
    if (spec.caption) h += `<tr><td colspan="2" class="ib-caption">${esc(spec.caption)}</td></tr>`;
    (spec.sections || []).forEach(s => {
      if (s.head) h += `<tr><th colspan="2" class="ib-head">${esc(s.head)}</th></tr>`;
      s.rows.forEach(r => { h += `<tr><th scope="row">${esc(r[0])}</th><td>${esc(r[1])}</td></tr>`; });
    });
    return h + '</tbody></table>';
  }

  function renderMarkdown(text, route, ctx) {
    const box = document.createElement('div');
    box.innerHTML = marked.parse(text);
    box.querySelectorAll('pre > code.language-infobox').forEach(code => {
      try {
        const t = document.createElement('template');
        t.innerHTML = infobox(JSON.parse(code.textContent));
        code.parentElement.replaceWith(t.content);
      } catch (e) { /* leave the block as text */ }
    });
    expandTags(box, ctx, route);
    decorate(box, route);
    return box;
  }

  function headingText(h) {
    const c = h.cloneNode(true);
    c.querySelectorAll('sup,.anchor').forEach(n => n.remove());
    return c.textContent.trim();
  }

  function decorate(box, route) {
    const seen = {};
    box.querySelectorAll('h1,h2,h3,h4,h5').forEach(h => {
      let id = slug(headingText(h)) || 'section';
      seen[id] = (seen[id] || 0) + 1;
      if (seen[id] > 1) id += '-' + seen[id];
      h.id = id;
    });
    box.querySelectorAll('blockquote').forEach(q => {
      const p = q.querySelector('p');
      if (p && p.textContent.trim().startsWith('[conflict]')) {
        const div = document.createElement('div');
        div.className = 'ambox';
        p.innerHTML = p.innerHTML.replace('[conflict]', '<span class="ambox-label">Conflicting sources.</span>');
        div.append(...q.childNodes);
        q.replaceWith(div);
      }
    });
    box.querySelectorAll('p').forEach(p => { if (/^Source:/.test(p.textContent)) p.classList.add('source'); });
    box.querySelectorAll('em').forEach(e => { if (/^Superseded/.test(e.textContent)) e.classList.add('was'); });
    box.querySelectorAll('table:not(.infobox)').forEach(t => {
      const head = [...t.querySelectorAll('thead th')].map(c => c.textContent.trim());
      const old = head.indexOf('Superseded value');
      if (old >= 0) t.querySelectorAll('tbody tr').forEach(tr => tr.children[old] && tr.children[old].classList.add('struck'));
      t.classList.add('wikitable');
      const wrap = document.createElement('div');
      wrap.className = 'tw' + (head.length > 7 ? ' wide' : '');
      t.replaceWith(wrap);
      wrap.appendChild(t);
    });
    // a paragraph holding only an image becomes a thumbnail; the paragraph after it is its caption
    box.querySelectorAll('p').forEach(p => {
      const img = p.querySelector('img');
      if (!img || p.textContent.trim() || p.children.length !== 1) return;
      const fig = document.createElement('figure');
      fig.className = 'thumb' + (route === 'home' ? '' : ' wide');
      const a = document.createElement('a');
      a.href = img.getAttribute('src');
      a.appendChild(img);
      fig.appendChild(a);
      const next = p.nextElementSibling;
      const cap = document.createElement('figcaption');
      if (next && next.tagName === 'P' && !next.querySelector('img') && !next.classList.contains('source')) { cap.append(...next.childNodes); next.remove(); }
      else cap.textContent = img.alt || '';
      fig.appendChild(cap);
      p.replaceWith(fig);
    });
    box.querySelectorAll('a[href^="http"]').forEach(a => { a.rel = 'noopener'; });
    if (BUNDLE) noDownloads(box);
  }

  /* the single-file preview carries no files to download, so those links become text */
  function noDownloads(root) {
    root.querySelectorAll('a[href^="sources/"], a[href^="data/"]').forEach(a => a.replaceWith(...a.childNodes));
  }

  /* ---------- charts declared in Markdown ---------- */
  async function mountCharts(root) {
    for (const code of [...root.querySelectorAll('pre > code.language-chart, pre > code.language-cases')]) {
      const pre = code.parentElement;
      const host = document.createElement(code.classList.contains('language-cases') ? 'div' : 'figure');
      if (host.tagName === 'FIGURE') host.className = 'chart';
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

  /* ---------- GitHub: last-edited dates and changelog ---------- */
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

  const MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'];
  const day = iso => { const d = new Date(iso); return `${d.getDate()} ${MONTHS[d.getMonth()]} ${d.getFullYear()}`; };
  const clock = iso => { const d = new Date(iso); return String(d.getHours()).padStart(2, '0') + ':' + String(d.getMinutes()).padStart(2, '0'); };

  function lastEdited(file) {
    const slot = $('#lastmod');
    slot.textContent = '';
    if (!file || !repo()) return;
    commits(file, 1).then(list => {
      if (list.length && slot.dataset.file === file) slot.innerHTML = `This page was last edited on ${esc(day(list[0].date))}, at ${esc(clock(list[0].date))} (<a href="${esc(list[0].url)}">${esc(list[0].sha.slice(0, 7))}</a>).`;
    }).catch(() => { /* leave blank */ });
    slot.dataset.file = file;
  }

  async function changelog(body) {
    const out = document.createElement('div');
    body.appendChild(out);
    if (!repo()) { out.innerHTML = '<p>The commit history appears here on the published site.</p>'; return; }
    out.textContent = 'Reading commit history…';
    try {
      const both = (await Promise.all([commits('content', 100), commits('data', 100)])).flat();
      const list = [...new Map(both.map(c => [c.sha, c])).values()].sort((a, b) => b.date.localeCompare(a.date));
      const rows = list.map(c => {
        const lines = c.message.split('\n').filter(l => !/^(co-authored-by|claude-session|signed-off-by):/i.test(l.trim()) && !l.includes('Generated with ['));
        const m = lines[0].match(/^(finding|decision|supersede):\s*(.*)$/i);
        const type = m ? m[1].toLowerCase() : '';
        return `<tr><td>${esc(day(c.date))}</td><td>${esc(type || 'other')}</td><td>${esc(m ? m[2] : lines[0])}</td><td><a href="${esc(c.url)}">${esc(c.sha.slice(0, 7))}</a></td></tr>`;
      }).join('');
      out.innerHTML = list.length
        ? `<p>Changes to the pages and data, newest first.</p><div class="tw"><table class="wikitable"><thead><tr><th>Date</th><th>Type</th><th>Change</th><th>Commit</th></tr></thead><tbody>${rows}</tbody></table></div>`
        : '<p>No commits yet.</p>';
    } catch (e) {
      out.innerHTML = `<p class="error">The history could not be read: ${esc(e.message)}.</p>`;
    }
  }

  /* ---------- baseline data sheet (data/baseline.json) ---------- */
  const raw = list => (list || []).map(s => '{{' + s + '}}').join('');
  async function baseline(body, texts, ctx) {
    const [json, assumptions] = texts;
    const d = JSON.parse(json);
    let html = `<p>${esc(d.status.text)} ${esc(raw(d.status.src))}${esc(raw((d.status.assume || []).map(a => '!' + a)))}</p>`;
    d.groups.forEach(g => {
      html += `<h2>${esc(g.title)}</h2>`;
      html += `<p class="hatnote">Main article: <a href="#/${esc(g.link)}">${esc((SITE.pages.find(p => p.id === g.link.split('/')[0]) || {}).title || g.link)}</a></p>`;
      if (g.note) html += `<p>${esc(g.note)}${esc(raw((g.assume || []).map(a => '!' + a)))}</p>`;
      html += '<div class="tw"><table class="wikitable"><thead><tr>' + g.columns.map(c => `<th>${esc(c)}</th>`).join('') + '</tr></thead><tbody>';
      g.rows.forEach(r => {
        const last = r.cells.length - 1;
        const at = r.at !== undefined ? r.at : last;
        html += '<tr>' + r.cells.map((c, i) => i === 0 ? `<th scope="row" style="text-align:left">${esc(c)}</th>`
          : `<td>${esc(c)}${i === at ? esc(raw(r.src)) + esc(raw((r.assume || []).map(a => '!' + a))) : ''}${i === last && r.note ? `<span class="rownote">${esc(r.note)}</span>` : ''}</td>`).join('') + '</tr>';
      });
      html += '</tbody></table></div>';
    });
    if (d.next && d.next.length) html += '<h2>Next steps</h2><ul>' + d.next.map(n => `<li><a href="#/${esc(n.link)}">${esc(n.text)}</a>${esc(raw(n.src))}</li>`).join('') + '</ul>';
    const box = document.createElement('div');
    box.className = 'sheet';
    box.innerHTML = html;
    expandTags(box, ctx, 'baseline');
    decorate(box, 'baseline');
    const extra = renderMarkdown(assumptions, 'baseline', ctx);
    box.append(...extra.childNodes);
    body.append(...box.childNodes);
  }

  /* ---------- sources ---------- */
  function sourcesIndex(body) {
    const rows = Object.entries(SITE.sources).map(([k, s]) => `<tr><td><a href="#/source/${k}">${esc(s.title)}</a></td><td><a href="${esc(s.file)}" download>${esc(s.file)}</a></td></tr>`).join('');
    body.innerHTML = `<p>Every footnote on this site links to the passage it cites. These are public copies of the project documents and code.</p>
      <div class="tw"><table class="wikitable"><thead><tr><th>Document</th><th>File</th></tr></thead><tbody>${rows}<tr><td>DARPA rules, original PDF</td><td><a href="sources/darpa-dlc-1-rules.pdf">sources/darpa-dlc-1-rules.pdf</a></td></tr></tbody></table></div>`;
    if (BUNDLE) noDownloads(body);
  }

  async function sourceView(body, alias, ctx) {
    const s = SITE.sources[alias];
    if (!s) throw new Error('unknown source ' + alias);
    const text = await load(s.file);
    currentText = text;
    const head = document.createElement('p');
    head.className = 'hatnote';
    head.innerHTML = `Source document. <a href="#/sources">All sources</a> · <a href="${esc(s.file)}" download>Download ${esc(s.file.split('/').pop())}</a>`;
    if (BUNDLE) noDownloads(head);
    body.appendChild(head);
    if (s.code) {
      const pre = document.createElement('pre'); pre.textContent = text;
      body.appendChild(pre);
    } else {
      const box = renderMarkdown(text, 'source/' + alias, ctx);
      body.append(...box.childNodes);
    }
  }

  /* ---------- navigation ---------- */
  function buildNav() {
    $('#nav').innerHTML = SITE.pages.filter(p => p.menu !== false).map(p => `<li data-id="${p.id}"><a href="#/${p.id}">${esc(p.menuTitle || p.title)}</a></li>`).join('');
  }
  function markNav(id) {
    document.querySelectorAll('#nav li').forEach(li => {
      const a = li.querySelector('a');
      if (li.dataset.id === id) a.setAttribute('aria-current', 'page'); else a.removeAttribute('aria-current');
    });
  }
  function buildToc(base) {
    const heads = [...document.querySelectorAll('#page .mw-body-content h2, #page .mw-body-content h3')];
    let html = `<li><a href="#/${base}">(Top)</a></li>`;
    let open = false;
    heads.forEach(h => {
      const item = `<li><a href="#/${base}/${h.id}" data-id="${h.id}">${esc(headingText(h))}</a>`;
      if (h.tagName === 'H2') { if (open) html += '</ul></li>'; html += item; html += '<ul>'; open = true; }
      else html += item + '</li>';
    });
    if (open) html += '</ul></li>';
    $('#toc').innerHTML = html.replace(/<ul><\/ul>/g, '');
  }
  function markToc() {
    const heads = [...document.querySelectorAll('#page .mw-body-content h2, #page .mw-body-content h3')];
    let cur = null;
    heads.forEach(h => { if (h.getBoundingClientRect().top < 80) cur = h.id; });
    document.querySelectorAll('#toc a').forEach(a => a.classList.toggle('active', a.dataset.id === cur));
  }

  function parseRoute() {
    const parts = location.hash.replace(/^#\/?/, '').split('/').filter(Boolean).map(decodeURIComponent);
    if (parts[0] === 'source') return { key: 'source/' + parts[1], page: 'source', alias: parts[1], anchor: parts[2] || '' };
    const page = parts[0] || 'home';
    return { key: page, page, anchor: parts[1] || '' };
  }

  function scrollToAnchor(anchor) {
    document.querySelectorAll('.reflist li.hl').forEach(li => li.classList.remove('hl'));
    if (!anchor) { window.scrollTo(0, 0); return; }
    const all = [...document.querySelectorAll('#page [id]')];
    const el = all.find(n => n.id === anchor) || all.find(n => n.id.startsWith(anchor + '-')) || all.find(n => n.id.startsWith(anchor));
    if (el) { el.scrollIntoView(); if (el.tagName === 'LI') el.classList.add('hl'); }
  }

  function pageShell(title, opts) {
    const root = document.createElement('div');
    root.id = 'page';
    const gh = repo() && opts.file ? `https://github.com/${repo()}` : '';
    root.innerHTML = `<h1 class="firstHeading">${esc(title)}</h1>
      <div class="page-tabs"><div><span class="selected">${esc(opts.tab || 'Article')}</span>${opts.tab === 'Source' ? '' : '<a href="#/sources">Sources</a>'}</div>
      <div><span class="selected">Read</span>${gh ? `<a href="${gh}/blob/${SITE.branch || 'main'}/${esc(opts.file)}">View source</a><a href="${gh}/commits/${SITE.branch || 'main'}/${esc(opts.file)}">View history</a>` : ''}</div></div>
      <div class="tagline">From Lift 2028, the quad tilt-duct design record</div>
      <div class="mw-body-content"></div>`;
    return root;
  }

  let token = 0;
  async function route(force) {
    if (location.hash === '#main') return;
    const r = parseRoute();
    closeMenu();
    hideResults();
    Charts.hideTip();
    if (!force && r.key === current) { scrollToAnchor(r.anchor); return; }
    const my = ++token;
    redraws = [];
    const page = SITE.pages.find(p => p.id === r.page);
    const ctx = newCites();
    const base = r.page === 'source' ? 'source/' + r.alias : r.page;
    let root, file = page && page.file;
    try {
      if (r.page === 'source') {
        const s = SITE.sources[r.alias];
        if (!s) throw new Error('unknown source ' + r.alias);
        file = s.file;
        root = pageShell(s.title, { tab: 'Source', file });
        await sourceView(root.querySelector('.mw-body-content'), r.alias, ctx);
      } else if (!page) {
        root = pageShell('Page not found', {});
        root.querySelector('.mw-body-content').innerHTML = '<p>There is no page by this name. <a href="#/home">Go to the main page</a>.</p>';
      } else if (r.page === 'baseline') {
        const texts = await Promise.all([load(page.file), load('content/assumptions.md')]);
        currentText = texts.join('\n');
        root = pageShell(page.title, { file });
        await baseline(root.querySelector('.mw-body-content'), texts, ctx);
      } else if (r.page === 'changelog') {
        root = pageShell(page.title, {});
        await changelog(root.querySelector('.mw-body-content'));
      } else if (r.page === 'sources') {
        root = pageShell(page.title, {});
        sourcesIndex(root.querySelector('.mw-body-content'));
      } else {
        currentText = await load(page.file);
        const box = renderMarkdown(currentText, r.page, ctx);
        const h1 = box.querySelector('h1');
        root = pageShell(h1 ? h1.textContent.trim() : page.title, { file });
        if (h1) h1.remove();
        root.querySelector('.mw-body-content').append(...box.childNodes);
      }
      const body = root.querySelector('.mw-body-content');
      const refs = referencesHTML(ctx, base);
      if (refs) {
        const t = document.createElement('template');
        t.innerHTML = refs;
        const tmp = document.createElement('div');
        tmp.appendChild(t.content);
        decorate(tmp, base);
        body.append(...tmp.childNodes);
      }
      if (my !== token) return;
      $('#page').replaceWith(root);
      current = r.key;
      const title = root.querySelector('.firstHeading').textContent;
      document.title = title + ' - Lift 2028';
      await mountCharts(root);
      buildToc(base);
      markNav(r.page === 'source' ? 'sources' : r.page);
      lastEdited(file);
      scrollToAnchor(r.anchor);
      markToc();
      fillLabels(root, ctx);
    } catch (e) {
      if (my !== token) return;
      root = pageShell('This page did not load', {});
      root.querySelector('.mw-body-content').innerHTML = `<p class="error">${esc(e.message)}. Reload to try again.</p>`;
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
      if (r.page === 'baseline') text = [text, await load('content/assumptions.md')].join('\n');
      if (text !== currentText) {
        Object.keys(fileCache).forEach(k => delete fileCache[k]);
        Object.keys(headCache).forEach(k => delete headCache[k]);
        const y = window.scrollY;
        await route(true);
        window.scrollTo(0, y);
      }
    } catch (e) { /* offline: keep what is on screen */ }
  }

  /* ---------- search ---------- */
  let index = null;
  function plain(s) {
    return s.replace(/```infobox[\s\S]*?```/g, '').replace(/\{\{[^}]*\}\}/g, '').replace(/!\[[^\]]*\]\([^)]*\)/g, '').replace(/\[([^\]]*)\]\([^)]*\)/g, '$1').replace(/[*`|>]/g, ' ').replace(/\\~/g, '~').replace(/-{3,}/g, ' ').replace(/\s+/g, ' ').trim();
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
    SITE.pages.filter(p => p.file && /\.md$/.test(p.file)).forEach(p => jobs.push(load(p.file).then(t => indexMarkdown(t, p.id, p.title, 0))));
    jobs.push(load('data/baseline.json').then(t => {
      const d = JSON.parse(t);
      return d.groups.map(g => ({ route: 'baseline', title: 'Baseline data', head: g.title, id: slug(g.title), rank: 0, text: [g.note || ''].concat(g.rows.map(r => r.cells.join(' '))).join(' · ') }));
    }));
    Object.entries(SITE.sources).filter(([, s]) => !s.code).forEach(([k, s]) => jobs.push(load(s.file).then(t => indexMarkdown(t, 'source/' + k, s.title, 1))));
    const parts = await Promise.all(jobs.map(j => j.catch(() => [])));
    return parts.flat();
  }
  function highlight(text, terms) {
    let out = esc(text);
    terms.forEach(t => { out = out.replace(new RegExp(esc(t).replace(/[.*+?^${}()|[\]\\]/g, '\\$&'), 'gi'), '\u0001$&\u0002'); });
    return out.replace(/\u0001/g, '<mark>').replace(/\u0002/g, '</mark>');
  }
  function hideResults() { $('#results').hidden = true; }
  async function search() {
    const q = $('#q').value.trim().toLowerCase();
    const box = $('#results');
    if (q.length < 2) { box.hidden = true; return; }
    if (!index) index = buildIndex();
    const entries = await index;
    if (q !== $('#q').value.trim().toLowerCase()) return;
    const terms = q.split(/\s+/);
    const hits = entries.map(e => {
      const hay = (e.head + ' ' + e.text).toLowerCase();
      if (!terms.every(t => hay.includes(t))) return null;
      const inHead = terms.every(t => e.head.toLowerCase().includes(t));
      return { e, score: e.rank * 10 + (inHead ? 0 : 5) };
    }).filter(Boolean).sort((a, b) => a.score - b.score).slice(0, 30);
    box.innerHTML = hits.length ? hits.map(({ e }) => {
      const at = Math.max(0, e.text.toLowerCase().indexOf(terms[0]) - 40);
      const snip = (at ? '…' : '') + e.text.slice(at, at + 120);
      return `<a href="#/${e.route}${e.id ? '/' + e.id : ''}"><b>${highlight(e.head, terms)}</b><span>${esc(e.title)}</span><span>${highlight(snip, terms)}</span></a>`;
    }).join('') : '<p>No results.</p>';
    box.hidden = false;
  }

  function closeMenu() {
    $('#mainmenu').hidden = true;
    $('#menu').setAttribute('aria-expanded', 'false');
  }

  async function start() {
    try {
      SITE = JSON.parse(await load('data/site.json'));
    } catch (e) {
      $('#page').innerHTML = `<h1 class="firstHeading">The site did not load</h1><p class="error">${esc(e.message)}. Opened from a file? Serve the folder instead: python3 -m http.server</p>`;
      return;
    }
    buildNav();
    $('#menu').addEventListener('click', e => {
      e.stopPropagation();
      const open = $('#mainmenu').hidden;
      $('#mainmenu').hidden = !open;
      $('#menu').setAttribute('aria-expanded', String(open));
    });
    document.addEventListener('click', e => {
      if (!e.target.closest('#mainmenu')) closeMenu();
      if (!e.target.closest('.header-search')) hideResults();
    });
    let timer;
    $('#q').addEventListener('input', () => { clearTimeout(timer); timer = setTimeout(search, 120); });
    $('#q').addEventListener('focus', () => { if (!index) index = buildIndex(); if ($('#q').value.trim().length > 1) search(); });
    $('#q').addEventListener('keydown', e => {
      if (e.key === 'Enter') { const a = $('#results a'); if (a) { location.hash = a.getAttribute('href'); hideResults(); } }
      if (e.key === 'Escape') { $('#q').value = ''; hideResults(); }
    });
    $('#results').addEventListener('click', e => { if (e.target.closest('a')) hideResults(); });
    $('#mainmenu').addEventListener('click', e => { if (e.target.closest('a')) closeMenu(); });
    document.querySelector('.skip').addEventListener('click', e => { e.preventDefault(); $('#main').focus(); });
    document.addEventListener('keydown', e => { if (e.key === 'Escape') { closeMenu(); hideResults(); } });
    window.addEventListener('hashchange', () => route(false));
    window.addEventListener('scroll', () => { Charts.hideTip(); markToc(); }, { passive: true });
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
