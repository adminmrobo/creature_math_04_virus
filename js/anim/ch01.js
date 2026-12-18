// 1장 실험: 정이십면체 — 꼭짓점 12, 모서리 30, 면 20
import { panel, loop, C, label } from '../chapter.js';
import { icosahedron, PHI } from '../virus-core.js';
import { rot, dot } from './proj.js';
export function mount(root) {
  const p = panel(root, { w: 880, h: 420, sliders: [
    { key: 'spin', label: '도는 빠르기', min: 0, max: 1, step: 0.05, value: 0.35 },
    { key: 'pick', label: '짚어 볼 꼭짓점 (1~12)', min: 1, max: 12, step: 1, value: 2, dp: 0 },
  ], toggles: [{ key: 'gold', label: '황금 직사각형 3장 보기', value: false }, { key: 'faces', label: '면 칠하기', value: true }] });
  const g = p.g, { V, E, F } = icosahedron();
  let yaw = 0.4;
  loop(p, dt => { yaw += dt * p.val.spin; }, () => {
    g.fillStyle = C.bg; g.fillRect(0, 0, 880, 420);
    const cx = 250, cy = 215, sc = 95, pitch = 0.35, Pp = V.map(v => rot(v, yaw, pitch)), pk = p.val.pick - 1;
    const S = q => [cx + q[0] * sc, cy - q[1] * sc];
    if (p.val.faces) {                                   // 뒤쪽 면부터 칠하기
      F.map(f => ({ f, z: f.reduce((s, i) => s + Pp[i][2], 0) })).sort((a, b) => a.z - b.z).forEach(({ f, z }) => {
        g.fillStyle = `rgba(123,224,168,${0.05 + 0.12 * (z / 4.5 + 0.5)})`; g.beginPath();
        f.forEach((i, k) => { const [x, y] = S(Pp[i]); k ? g.lineTo(x, y) : g.moveTo(x, y); }); g.closePath(); g.fill();
      });
    }
    for (const [i, j] of E) {
      const front = Pp[i][2] + Pp[j][2] > 0, touch = i === pk || j === pk;
      g.strokeStyle = touch ? C.coral : front ? C.cyan : 'rgba(127,211,255,.25)'; g.lineWidth = touch ? 2.5 : 1.3;
      const a = S(Pp[i]), b = S(Pp[j]); g.beginPath(); g.moveTo(...a); g.lineTo(...b); g.stroke();
    }
    g.lineWidth = 1;
    if (p.val.gold) {                                    // (0, ±1, ±φ) 꼴 네 점씩 = 황금 직사각형
      [[0, 1, 2], [1, 2, 0], [2, 0, 1]].forEach((ax, k) => {
        const col = [C.amber, C.coral, C.lilac][k], c4 = [[1, PHI], [1, -PHI], [-1, -PHI], [-1, PHI]].map(([a, b]) => { const v = [0, 0, 0]; v[ax[1]] = a; v[ax[2]] = b; return S(rot(v, yaw, pitch)); });
        g.strokeStyle = col; g.lineWidth = 2; g.beginPath(); c4.forEach((q, i) => i ? g.lineTo(...q) : g.moveTo(...q)); g.closePath(); g.stroke(); g.lineWidth = 1;
      });
    }
    Pp.forEach((q, i) => { const [x, y] = S(q); dot(g, x, y, i === pk ? 8 : 5, i === pk ? C.coral : q[2] > 0 ? C.amber : 'rgba(242,177,85,.4)'); });
    const v = V[pk], L = Math.hypot(...v), f = x => (Math.abs(x - PHI) < 1e-9 ? 'φ' : Math.abs(x + PHI) < 1e-9 ? '−φ' : x < 0 ? '−1' : x > 0 ? '1' : '0');
    label(g, '꼭짓점 12 · 모서리 30 · 면 20', 520, 70, C.text, 18);
    label(g, '12 − 30 + 20 = 2', 520, 104, C.green, 18);
    label(g, '분홍 꼭짓점에 모이는 모서리: 5개', 520, 150, C.coral, 15);
    label(g, `분홍 꼭짓점 = (${v.map(f).join(', ')})`, 520, 186, C.text, 15);
    label(g, `가운데까지 거리 √(1 + φ²) = ${L.toFixed(3)}`, 520, 214, C.sub, 14);
    label(g, `반지름 1로 줄이면 (${v.map(x => (x / L).toFixed(3)).join(', ')})`, 520, 242, C.sub, 14);
    if (p.val.gold) label(g, '세 직사각형 모두 긴 변 : 짧은 변 = 1.618 : 1', 520, 290, C.amber, 14);
    p.read.textContent = `V − E + F = 12 − 30 + 20 = 2  (오일러 공식)\n짚은 꼭짓점 ${pk + 1}: (${v.map(f).join(', ')}),  φ = ${PHI.toFixed(3)}`;
  });
}
