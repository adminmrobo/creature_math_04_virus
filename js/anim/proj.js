// 실험 화면 공통: 3D 점을 돌려서 화면에 그리기(정사영)
export function rot(p, yaw, pitch) {
  const [x, y, z] = p, cy = Math.cos(yaw), sy = Math.sin(yaw), cp = Math.cos(pitch), sp = Math.sin(pitch);
  const X = cy * x + sy * z, Z1 = -sy * x + cy * z;
  return [X, cp * y - sp * Z1, sp * y + cp * Z1];        // [화면 x, 화면 y, 앞뒤(클수록 앞)]
}
export function dot(g, x, y, r, col) { g.fillStyle = col; g.beginPath(); g.arc(x, y, r, 0, 7); g.fill(); }
