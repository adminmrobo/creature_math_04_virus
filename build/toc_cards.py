# 첫 화면 목차 카드: 장마다 작은 인포그래픽(SVG) + 식구 얼굴 + 미리보기 질문
import math

BG = '#0b1a24'; MINT = '#7be0c0'; GOLD = '#f2c14e'; LILAC = '#b9a6ff'; SKY = '#7fd3ff'; CORAL = '#ff8a8a'; GRID = '#24404f'

def _svg(body, label):
    return f'<svg viewBox="0 0 100 100" role="img" aria-label="{label}"><rect width="100" height="100" rx="14" fill="{BG}"/>{body}</svg>'

def icosa():
    c, R = (50, 52), 34
    hexp = [(c[0] + R * math.cos(math.radians(90 + 60 * k)), c[1] - R * math.sin(math.radians(90 + 60 * k))) for k in range(6)]
    inner = [(c[0] + R * .48 * math.cos(math.radians(-90 + 120 * k)), c[1] + R * .48 * math.sin(math.radians(-90 + 120 * k))) for k in range(3)]
    P = lambda pts: " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    s = f'<polygon points="{P(hexp)}" fill="rgba(123,224,192,.12)" stroke="{MINT}" stroke-width="1.6"/>'
    s += f'<polygon points="{P(inner)}" fill="rgba(123,224,192,.28)" stroke="{MINT}" stroke-width="1.6"/>'
    links = [(0, 0), (0, 1), (0, 5), (1, 1), (1, 2), (1, 3), (2, 2), (2, 3), (2, 4), (0, 4)]
    links = [(0, 0), (0, 1), (0, 5), (1, 1), (1, 2), (1, 3), (2, 3), (2, 4), (2, 5)]
    for i, h in links:
        s += f'<line x1="{inner[i][0]:.1f}" y1="{inner[i][1]:.1f}" x2="{hexp[h][0]:.1f}" y2="{hexp[h][1]:.1f}" stroke="{MINT}" stroke-width="1"/>'
    for x, y in hexp + inner: s += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3.2" fill="{GOLD}"/>'
    return _svg(s, '정이십면체: 삼각형 면과 금색 꼭짓점')

def geodesic(n=4):
    A, B, Cc = (50, 14), (12, 82), (88, 82)
    lerp = lambda p, q, t: (p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t)
    pt = lambda i, j: lerp(lerp(A, B, i / n), lerp(A, Cc, i / n), j / i) if i else A
    s = ''
    for i in range(1, n + 1):
        a, b = pt(i, 0), pt(i, i); s += f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" stroke="{GRID}" stroke-width="1"/>'
    for k in range(n):
        a, b = lerp(A, B, k / n) if k else A, lerp(B, Cc, k / n); s += f'<line x1="{lerp(A,Cc,k/n)[0]:.1f}" y1="{lerp(A,Cc,k/n)[1]:.1f}" x2="{lerp(B,Cc,k/n)[0]:.1f}" y2="{lerp(B,Cc,k/n)[1]:.1f}" stroke="{GRID}" stroke-width="1"/>'
        s += f'<line x1="{lerp(A,B,k/n)[0]:.1f}" y1="{lerp(A,B,k/n)[1]:.1f}" x2="{lerp(Cc,B,k/n)[0]:.1f}" y2="{lerp(Cc,B,k/n)[1]:.1f}" stroke="{GRID}" stroke-width="1"/>'
    s += f'<polygon points="{A[0]},{A[1]} {B[0]},{B[1]} {Cc[0]},{Cc[1]}" fill="none" stroke="{MINT}" stroke-width="1.6"/>'
    for i in range(n + 1):
        for j in range(i + 1):
            x, y = pt(i, j); corner = (i, j) in [(0, 0), (n, 0), (n, n)]
            s += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{3.2 if corner else 2.2}" fill="{GOLD if corner else MINT}"/>'
    return _svg(s, '측지 분할: 한 면을 작은 삼각형으로 쪼갠 모습')

def golden():
    s = ''; ga = math.radians(137.508)
    for k in range(1, 90):
        r = 4.3 * math.sqrt(k); a = k * ga
        s += f'<circle cx="{50 + r * math.cos(a):.1f}" cy="{50 + r * math.sin(a):.1f}" r="{1.6 + k / 70:.2f}" fill="{GOLD if k % 13 == 0 else LILAC}"/>'
    return _svg(s, '황금각 137.5도로 놓은 점들의 해바라기 나선')

def walk():
    import random
    r = random.Random(1); x = y = 50.0; pts = [(x, y)]
    for _ in range(100):
        a = r.random() * 6.283; x += 3.0 * math.cos(a); y += 3.0 * math.sin(a); pts.append((x, y))
    s = f'<circle cx="50" cy="50" r="30" fill="none" stroke="{GOLD}" stroke-dasharray="3 3" stroke-width="1.2"/>'
    s += '<polyline points="' + " ".join(f"{px:.1f},{py:.1f}" for px, py in pts) + f'" fill="none" stroke="{SKY}" stroke-width="1.3" stroke-linejoin="round"/>'
    s += f'<circle cx="50" cy="50" r="3" fill="{MINT}"/><circle cx="{pts[-1][0]:.1f}" cy="{pts[-1][1]:.1f}" r="3" fill="{CORAL}"/>'
    return _svg(s, '무작위 걸음: 가운데서 출발해 지그재그로 떠도는 길')

def doubling():
    s = f'<line x1="10" y1="86" x2="92" y2="86" stroke="{GRID}" stroke-width="1.2"/>'
    for k in range(6):
        h = 2.2 * 2 ** k; x = 13 + k * 13.5
        s += f'<rect x="{x}" y="{86 - h:.1f}" width="10" height="{h:.1f}" rx="2" fill="{MINT if k < 5 else CORAL}"/>'
    return _svg(s, '두 배씩 늘어나는 막대 1, 2, 4, 8, 16, 32')

def logistic():
    pts = []
    for i in range(0, 81):
        t = i / 80; N = 1 / (1 + 40 * math.exp(-9 * t)); pts.append((12 + 78 * t, 84 - 62 * N))
    s = f'<line x1="12" y1="22" x2="90" y2="22" stroke="{GOLD}" stroke-dasharray="4 3" stroke-width="1.3"/><text x="91" y="20" font-size="9" fill="{GOLD}" text-anchor="end">K</text>'
    s += f'<line x1="12" y1="84" x2="90" y2="84" stroke="{GRID}" stroke-width="1.2"/>'
    s += '<polyline points="' + " ".join(f"{x:.1f},{y:.1f}" for x, y in pts) + f'" fill="none" stroke="{SKY}" stroke-width="2.2"/>'
    return _svg(s, '로지스틱 성장: 한계 K에 다가가며 눕는 S자 곡선')

def ring():
    s = '<defs><radialGradient id="rg"><stop offset="0" stop-color="#7be0c0" stop-opacity=".9"/><stop offset=".72" stop-color="#7be0c0" stop-opacity=".75"/><stop offset=".86" stop-color="#7be0c0" stop-opacity=".25"/><stop offset="1" stop-color="#7be0c0" stop-opacity="0"/></radialGradient></defs>'
    s += f'<circle cx="50" cy="50" r="38" fill="url(#rg)"/>'
    for r_ in (14, 24, 34): s += f'<circle cx="50" cy="50" r="{r_}" fill="none" stroke="{GOLD}" stroke-width="1" stroke-dasharray="2 3" opacity=".8"/>'
    s += f'<line x1="50" y1="50" x2="84" y2="50" stroke="{CORAL}" stroke-width="1.6"/><circle cx="84" cy="50" r="2.6" fill="{CORAL}"/>'
    return _svg(s, '반응-확산: 가운데서 바깥으로 넓어지는 고리')

def practice():
    s = ''.join(f'<circle cx="50" cy="50" r="{r}" fill="none" stroke="{c}" stroke-width="2.2"/>' for r, c in ((34, GRID), (24, SKY), (14, MINT)))
    s += f'<circle cx="50" cy="50" r="5" fill="{GOLD}"/><line x1="78" y1="22" x2="54" y2="46" stroke="{CORAL}" stroke-width="2.4"/>'
    return _svg(s, '과녁: 미션을 맞히는 연습장')

def playground():
    s = ''
    for k in range(8):
        a = math.radians(k * 45 + 10); r = 28
        x, y = 50 + r * math.cos(a), 54 + r * .45 * math.sin(a); s += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5" fill="rgba(123,224,192,.35)" stroke="{MINT}"/>'
    s += f'<ellipse cx="50" cy="54" rx="40" ry="18" fill="none" stroke="{GRID}" stroke-width="1.4"/>'
    s += f'<circle cx="50" cy="38" r="12" fill="rgba(123,224,192,.3)" stroke="{MINT}" stroke-width="1.6"/>'
    for k in range(8):
        a = math.radians(k * 45); s += f'<line x1="{50+12*math.cos(a):.1f}" y1="{38+12*math.sin(a):.1f}" x2="{50+17*math.cos(a):.1f}" y2="{38+17*math.sin(a):.1f}" stroke="{LILAC}" stroke-width="1.4"/><circle cx="{50+18*math.cos(a):.1f}" cy="{38+18*math.sin(a):.1f}" r="1.8" fill="{LILAC}"/>'
    return _svg(s, '3D 놀이터: 접시 위의 바이러스 봇 무리')

def worksheet():
    s = f'<rect x="26" y="16" width="48" height="66" rx="4" fill="#f6f8fb" stroke="{MINT}" stroke-width="1.6"/>'
    for k in range(5): s += f'<line x1="33" y1="{30 + k * 10}" x2="{67 - (k % 2) * 12}" y2="{30 + k * 10}" stroke="#9fb3c2" stroke-width="2"/>'
    s += f'<path d="M58 66 l6 6 l12 -14" fill="none" stroke="{GOLD}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>'
    return _svg(s, '활동지와 체크 표시')

# 장 번호 → (인포그래픽, 답하는 식구, 미리보기 질문, 숫자 한 줄)
CARDS = {
    1: (icosa, 'sia', '시아', '똑같은 정삼각형으로 공을 감싸면 몇 장일까?', '12 − 30 + 20 = 2'),
    2: (geodesic, 'haru', '하루', '각진 정이십면체를 어떻게 둥글게 만들까?', 'n = 6이면 점 362개'),
    3: (golden, 'moa', '모아', '스파이크를 몇 도씩 돌려 꽂아야 고르게 퍼질까?', '황금각 137.5°'),
    4: (walk, 'haru', '하루', '아무렇게나 100걸음 떠돌면 얼마나 멀어질까?', '√100 = 10걸음'),
    5: (doubling, 'haru', '하루', '20분마다 두 배면, 3시간 뒤엔 몇 마리?', '2⁹ = 512마리'),
    6: (logistic, 'moa', '모아', '접시가 꽉 차면 복제는 어떻게 될까?', 'N + r·N·(1 − N/K)'),
    7: (ring, 'sia', '시아', '떠돌며 복제하면 얼마나 빨리 번질까?', '고리 속도 2√(rD)'),
}

CSS = '''
  .toc-cards { display:grid; grid-template-columns:repeat(2,minmax(0,1fr)); gap:12px; margin:8px 0 10px; }
  @media (max-width:640px){ .toc-cards { grid-template-columns:1fr; } }
  .tc { display:flex; gap:12px; align-items:stretch; text-decoration:none; color:inherit; background:#fff; border:1px solid var(--line); border-radius:14px; padding:10px; transition:border-color .15s, box-shadow .15s; }
  .tc:hover { border-color:#9cc7e4; box-shadow:0 4px 14px rgba(20,60,90,.08); }
  .tc svg { width:96px; height:96px; flex:none; display:block; }
  .tc .tx { min-width:0; display:flex; flex-direction:column; gap:4px; }
  .tc .no { font-size:12px; font-weight:700; color:#2f7fb8; letter-spacing:.2px; }
  .tc .tt { font-size:16px; font-weight:700; line-height:1.35; color:#1b2430; }
  .tc .q { display:flex; gap:7px; align-items:center; font-size:13px; line-height:1.4; color:var(--sub); }
  .tc .q img { width:30px; height:30px; border-radius:50%; border:1.5px solid var(--line); flex:none; object-fit:cover; }
  .tc .fx { font-size:12.5px; font-family:'DejaVu Sans Mono',monospace; color:#1d6b56; background:#eef8f3; border-radius:6px; padding:1px 7px; align-self:flex-start; }
  .tc.extra { background:#f8fafc; }
  .toc-more { font-size:13.5px; color:var(--sub); margin:2px 0 0; }
'''

def cards_html(chapters, E):
    out = []
    for c in chapters:
        fn, who, name, q, fx = CARDS[c['num']]
        main, _, sub = c['title'].partition(' — ')
        out.append(f'<a class="tc" href="{c["slug"]}.html">{fn()}<span class="tx"><span class="no">{c["num"]}장 · {E(sub or c["kg"][0][0])}</span>'
                   f'<span class="tt">{E(main)}</span><span class="q"><img src="img/cast/{who}.webp" alt="{name}" width="30" height="30">{E(q)}</span>'
                   f'<span class="fx">{E(fx)}</span></span></a>')
    out.append(f'<a class="tc extra" href="practice/">{practice()}<span class="tx"><span class="no">마지막 장 · 종합 미션</span><span class="tt">실전 연습장</span>'
               f'<span class="q"><img src="img/cast/fruitfly.webp" alt="초파리" width="30" height="30">껍질 설계실 · 배양실 · 번짐 관찰실, 미션 9개</span><span class="fx">일곱 장 한꺼번에</span></span></a>')
    out.append(f'<a class="tc extra" href="playground.html">{playground()}<span class="tx"><span class="no">놀이터 · 종합</span><span class="tt">3D 놀이터</span>'
               f'<span class="q"><img src="img/cast/doctor.webp" alt="박사" width="30" height="30">값 열 가지를 바꾸며 한 마리에서 접시 가득까지</span><span class="fx">슬라이더 10개</span></span></a>')
    out.append(f'<a class="tc extra" href="worksheet/ch01.html">{worksheet()}<span class="tx"><span class="no">수업 자료 · 강의·과제</span><span class="tt">활동지 · 노트북 · 검사기</span>'
               f'<span class="q"><img src="img/cast/jupanbot.webp" alt="주판봇" width="30" height="30">인쇄용 활동지 7장, Colab 노트북 7개, AI 코드 검사기</span><span class="fx">아래 줄에서 장별로</span></span></a>')
    return '<div class="toc-cards">' + "".join(out) + '</div>'
