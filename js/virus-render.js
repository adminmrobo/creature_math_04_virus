// virus-render.js — 엔진이 계산한 점들을 글자로 그리기 (Three.js)
// 껍질 점은 숫자 0~9, 꼭짓점 12개는 '5'(면 다섯 개가 만나는 자리), 스파이크 끝은 A·C·G·U.
import * as THREE from 'three';
import { OrbitControls } from 'three/addons/controls/OrbitControls.js';
import { EffectComposer } from 'three/addons/postprocessing/EffectComposer.js';
import { RenderPass } from 'three/addons/postprocessing/RenderPass.js';
import { UnrealBloomPass } from 'three/addons/postprocessing/UnrealBloomPass.js';
import { GLYPHS, KIND, MAX_BOTS, DISH_R, BOT_R, botTemplate } from './virus-core.js';

const COLS = 8, ROWS = 2, CELL = 64;

function glyphAtlas() {               // 라틴 글자와 숫자만 써서 어느 기기에서도 깨지지 않음
  const c = document.createElement('canvas');
  c.width = COLS * CELL; c.height = ROWS * CELL;
  const g = c.getContext('2d');
  g.fillStyle = '#fff'; g.textAlign = 'center'; g.textBaseline = 'middle';
  g.font = "700 50px 'DejaVu Sans Mono','Menlo','Consolas',monospace";
  [...GLYPHS].forEach((ch, i) => g.fillText(ch, (i % COLS + 0.5) * CELL, (Math.floor(i / COLS) + 0.54) * CELL));
  const t = new THREE.CanvasTexture(c);
  t.colorSpace = THREE.NoColorSpace; t.generateMipmaps = true; t.minFilter = THREE.LinearMipmapLinearFilter;
  return t;
}

function labBackground() {            // 어두운 현미경 시야: 가운데가 조금 밝은 원형 그러데이션
  const c = document.createElement('canvas'); c.width = 512; c.height = 512;
  const g = c.getContext('2d');
  const grd = g.createRadialGradient(256, 230, 20, 256, 256, 380);
  grd.addColorStop(0, '#12303a'); grd.addColorStop(0.55, '#081820'); grd.addColorStop(1, '#020608');
  g.fillStyle = grd; g.fillRect(0, 0, 512, 512);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.NoColorSpace; return t;
}

const COLORS = [
  [0.55, 0.95, 0.82],   // 껍질: 민트
  [1.00, 0.80, 0.35],   // 꼭짓점: 금색
  [0.72, 0.62, 1.00],   // 줄기: 라일락
  [0.95, 0.70, 1.00],   // 끝 구슬: 분홍빛 라일락
  [0.40, 0.62, 0.70],   // 접시
];

const VERT = /* glsl */`
attribute vec3 aNormal; attribute vec3 aColor; attribute float aSize; attribute float aGlyph; attribute float aKind;
uniform float uFresnel; uniform float uScale; uniform float uGain;
varying vec3 vColor; varying float vGlyph;
void main(){
  vec4 mv = modelViewMatrix * vec4(position, 1.0);
  vec3 n = normalize(normalMatrix * aNormal);
  vec3 view = normalize(-mv.xyz);
  float f = pow(1.0 - abs(dot(n, view)), uFresnel);      // 가장자리일수록 밝게(내적)
  float b = 0.35 + 1.4 * f;
  if (aKind > 0.5 && aKind < 1.5) b = 2.2;               // 꼭짓점 12개는 또렷하게
  if (aKind > 2.5 && aKind < 3.5) b = 1.6;               // 스파이크 끝 구슬
  if (aKind > 1.5 && aKind < 2.5) b = 0.9;
  if (aKind > 3.5) b = 0.8;                              // 접시
  vColor = aColor * b * 0.42 * uGain;
  vGlyph = aGlyph;
  gl_PointSize = aSize * uScale / max(-mv.z, 0.1);
  gl_Position = projectionMatrix * mv;
  if (aSize <= 0.0) gl_Position = vec4(2.0, 2.0, 2.0, 1.0);   // 크기 0인 점은 화면 밖으로(어떤 기기는 최소 1픽셀로 그림)
}`;
const FRAG = /* glsl */`
uniform sampler2D uAtlas;
varying vec3 vColor; varying float vGlyph;
void main(){
  float col = mod(vGlyph, ${COLS}.0), row = floor(vGlyph / ${COLS}.0);
  vec2 uv = vec2((col + gl_PointCoord.x) / ${COLS}.0, 1.0 - (row + gl_PointCoord.y) / ${ROWS}.0);
  float a = texture2D(uAtlas, uv).r;
  if (a < 0.02) discard;
  gl_FragColor = vec4(vColor, a);
}`;

// 축 ax 둘레로 각도 ang만큼 돌리는 3×3 행렬(로드리게스 공식)
function rotMat(ax, ang, m) {
  const [x, y, z] = ax, c = Math.cos(ang), s = Math.sin(ang), t = 1 - c;
  m[0] = t * x * x + c; m[1] = t * x * y - s * z; m[2] = t * x * z + s * y;
  m[3] = t * x * y + s * z; m[4] = t * y * y + c; m[5] = t * y * z - s * x;
  m[6] = t * x * z - s * y; m[7] = t * y * z + s * x; m[8] = t * z * z + c;
  return m;
}

export function createView(container, colony, opt = {}) {
  const renderer = new THREE.WebGLRenderer({ antialias: false, preserveDrawingBuffer: !!opt.capture });
  renderer.setPixelRatio(opt.pixelRatio ?? Math.min(window.devicePixelRatio || 1, 2));
  renderer.outputColorSpace = THREE.LinearSRGBColorSpace;
  container.appendChild(renderer.domElement);

  const scene = new THREE.Scene();
  scene.background = labBackground();
  const camera = new THREE.PerspectiveCamera(38, 1, 0.05, 200);
  camera.position.set(0, 1.4, 3.2);
  const controls = new OrbitControls(camera, renderer.domElement);
  controls.enableDamping = true; controls.target.set(0, 0.55, 0);
  controls.minDistance = 0.8; controls.maxDistance = 30;

  const uniforms = { uAtlas: { value: glyphAtlas() }, uFresnel: { value: colony.p.fresnel }, uScale: { value: 500 }, uGain: { value: 1 } };
  const mat = new THREE.ShaderMaterial({ uniforms, vertexShader: VERT, fragmentShader: FRAG, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending });

  const M = new Float32Array(9);
  let shown = 0;
  // 접시 테두리 점(고정)
  const DISH_N = 900;
  let tpl, cap, geo, points, pos, nrm;
  function attach() {
    tpl = botTemplate(colony.p);
    cap = MAX_BOTS * tpl.n + DISH_N;
    if (points) { scene.remove(points); geo.dispose(); }
    pos = new Float32Array(cap * 3); nrm = new Float32Array(cap * 3);
    const col = new Float32Array(cap * 3), size = new Float32Array(cap), glyph = new Float32Array(cap), kind = new Float32Array(cap);
    for (let b = 0; b < MAX_BOTS; b++) for (let i = 0; i < tpl.n; i++) {
      const k = b * tpl.n + i, kd = tpl.kind[i];
      col.set(COLORS[kd], k * 3); size[k] = tpl.size[i] * 0.03; glyph[k] = tpl.glyph[i]; kind[k] = kd;
    }
    for (let i = 0; i < DISH_N; i++) {
      const k = MAX_BOTS * tpl.n + i, ring = i % 3, a = (i / DISH_N) * Math.PI * 2 * 3;
      const R = DISH_R + 0.12 + ring * 0.1;
      pos.set([R * Math.cos(a), ring * 0.08, R * Math.sin(a)], k * 3); nrm.set([Math.cos(a), 0, Math.sin(a)], k * 3);
      col.set(COLORS[4], k * 3); size[k] = 0.05; glyph[k] = 14; kind[k] = KIND.DISH;
    }
    geo = new THREE.BufferGeometry();
    geo.setAttribute('position', new THREE.BufferAttribute(pos, 3).setUsage(THREE.DynamicDrawUsage));
    geo.setAttribute('aNormal', new THREE.BufferAttribute(nrm, 3).setUsage(THREE.DynamicDrawUsage));
    geo.setAttribute('aColor', new THREE.BufferAttribute(col, 3));
    geo.setAttribute('aSize', new THREE.BufferAttribute(size, 1).setUsage(THREE.DynamicDrawUsage));
    geo.setAttribute('aGlyph', new THREE.BufferAttribute(glyph, 1));
    geo.setAttribute('aKind', new THREE.BufferAttribute(kind, 1));
    geo.boundingSphere = new THREE.Sphere(new THREE.Vector3(), 1e4);
    points = new THREE.Points(geo, mat); points.frustumCulled = false; scene.add(points);
    shown = MAX_BOTS;                       // 다음 update에서 쓰지 않는 자리를 모두 숨김
  }
  attach();

  // 접시 바닥의 흐린 격자(눈금)
  const grid = new THREE.PolarGridHelper(DISH_R, 12, 6, 96, 0x1d4250, 0x16343f);
  grid.position.y = -0.02; scene.add(grid);

  const composer = new EffectComposer(renderer);
  composer.addPass(new RenderPass(scene, camera));
  const bloom = new UnrealBloomPass(new THREE.Vector2(256, 256), colony.p.glow, 0.4, 0.3);
  composer.addPass(bloom);

  function resize() {
    const w = container.clientWidth, h = container.clientHeight;
    renderer.setSize(w, h, false);
    renderer.domElement.style.width = w + 'px'; renderer.domElement.style.height = h + 'px';
    composer.setSize(w, h);
    camera.aspect = w / h; camera.updateProjectionMatrix();
    uniforms.uScale.value = renderer.getDrawingBufferSize(new THREE.Vector2()).y / (2 * Math.tan(THREE.MathUtils.degToRad(camera.fov / 2)));
  }
  resize();

  function update() {
    const bots = colony.bots, n = Math.min(bots.length, MAX_BOTS), S = geo.attributes.aSize.array;
    for (let b = 0; b < n; b++) {
      const B = bots[b], sc = BOT_R * B.scale; rotMat(B.ax, B.ang, M);
      for (let i = 0; i < tpl.n; i++) {
        const k = (b * tpl.n + i) * 3, [x, y, z] = tpl.pos[i], [a, c, d] = tpl.nrm[i];
        pos[k] = B.x + sc * (M[0] * x + M[1] * y + M[2] * z);
        pos[k + 1] = B.y + sc * (M[3] * x + M[4] * y + M[5] * z);
        pos[k + 2] = B.z + sc * (M[6] * x + M[7] * y + M[8] * z);
        nrm[k] = M[0] * a + M[1] * c + M[2] * d; nrm[k + 1] = M[3] * a + M[4] * c + M[5] * d; nrm[k + 2] = M[6] * a + M[7] * c + M[8] * d;
        S[b * tpl.n + i] = tpl.size[i] * 0.03 * (0.25 + 0.75 * B.scale);
      }
    }
    for (let b = n; b < shown; b++) for (let i = 0; i < tpl.n; i++) S[b * tpl.n + i] = 0;   // 사라진 자리는 숨김
    shown = n;
    geo.attributes.position.needsUpdate = true; geo.attributes.aNormal.needsUpdate = true; geo.attributes.aSize.needsUpdate = true;
  }

  let follow = opt.follow ?? false;
  function render() {
    update();
    uniforms.uFresnel.value = colony.p.fresnel;
    bloom.strength = colony.p.glow;
    if (follow && colony.bots[0]) {
      const m = colony.bots[0], tg = controls.target;
      const dx = (m.x - tg.x) * 0.05, dz = (m.z - tg.z) * 0.05;
      tg.x += dx; tg.z += dz; camera.position.x += dx; camera.position.z += dz;
    }
    controls.update();
    composer.render();
  }
  return {
    renderer, scene, camera, controls, bloom, resize, render, attach, uniforms,
    get pointCount() { return Math.min(colony.n, MAX_BOTS) * tpl.n; },
    get perBot() { return tpl.n; },
    setFollow(v) { follow = v; },
    look(dist, height, tx = 0, tz = 0, ty = 0.55) {
      controls.target.set(tx, ty, tz);
      const dir = camera.position.clone().sub(controls.target); dir.y = 0; if (dir.length() < 1e-3) dir.set(0, 0, 1); dir.normalize();
      camera.position.set(tx + dir.x * dist, ty + height, tz + dir.z * dist);
    },
  };
}
