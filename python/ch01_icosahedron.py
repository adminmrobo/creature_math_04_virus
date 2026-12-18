# 1장 정이십면체 — 꼭짓점 (0, ±1, ±φ)과 그 순서 바꿈 12개로 만드는 껍질
# 실행: python ch01_icosahedron.py  →  ch01_icosahedron.png
import itertools
import numpy as np
import matplotlib.pyplot as plt
plt.rcParams["axes.unicode_minus"] = False      # 그래프 글자는 영어(한글 글꼴이 없어도 보이게)

PHI = (1 + 5 ** 0.5) / 2                         # 황금비 1.618…

V = []
for a in (-1, 1):
    for b in (-PHI, PHI):
        V += [(0, a, b), (a, b, 0), (b, 0, a)]   # 세 자리를 돌려 가며 놓기
V = np.array(V)

def d(i, j):
    return np.linalg.norm(V[i] - V[j])

E = [(i, j) for i, j in itertools.combinations(range(12), 2) if abs(d(i, j) - 2) < 1e-9]       # 길이 2인 쌍 = 모서리
F = [t for t in itertools.combinations(range(12), 3) if all(abs(d(a, b) - 2) < 1e-9 for a, b in itertools.combinations(t, 2))]

print("황금비 φ =", round(PHI, 3))
print("꼭짓점 V =", len(V), " 모서리 E =", len(E), " 면 F =", len(F))
print("오일러: V − E + F =", len(V) - len(E) + len(F))
print("한 꼭짓점에 모이는 모서리:", sum(1 for e in E if 0 in e))
print("꼭짓점 (0, 1, φ)까지 거리 =", round(float(np.linalg.norm([0, 1, PHI])), 3))
top = np.array([0, 1, PHI]); u = top / np.linalg.norm(top)
print("반지름 1로 줄인 꼭짓점 (0, 1, φ) →", tuple(round(float(x), 3) for x in u))

fig = plt.figure(figsize=(9, 4.2), dpi=110)
ax = fig.add_subplot(1, 2, 1, projection="3d")
for i, j in E:
    ax.plot(*zip(V[i], V[j]), color="#2f7fb8", lw=1.2)
ax.scatter(*V.T, color="#e0952f", s=40)
ax.set_title("Icosahedron: 12 vertices, 30 edges, 20 faces"); ax.set_box_aspect((1, 1, 1)); ax.axis("off")
ax = fig.add_subplot(1, 2, 2)
cols = ["#2f7fb8", "#e2577f"]
ax.add_patch(plt.Rectangle((-1, -PHI), 2, 2 * PHI, fill=False, ec=cols[0], lw=2))
ax.add_patch(plt.Rectangle((-PHI, -1), 2 * PHI, 2, fill=False, ec=cols[1], lw=2))
ax.text(0, 0, "long : short\n= 1.618 : 1", ha="center", va="center")
ax.set_xlim(-2.2, 2.2); ax.set_ylim(-2.2, 2.2); ax.set_aspect("equal")
ax.set_title("Each vertex is a corner of a golden rectangle"); ax.grid(alpha=.3)
plt.tight_layout(); plt.savefig("ch01_icosahedron.png")
