// The map: a static board of tiles, one per debate, in nine field blocks (the owner's choice «Tiles»,
// .superpowers/mockups/map-styles-v5.html). No zoom and no pan. The blocks follow the hex geography
// (hq, hr from export.py layout.hex_map): the fields in bands from top to bottom, each band from left
// to right; inside a block the debates by hex row, then column. The tile size is chosen so the board
// fills the map area; when it cannot with 11px text, the board scrolls. Phones (700px or less): the
// blocks flow down the strip at full width. Each tile is a button; its classes carry the lamps.

// Colours that other scripts use (app.js ripple, engineui.js marks): one set per theme.
const THEMES = {
  dark: { gold: '#6f8dff', red: '#e57373', dim: '#4a4a60', excluded: '#6b4450', blue: '#c39bff', grey: '#9e9eb4', crimson: '#ff5a6e' },
  light: { gold: '#1d3fa8', red: '#3c3c4a', dim: '#8e8ea4', excluded: '#b4b4c6', blue: '#9d6fd8', grey: '#6a6a7e', crimson: '#c22d45' },
};
const COLORS = { ...THEMES.dark };

function applyTheme(name) {
  const t = THEMES[name] || THEMES.dark;
  Object.assign(COLORS, t);
  document.body.classList.toggle('light', t === THEMES.light);
  document.body.classList.toggle('dark', t !== THEMES.light);  // style.css: the OS theme applies only before this
}

// Sizes in CSS pixels. gap: between tiles; pad: inside a tile; bgap: between blocks; edge: around the
// board; top: above it (the Menu bar). LH: the line height of a tile's name.
const BOARD = { gap: 6, padX: 8, padY: 6, bgapX: 24, bgapY: 16, edge: 16, top: 56 };
const LH = 1.2;
const TILE_FONT = '-apple-system, Helvetica, sans-serif';
const PHONE = matchMedia('(max-width: 700px)');

// The fields in board order: by the middle of their hexes, in bands of about √n fields from top to
// bottom, each band from left to right (the mockup's order).
function boardFields(atlas) {
  const mid = f => {
    const ds = atlas.debates.filter(d => d.field === f), n = ds.length;
    return { f, x: ds.reduce((s, d) => s + Math.sqrt(3) * (d.hq + d.hr / 2), 0) / n, y: ds.reduce((s, d) => s + 1.5 * d.hr, 0) / n };
  };
  const all = atlas.fields.map(mid).sort((a, b) => a.y - b.y), band = Math.round(Math.sqrt(all.length)), out = [];
  for (let i = 0; i < all.length; i += band) out.push(...all.slice(i, i + band).sort((a, b) => a.x - b.x));
  return out.map(m => m.f);
}

// A field's debates in tile order: by hex row, then column.
const fieldDebates = (atlas, f) => atlas.debates.filter(d => d.field === f).sort((a, b) => a.hr - b.hr || a.hq - b.hq);

// The widest line of a title broken into at most two lines at its best word break (canvas ctx's font).
function twoLineWidth(ctx, title) {
  const words = title.split(' '), w = s => ctx.measureText(s).width;
  let best = w(title);
  for (let i = 1; i < words.length; i++) best = Math.min(best, Math.max(w(words.slice(0, i).join(' ')), w(words.slice(i).join(' '))));
  return best;
}

// The tile and header sizes for text of f pixels: every title fits in two lines.
function tileSize(titles, f) {
  const ctx = document.createElement('canvas').getContext('2d');
  ctx.font = `600 ${f}px ${TILE_FONT}`;
  const wide = Math.max(...titles.map(t => twoLineWidth(ctx, t))), headPx = f >= 12.5 ? 20 : 16;
  return { f, tw: Math.ceil(wide) + 2 * BOARD.padX + 4, th: Math.round(2 * LH * f + 2 * BOARD.padY), headPx, head: Math.round(headPx * 1.3 + 8) };
}

// One row of blocks, each r tile rows high (ceil(n / r) tiles wide, at least as wide as its header).
function shelfRow(row, s, r) {
  const { gap, bgapX } = BOARD, blocks = row.map(({ f, n, headW }) => {
    const cols = Math.ceil(n / r);
    return { f, n, cols, w: Math.max(headW, cols * (s.tw + gap) - gap), h: s.head + Math.ceil(n / cols) * (s.th + gap) - gap };
  });
  return { blocks, w: blocks.reduce((t, b) => t + b.w + bgapX, -bgapX), h: Math.max(...blocks.map(b => b.h)) };
}

// The lowest version of a row of blocks no wider than maxW; null when none is.
function fitRow(row, s, maxW) {
  for (let r = 1; r <= Math.max(...row.map(x => x.n)); r++) {
    const x = shelfRow(row, s, r);
    if (x.w <= maxW) return x;
  }
  return null;
}

// The rows one above the other, each centred; the blocks get their places (x, y).
function stack(rows) {
  const w = Math.max(...rows.map(r => r.w));
  let y = 0;
  for (const r of rows) {
    let x = (w - r.w) / 2;
    for (const b of r.blocks) Object.assign(b, { x, y }), x += b.w + BOARD.bgapX;
    y += r.h + BOARD.bgapY;
  }
  return { blocks: rows.flatMap(r => r.blocks.map(b => ({ ...b }))), w, h: y - BOARD.bgapY };
}

// Every way to cut the fields (in board order) into rows of blocks no wider than maxW.
function packings(fields, s, maxW) {
  const rowOf = {}, fit = (i, j) => rowOf[i + ',' + j] ??= fitRow(fields.slice(i, j), s, maxW), out = [];
  for (let mask = 0; mask < 1 << (fields.length - 1); mask++) {
    const cuts = [0, ...fields.slice(1).map((_, i) => i + 1).filter(i => mask >> (i - 1) & 1), fields.length];
    const rows = cuts.slice(1).map((j, k) => fit(cuts[k], j));
    if (rows.every(Boolean)) out.push(rows);
  }
  return out;
}

// Of the packings at several row widths, the one with the best score (lowest; see boardLayout).
function bestPack(fields, s, area, score) {
  let best = null;
  for (let k = 0; k <= 4; k++) {
    for (const rows of packings(fields, s, area.W * (0.6 + 0.1 * k))) {
      const p = stack(rows), v = score(p);
      if (!best || v < best.score - 1e-9) best = { ...p, score: v };
    }
  }
  return best;
}

// The board for an area {W, H}: the largest text from 14 down to 11 pixels at which a packing fits
// (the most compact one); else 11px text in the lowest packing as wide as the area (the board scrolls).
function boardLayout(fields, titles, area) {
  for (let f = 14; f >= 11; f -= 0.5) {
    const s = tileSize(titles, f), p = bestPack(withHeads(fields, s), s, area, p => Math.max(p.w / area.W, p.h / area.H));
    if (p.score <= 1) return grow(fields, s, area, { ...p, s });
  }
  const s = tileSize(titles, 11);
  return { ...bestPack(withHeads(fields, s), s, area, p => p.w > area.W ? Infinity : p.h), s };
}

// A board that fits with room to spare: its tiles grow (up to 1.25 times, text unchanged) to fill the area.
function grow(fields, s, area, p) {
  for (let k = Math.min(1.25, 1 / p.score); k > 1.01; k -= 0.03) {
    const big = { ...s, tw: Math.round(s.tw * k), th: Math.round(s.th * k) };
    const q = bestPack(withHeads(fields, big), big, area, q => Math.max(q.w / area.W, q.h / area.H));
    if (q.score <= 1) return { ...q, s: big };
  }
  return p;
}

// The fields with the width of their headers (name and count) at the header size of s.
function withHeads(fields, s) {
  const ctx = document.createElement('canvas').getContext('2d');
  ctx.font = `600 ${s.headPx}px system-ui, -apple-system, "Segoe UI", Roboto, Helvetica, Arial, sans-serif`;
  return fields.map(x => ({ ...x, headW: Math.ceil(ctx.measureText(x.f).width) + 8 + 7 * String(x.n).length + 4 }));
}

// The words a screen reader hears after a tile's name: its lamp, then a friend's or a party member's mark.
const LAMP_WORDS = { fog: 'not opened', opened: 'opened', shared: 'answered through shared claims', lit: 'answered' };
function tileWords(id, L, open) {
  const words = [L.done.has(id) ? 'finished' : LAMP_WORDS[L.state[id]]];
  if (L.split.has(id)) words.push(L.overlay ? `split with ${L.who}` : 'the views split');
  else if (L.agree.has(id)) words.push(`agrees with ${L.who}`);
  else if (L.friend.has(id)) words.push(L.overlay ? `${L.who} answered` : 'the other view answered');
  if (open) words.push('open now');
  return ', ' + words.join(', ');
}

// A tile's classes: its lamp, finished, the friend's outline, a split or agree ring, faded (a party
// overlay: not the member's), the open debate, in focus (hl).
function tileClass(id, L, m) {
  const met = L.split.has(id) || L.agree.has(id);
  return ['tile', L.state[id], L.done.has(id) && 'done', L.friend.has(id) && !met && 'friend', L.split.has(id) && 'split',
    L.agree.has(id) && 'agree', L.overlay && !L.friend.has(id) && 'faded', m.ui.debate?.id === id && 'current',
    (m.hl.has(id) || m.spotId === id) && m.ui.debate?.id !== id && 'hl', m.glows.has(id) && 'glow'].filter(Boolean).join(' ');
}

class AtlasMap {
  constructor(el, atlas, route, ui) {
    Object.assign(this, { el, atlas, route, ui });
    this.hl = new Set();
    this.glows = new Set();
    this.order = boardFields(atlas);
    this.build();
  }

  // The DOM, once: per field a block (header button, list of tile buttons). One tile takes the Tab
  // stop (roving tabindex); the arrow keys move between tiles (input.js).
  build() {
    const tile = d => `<li><button type="button" class="tile fog" data-debate="${d.id}" tabindex="-1"><span class="tname">${esc(d.title)}</span><span class="sr-only"></span><span class="tick" aria-hidden="true">✓</span></button></li>`;
    const block = f => {
      const ds = fieldDebates(this.atlas, f), i = this.atlas.fields.indexOf(f);
      return `<section class="fb ft${i}" data-field="${esc(f)}" aria-labelledby="fh${i}"><h2 class="fh" id="fh${i}"><button type="button" class="fh-btn" data-field="${esc(f)}">${esc(f)}<span class="n"><span class="sr-only">, </span>${ds.length}<span class="sr-only"> debates</span></span></button></h2>
        <ul class="tiles">${ds.map(tile).join('')}</ul></section>`;
    };
    this.el.innerHTML = `<div class="board">${this.order.map(block).join('')}</div>`;
    this.board = this.el.firstElementChild;
    this.tiles = Object.fromEntries([...this.el.querySelectorAll('.tile')].map(b => [b.dataset.debate, b]));
    this.el.querySelector('.tile').tabIndex = 0;
  }

  // Lays the board out for the map area's size (and again on every resize).
  resize() {
    const flow = PHONE.matches;
    this.el.classList.toggle('flow', flow);
    if (flow || !this.el.offsetParent) return this.place(null);
    const area = { W: this.el.clientWidth - 2 * BOARD.edge, H: this.el.clientHeight - BOARD.top - BOARD.edge };
    const fields = this.order.map(f => ({ f, n: fieldDebates(this.atlas, f).length }));
    this.place(boardLayout(fields, this.atlas.debates.map(d => d.title), area), area);
  }

  // Puts the blocks where the layout p says (null: the CSS flow of phones), the board centred in the area.
  place(p, area) {
    this.layout = p;
    this.laidAt = performance.now();  // input.js: no tooltip under a still pointer after a new layout
    const style = this.board.style;
    if (!p) {
      style.cssText = '';
      return this.el.querySelectorAll('.fb, .tiles').forEach(x => { x.style.cssText = ''; });
    }
    const { s } = p, left = BOARD.edge + Math.max(0, (area.W - p.w) / 2), top = BOARD.top + Math.max(0, (area.H - p.h) / 2);
    style.cssText = `width: ${p.w}px; height: ${p.h}px; margin: ${top}px 0 ${BOARD.edge}px ${left}px; --f: ${s.f}px; --th: ${s.th}px; --head: ${s.head}px; --headpx: ${s.headPx}px`;
    for (const b of p.blocks) {
      const el = this.el.querySelector(`.fb[data-field="${CSS.escape(b.f)}"]`);
      el.style.cssText = `left: ${b.x}px; top: ${b.y}px; width: ${b.w}px`;
      el.querySelector('.tiles').style.cssText = `grid-template-columns: repeat(${b.cols}, ${s.tw}px)`;
    }
  }

  // The lamps (lampState), worked out again at most every 200 ms.
  lamps(now = performance.now()) {
    if (!this.lampCache || now - this.lampCache.t > 200) this.lampCache = { t: now, state: lampState(this.atlas, this.route, this.ui) };
    return this.lampCache.state;
  }

  // Each tile's classes and words from the lamps (only the tiles that changed are touched).
  render() {
    const L = this.lamps();
    for (const [id, b] of Object.entries(this.tiles)) {
      const cls = tileClass(id, L, this), words = tileWords(id, L, this.ui.debate?.id === id);
      if (b.className !== cls) b.className = cls;
      if (b.children[1].textContent !== words) b.children[1].textContent = words;
    }
    for (const fb of this.el.querySelectorAll('.fb')) fb.classList.toggle('hl', fb.dataset.field === this.field);
  }

  // Focus on claims (by id) and debates (by id): their tiles are highlighted (up to 12; more, such as a
  // party member's debates, have their own marks) and the first scrolls into view. None: the whole board.
  focusOn(claims, debates = []) {
    const ids = new Set([...debates, ...claims.map(c => this.atlas.claims[c].home)]);
    this.field = null;
    this.hl = ids.size <= 12 ? ids : new Set();
    this.render();
    this.reveal([...ids]);
  }

  // A field's block is highlighted and scrolls into view (the field page).
  focusField(f) {
    this.hl = new Set();
    this.field = f;
    this.render();
    this.reveal(fieldDebates(this.atlas, f).map(d => d.id));
  }

  // Scrolls the board so the first of the tiles (by id, in board order) shows; none: to the top.
  reveal(ids, smooth = true) {
    this.revealed = ids;
    const first = Object.keys(this.tiles).find(id => ids.includes(id)), b = first && this.tiles[first], el = this.el;
    if (!el.offsetParent || el.scrollHeight <= el.clientHeight) return;
    if (!b) return el.scrollTo({ top: 0, behavior: smooth ? 'smooth' : 'auto' });
    const box = b.getBoundingClientRect(), view = el.getBoundingClientRect(), head = b.closest('.fb').querySelector('.fh').offsetHeight;
    if (box.top >= view.top + head && box.bottom <= view.bottom) return;
    el.scrollTo({ top: el.scrollTop + box.top - view.top - head - BOARD.gap - 8, behavior: smooth ? 'smooth' : 'auto' });
  }

  // A debate chip in the panel has the focus: its tile is highlighted (id), or none (null).
  spot(id) {
    if (this.spotId === id) return;
    this.spotId = id;
    this.render();
  }

  // The last reveal again (after the map area changes size).
  refocus() { if (this.revealed) this.reveal(this.revealed, false); }

  // A short pulse on the tile of claim c's debate (an answer was given).
  ripple(c) {
    const b = this.tiles[this.atlas.claims[c]?.home];
    if (!b) return;
    b.classList.remove('ping');
    void b.offsetWidth;  // restarts the animation
    b.classList.add('ping');
    setTimeout(() => b.classList.remove('ping'), 900);
  }

  // Debates (by id) that glow for a while: a pulsing ring (Explore nearby).
  glow(ids) {
    this.glows = new Set(ids);
    this.render();
    clearTimeout(this.glowEnd);
    this.glowEnd = setTimeout(() => { this.glows = new Set(); this.render(); }, 6000);
  }
}

// ---- Fog and lamps ----

// Whether route r has an answer on a claim of debate d's own (as progress.js homeAnswered).
const hasAnswerIn = (atlas, r, d) => d.claims.some(c => atlas.claims[c].home === d.id && r.decided(c));

// The debates where the other side of a comparison, a thread or a live group (groups.js) has answers.
function friendDebates(atlas, ui) {
  if (ui.other) return new Set(atlas.debates.filter(d => hasAnswerIn(atlas, ui.other, d)).map(d => d.id));
  if (typeof loadThreads !== 'function') return new Set();
  return new Set([...Object.keys(loadThreads()), ...groupDebates()].filter(id => debateOthers(id).length));
}

// Whether route r has an answer on any claim of debate d (also claims shared with other debates).
const hasAnyAnswer = (r, d) => d.claims.some(c => r.decided(c));

// The state of each debate's tile: {id: 'fog' | 'opened' | 'shared' | 'lit'}, the finished debates
// (done: a ✓ badge), the friend's debates, the split debates (a claim of the last comparison's
// disagreements at home there). With a party overlay (party.js overlayState): the member's debates,
// and of those both answered the split and the agreed ones (agree); who: the member's name.
// 'lit' only when the visitor opened the debate and answered one of its claims (round 35: a claim's
// home debate lit up unopened debates); answers in a debate not opened are 'shared' (round 34).
function lampState(atlas, route, ui) {
  const opened = typeof loadOpened === 'function' ? loadOpened() : {}, state = {};
  for (const d of atlas.debates) {
    const open = Object.hasOwn(opened, d.id), any = hasAnyAnswer(route, d);
    state[d.id] = open && any ? 'lit' : any ? 'shared' : open ? 'opened' : 'fog';
  }
  const split = new Set([...ui.crux || []].map(c => atlas.claims[c]?.home).filter(Boolean));
  const done = new Set(atlas.debates.filter(d => debateFinished(route, d)).map(d => d.id));  // finished (progress.js)
  const ov = typeof overlayState === 'function' ? overlayState(atlas, route) : null;  // a party member on the map (party.js)
  if (ov) return { state, done, friend: ov.friend, split: ov.split, agree: ov.agree, overlay: true, who: quoted(ov.member.name) };
  return { state, done, friend: friendDebates(atlas, ui), split, agree: new Set() };
}
