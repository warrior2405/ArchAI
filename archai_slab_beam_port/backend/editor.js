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
  html('h2', 'Edit the ' + plan.title.toLowerCase());
  html('p', 'Drag a room to move it. Drag its corner square to resize. To add a door or window, press its button and click near a wall; click it again to remove it. Red means it overlaps another room or is below the minimum size.');
  const svg = make(box, 'svg', {viewBox: `-1.4 -1.4 ${plan.width + 2.8} ${plan.length + 3}`, style: 'width:100%;background:#fff;touch-action:none;user-select:none;border-radius:10px'});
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

  const INK = '#343b52', THIN = 0.025;
  const names = {master_bedroom: 'Master bedroom', bedroom: 'Bedroom', living: 'Living room', kitchen: 'Kitchen', dining: 'Dining room', bathroom: 'Bath', staircase: 'Stairs', pooja: 'Pooja', study: 'Study', utility: 'Utility', store: 'Store', passage: 'Passage', lobby: 'Lobby', garage: 'Garage', parking: 'Stilt parking'};

  // Starting doors and windows: a door on the inner wall, a window on one outer wall
  rooms.forEach(r => {
    if (r.openings) return;
    const top = r.y + r.h / 2 < plan.length / 2;
    r.openings = r.name === 'staircase' ? [] : [{kind: 'door', side: top ? 'bottom' : 'top', at: 0.9}];
    const outer = r.y < 0.05 ? 'top' : r.y + r.h > plan.length - 0.05 ? 'bottom' : r.x < 0.05 ? 'left' : r.x + r.w > plan.width - 0.05 ? 'right' : null;
    if (outer && r.name !== 'staircase') r.openings.push({kind: 'window', side: outer, at: 0.5});
  });

  // Furniture as fractions of the room: [shape, x, y, width, height]
  const furniture = {
    master_bedroom: [['r', .25, .12, .5, .55], ['r', .29, .15, .18, .12], ['r', .53, .15, .18, .12], ['r', .06, .12, .14, .14], ['r', .8, .12, .14, .14]],
    bedroom: [['r', .12, .12, .5, .55], ['r', .2, .15, .34, .12], ['r', .72, .12, .2, .5]],
    living: [['r', .08, .1, .6, .2], ['r', .72, .34, .18, .24], ['r', .25, .4, .3, .2], ['r', .2, .84, .45, .1]],
    dining: [['r', .25, .32, .5, .3], ['r', .3, .2, .15, .09], ['r', .55, .2, .15, .09], ['r', .3, .65, .15, .09], ['r', .55, .65, .15, .09]],
    kitchen: [['r', 0, 0, 1, .16], ['r', .76, .16, .24, .5], ['c', .82, .26, .12, .08], ['c', .82, .42, .12, .08], ['r', .2, .03, .28, .1]],
    bathroom: [['r', .15, .05, .7, .07], ['c', .25, .13, .5, .12], ['r', .2, .7, .6, .14], ['c', .32, .72, .36, .1]],
    study: [['r', .2, .1, .6, .2], ['c', .38, .34, .24, .12]],
    pooja: [['r', .2, .08, .6, .2], ['c', .42, .12, .16, .1]],
    utility: [['r', .08, .08, .4, .22], ['c', .16, .11, .24, .15], ['r', .52, .08, .4, .22]],
    store: [['r', .05, .05, .9, .14], ['r', .05, .25, .9, .14]],
    garage: [['r', .15, .2, .7, .6], ['r', .25, .38, .5, .25]],
    staircase: Array.from({length: 10}, (_, i) => ['r', 0, .08 + i * .08, 1, .08])
  };

  const text = (x, y, value, size, extra = {}) => make(svg, 'text', {x, y, 'text-anchor': 'middle', 'font-size': size, fill: INK, 'font-family': 'Arial, sans-serif', 'pointer-events': 'none', ...extra}, value);
  const line = (x1, y1, x2, y2, stroke = INK, width = THIN, extra = {}) => make(svg, 'line', {x1, y1, x2, y2, stroke, 'stroke-width': width, ...extra});

  function draw() {
    svg.replaceChildren();
    make(svg, 'rect', {x: -1.4, y: -1.4, width: plan.width + 2.8, height: plan.length + 3, fill: '#fff'});
    let problems = 0, total = 0;
    rooms.forEach((r, i) => {
      const bad = r.w * r.h < r.min - 0.01 || rooms.some(o => overlaps(r, o));
      problems += bad;
      total += r.w * r.h;
      make(svg, 'rect', {x: r.x, y: r.y, width: r.w, height: r.h, fill: bad ? '#ffd9d2' : '#fff', 'fill-opacity': 0.9, stroke: INK, 'stroke-width': 0.12, 'data-move': i, style: 'cursor:move'});
      for (const [shape, fx, fy, fw, fh] of furniture[r.name] || []) {
        const look = {fill: '#f2f4f7', stroke: '#7b849c', 'stroke-width': THIN, 'pointer-events': 'none'};
        const x = r.x + .08 + fx * (r.w - .16), y = r.y + .08 + fy * (r.h - .16), w = fw * (r.w - .16), h = fh * (r.h - .16);
        if (shape === 'r') make(svg, 'rect', {x, y, width: w, height: h, rx: 0.04, ...look});
        else make(svg, 'ellipse', {cx: x + w / 2, cy: y + h / 2, rx: w / 2, ry: h / 2, ...look});
      }
      const size = Math.min(0.28, r.w / 7), y = r.y + r.h * (r.name === 'passage' ? 0.45 : 0.78);
      text(r.x + r.w / 2, y, names[r.name] || r.name, size, {'font-weight': 'bold'});
      text(r.x + r.w / 2, y + size * 1.2, (r.w * r.h).toFixed(2) + ' m²', size * 0.85, {fill: '#7b849c'});
    });
    make(svg, 'rect', {x: -0.1, y: -0.1, width: plan.width + 0.2, height: plan.length + 0.2, fill: 'none', stroke: INK, 'stroke-width': 0.23, 'pointer-events': 'none'});

    rooms.forEach((r, i) => r.openings.forEach((o, j) => {
      const flat = o.side === 'top' || o.side === 'bottom';
      const length = flat ? r.w : r.h, size = Math.min(widths[o.kind], length * 0.8);
      const start = Math.min(Math.max(o.at * length - size / 2, 0), length - size);
      const wall = o.side === 'right' ? r.x + r.w : o.side === 'bottom' ? r.y + r.h : o.side === 'left' ? r.x : r.y;
      const along = (flat ? r.x : r.y) + start;
      const inward = o.side === 'top' || o.side === 'left' ? 1 : -1;
      const at = (a, d) => flat ? [a, wall + d * inward] : [wall + d * inward, a];
      line(...at(along, 0), ...at(along + size, 0), '#fff', 0.26, {'data-opening': i + ':' + j, style: 'cursor:pointer'});
      if (o.kind === 'window') {
        for (const d of [-0.08, 0, 0.08]) line(...at(along, d), ...at(along + size, d), INK, THIN, {'pointer-events': 'none'});
      } else {
        const hinge = at(along, 0), open = at(along, size), closed = at(along + size, 0);
        line(...hinge, ...open, INK, 0.04, {'pointer-events': 'none'});
        const sweep = (flat ? inward : -inward) > 0 ? 0 : 1;
        make(svg, 'path', {d: `M ${open} A ${size} ${size} 0 0 ${sweep} ${closed}`, fill: 'none', stroke: '#7b849c', 'stroke-width': THIN, 'stroke-dasharray': '0.08 0.06', 'pointer-events': 'none'});
      }
    }));
    rooms.forEach((r, i) => make(svg, 'rect', {x: r.x + r.w - 0.22, y: r.y + r.h - 0.22, width: 0.18, height: 0.18, fill: '#1d6fa5', 'data-size': i, style: 'cursor:nwse-resize'}));

    const green = '#2e7d4f';
    line(0, -0.7, plan.width, -0.7, green);
    line(-0.7, 0, -0.7, plan.length, green);
    for (const x of [0, plan.width]) line(x, -0.85, x, -0.55, green);
    for (const y of [0, plan.length]) line(-0.85, y, -0.55, y, green);
    text(plan.width / 2, -0.82, plan.width.toFixed(2) + ' m', 0.26, {fill: green});
    text(-0.82, plan.length / 2, plan.length.toFixed(2) + ' m', 0.26, {fill: green, transform: `rotate(-90 -0.82 ${plan.length / 2})`});

    const base = plan.length + 0.75;
    line(0, base - 0.25, plan.width, base - 0.25, '#b9c0cf');
    text(0, base + 0.15, 'ArchAI house - ' + plan.title, 0.32, {'text-anchor': 'start', 'font-weight': 'bold'});
    text(0, base + 0.5, `Room area ${total.toFixed(2)} m² - Preliminary, not for construction`, 0.22, {'text-anchor': 'start'});
    line(plan.width - 2, base + 0.2, plan.width, base + 0.2, INK, 0.08);
    text(plan.width - 1, base + 0.55, 'Scale bar: 2 m', 0.22);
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
    link.download = 'archai-' + plan.title.toLowerCase().replace(' ', '-') + '.svg';
    link.click();
  };
  draw();
};
