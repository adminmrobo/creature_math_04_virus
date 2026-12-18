# 7장 반응-확산 — 떠돌기(이웃과 고르게 나누기) + 복제(로지스틱)로 둥글게 번지는 고리
#   u ← u + dt × ( D × (네 이웃 합 − 4u) + r × u × (1 − u) )
# 실행: python ch07_spread.py  →  ch07_spread.png
import numpy as np
import matplotlib.pyplot as plt
plt.rcParams["axes.unicode_minus"] = False

D, R, DT, SIZE = 1.0, 1.0, 0.2, 161               # 칸 간격 1, 접시 161 × 161칸

def simulate(t_end, dt=DT):
    u = np.zeros((SIZE, SIZE)); c = SIZE // 2
    u[c - 1:c + 2, c - 1:c + 2] = 1.0              # 가운데 3×3칸에 봇을 놓고 시작
    radius = []
    for k in range(int(round(t_end / dt))):
        lap = np.roll(u, 1, 0) + np.roll(u, -1, 0) + np.roll(u, 1, 1) + np.roll(u, -1, 1) - 4 * u
        u = u + dt * (D * lap + R * u * (1 - u))
        row = u[c, c:]
        radius.append(int(np.argmax(row < 0.5)) if row.min() < 0.5 else SIZE // 2)   # 가운데 줄에서 0.5 아래로 떨어지는 칸
    return u, np.array(radius)

print("이론 고리 속도 2 × √(r × D) =", 2 * np.sqrt(R * D))
u, rad = simulate(40)
t20, t40 = int(20 / DT) - 1, int(40 / DT) - 1
print("t=20 반지름", rad[t20], "칸,  t=40 반지름", rad[t40], "칸")
print("측정 속도 =", round((rad[t40] - rad[t20]) / 20, 2), "칸/시간")

def speed_1d(dx):                                  # 칸을 더 잘게 나누면(1D 직선) 이론 속도 2에 가까워짐
    dt = dx * dx / 5; u = np.zeros(int(100 / dx) + 1); u[:max(1, int(1 / dx))] = 1; rad = []
    for k in range(int(round(50 / dt))):
        lap = np.zeros_like(u); lap[1:-1] = u[2:] + u[:-2] - 2 * u[1:-1]; lap[0] = 2 * (u[1] - u[0])
        u = u + dt * (D * lap / dx ** 2 + R * u * (1 - u)); rad.append(np.argmax(u < 0.5) * dx)
    return (rad[-1] - rad[int(round(30 / dt)) - 1]) / 20
for dx in (1, 0.5, 0.25):
    print(f"칸 간격 {dx}: 측정 속도 {speed_1d(dx):.2f}")
print("안정 조건: dt ≤ 1 ÷ (4D) =", 1 / (4 * D))
bad, _ = simulate(6, dt=0.3)
print("dt=0.3으로 6시간 뒤 가장 큰 값:", f"{np.abs(bad).max():.1e}", "(1을 넘으면 계산이 터진 것)")

fig, (a1, a2) = plt.subplots(1, 2, figsize=(9, 3.8), dpi=110)
a1.imshow(u, cmap="magma", vmin=0, vmax=1); a1.set_title("t = 40: the edge (ring) keeps moving out"); a1.axis("off")
t = np.arange(1, len(rad) + 1) * DT
a2.plot(t, rad, color="#2f7fb8", label="measured radius"); a2.plot(t, 2 * t, "--", color="#e0952f", label="slope 2 = 2*sqrt(rD)")
a2.set_xlabel("Time"); a2.set_title("Radius grows at a steady speed"); a2.legend(); a2.grid(alpha=.3)
plt.tight_layout(); plt.savefig("ch07_spread.png")
