# 6장 로지스틱 성장 — 접시가 차면 복제가 느려진다: N ← N + r × N × (1 − N/K)
# 실행: python ch06_logistic.py  →  ch06_logistic.png
import numpy as np
import matplotlib.pyplot as plt
plt.rcParams["axes.unicode_minus"] = False

K = 1000                                           # 접시가 품을 수 있는 최대 수

def run(r, steps=40, N=10.0, limit=True):
    out = [N]
    for _ in range(steps):
        N = N + r * N * ((1 - N / K) if limit else 1)
        out.append(N)
    return np.array(out)

a = run(0.5)
print("r=0.5, 10마리에서 한 번:", round(a[1], 2))
print("N=500일 때 한 번에 늘어나는 수: 0.5 × 500 × 0.5 =", 0.5 * 500 * (1 - 500 / K))
print("N=900일 때: 0.5 × 900 × 0.1 =", round(0.5 * 900 * (1 - 900 / K), 1))
print("r=0.5, 20번 뒤:", round(a[20], 1), " 40번 뒤:", round(a[40], 1))
print("한계 없이 20번 뒤:", round(run(0.5, limit=False)[20]))
c = run(2.6, 60)
print("r=2.6 마지막 4번:", [round(x) for x in c[-4:]])

fig, (a1, a2) = plt.subplots(1, 2, figsize=(9, 3.8), dpi=110)
a1.plot(run(0.5), "o-", ms=3, color="#2f7fb8", label="with limit (S-curve)")
a1.plot(run(0.5, limit=False)[:13], "o-", ms=3, color="#e0952f", label="no limit")
a1.axhline(K, ls="--", color="#999"); a1.set_ylim(0, 1500); a1.set_title("r = 0.5, K = 1000"); a1.set_xlabel("Copy rounds"); a1.legend(); a1.grid(alpha=.3)
for r, col in ((1.8, "#2e9d6a"), (2.3, "#8a6fd1"), (2.6, "#e2577f")):
    a2.plot(run(r, 40), ".-", color=col, label=f"r = {r}")
a2.axhline(K, ls="--", color="#999"); a2.set_title("Too fast: overshoots and wobbles"); a2.set_xlabel("Copy rounds"); a2.legend(); a2.grid(alpha=.3)
plt.tight_layout(); plt.savefig("ch06_logistic.png")
