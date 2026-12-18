// 3장 실험: 황금각 나선 — 해바라기 씨앗과 스파이크
import { panel, loop, C, label } from '../chapter.js';
import { spiral, evenness, GOLDEN_ANGLE } from '../virus-core.js';
import { rot, dot } from './proj.js';
export function mount(root) {
  let P = [], ev = { score: 0 };
  let p = null;
  const build = () => { if (!p) return; P = spiral(p.val.N, p.val.angle); ev = evenness(P); };
  p = panel(root, { w: 880, h: 420, sliders: [
    { key: 'angle', label: '하나마다 도는 각도 (°)', min: 90, max: 180, step: 0.1, value: 137.5, dp: 1, on: () => build() },
    { key: 'N', label: '스파이크 개수', min: 10, max: 200, step: 1, value: 60, dp: 0, on: () => build() },
  ], toggles: [] });
  build();
  const g = p.g; let yaw = 0;
  loop(p, dt => { yaw += dt * 0.35; }, () => {
    g.fillStyle = C.bg; g.fillRect(0, 0, 880, 420);
    const a = p.val.angle * Math.PI / 180;
    // 왼쪽: 해바라기 씨앗 (k번째 씨앗: 거리 √k, 각도 k × angle)
    for (let k = 0; k < 300; k++) { const r = 11 * Math.sqrt(k), th = k * a; dot(g, 170 + r * Math.cos(th), 210 + r * Math.sin(th), 3.2, k % 21 === 0 ? C.coral : C.amber); }
    label(g, '해바라기 씨앗 300개', 170, 400, C.sub, 13, 'center');
    // 오른쪽: 구 위의 스파이크
    const cx = 520, cy = 205, sc = 140;
    g.strokeStyle = 'rgba(255,255,255,.12)'; g.beginPath(); g.arc(cx, cy, sc, 0, 7); g.stroke();
    P.map(q => rot(q, yaw, 0.3)).sort((u, v) => u[2] - v[2]).forEach(q => {
      const front = q[2] > 0; if (front) { g.strokeStyle = 'rgba(199,166,255,.6)'; g.beginPath(); g.moveTo(cx + q[0] * sc * 0.9, cy - q[1] * sc * 0.9); g.lineTo(cx + q[0] * sc * 1.08, cy - q[1] * sc * 1.08); g.stroke(); }
      dot(g, cx + q[0] * sc * 1.08, cy - q[1] * sc * 1.08, front ? 4.5 : 2.2, front ? C.lilac : 'rgba(199,166,255,.3)');
    });
    const sc2 = ev.score, col = sc2 > 0.85 ? C.green : sc2 > 0.7 ? C.amber : C.coral;
    label(g, `고른 정도 ${sc2.toFixed(3)}`, 700, 60, col, 18);
    label(g, '(가장 가까운 이웃 거리:', 700, 86, C.sub, 12); label(g, ' 최솟값 ÷ 평균)', 700, 104, C.sub, 12);
    label(g, `황금각 = ${GOLDEN_ANGLE.toFixed(1)}°`, 700, 140, C.text, 14);
    p.read.textContent = `${p.val.N}개를 ${p.val.angle.toFixed(1)}°씩 돌며 꽂음 → 고른 정도 ${sc2.toFixed(3)} (1이면 완전히 고름)\n2번째는 ${(2 * p.val.angle % 360).toFixed(1)}°, 3번째는 ${(3 * p.val.angle % 360).toFixed(1)}° 자리`;
  });
}
