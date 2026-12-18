# 5장 두 배씩 — 20분마다 두 배가 되는 봇 수 N(t) = N0 × 2^(t / 20)
# 실행: python ch05_doubling.py  →  ch05_doubling.png
import math
import numpy as np
import matplotlib.pyplot as plt
plt.rcParams["axes.unicode_minus"] = False

N0, TD = 1, 20                                     # 처음 1마리, 복제 간격 20분

def N(t):
    return N0 * 2 ** (t / TD)

for t in (20, 60, 180, 200):
    print(f"{t}분 뒤: 2^({t}/20) = {N(t):,.0f}마리")
need = math.log2(1_000_000)
print("100만 마리까지 두 배 횟수 log2(1,000,000) =", round(need, 2), "→", round(need * TD), "분 =", round(need * TD / 60, 1), "시간")
r = math.log(2) / TD
print("성장률 r = ln2 ÷ 20 =", round(r, 4), "/분  →  e^(r × 180) =", round(math.exp(r * 180)))

t = np.linspace(0, 200, 400)
fig, (a1, a2) = plt.subplots(1, 2, figsize=(9, 3.8), dpi=110)
a1.plot(t, N(t), color="#2f7fb8"); a1.set_title("Ordinary scale: flat, then explodes"); a1.set_xlabel("Minutes"); a1.grid(alpha=.3)
a2.semilogy(t, N(t), color="#e2577f"); a2.set_title("Log scale: a straight line"); a2.set_xlabel("Minutes"); a2.grid(alpha=.3, which="both")
plt.tight_layout(); plt.savefig("ch05_doubling.png")
