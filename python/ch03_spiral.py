# 3장 황금각 나선 — 137.5°씩 돌며 스파이크 60개를 구 위에 고르게 꽂기
# 실행: python ch03_spiral.py  →  ch03_spiral.png
import numpy as np
import matplotlib.pyplot as plt
plt.rcParams["axes.unicode_minus"] = False

PHI = (1 + 5 ** 0.5) / 2
GOLDEN = 360 * (1 - 1 / PHI)                       # 황금각 137.507…°

def spiral(N, angle):
    i = np.arange(N)
    y = 1 - 2 * (i + 0.5) / N                      # 위에서 아래로 같은 간격
    r = np.sqrt(1 - y * y)
    th = np.radians(angle) * i                     # 하나 꽂을 때마다 angle만큼 돌기
    return np.stack([r * np.cos(th), y, r * np.sin(th)], 1)

def evenness(P):
    D = np.linalg.norm(P[:, None] - P[None], axis=2); np.fill_diagonal(D, 9)
    nn = D.min(1)
    return nn.min() / nn.mean()                    # 가장 가까운 이웃 거리: 최솟값 ÷ 평균 (1이면 완전히 고름)

print("황금각 =", round(GOLDEN, 3), "°")
print("1번째 137.5°, 2번째", round(2 * GOLDEN % 360, 1), "°, 3번째", round(3 * GOLDEN % 360, 1), "°")
for a in (GOLDEN, 120, 180, 90):
    print(f"각도 {a:.3f}° → 고른 정도 {evenness(spiral(60, a)):.3f}")

fig, axs = plt.subplots(1, 3, figsize=(10, 3.6), dpi=110)
for ax, a in zip(axs, (GOLDEN, 120, 180)):
    P = spiral(60, a); front = P[:, 2] > 0
    ax.scatter(P[front, 0], P[front, 1], s=30, color="#2e9d6a"); ax.scatter(P[~front, 0], P[~front, 1], s=12, color="#c9d3dd")
    ax.set_title(f"{a:.1f} deg: evenness {evenness(P):.2f}"); ax.set_aspect("equal"); ax.axis("off")
plt.tight_layout(); plt.savefig("ch03_spiral.png")
