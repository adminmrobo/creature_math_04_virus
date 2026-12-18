// 6장 실험: 로지스틱 성장 — N ← N + r·N·(1 − N/K)
import { panel, loop, C, label } from '../chapter.js';
import { rng } from '../virus-core.js';
import { dot } from './proj.js';
export function mount(root) {
  const p = panel(root, { w: 880, h: 420, sliders: [
    { key: 'r', label: '한 번에 늘어나는 비율 r', min: 0.1, max: 2.9, step: 0.05, value: 0.5 },
    { key: 'K', label: '접시가 품는 최대 수 K', min: 200, max: 2000, step: 50, value: 1000, dp: 0 },
  ], toggles: [{ key: 'nolimit', label: '한계 빼기 (AI가 자주 하는 실수)', value: false }] });
  const g = p.g, rr = rng(6), spots = Array.from({ length: 3000 }, () => { const a = rr() * 6.283, d = 170 * Math.sqrt(rr()); return [Math.cos(a) * d, Math.sin(a) * d]; });
  let H = [10], acc = 0; p.st.onReset = () => { H = [10]; acc = 0; };
  const next = N => N + p.val.r * N * (p.val.nolimit ? 1 : 1 - N / p.val.K);
  loop(p, dt => { acc += dt * 2; while (acc >= 1) { acc -= 1; H.push(next(H[H.length - 1])); if (H.length > 41 || !isFinite(H[H.length - 1]) || H[H.length - 1] > 1e6) H = [10]; } }, () => {
    const K = p.val.K, N = H[H.length - 1], prev = H.length > 1 ? H[H.length - 2] : N;
    g.fillStyle = C.bg; g.fillRect(0, 0, 880, 420);
    g.strokeStyle = 'rgba(255,255,255,.2)'; g.beginPath(); g.arc(195, 210, 180, 0, 7); g.stroke();
    const show = Math.max(0, Math.min(3000, Math.round(N / K * 1500)));
    for (let i = 0; i < show; i++) dot(g, 195 + spots[i][0], 210 + spots[i][1], 2.2, i < 1500 ? C.green : C.coral);
    label(g, `접시: K = ${K}이면 1,500점이 가득`, 195, 408, C.sub, 12, 'center');
    const gx = 440, gy = 370, gw = 410, gh = 300, ym = K * 1.6;
    const X = k => gx + gw * k / 40, Y = n => gy - gh * Math.max(0, Math.min(1, n / ym));
    g.strokeStyle = C.grid; g.strokeRect(gx, gy - gh, gw, gh);
    g.strokeStyle = 'rgba(255,255,255,.4)'; g.setLineDash([5, 5]); g.beginPath(); g.moveTo(gx, Y(K)); g.lineTo(gx + gw, Y(K)); g.stroke(); g.setLineDash([]);
    label(g, 'K', gx + gw + 6, Y(K) + 4, C.sub, 12);
    g.strokeStyle = C.cyan; g.lineWidth = 2; g.beginPath(); H.forEach((n, k) => k ? g.lineTo(X(k), Y(n)) : g.moveTo(X(k), Y(n))); g.stroke(); g.lineWidth = 1;
    H.forEach((n, k) => dot(g, X(k), Y(n), 2.5, n > ym ? C.coral : C.white));
    label(g, '봇 수 (복제 차례마다)', gx, gy - gh - 10, C.text, 13);
    label(g, '차례 →', gx + gw, gy + 18, C.sub, 12, 'right');
    const room = p.val.nolimit ? 1 : 1 - prev / K;
    p.read.textContent = `${H.length - 1}번째: ${prev.toFixed(1)} + ${p.val.r.toFixed(2)} × ${prev.toFixed(1)} × ${room.toFixed(3)} = ${N.toFixed(1)}\n` +
      (p.val.nolimit ? '한계를 빼면 K를 무시하고 계속 늘어납니다' : p.val.r > 2 ? 'r이 2를 넘으면 K를 지나쳤다 되돌아오기를 반복합니다' : `남은 자리 (1 − N/K)가 0에 가까워질수록 늘어나는 수가 줄어듭니다`);
  });
}
