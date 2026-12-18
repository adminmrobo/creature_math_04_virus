// 7장 실험: 반응-확산 — 떠돌기 + 복제로 둥글게 번지는 고리
import { panel, loop, C, label } from '../chapter.js';
export function mount(root) {
  const p = panel(root, { w: 880, h: 420, sliders: [
    { key: 'D', label: '떠도는 세기 D', min: 0, max: 2, step: 0.05, value: 1 },
    { key: 'r', label: '복제 빠르기 r', min: 0, max: 2, step: 0.05, value: 1 },
    { key: 'dt', label: '한 번에 넘기는 시간 dt', min: 0.05, max: 0.35, step: 0.01, value: 0.2 },
  ], toggles: [] });
  const g = p.g, S = 161, c = 80;
  let u, t, rad, img = g.createImageData(S, S), off = document.createElement('canvas'); off.width = off.height = S;
  const reset = () => { u = new Float64Array(S * S); for (let i = -1; i <= 1; i++) for (let j = -1; j <= 1; j++) u[(c + i) * S + c + j] = 1; t = 0; rad = []; };
  reset(); p.st.onReset = reset;
  const step = () => {
    const { D, r, dt } = p.val, n = new Float64Array(S * S);
    for (let i = 0; i < S; i++) for (let j = 0; j < S; j++) {
      const k = i * S + j, v = u[k];
      const lap = (i > 0 ? u[k - S] : v) + (i < S - 1 ? u[k + S] : v) + (j > 0 ? u[k - 1] : v) + (j < S - 1 ? u[k + 1] : v) - 4 * v;
      n[k] = v + dt * (D * lap + r * v * (1 - v));
    }
    u = n; t += dt;
    let R = 0; while (R < c && u[c * S + c + R] >= 0.5) R++;
    rad.push([t, R]);
    if (t > 60 || !isFinite(u[c * S + c]) || Math.abs(u[c * S + c]) > 1e6) reset();
  };
  let acc = 0;
  loop(p, dt => { acc += dt * 5; while (acc >= p.val.dt) { acc -= p.val.dt; step(); } }, () => {
    g.fillStyle = C.bg; g.fillRect(0, 0, 880, 420);
    for (let k = 0; k < S * S; k++) {
      const v = Math.max(-1, Math.min(2, u[k])), bad = v > 1.05 || v < -0.05, a = Math.max(0, Math.min(1, v));
      img.data[k * 4] = bad ? 255 : 30 + 93 * a; img.data[k * 4 + 1] = bad ? 80 : 40 + 184 * a; img.data[k * 4 + 2] = bad ? 120 : 50 + 118 * a; img.data[k * 4 + 3] = 255;
    }
    off.getContext('2d').putImageData(img, 0, 0);
    g.imageSmoothingEnabled = false; g.drawImage(off, 20, 15, 390, 390);
    const { D, r, dt } = p.val, th = 2 * Math.sqrt(r * D), lim = D > 0 ? 1 / (4 * D) : Infinity;
    const gx = 460, gy = 370, gw = 390, gh = 290;
    g.strokeStyle = C.grid; g.strokeRect(gx, gy - gh, gw, gh);
    g.strokeStyle = C.amber; g.setLineDash([4, 4]); g.beginPath(); g.moveTo(gx, gy); g.lineTo(gx + gw, gy - gh * Math.min(1, th * 60 / 100)); g.stroke(); g.setLineDash([]);
    g.strokeStyle = C.cyan; g.lineWidth = 2; g.beginPath(); rad.forEach(([tt, R], i) => { const x = gx + gw * tt / 60, y = gy - gh * Math.min(1, R / 100); i ? g.lineTo(x, y) : g.moveTo(x, y); }); g.stroke(); g.lineWidth = 1;
    label(g, '고리 반지름 (파랑 = 실제, 주황 = 2√(rD) 속도)', gx, gy - gh - 10, C.text, 13);
    label(g, '시간 →', gx + gw, gy + 18, C.sub, 12, 'right');
    let meas = '';
    const a = rad.find(x => x[0] >= 20), b = rad.find(x => x[0] >= 40);
    if (a && b) meas = `  ·  t=20→40 측정 ${((b[1] - a[1]) / (b[0] - a[0])).toFixed(2)}`;
    if (dt > lim) label(g, `dt ${dt.toFixed(2)} > 1 ÷ (4D) = ${lim.toFixed(3)} → 계산이 터짐 (분홍 칸)`, 20, 412, C.coral, 13);
    p.read.textContent = `시각 ${t.toFixed(1)}, 반지름 ${rad.length ? rad[rad.length - 1][1] : 0}칸 · 이론 속도 2 × √(${r.toFixed(2)} × ${D.toFixed(2)}) = ${th.toFixed(2)}${meas}\n안정 조건 dt ≤ 1 ÷ (4D) = ${isFinite(lim) ? lim.toFixed(3) : '없음'}  (지금 dt = ${dt.toFixed(2)}${dt > lim ? ', 넘음!' : ''})`;
  });
}
