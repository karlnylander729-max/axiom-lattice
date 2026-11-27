// Drawing primitives and the three layers of the map: edges, dots, labels.

function line(map, p, q, style) {
  const a = map.screen(p), b = map.screen(q), ctx = map.ctx;
  ctx.strokeStyle = style.color;
  ctx.lineWidth = (style.width || 1) * map.dpr;
  ctx.beginPath();
  ctx.moveTo(a.x, a.y);
  ctx.lineTo(b.x, b.y);
  ctx.stroke();
}

function circle(map, p, r, style) {
  const a = map.screen(p), ctx = map.ctx;
  ctx.globalAlpha = style.alpha ?? 1;
  ctx.beginPath();
  ctx.arc(a.x, a.y, Math.max(0, r), 0, 2 * Math.PI);
  if (style.ring) {
    ctx.strokeStyle = style.color;
    ctx.lineWidth = 1.5 * map.dpr;
    ctx.stroke();
  } else {
    ctx.fillStyle = style.color;
    ctx.fill();
  }
  ctx.globalAlpha = 1;
}

// Writes text centred at p and records its box, so a click can hit it.
function text(map, p, s, style) {
  const a = map.screen(p), ctx = map.ctx, size = style.size * map.dpr;
  ctx.font = `${style.weight || 400} ${size}px -apple-system, Helvetica, sans-serif`;
  ctx.fillStyle = style.color;
  ctx.textAlign = 'center';
  const y = a.y + (style.dy || 0) * map.dpr, w = ctx.measureText(s).width;
  ctx.fillText(s, a.x, y);
  if (style.onClick) map.hits.push({ x0: a.x - w / 2, x1: a.x + w / 2, y0: y - size, y1: y + 4, onClick: style.onClick });
}

function drawEdges(map, now) {
  const { pos, route, ui } = map;
  for (const [a, b] of map.debateEdges) {
    const same = a.field === b.field;
    line(map, pos.debate[a.id], pos.debate[b.id], { color: same ? 'rgba(110,130,190,.12)' : 'rgba(90,110,160,.035)' });
  }
  if (map.cam.s > 0.45) {
    for (const [a, b] of map.claimEdges) {
      const lit = route.accepted.has(a) && route.accepted.has(b);
      line(map, pos.claim[a], pos.claim[b], lit ? { color: 'rgba(240,214,138,.55)', width: 1.6 } : { color: 'rgba(110,125,160,.16)' });
    }
  }
  if (ui.debate) {
    for (const c of ui.debate.claims.filter(c => map.atlas.claims[c].home !== ui.debate.id)) {
      line(map, pos.debate[ui.debate.id], pos.claim[c], { color: 'rgba(122,156,255,.35)' });
    }
  }
  if (ui.clash) drawClash(map, ui.clash, now);
}

function drawClash(map, k, now) {
  const alpha = 0.55 + 0.4 * Math.sin(now / 120);
  k.forEach((a, i) => k.slice(i + 1).forEach(b =>
    line(map, map.pos.claim[a], map.pos.claim[b], { color: `rgba(229,115,115,${alpha})`, width: 2 })));
}

function compareStyle(a, b, c) {
  if (a.accepted.has(c) && b.accepted.has(c)) return { color: '#ffffff' };
  if (a.accepted.has(c)) return { color: COLORS.gold };
  if (b.accepted.has(c)) return { color: COLORS.blue };
  return { color: COLORS.dim };
}

function dotStyle(route, c, other) {
  if (other) return compareStyle(route, other, c);
  // Accepted: gold, more opaque as p rises (55% -> 0.3, 100% -> 1). Rejected: red ring. 50%: grey ring.
  if (route.accepted.has(c)) return { color: COLORS.gold, alpha: 0.3 + 1.4 * (route.p[c] - 0.5) };
  if (route.rejected.has(c)) return { color: COLORS.red, ring: true };
  if (route.decided(c)) return { color: COLORS.grey, ring: true };
  if (route.excluded[c]) return { color: COLORS.excluded, ring: true };
  return { color: COLORS.dim };
}

function drawDots(map, now) {
  const { pos, route, ui } = map;
  const r = Math.max(1.5, Math.min(7, 5 * map.cam.s)) * map.dpr;
  for (const c in pos.claim) {
    circle(map, pos.claim[c], r, dotStyle(route, c, ui.other));
    if (!ui.other && route.accepted.has(c)) circle(map, pos.claim[c], r * 3, { color: COLORS.gold, alpha: 0.3 * (route.p[c] - 0.5) });
    if (ui.crux?.has(c)) circle(map, pos.claim[c], r * (2.2 + 0.4 * Math.sin(now / 200)), { color: COLORS.red, ring: true });
  }
  if (ui.question) circle(map, pos.claim[ui.question], r * (2 + Math.sin(now / 200)), { color: '#fff', ring: true });
  if (ui.selected) circle(map, pos.claim[ui.selected], r * 2.4, { color: COLORS.blue, ring: true });
  for (const c in ui.marks || {}) circle(map, pos.claim[c], r * 2.2, { color: ui.marks[c], ring: true });
  map.ripples = map.ripples.filter(x => now - x.t < 900);
  for (const x of map.ripples) {
    const k = Math.max(0, (now - x.t) / 900);
    circle(map, pos.claim[x.c], r + 40 * k * map.dpr, { color: x.color, ring: true, alpha: 1 - k });
  }
}

function drawLabels(map) {
  const { pos, atlas, cam, ui } = map;
  if (cam.s < 0.55) {
    for (const f of atlas.fields) {
      text(map, pos.field[f], f.toUpperCase(), { size: 13 + 8 * (0.55 - cam.s), color: 'rgba(210,215,228,.8)',
        weight: 600, dy: -10, onClick: () => ui.openField(f) });
    }
  }
  if (cam.s > 0.3) {
    for (const d of atlas.debates) {
      text(map, pos.debate[d.id], d.title, { size: 11, color: cam.s > 0.55 ? '#9aa3b8' : 'rgba(150,160,180,.55)',
        dy: -(16 * cam.s + 30) / 1.2, onClick: () => ui.openDebate(d.id) });
    }
  }
  const claimLabel = (c, color) => text(map, pos.claim[c], atlas.claims[c].claim, { size: 11, color, dy: 16 });
  if (cam.s > 3.5) {
    for (const c in pos.claim) claimLabel(c, '#c3c8d2');
  } else if (cam.s > 1) {
    if (ui.question) claimLabel(ui.question, '#ffffff');
    if (ui.selected) claimLabel(ui.selected, COLORS.blue);
  }
}
