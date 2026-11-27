// Mouse input: drag to pan, scroll to zoom, click a label or a dot.
let drag = null;

function nearestClaim(px, py) {
  let best = null, bestDist = 14 * map.dpr;
  for (const c in map.pos.claim) {
    const p = map.screen(map.pos.claim[c]), dist = Math.hypot(p.x - px, p.y - py);
    if (dist < bestDist) { bestDist = dist; best = c; }
  }
  return best;
}

function click(e) {
  const px = e.offsetX * map.dpr, py = e.offsetY * map.dpr;
  const label = map.hits.find(h => px >= h.x0 && px <= h.x1 && py >= h.y0 && py <= h.y1);
  if (label) return label.onClick();
  const c = nearestClaim(px, py);
  if (c) app.showClaim(c);
}

map.canvas.onmousedown = e => {
  drag = { x: e.clientX, y: e.clientY, cx: map.cam.x, cy: map.cam.y, moved: false };
  map.flight = null;
};

window.onmousemove = e => {
  if (!drag) return;
  const dx = e.clientX - drag.x, dy = e.clientY - drag.y;
  if (Math.abs(dx) + Math.abs(dy) > 3) drag.moved = true;
  map.cam.x = drag.cx - dx / map.cam.s;
  map.cam.y = drag.cy - dy / map.cam.s;
};

window.onmouseup = e => {
  if (drag && !drag.moved && e.target === map.canvas) click(e);
  drag = null;
};

map.canvas.onwheel = e => {
  e.preventDefault();
  map.flight = null;
  const mx = e.offsetX - map.W / map.dpr / 2, my = e.offsetY - map.H / map.dpr / 2;
  const wx = mx / map.cam.s + map.cam.x, wy = my / map.cam.s + map.cam.y;
  map.cam.s = Math.min(8, Math.max(0.1, map.cam.s * Math.exp(-e.deltaY * 0.0015)));
  map.cam.x = wx - mx / map.cam.s;
  map.cam.y = wy - my / map.cam.s;
};

function loop() {
  map.draw();
  map.canvas.style.cursor = drag ? 'grabbing' : 'grab';
  requestAnimationFrame(loop);
}

window.onresize = () => map.resize();
map.resize();
map.cam.s = map.fit();
Object.assign(map.cam, map.centre());
app.home();
const shared = new URLSearchParams(location.hash.slice(1));
if (shared.has('route')) app.loadShared(shared.get('route'), shared.get('concepts') || '', shared.get('view') || '');
requestAnimationFrame(loop);
