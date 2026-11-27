/* Plain SVG charts. Line charts read their numbers from the table that follows them,
   so editing the table updates the chart. */
(function () {
  'use strict';
  const NS = 'http://www.w3.org/2000/svg';
  const COLORS = ['var(--s1)', 'var(--s4)', 'var(--s2)', 'var(--s3)'];

  function el(tag, attrs, text) {
    const n = document.createElementNS(NS, tag);
    for (const k in attrs) n.setAttribute(k, attrs[k]);
    if (text !== undefined) n.textContent = text;
    return n;
  }
  function html(tag, cls, text) {
    const n = document.createElement(tag);
    if (cls) n.className = cls;
    if (text !== undefined) n.textContent = text;
    return n;
  }
  function marker(shape, x, y, r, attrs) {
    if (shape === 1) return el('rect', Object.assign({ x: x - r * 0.9, y: y - r * 0.9, width: r * 1.8, height: r * 1.8 }, attrs));
    if (shape === 2) return el('path', Object.assign({ d: `M${x} ${y - r * 1.2}L${x + r * 1.1} ${y + r * 0.8}L${x - r * 1.1} ${y + r * 0.8}Z` }, attrs));
    if (shape === 3) return el('path', Object.assign({ d: `M${x} ${y - r * 1.25}L${x + r * 1.25} ${y}L${x} ${y + r * 1.25}L${x - r * 1.25} ${y}Z` }, attrs));
    return el('circle', Object.assign({ cx: x, cy: y, r: r }, attrs));
  }
  function ticks(lo, hi, n) {
    const raw = (hi - lo) / n;
    const mag = Math.pow(10, Math.floor(Math.log10(raw)));
    const step = [1, 2, 2.5, 5, 10].map(m => m * mag).find(s => s >= raw);
    const out = [];
    for (let v = Math.ceil(lo / step - 1e-9) * step; v <= hi + step * 1e-6; v += step) out.push(+v.toFixed(6));
    return { step, values: out };
  }
  function showTip(evt, text) {
    const tip = document.getElementById('tip');
    tip.textContent = text;
    tip.hidden = false;
    const w = tip.offsetWidth, h = tip.offsetHeight;
    tip.style.left = Math.min(evt.clientX + 12, window.innerWidth - w - 6) + 'px';
    tip.style.top = Math.max(6, evt.clientY - h - 10) + 'px';
  }
  function hideTip() { document.getElementById('tip').hidden = true; }

  function legend(items) {
    const box = html('div', 'legend');
    items.forEach(it => {
      const s = html('span');
      const g = el('svg', { viewBox: '0 0 12 12', 'aria-hidden': 'true' });
      g.appendChild(marker(it.shape, 6, 6, 4.5, { fill: it.color }));
      s.appendChild(g);
      s.appendChild(document.createTextNode(it.name));
      box.appendChild(s);
    });
    return box;
  }

  function frame(host, o) {
    const W = Math.max(300, Math.min(760, host.clientWidth || 760));
    const H = o.height || 270;
    const m = { l: 46, r: o.right || 18, t: 12, b: 38 };
    const svg = el('svg', { viewBox: `0 0 ${W} ${H}`, role: 'img', 'aria-label': o.title });
    const x = v => m.l + (v - o.x0) / (o.x1 - o.x0) * (W - m.l - m.r);
    const y = v => H - m.b - (v - o.y0) / (o.y1 - o.y0) * (H - m.t - m.b);
    const yt = ticks(o.y0, o.y1, 5), xt = ticks(o.x0, o.x1, W < 480 ? 4 : 7);
    yt.values.forEach(v => {
      svg.appendChild(el('line', { class: 'grid', x1: m.l, x2: W - m.r, y1: y(v), y2: y(v) }));
      svg.appendChild(el('text', { x: m.l - 7, y: y(v) + 4, 'text-anchor': 'end' }, String(v)));
    });
    xt.values.forEach(v => svg.appendChild(el('text', { x: x(v), y: H - m.b + 15, 'text-anchor': 'middle' }, String(v))));
    svg.appendChild(el('line', { class: 'axis', x1: m.l, x2: W - m.r, y1: H - m.b, y2: H - m.b }));
    svg.appendChild(el('text', { x: (m.l + W - m.r) / 2, y: H - 5, 'text-anchor': 'middle' }, o.xLabel));
    svg.appendChild(el('text', { x: 11, y: (m.t + H - m.b) / 2, 'text-anchor': 'middle', transform: `rotate(-90 11 ${(m.t + H - m.b) / 2})` }, o.yLabel));
    return { svg, x, y, W, H, m };
  }

  /* ---- line chart ---- */
  function cellNumber(text, unit) {
    const t = text.replace(/,/g, '').replace(/−/g, '-');
    if (unit) {
      const esc = unit.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
      const m = t.match(new RegExp('(-?\\d+(?:\\.\\d+)?)\\s*' + esc));
      return m ? parseFloat(m[1]) : NaN;   // a cell without the unit is not a data point
    }
    const m = t.match(/-?\d+(?:\.\d+)?/);
    return m ? parseFloat(m[0]) : NaN;
  }

  function lineChart(host, spec, table) {
    const head = [...table.querySelectorAll('thead th')].map(c => c.textContent.trim());
    const col = name => head.findIndex(h => h.startsWith(name));
    const xi = col(spec.x.column);
    const rows = [...table.querySelectorAll('tbody tr')].map(tr => [...tr.children].map(c => c.textContent.trim()));
    const series = spec.series.map((s, i) => {
      const yi = col(s.column);
      const pts = rows.map(r => ({ x: cellNumber(r[xi] || ''), y: yi < 0 ? NaN : cellNumber(r[yi] || '', spec.y.unit) }))
        .filter(p => isFinite(p.x) && isFinite(p.y));
      return { name: s.name, color: COLORS[i], shape: i, pts };
    }).filter(s => s.pts.length);
    if (xi < 0 || !series.length) { host.textContent = 'Chart columns not found in the table below.'; return; }

    function draw() {
      host.textContent = '';
      host.appendChild(html('figcaption', '', spec.title));
      if (series.length > 1) host.appendChild(legend(series));
      const all = series.flatMap(s => s.pts);
      const xs = all.map(p => p.x), ys = all.map(p => p.y);
      if (spec.ref) ys.push(spec.ref.value);
      const y0 = spec.y.min !== undefined ? spec.y.min : 0;
      const t = ticks(y0, Math.max(...ys) * 1.04, 5);
      const y1 = t.values[t.values.length - 1] + (t.values[t.values.length - 1] < Math.max(...ys) ? t.step : 0);
      const f = frame(host, { title: spec.title, x0: Math.min(...xs), x1: Math.max(...xs), y0, y1, xLabel: spec.x.label, yLabel: spec.y.label });
      if (spec.ref) {
        f.svg.appendChild(el('line', { class: 'ref', x1: f.m.l, x2: f.W - f.m.r, y1: f.y(spec.ref.value), y2: f.y(spec.ref.value) }));
        f.svg.appendChild(el('text', { class: 'ref-label', x: f.W - f.m.r, y: f.y(spec.ref.value) - 5, 'text-anchor': 'end' }, spec.ref.label));
      }
      series.forEach(s => {
        f.svg.appendChild(el('path', { d: s.pts.map((p, i) => `${i ? 'L' : 'M'}${f.x(p.x)} ${f.y(p.y)}`).join(''), fill: 'none', stroke: s.color, 'stroke-width': 2 }));
        s.pts.forEach(p => f.svg.appendChild(marker(s.shape, f.x(p.x), f.y(p.y), 4, { fill: s.color, stroke: 'var(--paper)', 'stroke-width': 1.5 })));
      });
      const cross = el('line', { class: 'grid', y1: f.m.t, y2: f.H - f.m.b, visibility: 'hidden', style: 'stroke:var(--ink)' });
      f.svg.appendChild(cross);
      const hit = el('rect', { x: f.m.l, y: f.m.t, width: f.W - f.m.l - f.m.r, height: f.H - f.m.t - f.m.b, fill: 'transparent' });
      const uniq = [...new Set(xs)].sort((a, b) => a - b);
      const move = evt => {
        const box = f.svg.getBoundingClientRect();
        const px = (evt.clientX - box.left) * f.W / box.width;
        const xv = uniq.reduce((a, b) => Math.abs(f.x(b) - px) < Math.abs(f.x(a) - px) ? b : a);
        cross.setAttribute('x1', f.x(xv)); cross.setAttribute('x2', f.x(xv)); cross.setAttribute('visibility', 'visible');
        const lines = series.map(s => { const p = s.pts.find(q => q.x === xv); return p ? `${s.name}: ${p.y} ${spec.y.unit || ''}` : null; }).filter(Boolean);
        showTip(evt, `${xv} ${(spec.x.label.match(/\(([^)]+)\)/) || [, ''])[1]}\n${lines.join('\n')}`);
      };
      hit.addEventListener('pointermove', move);
      hit.addEventListener('pointerdown', move);
      hit.addEventListener('pointerleave', () => { hideTip(); cross.setAttribute('visibility', 'hidden'); });
      f.svg.appendChild(hit);
      host.appendChild(f.svg);
    }
    draw();
    return draw;
  }

  /* ---- the 108 cases ---- */
  function parseCSV(text) {
    const lines = text.trim().split(/\r?\n/);
    const head = lines[0].split(',');
    return lines.slice(1).map(l => Object.fromEntries(l.split(',').map((v, i) => [head[i], v])));
  }
  const CONFIG = {
    A: 'A: conventional / conventional', B: 'B: conventional top, toroidal bottom',
    C: 'C: toroidal top, conventional bottom', D: 'D: toroidal / toroidal'
  };

  function casesView(host, spec, text) {
    const data = parseCSV(text);
    const order = ['A', 'B', 'C', 'D'];
    const num = (d, k) => parseFloat(d[k]);
    const nameOf = d => d.case_id === spec.practical ? 'practical pick' : d.case_id === spec.best ? 'best case' : '';
    const chart = html('figure');
    const tableBox = html('div');
    host.append(chart, tableBox);

    function draw() {
      chart.textContent = '';
      const title = 'Thrust at 10 kW shaft against RPM ratio, 108 cases (model)';
      chart.appendChild(html('figcaption', '', title));
      chart.appendChild(legend(order.map((c, i) => ({ name: CONFIG[c], color: COLORS[i], shape: i }))));
      const xs = data.map(d => num(d, 'rpm_ratio_bot_over_top')), ys = data.map(d => num(d, 'thrust_at_P0_lbf'));
      const f = frame(chart, {
        title, height: 320, x0: Math.floor(Math.min(...xs) * 10) / 10, x1: Math.ceil(Math.max(...xs) * 10) / 10,
        y0: Math.floor(Math.min(...ys)), y1: Math.ceil(Math.max(...ys)) + 0.5, xLabel: 'RPM ratio, bottom / top', yLabel: 'Thrust (lbf)'
      });
      const tipFor = d => `${nameOf(d) ? nameOf(d).toUpperCase() + '\n' : ''}${d.case_id}\n${d.thrust_at_P0_lbf} lbf at 10 kW\nRPM ratio ${d.rpm_ratio_bot_over_top}\nconfidence ${d.confidence}`;
      data.forEach(d => {
        const i = order.indexOf(d.config);
        const cx = f.x(num(d, 'rpm_ratio_bot_over_top')), cy = f.y(num(d, 'thrust_at_P0_lbf'));
        f.svg.appendChild(marker(i, cx, cy, 3.6, { fill: COLORS[i], stroke: 'var(--paper)', 'stroke-width': 1 }));
        const hit = el('circle', { cx, cy, r: 8, fill: 'transparent' });
        hit.addEventListener('pointerenter', e => showTip(e, tipFor(d)));
        hit.addEventListener('pointerdown', e => showTip(e, tipFor(d)));
        hit.addEventListener('pointerleave', hideTip);
        f.svg.appendChild(hit);
      });
      data.filter(nameOf).forEach(d => {
        const cx = f.x(num(d, 'rpm_ratio_bot_over_top')), cy = f.y(num(d, 'thrust_at_P0_lbf'));
        f.svg.appendChild(el('circle', { cx, cy, r: 7.5, fill: 'none', stroke: 'var(--ink)', 'stroke-width': 1.5, 'pointer-events': 'none' }));
        const left = d.case_id === spec.best;
        f.svg.appendChild(el('text', { class: 'direct', x: cx + (left ? -11 : 11), y: cy - 7, 'text-anchor': left ? 'end' : 'start' }, nameOf(d)));
      });
      chart.appendChild(f.svg);
    }

    const cols = [
      ['Rank', d => +d.rank_combined, d => d.rank_combined],
      ['Case', d => d.case_id, d => d.case_id + (nameOf(d) ? ` (${nameOf(d)})` : '')],
      ['Top: blades, pitch, chord', d => +d.top_blades, d => `${d.top_blades}, ${d.top_theta75_deg}°, ${d.top_chord_mm} mm`],
      ['Bottom: blades, pitch, chord', d => +d.bottom_blades, d => `${d.bottom_blades}, ${d.bottom_theta75_deg}°, ${d.bottom_chord_mm} mm`],
      ['Thrust at 10 kW (lbf)', d => +d.thrust_at_P0_lbf, d => d.thrust_at_P0_lbf],
      ['Hover power at 70 lbf (kW)', d => +d.hover_shaft_kW, d => d.hover_shaft_kW],
      ['FM, duct-ref.', d => +d.hover_FM_duct_ref, d => d.hover_FM_duct_ref],
      ['Unloaded power (kW)', d => +d.unloaded_shaft_kW, d => d.unloaded_shaft_kW],
      ['RPM ratio', d => +d.rpm_ratio_bot_over_top, d => d.rpm_ratio_bot_over_top],
      ['Confidence', d => d.confidence, d => d.confidence]
    ];
    let sortBy = 0, dir = 1, cfg = 'all';
    const filters = html('div', 'filters');
    const label = html('label', '', 'Configuration ');
    const select = html('select');
    [['all', 'All 108']].concat(order.map(c => [c, CONFIG[c]])).forEach(([v, t]) => { const o = html('option', '', t); o.value = v; select.appendChild(o); });
    label.appendChild(select);
    filters.append(label, html('span', '', 'Select a column heading to sort.'));
    const scroll = html('div', 'cases');
    tableBox.append(filters, scroll);
    select.addEventListener('change', () => { cfg = select.value; renderTable(); });

    function renderTable() {
      const list = data.filter(d => cfg === 'all' || d.config === cfg).sort((a, b) => {
        const va = cols[sortBy][1](a), vb = cols[sortBy][1](b);
        return (va < vb ? -1 : va > vb ? 1 : 0) * dir;
      });
      const table = html('table'), thead = html('thead'), hr = html('tr'), tbody = html('tbody');
      cols.forEach((c, i) => {
        const th = html('th');
        const b = html('button', '', c[0] + (i === sortBy ? (dir > 0 ? ' ▲' : ' ▼') : ''));
        b.type = 'button';
        b.addEventListener('click', () => { dir = sortBy === i ? -dir : 1; sortBy = i; renderTable(); });
        th.appendChild(b); hr.appendChild(th);
      });
      thead.appendChild(hr);
      list.forEach(d => {
        const tr = html('tr', nameOf(d) ? 'mark' : '');
        cols.forEach(c => tr.appendChild(html('td', '', c[2](d))));
        tbody.appendChild(tr);
      });
      table.append(thead, tbody);
      scroll.textContent = '';
      scroll.appendChild(table);
    }
    draw();
    renderTable();
    return draw;
  }

  window.Charts = { lineChart, casesView, hideTip };
})();
