// Drag rooms to move them, drag the square corner to resize. Units are metres.
window.editPlan = function (box, plan) {
  box.replaceChildren();
  if (!plan) return;
  const NS = 'http://www.w3.org/2000/svg';
  const rooms = plan.rooms.map(r => ({...r}));
  const snap = v => Math.round(v * 10) / 10;
  const make = (parent, tag, attrs, text) => {
    const el = document.createElementNS(NS, tag);
    for (const [k, v] of Object.entries(attrs)) el.setAttribute(k, v);
    if (text) el.textContent = text;
    parent.appendChild(el);
    return el;
  };
  const html = (tag, text) => {
    const el = box.appendChild(document.createElement(tag));
    if (text) el.textContent = text;
    return el;
  };
  html('h2', 'Edit the first floor');
  html('p', 'Drag a room to move it. Drag its corner square to resize. Red means it overlaps another room or is below the minimum size.');
  const svg = make(box, 'svg', {viewBox: `-0.5 -0.5 ${plan.width + 1} ${plan.length + 1}`, style: 'width:100%;background:#fff;touch-action:none;user-select:none;border-radius:10px'});
  const status = html('p');
  const download = html('button', 'Download edited plan');
  let drag = null;

  const overlaps = (a, b) => a !== b && a.x < b.x + b.w - 0.05 && b.x < a.x + a.w - 0.05 && a.y < b.y + b.h - 0.05 && b.y < a.y + a.h - 0.05;

  function draw() {
    svg.replaceChildren();
    make(svg, 'rect', {x: 0, y: 0, width: plan.width, height: plan.length, fill: 'none', stroke: '#14324d', 'stroke-width': 0.08});
    let problems = 0, total = 0;
    rooms.forEach((r, i) => {
      const bad = r.w * r.h < r.min - 0.01 || rooms.some(o => overlaps(r, o));
      problems += bad;
      total += r.w * r.h;
      make(svg, 'rect', {x: r.x, y: r.y, width: r.w, height: r.h, fill: bad ? '#ffd9d2' : '#e4eef6', 'fill-opacity': 0.85, stroke: '#14324d', 'stroke-width': 0.05, 'data-move': i, style: 'cursor:move'});
      const label = {x: r.x + r.w / 2, 'text-anchor': 'middle', 'font-size': Math.min(0.3, r.w / 6), fill: '#14202a', 'pointer-events': 'none'};
      make(svg, 'text', {...label, y: r.y + r.h / 2}, r.name.replace('_', ' '));
      make(svg, 'text', {...label, y: r.y + r.h / 2 + 0.4}, `${r.w.toFixed(1)} × ${r.h.toFixed(1)} m`);
      make(svg, 'rect', {x: r.x + r.w - 0.4, y: r.y + r.h - 0.4, width: 0.4, height: 0.4, fill: '#1d6fa5', 'data-size': i, style: 'cursor:nwse-resize'});
    });
    status.textContent = `Total room area ${total.toFixed(1)} sq m. ` + (problems ? `${problems} room(s) need attention.` : 'No overlaps or undersized rooms.');
  }

  const point = e => new DOMPoint(e.clientX, e.clientY).matrixTransform(svg.getScreenCTM().inverse());
  svg.onpointerdown = e => {
    const {move, size} = e.target.dataset;
    if (move === undefined && size === undefined) return;
    const room = rooms[move ?? size];
    drag = {room, resize: size !== undefined, start: point(e), from: {...room}};
    svg.setPointerCapture(e.pointerId);
  };
  svg.onpointermove = e => {
    if (!drag) return;
    const p = point(e), dx = p.x - drag.start.x, dy = p.y - drag.start.y;
    const {room, from} = drag;
    const clamp = (v, low, high) => Math.min(Math.max(snap(v), low), high);
    if (drag.resize) {
      room.w = clamp(from.w + dx, 1, plan.width - room.x);
      room.h = clamp(from.h + dy, 1, plan.length - room.y);
    } else {
      room.x = clamp(from.x + dx, 0, plan.width - room.w);
      room.y = clamp(from.y + dy, 0, plan.length - room.h);
    }
    draw();
  };
  svg.onpointerup = svg.onpointercancel = () => { drag = null; };
  download.onclick = () => {
    const link = document.createElement('a');
    link.href = URL.createObjectURL(new Blob([new XMLSerializer().serializeToString(svg)], {type: 'image/svg+xml'}));
    link.download = 'archai-first-floor.svg';
    link.click();
  };
  draw();
};
