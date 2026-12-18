// 5장 실험: 두 배씩 — N = 2^(t ÷ 복제 간격)
import { panel, loop, C, label } from '../chapter.js';
import { rng } from '../virus-core.js';
import { dot } from './proj.js';
export function mount(root) {
  const p = panel(root, { w: 880, h: 420, sliders: [
    { key: 'td', label: '복제 간격 (분)', min: 10, max: 40, step: 1, value: 20, dp: 0 },
  ], toggles: [{ key: 'log', label: '세로축을 로그 눈금으로', value: false }] });
  const g = p.g, r = rng(5), spots = Array.from({ length: 4096 }, (_, i) => { const a = r() * 6.283, d = 175 * Math.sqrt(r()); return [Math.cos(a) * d, Math.sin(a) * d]; });
  let t = 0; p.st.onReset = () => { t = 0; };
  const TEND = 240;
  loop(p, dt => { t += dt * 12; if (t > TEND) t = 0; }, () => {   // 실제 1초 = 12분
    const td = p.val.td, N = Math.pow(2, t / td), k = Math.floor(t / td), Nk = Math.pow(2, k);
    g.fillStyle = C.bg; g.fillRect(0, 0, 880, 420);
    g.strokeStyle = 'rgba(255,255,255,.2)'; g.beginPath(); g.arc(200, 210, 185, 0, 7); g.stroke();
    const show = Math.min(4096, Nk);
    for (let i = 0; i < show; i++) dot(g, 200 + spots[i][0], 210 + spots[i][1], show > 1000 ? 1.6 : show > 100 ? 2.4 : 4, C.green);
    if (Nk > 4096) label(g, '4,096마리까지만 그림', 200, 405, C.sub, 12, 'center');
    const gx = 450, gy = 370, gw = 400, gh = 300, top = Math.pow(2, TEND / td);
    const Y = n => p.val.log ? gy - gh * Math.log2(Math.max(1, n)) / Math.log2(top) : gy - gh * n / top;
    g.strokeStyle = C.grid; g.strokeRect(gx, gy - gh, gw, gh);
    g.strokeStyle = C.coral; g.lineWidth = 2; g.beginPath();
    for (let i = 0; i <= 240; i++) { const tt = TEND * i / 240; if (tt > t) break; const x = gx + gw * tt / TEND, y = Y(Math.pow(2, tt / td)); i ? g.lineTo(x, y) : g.moveTo(x, y); }
    g.stroke(); g.lineWidth = 1;
    label(g, p.val.log ? '로그 눈금: 곧은 직선' : '보통 눈금: 한참 바닥에 붙어 있다가 솟구침', gx, gy - gh - 10, C.text, 13);
    label(g, `${TEND}분 →`, gx + gw, gy + 18, C.sub, 12, 'right');
    label(g, `${Math.round(top).toLocaleString()}`, gx - 4, gy - gh + 12, C.sub, 11, 'right');
    p.read.textContent = `${t.toFixed(0)}분: 두 배 ${k}번 → ${Nk.toLocaleString()}마리  (식으로는 2^(${t.toFixed(0)} ÷ ${td}) = ${N.toFixed(1)})\n180분이면 2^(180 ÷ ${td}) = ${Math.round(Math.pow(2, 180 / td)).toLocaleString()}마리`;
  });
}
