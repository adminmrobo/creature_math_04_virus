// 4장 실험: 무작위 걸음 — n걸음 뒤 평균적으로 √n만큼 멀어짐
import { panel, loop, C, label } from '../chapter.js';
import { rng } from '../virus-core.js';
import { dot } from './proj.js';
export function mount(root) {
  const p = panel(root, { w: 880, h: 420, sliders: [
    { key: 'L', label: '한 걸음 길이', min: 0.5, max: 2, step: 0.1, value: 1, dp: 1 },
    { key: 'speed', label: '1초에 걷는 걸음 수', min: 2, max: 30, step: 1, value: 10, dp: 0 },
  ], toggles: [{ key: 'straight', label: '비교: 모두 똑바로 걷기', value: false }] });
  const g = p.g, M = 300; let W, n, acc, hist, r;
  const reset = () => { r = rng(4); W = Array.from({ length: M }, () => ({ x: 0, y: 0, a: r() * 6.283 })); n = 0; acc = 0; hist = [[0, 0]]; };
  reset(); p.st.onReset = reset;
  const rms = () => Math.sqrt(W.reduce((s, w) => s + w.x * w.x + w.y * w.y, 0) / M);
  loop(p, dt => {
    acc += dt * p.val.speed;
    while (acc >= 1) {
      acc -= 1; n++;
      for (const w of W) { const a = p.val.straight ? w.a : r() * 6.283; w.x += p.val.L * Math.cos(a); w.y += p.val.L * Math.sin(a); }
      hist.push([n, rms()]);
      if (n >= 400) reset();
    }
  }, () => {
    g.fillStyle = C.bg; g.fillRect(0, 0, 880, 420);
    const cx = 210, cy = 210, sc = 4.2;
    g.save(); g.beginPath(); g.rect(10, 10, 400, 400); g.clip();
    for (const w of W) dot(g, cx + w.x * sc, cy + w.y * sc, 2.2, 'rgba(123,224,168,.8)');
    const th = p.val.L * Math.sqrt(n);
    g.strokeStyle = C.amber; g.setLineDash([5, 5]); g.beginPath(); g.arc(cx, cy, th * sc, 0, 7); g.stroke(); g.setLineDash([]);
    g.restore();
    dot(g, cx, cy, 4, C.white);
    label(g, `주황 점선 = 반지름 ${p.val.L.toFixed(1)} × √${n}`, 20, 400, C.amber, 13);
    // 그래프
    const gx = 470, gy = 370, gw = 380, gh = 300, xm = 400, ym = Math.max(25, p.val.L * 20 * 1.2) * (p.val.straight ? 16 : 1);
    g.strokeStyle = C.grid; g.strokeRect(gx, gy - gh, gw, gh);
    g.strokeStyle = C.amber; g.setLineDash([4, 4]); g.beginPath();
    for (let k = 0; k <= 400; k += 4) { const x = gx + gw * k / xm, y = gy - gh * Math.min(1, p.val.L * Math.sqrt(k) / ym); k ? g.lineTo(x, y) : g.moveTo(x, y); }
    g.stroke(); g.setLineDash([]);
    g.strokeStyle = C.cyan; g.lineWidth = 2; g.beginPath(); hist.forEach(([k, d], i) => { const x = gx + gw * k / xm, y = gy - gh * Math.min(1, d / ym); i ? g.lineTo(x, y) : g.moveTo(x, y); }); g.stroke(); g.lineWidth = 1;
    label(g, '멀어진 거리 (파랑 = 실제, 주황 = √n 법칙)', gx, gy - gh - 10, C.text, 13);
    label(g, '걸음 수 →', gx + gw, gy + 18, C.sub, 12, 'right');
    const d = rms();
    p.read.textContent = `${n}걸음: 봇 ${M}마리의 멀어진 거리(제곱 평균의 제곱근) = ${d.toFixed(1)}\n` +
      (p.val.straight ? `똑바로 걸으면 ${p.val.L.toFixed(1)} × ${n} = ${(p.val.L * n).toFixed(1)}` : `√n 법칙: ${p.val.L.toFixed(1)} × √${n} = ${(p.val.L * Math.sqrt(n)).toFixed(1)}`);
  });
}
