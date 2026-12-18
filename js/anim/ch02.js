// 2장 실험: 측지 분할 — 한 변을 n칸으로 쪼개고 구 위로 밀어내기
import { panel, loop, C, label } from '../chapter.js';
import { geodesic } from '../virus-core.js';
import { rot, dot } from './proj.js';
export function mount(root) {
  let pts = [], dist = [];
  const build = () => { if (!p) return; const r = geodesic(p.val.n, p.val.flat); pts = r.pts; dist = pts.map(q => Math.hypot(...q)); };
  let p = null;
  p = panel(root, { w: 880, h: 420, sliders: [
    { key: 'n', label: '한 변을 쪼갠 칸 수 n', min: 1, max: 8, step: 1, value: 3, dp: 0, on: () => build() },
  ], toggles: [{ key: 'flat', label: '구로 밀어내지 않기 (평평한 면 그대로)', value: false, on: () => build() }] });
  build();
  const g = p.g; let yaw = 0.3;
  loop(p, dt => { yaw += dt * 0.3; }, () => {
    g.fillStyle = C.bg; g.fillRect(0, 0, 880, 420);
    const cx = 230, cy = 210, sc = 175, n = p.val.n;
    const P = pts.map((q, i) => [rot(q, yaw, 0.35), dist[i]]).sort((a, b) => a[0][2] - b[0][2]);
    g.strokeStyle = 'rgba(255,255,255,.12)'; g.beginPath(); g.arc(cx, cy, sc, 0, 7); g.stroke();
    for (const [q, d] of P) {
      const front = q[2] > 0, t = Math.max(0, Math.min(1, (d - 0.79) / 0.21));
      const col = `rgb(${Math.round(242 - 120 * t)},${Math.round(177 + 47 * t)},${Math.round(85 + 83 * t)})`;
      dot(g, cx + q[0] * sc, cy - q[1] * sc, front ? 3.6 : 2, front ? col : 'rgba(150,180,190,.35)');
    }
    const mn = Math.min(...dist), mx = Math.max(...dist);
    label(g, `n = ${n}`, 480, 70, C.text, 20);
    label(g, `점 10 × ${n}² + 2 = ${10 * n * n + 2}개`, 480, 108, C.green, 18);
    label(g, `작은 삼각형 20 × ${n}² = ${20 * n * n}개`, 480, 140, C.text, 15);
    label(g, `모서리 30 × ${n}² = ${30 * n * n}개`, 480, 166, C.text, 15);
    label(g, `확인: ${10 * n * n + 2} − ${30 * n * n} + ${20 * n * n} = 2`, 480, 192, C.sub, 14);
    label(g, `가운데까지 거리: 가장 짧은 ${mn.toFixed(3)} ~ 가장 긴 ${mx.toFixed(3)}`, 480, 240, p.val.flat ? C.amber : C.text, 15);
    label(g, p.val.flat ? '주황 = 움푹 들어간 점 (면 가운데일수록 0.795까지)' : '모든 점이 거리 1 — 둥근 공', 480, 268, C.sub, 13);
    p.read.textContent = `n = ${n}: 점 ${10 * n * n + 2}개 = 10 × ${n}² + 2\n${p.val.flat ? '평평한 면: 거리 ' + mn.toFixed(3) + ' ~ 1 (울퉁불퉁)' : '구 위로 밀어냄: 모든 점의 거리 1.000'}`;
  });
}
