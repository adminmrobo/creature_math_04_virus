# -*- coding: utf-8 -*-
"""바이러스 봇 설계도 설정(공통 틀 build/blueprint.py가 읽음). 부품 k번 = k장.
실제 병원체가 아니라 가상의 '바이러스 봇' 설계도입니다."""
import math
from blueprint import INK, LINE, AMB, COR, LIL, GRN, CYN, BG, arrow, dim, rep

PHI = (1 + 5 ** .5) / 2
TOP = None  # 아래 icosa_svg 정의 뒤에 채움

CONF = dict(
    creature="바이러스 봇", code="VB-04", view="정면도", scale="1 : 4 (놀이용 값)", date="2026-12-21",
    designer="doctor", reviewer="sia", helper="bot",
    note="박사가 직접 그리고 시아가 검토한 정면도입니다. 실제 병원체가 아닌 가상의 봇이고, 숫자는 놀이터와 같은 값입니다. 부품 번호를 누르면 원리 카드로, 카드를 누르면 그 장으로 갑니다.",
    parts=[
        ("정이십면체 뼈대", "φ = (1 + √5) ÷ 2,  꼭짓점 12개", "삼각형 20개로 만든 공", "icosa", TOP),
        ("측지 분할 껍질", "점 = 10n² + 2", "면을 n × n칸으로 쪼개 둥글게", "geodesic", (466, 336)),
        ("스파이크 60개", "i번째 각도 = i × 137.5°", "황금각으로 고르게 꽂음", "golden", (round(420 + 150 * 1.13 * math.cos(math.radians(50))), round(310 - 150 * 1.13 * math.sin(math.radians(50))))),
        ("떠돌기 바퀴", "대표 거리 = L × √n", "n걸음 가도 √n만큼만 멀어짐", "walk", (300, 500)),
        ("복제기", "N = N₀ × 2^(t ÷ 20분)", "20분마다 두 배", "double", (650, 150)),
        ("자리 계기판", "다음 = N + rN(1 − N ÷ K)", "자리가 찰수록 느려져 K에서 멈춤", "logistic", (650, 360)),
        ("번지는 고리", "고리 속도 c = 2√(rD)", "떠돌기 + 복제 = 일정한 속도로 넓어짐", "diffuse", (470, 530)),
    ],
)

PHI = (1 + 5 ** .5) / 2

def icosa_svg(cx, cy, R):
    V = [(0, s1, s2 * PHI) for s1 in (1, -1) for s2 in (1, -1)] + [(s1, s2 * PHI, 0) for s1 in (1, -1) for s2 in (1, -1)] + [(s2 * PHI, 0, s1) for s1 in (1, -1) for s2 in (1, -1)]
    n = math.sqrt(1 + PHI * PHI); a = .5; b = .35
    def rot(p):
        x, y, z = p; x, z = x * math.cos(a) + z * math.sin(a), -x * math.sin(a) + z * math.cos(a); y, z = y * math.cos(b) - z * math.sin(b), y * math.sin(b) + z * math.cos(b); return x / n, y / n, z / n
    P = [rot(v) for v in V]; s = ""
    for i in range(12):
        for j in range(i + 1, 12):
            d = sum((V[i][k] - V[j][k]) ** 2 for k in range(3))
            if abs(d - 4) < 1e-6:
                front = P[i][2] + P[j][2] > 0
                s += f'<line x1="{cx + R * P[i][0]:.1f}" y1="{cy - R * P[i][1]:.1f}" x2="{cx + R * P[j][0]:.1f}" y2="{cy - R * P[j][1]:.1f}" stroke="{INK if front else CYN}" stroke-width="{2 if front else 1}" stroke-dasharray="{"" if front else "4 4"}" opacity="{1 if front else .5}"/>'
    s += "".join(f'<circle cx="{cx + R * p[0]:.1f}" cy="{cy - R * p[1]:.1f}" r="{3.5 if p[2] > 0 else 2}" fill="{AMB if p[2] > 0 else CYN}"/>' for p in P)
    top = max(P, key=lambda p: p[1] - p[0] + p[2])
    return s, (cx + R * top[0], cy - R * top[1])

_, _top = icosa_svg(420, 310, 150 * .97)
CONF["parts"][0] = CONF["parts"][0][:4] + ((round(_top[0]), round(_top[1])),)

def drawing():
    cx, cy, R = 420, 310, 150
    ico, _ = icosa_svg(cx, cy, R * .97)
    shell = f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="rgba(159,224,255,.07)" stroke="{INK}" stroke-width="2"/>'
    # 측지 분할: 앞쪽 삼각형 하나를 4×4로 잘게
    A, B, C = (cx + 6, cy - 4), (cx + 70, cy + 52), (cx - 10, cy + 74); n = 4; geo = ""
    P = lambda i, j: (A[0] + (B[0] - A[0]) * i / n + (C[0] - B[0]) * j / n, A[1] + (B[1] - A[1]) * i / n + (C[1] - B[1]) * j / n)
    for i in range(1, n + 1):
        for (p, q) in ((P(i, 0), P(i, i)), (P(i, i), P(n, i)), (P(i, 0), P(n, n - i))):
            geo += f'<line x1="{p[0]:.1f}" y1="{p[1]:.1f}" x2="{q[0]:.1f}" y2="{q[1]:.1f}" stroke="{AMB}" stroke-width="1"/>'
    geo = f'<polygon points="{A[0]},{A[1]} {B[0]},{B[1]} {C[0]},{C[1]}" fill="{AMB}" fill-opacity=".15" stroke="{AMB}" stroke-width="1.6"/>' + geo
    # 황금각 스파이크: 테두리 둘레에 i × 137.5°씩 돌려 꽂으면 어디에도 뭉치지 않는다(천천히 돈다)
    sp = ""
    for i in range(24):
        a = math.radians(50 + 137.5 * i); x0, y0 = cx + R * math.cos(a), cy - R * math.sin(a); x1, y1 = cx + R * 1.13 * math.cos(a), cy - R * 1.13 * math.sin(a)
        sp += f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x1:.1f}" y2="{y1:.1f}" stroke="{LIL}" stroke-width="2.6"/><circle cx="{x1:.1f}" cy="{y1:.1f}" r="{6 if i == 0 else 4.5}" fill="{AMB if i == 0 else COR}"/>'
    spikes = f'<g>{sp}<animateTransform attributeName="transform" type="rotate" values="0 {cx} {cy};8 {cx} {cy};0 {cx} {cy}" {rep("6s")}/></g>'
    body = f'<g>{shell}{ico}{geo}<animateTransform attributeName="transform" type="rotate" values="0 {cx} {cy};-8 {cx} {cy};0 {cx} {cy}" {rep("6s")}/></g>'
    # 떠돌기 발자국(왼쪽 아래)
    import random
    rnd = random.Random(4); x, y = 300, 500; pts = [(x, y)]
    for _ in range(30):
        a = rnd.uniform(0, 2 * math.pi); x = min(370, max(232, x + 14 * math.cos(a))); y = min(560, max(470, y + 14 * math.sin(a))); pts.append((x, y))
    d = "M" + " L".join(f"{a:.1f} {b:.1f}" for a, b in pts)
    walk = (f'<circle cx="300" cy="500" r="{14 * math.sqrt(30) * .5:.0f}" fill="none" stroke="{LINE}" stroke-dasharray="3 4" opacity=".4"/><path d="{d}" fill="none" stroke="{CYN}" stroke-width="1.4" opacity=".6"/>'
            f'<circle r="5" fill="{AMB}"><animateMotion {rep("8s")} path="{d}"/></circle>')
    # 복제기(오른쪽 위): 1 → 2 → 4 → 8
    dbl = f'<rect x="600" y="100" width="120" height="100" rx="8" fill="none" stroke="{LINE}" stroke-dasharray="4 4"/>'
    for lvl, n in enumerate((1, 2, 4, 8)):
        for i in range(n):
            xx = 618 + lvl * 28; yy = 150 + (i - (n - 1) / 2) * (11 if n == 8 else 18)
            dbl += f'<circle cx="{xx}" cy="{yy:.0f}" r="{6 - lvl:.0f}" fill="{COR if lvl == 3 else CYN}" opacity="0"><animate attributeName="opacity" values="0;0;1;1;0" keyTimes="0;{lvl * .2:.2f};{lvl * .2 + .05:.2f};.92;1" {rep("5s")}/></circle>'
    # 자리 계기판(로지스틱)
    lg = " ".join(f"{604 + i * 1.4:.1f},{400 - 70 / (1 + math.exp(-(i - 40) / 8)):.1f}" for i in range(81))
    gauge = (f'<rect x="600" y="315" width="120" height="95" rx="8" fill="none" stroke="{LINE}" stroke-dasharray="4 4"/><line x1="604" y1="330" x2="716" y2="330" stroke="{COR}" stroke-dasharray="3 3"/>'
             f'<text x="714" y="326" font-size="12" fill="{COR}" text-anchor="end">K</text><polyline points="{lg}" fill="none" stroke="{CYN}" stroke-width="2"/>'
             f'<circle r="4" fill="{AMB}"><animateMotion {rep("4s")} path="M{lg.replace(" ", " L")}"/></circle>')
    # 번지는 고리(봇 아래 접시)
    rings = f'<ellipse cx="470" cy="530" rx="90" ry="22" fill="none" stroke="{LINE}" stroke-dasharray="4 4" opacity=".6"/>' + "".join(
        f'<ellipse cx="470" cy="530" fill="none" stroke="{AMB if k == 0 else CYN}" stroke-width="2"><animate attributeName="rx" values="4;86" {rep("3s", f"-{k}s")}/><animate attributeName="ry" values="1;21" {rep("3s", f"-{k}s")}/><animate attributeName="opacity" values="1;0" {rep("3s", f"-{k}s")}/></ellipse>' for k in range(3))
    dims = dim(250, cy - R, 250, cy + R, "지름 2.00", -1, 13)
    return body + spikes + walk + dbl + gauge + rings + dims
