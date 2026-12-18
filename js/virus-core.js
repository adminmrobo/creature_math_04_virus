// virus-core.js — 바이러스 봇 엔진 (계산만 하고 그리지는 않는다)
// creature_math_04_virus · 글 안상선 ((주)M-Robo)
//
// 실제 병원체가 아니라, 실험 접시 속에서 자기를 복제하는 가상의 '바이러스 봇'이다.
// 이 파일 하나에 봇을 만들고 움직이고 늘리는 수학이 모두 들어 있다.
//   1장 정이십면체    : icosahedron()   — 꼭짓점 12, 모서리 30, 면 20 (황금비 φ)
//   2장 측지 분할     : geodesic()      — 면을 n×n으로 쪼개고 구 위로 밀어내기 → 점 10n²+2개
//   3장 황금각 나선   : spiral()        — 137.5°씩 돌며 스파이크를 고르게 꽂기
//   4장 무작위 걸음   : Colony.step()   — 한 걸음 크기 √(2·D·dt), 멀어지는 거리는 √시간
//   5장 지수 증가     : Colony.step()   — 복제 간격마다 두 배 (r = ln2 ÷ 복제 간격)
//   6장 로지스틱 성장 : Colony.step()   — 접시가 차면 복제가 느려짐 r·(1 − N/K)
//   7장 반응-확산     : (해설 7장 실험) — 떠돌기 + 복제 = 일정한 속도로 번지는 고리

export const DEFAULTS = {
  freq: 6,            // 1·2장: 면 한 변을 몇 칸으로 쪼갤까 (1이면 꼭짓점 12개뿐)
  flat: 0,            // 2장: 1이면 구로 밀어내지 않음(평평한 면 그대로)
  spikes: 48,         // 3장: 스파이크 개수
  angle: 137.508,     // 3장: 한 개 꽂을 때마다 도는 각도 (황금각)
  D: 0.05,            // 4장: 떠도는 세기(확산 계수, 접시 단위² / 초)
  td: 2.0,            // 5장: 복제 간격(초) — 이 시간마다 수가 두 배
  K: 240,             // 6장: 접시가 품을 수 있는 최대 수
  logistic: 1,        // 6장: 0이면 한계 없이 늘어남(AI가 자주 하는 실수)
  fresnel: 2.0,       // 가장자리 빛 지수
  glow: 0.55,         // 빛 번짐 세기
};

export const PHI = (1 + Math.sqrt(5)) / 2;    // 황금비 1.618…
export const GOLDEN_ANGLE = 360 * (1 - 1 / PHI);   // 137.507…°
export const DISH_R = 6;                      // 접시 반지름(놀이터 단위)
export const BOT_R = 0.32;                    // 봇 반지름(놀이터 단위)
export const MAX_BOTS = 420;

// 글자판 순서: 0~9 숫자(껍질), A C G U(스파이크 끝), + (접시)
export const GLYPHS = '0123456789ACGU+';
export const KIND = { SHELL: 0, CORNER: 1, STALK: 2, TIP: 3, DISH: 4 };

export function rng(seed) {                   // 같은 씨앗이면 늘 같은 난수 (영상 재현용)
  let a = seed >>> 0;
  return () => {
    a = (a + 0x6D2B79F5) >>> 0;
    let t = a;
    t = Math.imul(t ^ (t >>> 15), t | 1);
    t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}
export function gauss(r) {                    // 평균 0, 표준편차 1 정규분포 (박스-뮬러)
  const u = Math.max(1e-12, r()), v = r();
  return Math.sqrt(-2 * Math.log(u)) * Math.cos(2 * Math.PI * v);
}

// ── 1장. 정이십면체: 꼭짓점 (0, ±1, ±φ)과 그 순환 ────────────────────
// 꼭짓점 12개, 거리가 2인 쌍이 모서리(30개), 세 점이 서로 모서리로 이어지면 면(20개)
export function icosahedron() {
  const V = [];
  for (const a of [-1, 1]) for (const b of [-PHI, PHI]) { V.push([0, a, b]); V.push([a, b, 0]); V.push([b, 0, a]); }
  const d2 = (p, q) => (p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2 + (p[2] - q[2]) ** 2;
  const E = [], F = [];
  for (let i = 0; i < 12; i++) for (let j = i + 1; j < 12; j++) if (Math.abs(d2(V[i], V[j]) - 4) < 1e-9) E.push([i, j]);
  for (let i = 0; i < 12; i++) for (let j = i + 1; j < 12; j++) for (let k = j + 1; k < 12; k++)
    if ([d2(V[i], V[j]), d2(V[j], V[k]), d2(V[i], V[k])].every(x => Math.abs(x - 4) < 1e-9)) F.push([i, j, k]);
  return { V, E, F };
}
const norm = p => { const L = Math.hypot(p[0], p[1], p[2]) || 1; return [p[0] / L, p[1] / L, p[2] / L]; };

// ── 2장. 측지 분할: 면마다 (i·A + j·B + k·C) ÷ n,  i + j + k = n ───────
// 겹치는 점을 하나로 합치면 점 = 10n² + 2개. flat이 아니면 반지름 1인 구 위로 밀어낸다.
export function geodesic(n, flat = false) {
  const { V, F } = icosahedron();
  const R0 = Math.hypot(1, PHI);                 // 꼭짓점까지 거리 1.902
  const pts = [], corner = [], seen = new Map();
  for (const [a, b, c] of F) {
    const A = V[a], B = V[b], C = V[c];
    for (let i = 0; i <= n; i++) for (let j = 0; j <= n - i; j++) {
      const k = n - i - j;
      let p = [0, 1, 2].map(m => (i * A[m] + j * B[m] + k * C[m]) / n / R0);
      const key = p.map(x => Math.round(x * 1e6)).join(',');
      if (seen.has(key)) continue;
      seen.set(key, pts.length);
      if (!flat) p = norm(p);
      pts.push(p); corner.push(i === n || j === n || k === n);
    }
  }
  return { pts, corner };
}

// ── 3장. 황금각 나선: 위에서 아래로 고르게 내려가며 angle°씩 돈다 ───────
export function spiral(N, angleDeg = GOLDEN_ANGLE) {
  const out = [], a = angleDeg * Math.PI / 180;
  for (let i = 0; i < N; i++) {
    const y = 1 - 2 * (i + 0.5) / N, r = Math.sqrt(1 - y * y), th = i * a;
    out.push([r * Math.cos(th), y, r * Math.sin(th)]);
  }
  return out;
}
// 고른 정도: 가장 가까운 이웃까지 거리의 (최솟값 ÷ 평균). 1에 가까울수록 고름
export function evenness(P) {
  const nn = P.map((p, i) => { let m = 9; P.forEach((q, j) => { if (i !== j) m = Math.min(m, Math.hypot(p[0] - q[0], p[1] - q[1], p[2] - q[2])); }); return m; });
  const mean = nn.reduce((s, x) => s + x, 0) / nn.length;
  return { min: Math.min(...nn), mean, score: Math.min(...nn) / mean };
}

// 봇 한 마리의 점 모양(자기 자리 기준). 껍질 + 꼭짓점 + 스파이크 줄기 + 끝 구슬
export function botTemplate(p) {
  const r = rng(7);
  const { pts, corner } = geodesic(Math.max(1, Math.round(p.freq)), !!p.flat);
  const pos = [], nrm = [], kind = [], glyph = [], size = [];
  pts.forEach((q, i) => {
    pos.push(q); nrm.push(norm(q));
    kind.push(corner[i] ? KIND.CORNER : KIND.SHELL);
    glyph.push(corner[i] ? 5 : Math.floor(r() * 10));     // 꼭짓점은 '5' — 면 다섯 개가 만나는 자리
    size.push(corner[i] ? 1.6 : 1.0);
  });
  for (const s of spiral(Math.round(p.spikes), p.angle)) {
    for (const t of [1.1, 1.22]) { pos.push(s.map(x => x * t)); nrm.push(s); kind.push(KIND.STALK); glyph.push(Math.floor(r() * 10)); size.push(0.7); }
    pos.push(s.map(x => x * 1.38)); nrm.push(s); kind.push(KIND.TIP); glyph.push(10 + Math.floor(r() * 4)); size.push(1.3);
  }
  return { pos, nrm, kind, glyph, size, n: pos.length };
}

// ── 4·5·6장. 접시 속 봇 무리 ──────────────────────────────────────────
export class Colony {
  constructor(params = {}, opt = {}) {
    this.p = { ...DEFAULTS, ...params };
    this.seed = opt.seed ?? 4;
    this.start = opt.count ?? 1;
    this.reset();
  }
  reset() {
    this.r = rng(this.seed);
    this.t = 0; this.copies = 0;
    this.bots = [];
    for (let i = 0; i < this.start; i++) this.add(i ? (this.r() - 0.5) * 3 : 0, i ? (this.r() - 0.5) * 3 : 0, 1);
    this.hist = [[0, this.bots.length]];
  }
  add(x, z, scale = 0) {
    const r = this.r, ax = norm([r() - 0.5, r() - 0.5, r() - 0.5]);
    this.bots.push({ x, z, y: 0, ax, ang: r() * 6.28, spin: 0.4 + r() * 0.5, phase: r() * 6.28, scale });
  }
  get n() { return this.bots.length; }
  get rate() { return Math.LN2 / this.p.td; }          // 5장: 두 배가 되는 시간 td → 성장률 r = ln2 ÷ td
  step(dt) {
    const p = this.p, r = this.r, N = this.n;
    const sd = Math.sqrt(2 * p.D * dt);                  // 4장: 한 장면 걸음 크기 = √(2·D·dt)
    const lim = DISH_R - BOT_R * 1.6;
    // 6장: 한 마리가 dt 동안 복제할 확률 = r × (1 − N/K) × dt  (logistic이 꺼지면 r × dt)
    const room = p.logistic ? Math.max(0, 1 - N / p.K) : 1;
    const pc = this.rate * room * dt;
    const born = [];
    for (const b of this.bots) {
      b.x += sd * gauss(r); b.z += sd * gauss(r);
      const d = Math.hypot(b.x, b.z);
      if (d > lim) { const k = (2 * lim - d) / d; b.x *= k; b.z *= k; }   // 접시 벽에서 되튀기
      b.ang += b.spin * dt;
      b.y = 0.55 + 0.06 * Math.sin(this.t * 1.3 + b.phase);
      if (b.scale < 1) b.scale = Math.min(1, b.scale + dt / 0.6);       // 새로 생긴 봇은 크기 0.35에서 시작해 커짐
      if (N + born.length < MAX_BOTS && r() < pc) {
        const a = r() * 6.283;
        born.push([b.x + Math.cos(a) * BOT_R * 2.2, b.z + Math.sin(a) * BOT_R * 2.2]);
      }
    }
    for (const [x, z] of born) this.add(x, z, 0.35);
    this.copies += born.length;
    this.t += dt;
    const last = this.hist[this.hist.length - 1];
    if (this.t - last[0] >= 0.25) { this.hist.push([this.t, this.n]); if (this.hist.length > 400) this.hist.shift(); }
  }
}

// ── 해설 장과 파이썬이 같은 숫자를 내는지 맞춰 보는 작은 계산들 ─────────
export const doubling = (N0, minutes, td) => N0 * Math.pow(2, minutes / td);                 // 5장
export const logisticStep = (N, r, K) => N + r * N * (1 - N / K);                             // 6장
export const frontSpeed = (r, D) => 2 * Math.sqrt(r * D);                                     // 7장
