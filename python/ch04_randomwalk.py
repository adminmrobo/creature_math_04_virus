# 4장 무작위 걸음 — 길이 1인 걸음을 아무 방향으로 n번 걸으면 평균적으로 √n만큼 멀어진다
# 실행: python ch04_randomwalk.py  →  ch04_randomwalk.png
import numpy as np
import matplotlib.pyplot as plt
plt.rcParams["axes.unicode_minus"] = False

rng = np.random.default_rng(4)                     # 같은 씨앗 → 늘 같은 결과
BOTS, STEPS = 2000, 400
ang = rng.uniform(0, 2 * np.pi, (BOTS, STEPS))
x = np.cumsum(np.cos(ang), 1); y = np.cumsum(np.sin(ang), 1)
rms = np.sqrt((x ** 2 + y ** 2).mean(0))           # 제곱 평균의 제곱근(멀어진 거리의 대표값)

for n in (1, 4, 100, 400):
    print(f"{n}걸음: 이론 √{n} = {n ** 0.5:.1f},  봇 {BOTS}마리 실제 {rms[n - 1]:.1f}")
print("100걸음을 똑바로 걸으면 100, 무작위로 걸으면 약", round(float(rms[99]), 1))

fig, (a1, a2) = plt.subplots(1, 2, figsize=(9, 3.8), dpi=110)
for k in range(6):
    a1.plot(x[k, :100], y[k, :100], lw=1)
a1.add_patch(plt.Circle((0, 0), 10, fill=False, ls="--", ec="#e0952f"))
a1.set_aspect("equal"); a1.set_title("6 bots, 100 steps; dashed circle r = 10"); a1.grid(alpha=.3)
n = np.arange(1, STEPS + 1)
a2.plot(n, rms, color="#2f7fb8", label="measured (2000 bots)"); a2.plot(n, np.sqrt(n), "--", color="#e0952f", label="sqrt(n)")
a2.set_xlabel("Steps n"); a2.set_title("Typical distance grows like sqrt(n)"); a2.legend(); a2.grid(alpha=.3)
plt.tight_layout(); plt.savefig("ch04_randomwalk.png")
