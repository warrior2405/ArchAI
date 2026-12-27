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
  html('p', 'Drag a room to move it. Drag its corner square to resize. To add a door or window, press its button and click near a wall; click it again to remove it. Red means it overlaps another room or is below the minimum size.');
  const svg = make(box, 'svg', {viewBox: `-0.5 -0.5 ${plan.width + 1} ${plan.length + 1}`, style: 'width:100%;background:#fff;touch-action:none;user-select:none;border-radius:10px'});
  let tool = null;
  const widths = {door: 0.9, window: 1.2};
  const buttons = ['door', 'window'].map(kind => {
    const b = html('button', 'Add ' + kind);
    b.type = 'button';
    b.setAttribute('aria-pressed', 'false');
    b.onclick = () => {
      tool = tool === kind ? null : kind;
      buttons.forEach(x => x.setAttribute('aria-pressed', String(x.textContent === 'Add ' + tool)));
    };
    return b;
  });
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
    rooms.forEach((r, i) => (r.openings || []).forEach((o, j) => {
      const flat = o.side === 'top' || o.side === 'bottom';
      const length = flat ? r.w : r.h, size = Math.min(widths[o.kind], length);
      const start = Math.min(Math.max(o.at * length - size / 2, 0), length - size);
      const x = flat ? r.x + start : r.x + (o.side === 'right' ? r.w : 0);
      const y = flat ? r.y + (o.side === 'bottom' ? r.h : 0) : r.y + start;
      make(svg, 'line', {x1: x, y1: y, x2: x + (flat ? size : 0), y2: y + (flat ? 0 : size),
        stroke: o.kind === 'door' ? '#b5541c' : '#2aa7d8', 'stroke-width': 0.18, 'data-opening': i + ':' + j, style: 'cursor:pointer'});
    }));
    status.textContent = `Total room area ${total.toFixed(1)} sq m. ` + (problems ? `${problems} room(s) need attention.` : 'No overlaps or undersized rooms.');
  }

  const point = e => new DOMPoint(e.clientX, e.clientY).matrixTransform(svg.getScreenCTM().inverse());
  svg.onpointerdown = e => {
    const {move, size, opening} = e.target.dataset;
    if (opening !== undefined) {  // click an opening to remove it
      const [i, j] = opening.split(':').map(Number);
      rooms[i].openings.splice(j, 1);
      draw();
      return;
    }
    if (tool && (move !== undefined || size !== undefined)) {  // place on the nearest wall
      const r = rooms[move ?? size], p = point(e);
      const [side] = Object.entries({top: p.y - r.y, bottom: r.y + r.h - p.y, left: p.x - r.x, right: r.x + r.w - p.x})
        .sort((a, b) => a[1] - b[1])[0];
      const at = side === 'top' || side === 'bottom' ? (p.x - r.x) / r.w : (p.y - r.y) / r.h;
      (r.openings ||= []).push({kind: tool, side, at});
      draw();
      return;
    }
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
