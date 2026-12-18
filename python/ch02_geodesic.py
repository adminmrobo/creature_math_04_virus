# 2장 측지 분할 — 삼각형 면을 n×n 칸으로 쪼개고 구 위로 밀어내기
# 실행: python ch02_geodesic.py  →  ch02_geodesic.png
import itertools
import numpy as np
import matplotlib.pyplot as plt
plt.rcParams["axes.unicode_minus"] = False

PHI = (1 + 5 ** 0.5) / 2
V = np.array([p for a in (-1, 1) for b in (-PHI, PHI) for p in ((0, a, b), (a, b, 0), (b, 0, a))], float)
F = [t for t in itertools.combinations(range(12), 3)
     if all(abs(np.linalg.norm(V[a] - V[b]) - 2) < 1e-9 for a, b in itertools.combinations(t, 2))]
R0 = np.linalg.norm(V[0])                         # 꼭짓점까지 거리 1.902

def geodesic(n, flat=False):
    pts = {}
    for a, b, c in F:
        for i in range(n + 1):
            for j in range(n + 1 - i):
                k = n - i - j
                p = (i * V[a] + j * V[b] + k * V[c]) / n / R0     # 면 위의 점 (꼭짓점까지 거리 1)
                pts[tuple(np.round(p, 6))] = p if flat else p / np.linalg.norm(p)   # 구 위로 밀어내기
    return np.array(list(pts.values()))

for n in range(1, 7):
    print(f"n = {n}: 점 {len(geodesic(n))}개  (10 × {n}² + 2 = {10 * n * n + 2}),  작은 면 {20 * n * n}개,  모서리 {30 * n * n}개")
c = (V[F[0][0]] + V[F[0][1]] + V[F[0][2]]) / 3 / R0
print("평평한 면 가운데까지 거리 =", round(float(np.linalg.norm(c)), 3), "→ 밀어내면 1")
flat = np.linalg.norm(geodesic(4, flat=True), axis=1)
print("n=4 평평할 때 거리 가장 작은 값 =", round(float(flat.min()), 3), " 가장 큰 값 =", round(float(flat.max()), 3))

fig = plt.figure(figsize=(9, 4.2), dpi=110)
for k, (flatq, title) in enumerate(((True, "n=4, flat faces"), (False, "n=4, pushed onto the sphere"))):
    ax = fig.add_subplot(1, 2, k + 1, projection="3d")
    P = geodesic(4, flat=flatq)
    ax.scatter(*P.T, c=np.linalg.norm(P, axis=1), cmap="viridis", s=10, vmin=0.79, vmax=1)
    ax.set_title(title + f"  ({len(P)} points)"); ax.set_box_aspect((1, 1, 1)); ax.axis("off")
plt.tight_layout(); plt.savefig("ch02_geodesic.png")
