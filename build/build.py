# -*- coding: utf-8 -*-
"""장 페이지 7개(ch01~ch07.html)와 꾸러미(data/ontology.json)를 만든다.
python3 build/build.py   (저장소 맨 위에서 실행)
- 파이썬 코드 본문과 실행 결과(출력)는 python/ 폴더의 스크립트를 실제로 돌려서 넣는다."""
import html, json, os, shutil, subprocess, sys, tempfile
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from chapters import CAST, CHAPTERS, MORE_QUIZ
import toc_cards as TC

SITE = "https://adminmrobo.github.io/creature_math_04_virus/"
AUTHOR = "안상선"
E = html.escape

def run_py(name):
    d = tempfile.mkdtemp()
    shutil.copy(os.path.join(ROOT, "python", name), d)
    r = subprocess.run([sys.executable, name], cwd=d, capture_output=True, text=True, timeout=300)
    if r.returncode: raise SystemExit(f"{name} 실행 실패\n{r.stderr}")
    png = os.path.join(d, name.replace(".py", ".png"))
    if os.path.exists(png):
        from PIL import Image
        os.makedirs(os.path.join(ROOT, "img", "py"), exist_ok=True)
        Image.open(png).convert("RGB").save(os.path.join(ROOT, "img", "py", name.replace(".py", ".webp")), quality=88)
    return r.stdout.strip()

def say(lines):
    out = []
    for k, t in lines:
        name, img, cls = CAST[k]
        out.append(f'<div class="say {cls}"><img src="{img}" alt="{name}" width="52" height="52"><div class="b"><span class="who">{name}</span>{E(t)}</div></div>')
    return '<div class="talk">' + "".join(out) + "</div>"

def nav(cur):
    items = ['<a href="index.html">처음</a>'] + [f'<a href="{c["slug"]}.html"{" class=on" if c["num"] == cur else ""}>{c["num"]} {c["short"]}</a>' for c in CHAPTERS] + ['<a href="practice/">마지막 장 연습장</a>', '<a href="playground.html">놀이터</a>']
    return '<nav class="topnav" aria-label="장 목록">' + "".join(items) + "</nav>"

def chmap(cur):
    parts = []
    for c in CHAPTERS:
        parts.append(f'<span class="{"on" if c["num"] == cur else ""}">{c["num"]} {c["short"]}</span>')
    return '<div class="map" aria-label="전체 지도">' + '<i>→</i>'.join(parts) + "</div>"

def hero(c):
    img, alt = c["scene"]
    if os.path.exists(os.path.join(ROOT, img)):
        return f'<figure class="hero"><img src="{img}" alt="{E(alt)}" width="1200" height="675"><figcaption>{E(alt)}</figcaption></figure>'
    return f'<figure class="hero"><div class="todo" role="img" aria-label="그림 준비 중: {E(alt)}">그림 준비 중</div><figcaption>{E(alt)}</figcaption></figure>'

def page(c):
    m, w = c["math"], c["why"]
    code = open(os.path.join(ROOT, "python", c["py"]), encoding="utf-8").read()
    out = run_py(c["py"])
    prev_c = next((x for x in CHAPTERS if x["num"] == c["num"] - 1), None)
    next_c = next((x for x in CHAPTERS if x["num"] == c["num"] + 1), None)
    asker = CAST[m["who"]]
    ld = {"@context": "https://schema.org", "@type": "LearningResource", "name": c["title"], "inLanguage": "ko",
          "author": {"@type": "Person", "name": AUTHOR}, "isPartOf": {"@type": "CreativeWorkSeries", "name": "바이러스 수학 연구실"},
          "teaches": [k for k, _ in c["kg"]], "url": SITE + c["slug"] + ".html"}
    pager = '<div class="pager">' + (f'<a href="{prev_c["slug"]}.html"><small>← 앞 장</small>{prev_c["num"]}장 {E(prev_c["short"])}</a>' if prev_c else '<a href="index.html"><small>← 처음으로</small>바이러스 수학 연구실</a>') \
            + (f'<a class="next" href="{next_c["slug"]}.html"><small>다음 장 →</small>{next_c["num"]}장 {E(next_c["short"])}</a>' if next_c else '<a class="next" href="practice/"><small>마지막 장 →</small>실전 연습장</a>') + "</div>"
    quizzes = [c["quiz"]] + MORE_QUIZ.get(c["num"], [])
    def qhtml(k, q):
        opts = "".join(f'<button class="opt" data-ok="{1 if ok else 0}">{E(t)}</button>' for t, ok in q["opts"])
        return f'<div class="quiz" data-right="{E(q["right"])}" data-wrong="{E(q["wrong"])}"><b>질문 {k}. {E(q["q"])}</b><div class="opts">{opts}</div><div class="fb" aria-live="polite"></div></div>'
    quiz_html = "".join(qhtml(k + 1, q) for k, q in enumerate(quizzes))
    return f"""<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{c['num']}장 {E(c['title'])} · 바이러스 수학 연구실</title>
<meta name="author" content="{AUTHOR} ((주)M-Robo 대표)">
<meta name="description" content="{E(c['three'][0])}">
<meta name="ahnboat:skill" content="ai-lab-explainer-plain 1.6">
<meta property="og:title" content="{c['num']}장 {E(c['title'])}">
<meta property="og:description" content="{E(c['three'][0])}">
<meta property="og:image" content="{SITE}img/og_cover.jpg">
<link rel="icon" href="img/favicon.svg">
<meta property="og:type" content="article">
<link rel="stylesheet" href="css/lab.css">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>
<body>
<main>
{nav(c['num'])}
<div class="kicker">바이러스 수학 연구실 · {c['num']}장</div>
<h1>{E(c['title'])}</h1>
{hero(c)}

<div class="three">
  <h3>처음 오신 분께 — 이 장을 3줄로</h3>
  <ol><li><b>무엇을:</b> {E(c['three'][0])}</li><li><b>왜 중요한가:</b> {E(c['three'][1])}</li><li><b>현장에서는:</b> {E(c['three'][2])}</li></ol>
  <p class="note">코드와 수식을 몰라도 됩니다. 파이썬 코드는 맨 아래 접기 상자에 있습니다.</p>
  {chmap(c['num'])}
</div>
<nav class="jump" aria-label="이 장 안에서 바로 가기"><a href="#situation">① 상황</a><a href="#why">② 왜</a><a href="#diagram">③ 그림</a><a href="#experiment">④ 실험</a><a href="#meaning">⑤ 뜻</a><a href="#python">⑥ 파이썬</a><a href="#prompt">⑦ 프롬프트</a><a href="#quiz">⑧ 질문</a></nav>

<section class="step" id="situation">
  <h2>① 상황 — 오늘의 질문</h2>
  {say(c['open_talk'])}
</section>

<section class="step" id="why">
  <h2>② 왜 이 방법을 쓰나</h2>
  <div class="pair">
    <div class="box why">
      <h3>왜 이 방법을 쓰나</h3>
      <p><b>문제 상황</b> — {E(w['problem'])}</p>
      <p><b>앞 방법의 한계</b> — {E(w['limit'])}</p>
      <p><b>해법</b> — {E(w['fix'])}</p>
      <div class="easy"><b>쉽게 말하면</b> {E(w['easy'])}</div>
    </div>
    <div class="box math">
      <h3>수학 수식을 어려워하는 조수가 대신 물어봅니다</h3>
      <div class="qa"><img src="{asker[1]}" alt="{asker[0]}"><div><b>{asker[0]}</b> {E(m['q'])}</div></div>
      <p class="school">{E(m['school'])}</p>
      <div class="formula">{E(m['formula']).replace(chr(10), '<br>')}</div>
      <table class="parts"><tr><th>조각</th><th>읽는 법과 뜻</th></tr>{''.join(f'<tr><td><b>{E(a)}</b></td><td>{E(b)}</td></tr>' for a, b in m['parts'])}</table>
      <h3 style="margin-top:12px">숫자로 한 번 해 보기</h3>
      <ul class="calc">{''.join(f'<li>{x}</li>' for x in m['calc'])}</ul>
      <div class="qa" style="margin-top:12px"><img src="{asker[1]}" alt="{asker[0]}"><div><b>{asker[0]}</b> {E(m['after'])}</div></div>
    </div>
  </div>
  <p class="relax">여기서 한 번 멈춰도 괜찮아요. 위 계산은 아래 실험 패널과 파이썬 코드에서 똑같은 값으로 다시 나옵니다.</p>
</section>

<section class="step" id="diagram">
  <h2>③ 그림으로 보기</h2>
  <figure class="diagram">{c['diagram']}<figcaption>{E(c['diagram_cap'])}</figcaption></figure>
</section>

<section class="step" id="experiment">
  <h2>④ 직접 움직여 보기</h2>
  {say(c['pre_talk'])}
  <div id="anim" data-hint="{E(c['anim_hint'])}" data-alt="{E(c['title'])} 실험 애니메이션"></div>
  <a class="playlink" href="playground.html?{c['playq']}">3D 놀이터에서 이 값 바꿔 보기 →</a>
  <details class="fold"><summary>15초 쇼츠로 다시 보기 <span class="sub">video/shorts/short_ch{c['num']}.mp4</span></summary><div class="in">
    <video src="video/shorts/short_ch{c['num']}.mp4" controls playsinline preload="none" style="width:100%;max-width:300px;display:block;margin:0 auto;border-radius:12px;border:1px solid var(--line)" aria-label="{c['num']}장 15초 쇼츠: 질문, 실험 화면, 숫자 자막 세 개"></video>
  </div></details>
</section>

<section class="step" id="meaning">
  <h2>⑤ 이 숫자가 뜻하는 것</h2>
  <div class="cols"><div><h3>일상으로 치면</h3><p>{E(c['daily'])}</p></div><div><h3>현장에서는</h3><p>{E(c['field'])}</p></div></div>
  <div class="limit"><h3>이 방법의 한계 — 여기서는 단순하게 봤어요</h3><p>{E(c['limit'])}</p>{c.get('limit_ref', '')}</div>
</section>

<section class="step" id="python">
  <h2>⑥ 파이썬으로 같은 값 확인하기</h2>
  <p>아래 코드는 이 장의 계산을 그대로 옮긴 것입니다. 실제로 실행한 출력과 그림을 함께 실었습니다.</p>
  <details class="fold"><summary>교안의 파이썬 코드로 보면 (몰라도 됩니다) <span class="sub">python/{c['py']}</span></summary><div class="in">
    <table class="parts"><tr><th>코드 한 줄</th><th>뜻</th></tr>{''.join(f'<tr><td><code>{E(a)}</code></td><td>{E(b)}</td></tr>' for a, b in c['pyline'])}</table>
    <pre class="code"><code>{E(code)}</code></pre>
    <h3>실행하면 나오는 출력</h3>
    <div class="out">{E(out)}</div>
  </div></details>
  <p><a class="playlink" href="https://colab.research.google.com/github/{REPO}/blob/main/python/notebooks/{c['py'].replace('.py', '.ipynb')}">Colab에서 바로 실행하기 (설치 없이) →</a></p>
  <figure class="result"><img src="{c['pyimg']}" alt="{E(c['title'])} 파이썬 실행 결과 그래프" loading="lazy"><figcaption class="kicker">python/{c['py']} 실행 결과</figcaption></figure>
</section>

<section class="step" id="prompt">
  <h2>⑦ 이 코드를 AI에게 만들게 하려면</h2>
  <div class="prompt"><h3>코드를 만드는 프롬프트</h3><button class="btn copy">프롬프트 복사</button><pre>{E(c['prompt'])}</pre></div>
  <div class="aicheck"><h3>AI 판단 코너 — AI가 낸 코드에서 이것부터 확인하세요</h3><ol>{''.join(f'<li>{E(x)}</li>' for x in c['aicheck'])}</ol>
  <p class="kicker" style="margin:8px 0 0">위 목록은 이런 코드를 만들 때 흔히 생기는 실수 유형입니다. 실제로 확인하려면 AI가 만든 코드를 <code>ai.py</code>로 저장하고 <a href="python/check_ai.py">check_ai.py</a>로 기준값과 대조하세요: <code>python check_ai.py {c['slug']} ai.py</code></p></div>
</section>

<section class="step" id="quiz">
  <h2>⑧ 확인 질문</h2>
  {quiz_html}
  <p><a class="playlink" href="worksheet/{c['slug']}.html">인쇄용 활동지 (질문 3개 · 실험 기록표 · AI 결과 확인표 · 교사용 답) →</a></p>
  {say([('doctor', c['close'])])}
</section>

{pager}

<section id="kg" aria-label="지식 색인">
  <h3>지식 색인</h3>
  <dl>{''.join(f'<dt>{E(a)}</dt><dd>{E(b)}</dd>' for a, b in c['kg'])}</dl>
  <p class="kicker">모든 장의 개념과 관계는 <a href="index.html#export">처음 페이지의 꾸러미</a>에서 받을 수 있습니다.</p>
</section>

<footer class="foot">글 · {AUTHOR} (<a href="https://adminmrobo.github.io/who_am_i/who_am_i.html">소개</a>) · (주)M-Robo 대표 · 그림: GPT 이미지 · 엔진 <a href="js/virus-core.js">virus-core.js</a> · 실제 병원체가 아닌 가상의 봇입니다</footer>
</main>
<script type="module">
import {{ initPage }} from './js/chapter.js';
import {{ mount }} from './js/anim/{c['slug']}.js';
initPage(); mount(document.getElementById('anim'));
</script>
</body>
</html>
"""


REPO = "adminmrobo/creature_math_04_virus"
TRY = {
 1: ["짚어 볼 꼭짓점을 1에서 12까지", "'황금 직사각형 3장 보기' 켜기", "'면 칠하기' 끄고 분홍 꼭짓점의 선 세기"],
 2: ["n을 1, 2, 3으로", "n을 8로", "'구로 밀어내지 않기' 켜기"],
 3: ["각도를 120°로", "각도를 180°로", "개수를 200개로 (각도 137.5°)"],
 4: ["처음으로 → 100걸음에서 멈추기", "한 걸음 길이를 2로", "'모두 똑바로 걷기' 켜기"],
 5: ["180분에서 멈추고 수 읽기", "복제 간격을 10분으로", "'로그 눈금' 켜기"],
 6: ["r을 0.5에서 1.8로", "r을 2.6으로", "'한계 빼기' 켜기"],
 7: ["r을 0으로", "D를 0으로", "dt를 0.3으로"],
}

def notebook(c):
    code = open(os.path.join(ROOT, "python", c["py"]), encoding="utf-8").read().rstrip() + "\nplt.show()\n"
    font = ("# Colab에서 한글 글꼴 준비 (다른 곳에서는 건너뜀)\ntry:\n    import google.colab  # noqa: F401\n    import subprocess\n"
            "    subprocess.run('apt-get -qq install -y fonts-nanum > /dev/null', shell=True)\n"
            "    import matplotlib.font_manager as fm\n    fm.fontManager.addfont('/usr/share/fonts/truetype/nanum/NanumGothic.ttf')\nexcept ImportError:\n    pass\n")
    md = (f"# {c['num']}장 {c['title']}\n\n바이러스 수학 연구실 · 글 안상선 ((주)M-Robo 대표)\n\n"
          f"- 해설: {SITE}{c['slug']}.html\n- 이 노트북은 저장소의 `python/{c['py']}`와 같은 코드입니다. 위에서부터 차례로 실행하세요.\n- 그래프의 제목·축·범례는 한글 글꼴 없이도 보이도록 영어로 되어 있습니다.\n")
    md2 = ("## AI가 만든 코드 확인하기\n\n장 페이지 ⑦의 프롬프트로 AI가 만든 코드를 `ai.py`로 저장한 뒤, 저장소의 `python/check_ai.py`로 기준값과 맞는지 볼 수 있습니다.\n\n"
           f"```\npython check_ai.py ch0{c['num']} ai.py\n```")
    ids = iter(f"c{c['num']}-{k}" for k in range(10))
    cell = lambda t, src: {"cell_type": t, "id": next(ids), "metadata": {}, "source": src.splitlines(True), **({"outputs": [], "execution_count": None} if t == "code" else {})}
    return {"nbformat": 4, "nbformat_minor": 5, "metadata": {"kernelspec": {"name": "python3", "display_name": "Python 3"}, "language_info": {"name": "python"}},
            "cells": [cell("markdown", md), cell("code", code), cell("markdown", md2)]}

def worksheet(c):
    qs = [c["quiz"]] + MORE_QUIZ.get(c["num"], [])
    qhtml = "".join(f'<li><p>{E(q["q"])}</p><ol type="a">' + "".join(f"<li>{E(t)}</li>" for t, _ in q["opts"]) + '</ol><p class="blank">내 답과 이유: </p></li>' for q in qs)
    rows = "".join(f"<tr><td>{E(t)}</td><td></td><td></td></tr>" for t in TRY[c["num"]])
    ans = "".join(f'<li>{E(next(t for t, ok in q["opts"] if ok))} — {E(q["right"])}</li>' for q in qs)
    m = c["math"]
    return f"""<!DOCTYPE html>
<html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>활동지 {c['num']}장 · 바이러스 수학 연구실</title><link rel="icon" href="../img/favicon.svg">
<style>
 body {{ font-family:'Pretendard','Noto Sans KR','Malgun Gothic',sans-serif; color:#1b2430; max-width:760px; margin:24px auto; padding:0 18px; line-height:1.7; }}
 h1 {{ font-size:22px; margin:0 0 4px; }} h2 {{ font-size:16px; margin:22px 0 8px; border-bottom:1px solid #d7dee6; padding-bottom:4px; }}
 .meta {{ color:#5b6878; font-size:13px; }} .name {{ display:flex; gap:24px; margin:12px 0; font-size:14px; }} .name span {{ flex:1; border-bottom:1px solid #9aa8b6; }}
 table {{ width:100%; border-collapse:collapse; font-size:14px; }} td, th {{ border:1px solid #c9d3dd; padding:8px; vertical-align:top; height:34px; }} th {{ background:#f3f6f9; text-align:left; }}
 .blank {{ border-bottom:1px dashed #9aa8b6; min-height:44px; color:#5b6878; font-size:13px; }} .formula {{ font-family:ui-monospace,monospace; background:#fffaf2; border:1px dashed #e7cfa6; padding:8px 10px; border-radius:6px; }}
 .no-print {{ margin:10px 0; }} .teacher {{ break-before:page; page-break-before:always; }}
 @media print {{ .no-print {{ display:none; }} body {{ margin:0 auto; }} }}
</style></head><body>
<div class="no-print"><button onclick="print()">인쇄하기</button> · <a href="../{c['slug']}.html">{c['num']}장 해설로</a></div>
<div class="meta">바이러스 수학 연구실 · 활동지</div>
<h1>{c['num']}장 {E(c['title'])}</h1>
<div class="name"><span>이름: </span><span>날짜: </span></div>
<p><b>오늘의 목표</b> — {E(c['three'][0])}</p>
<h2>1. 식을 말로 풀기</h2>
<div class="formula">{E(m['formula']).replace(chr(10), '<br>')}</div>
<p class="blank">이 식이 하는 일을 한 문장으로: </p>
<h2>2. 실험 기록 (해설 페이지 ④ 또는 놀이터에서)</h2>
<table><tr><th style="width:34%">바꾼 것</th><th>보인 것</th><th style="width:30%">왜 그럴까?</th></tr>{rows}</table>
<h2>3. 확인 질문</h2><ol>{qhtml}</ol>
<h2>4. AI 결과 확인 (해설 페이지 ⑦의 프롬프트)</h2>
<table><tr><th style="width:30%">쓴 AI와 날짜</th><th>기준값 일치 (check_ai.py)</th><th>빼먹은 것·틀린 것</th></tr><tr><td></td><td></td><td></td></tr><tr><td></td><td></td><td></td></tr></table>
<div class="teacher"><h2>교사용 답</h2><ol>{ans}</ol><p class="meta">숫자는 저장소의 python/{c['py']} 실행 결과와 같습니다. 글 · 안상선 ((주)M-Robo 대표)</p></div>
</body></html>"""

def ontology():
    nodes, edges = [], []
    for c in CHAPTERS:
        cid = f"ch{c['num']:02d}"
        nodes.append({"id": cid, "type": "Chapter", "label": f"{c['num']}장 {c['title']}", "url": SITE + c["slug"] + ".html"})
        for k, d in c["kg"]:
            nodes.append({"id": k, "type": "Concept", "label": k, "definition": d})
            edges.append({"from": cid, "to": k, "rel": "teaches"})
        if c["num"] > 1: edges.append({"from": f"ch{c['num']-1:02d}", "to": cid, "rel": "leadsTo"})
    edges += [{"from": "황금비", "to": "황금각", "rel": "defines"}, {"from": "정이십면체", "to": "측지 분할", "rel": "refinedBy"},
              {"from": "오일러 공식", "to": "10n² + 2", "rel": "proves"}, {"from": "지수 증가", "to": "로지스틱 성장", "rel": "limitedBy"},
              {"from": "무작위 걸음", "to": "반응-확산", "rel": "partOf"}, {"from": "로지스틱 성장", "to": "반응-확산", "rel": "partOf"}]
    seen, uniq = set(), []
    for n in nodes:
        if n["id"] not in seen: seen.add(n["id"]); uniq.append(n)
    return {"series": "바이러스 수학 연구실 (creature_math_04_virus)", "author": AUTHOR, "url": SITE, "language": "ko",
            "nodes": uniq, "edges": edges,
            "bibliography": [
                {"title": "Physical principles in the construction of regular viruses", "note": "Caspar, D. L. D. & Klug, A. (1962), Cold Spring Harbor Symp. Quant. Biol. 27, 1–24 — 1·2장 정이십면체 껍질"},
                {"title": "A better way to construct the sunflower head", "note": "Vogel, H. (1979), Mathematical Biosciences 44, 179–189 — 3장 황금각 나선"},
                {"title": "Über die von der molekularkinetischen Theorie der Wärme geforderte Bewegung von in ruhenden Flüssigkeiten suspendierten Teilchen", "note": "Einstein, A. (1905), Annalen der Physik 17, 549–560 — 4장 브라운 운동"},
                {"title": "Notice sur la loi que la population suit dans son accroissement", "note": "Verhulst, P.-F. (1838), Corresp. Math. Phys. 10, 113–121 — 6장 로지스틱 성장"},
                {"title": "The wave of advance of advantageous genes", "note": "Fisher, R. A. (1937), Annals of Eugenics 7, 355–369 — 7장 반응-확산"},
                {"title": "Étude de l'équation de la diffusion avec croissance de la quantité de matière", "note": "Kolmogorov, Petrovsky & Piskunov (1937), Bull. Univ. Moscou Math. 1, 1–25 — 7장 고리 속도 2√(rD)"},
                {"title": "Three.js", "note": "3D 놀이터 그리기, MIT License"},
                {"title": "주의", "note": "바이러스 봇은 수학을 보여 주려고 만든 가상의 봇이며, 실제 병원체나 감염의 예측 모형이 아닙니다."}]}


# ── 첫 화면(index.html) ─────────────────────────────────────────────
STYLE = """<style>
  :root { --ink:#1b2430; --sub:#5b6878; --line:#e3e8ee; --accent:#2f7fb8; }
  * { box-sizing:border-box; }
  body { margin:0; background:#fff; color:var(--ink); font-family:'Pretendard','Noto Sans KR','Apple SD Gothic Neo','Malgun Gothic',sans-serif; line-height:1.65; }
  main { max-width:880px; margin:0 auto; padding:40px 24px 56px; }
  .tag { font-size:13px; color:var(--sub); letter-spacing:.3px; }
  h1 { font-size:30px; margin:6px 0 4px; letter-spacing:-.5px; }
  .by { color:var(--sub); font-size:14px; margin:0 0 22px; }
  .hero { display:block; border-radius:16px; overflow:hidden; box-shadow:0 8px 28px rgba(10,30,50,.18); }
  .hero img { display:block; width:100%; }
  .cta { display:flex; flex-wrap:wrap; gap:10px; margin:22px 0 8px; }
  .cta a { text-decoration:none; padding:11px 18px; border-radius:10px; font-weight:600; font-size:15px; }
  .cta a.main { background:var(--ink); color:#fff; }
  .cta a.sub { border:1px solid var(--line); color:var(--ink); }
  h2 { font-size:18px; margin:34px 0 10px; }
  table { width:100%; border-collapse:collapse; font-size:14px; }
  th, td { text-align:left; padding:9px 10px; border-bottom:1px solid var(--line); vertical-align:top; }
  th { color:var(--sub); font-weight:600; font-size:13px; }
  code { font-size:12.5px; background:#f3f6f9; padding:1px 5px; border-radius:4px; }
  .soon { margin-top:28px; padding:14px 16px; border:1px dashed var(--line); border-radius:12px; color:var(--sub); font-size:14px; }
  .crew { display:grid; grid-template-columns:repeat(4,minmax(0,1fr)); gap:14px; }
  @media (max-width:640px){ .crew { grid-template-columns:repeat(2,minmax(0,1fr)); } }
  .crew figure { margin:0; background:#fff; border:1px solid var(--line); border-radius:14px; padding:10px 10px 12px; text-align:center; }
  .crew img { width:100%; height:200px; object-fit:contain; display:block; }
  @media (max-width:640px){ .crew img { height:170px; } }
  .crew figcaption { font-size:13px; color:var(--sub); line-height:1.5; margin-top:6px; text-align:left; }
  .crew figcaption b { display:block; font-size:16px; color:inherit; text-align:center; margin-bottom:2px; color:#1b2430; }
  /*TOC*/
  .cast { display:grid; grid-template-columns:repeat(2,minmax(0,1fr)); gap:16px; }
  @media (max-width:640px){ .cast { grid-template-columns:1fr; } }
  .cast figure { margin:0; }
  .cast img { width:100%; display:block; border-radius:12px; border:1px solid var(--line); }
  .cast figcaption { font-size:13px; color:var(--sub); margin-top:6px; line-height:1.5; }
  .cast figcaption b { color:var(--ink); }
  .shot { margin-top:14px; }
  .shot img { width:100%; border-radius:12px; display:block; }
  footer { margin-top:36px; font-size:12px; color:var(--sub); }
  footer a { color:var(--accent); }
</style>"""
SCENES = [
    ("img/scene_01_sia_icosa.webp", "1·2장 정이십면체와 측지 분할", "시아가 정삼각형 20장으로 접은 종이 모형과 봇의 껍질을 비교합니다. 꼭짓점마다 다섯 장이 모입니다.", "시아가 정삼각형 20개로 접은 종이 모형을 들고 바이러스 봇의 껍질과 비교하는 장면"),
    ("img/scene_02_moa_spikes.webp", "3장 황금각 나선", "모아가 해바라기를 들고, 씨앗의 나선과 봇의 스파이크가 같은 137.5° 규칙이라는 것을 가리킵니다.", "모아가 해바라기를 들고 씨앗 나선과 바이러스 봇의 스파이크 배치를 비교하는 장면"),
    ("img/scene_03_haru_doubling.webp", "5장 두 배씩", "접시 다섯 개에 1, 2, 4, 8마리, 그리고 가득. 하루가 마지막 접시를 보고 놀랍니다.", "실험대 위 접시 다섯 개에 바이러스 봇이 1, 2, 4, 8마리, 그리고 가득 들어 있고 하루가 놀라는 장면"),
    ("img/scene_04_ring_spread.webp", "4·7장 떠돌기와 번지는 고리", "박사가 넓어지는 고리의 반지름을 재고, 초파리는 지그재그로 떠돕니다.", "실험 접시에서 바이러스 봇이 둥근 고리로 번지고 박사가 자로 재며 초파리가 지그재그로 나는 장면"),
]

def have(p): return os.path.exists(os.path.join(ROOT, p))

CREW = [
    ("img/cast/full/doctor.webp", "박사", "연구실 책임자이자 친절한 선생님. 장마다 질문으로 문을 엽니다.", "흰 가운에 안경을 쓴 박사 전신 그림"),
    ("img/cast/full/haru.webp", "하루", "조수. 계산을 차근차근 따라가며 숫자로 확인합니다.", "분홍 머리 번 두 개에 앞머리 가운데 남색 줄, 흰 가운을 입은 하루 전신 그림"),
    ("img/cast/full/sia.webp", "시아", "조수. 낯선 분 대신 '왜요?'를 묻고 그림으로 정리합니다.", "긴 검은 머리에 검은 원피스와 흰 앞치마를 입은 시아 전신 그림"),
    ("img/cast/full/moa.webp", "모아", "조수. 실험을 직접 돌려 보고 결과를 보고합니다.", "밝은 갈색 긴 머리에 흰 프릴 머리띠를 한 모아 전신 그림"),
    ("img/cast/full/jupanbot.webp", "주판봇", "계산은 빠르지만 성급하게 확신합니다. 'AI가 낸 결과'를 맡습니다.", "화면 얼굴에 주판을 든 바퀴 달린 주판봇 그림"),
    ("img/cast/full/fruitfly.webp", "초파리", "의심이 많습니다. 일부러 한 줄을 빼먹어 원리를 드러냅니다.", "빨간 겹눈에 파란 헬멧, 흰 가운을 걸친 초파리 픽셀 그림"),
    ("img/cast/full/virusbot.webp", "바이러스 봇", "이번 편의 주인공. 정이십면체 껍질과 스파이크를 가진 가상의 복제 봇(실제 병이 아님).", "민트색 정이십면체 껍질에 금색 꼭짓점과 보라색 스파이크가 달린 바이러스 봇 설정 그림"),
]

def index_page():
    toc_cards = TC.cards_html(CHAPTERS, E)
    toc = "".join(f'<tr><td>{c["num"]}</td><td><a href="{c["slug"]}.html">{E(c["title"])}</a></td><td>{E(c["kg"][0][0])}</td></tr>' for c in CHAPTERS)
    ws = " · ".join(f'<a href="worksheet/{c["slug"]}.html">{c["num"]}장</a>' for c in CHAPTERS)
    kg = "\n".join(f'<dt>{E(a)}</dt><dd>{E(b)} <a href="{c["slug"]}.html">({c["num"]}장)</a></dd>' for c in CHAPTERS for a, b in c["kg"])
    cover = "img/cover_virus.webp" if have("img/cover_virus.webp") else "img/preview_colony.webp"
    cover_alt = ("연구실 식구 픽셀 표지: 하얀 연구실 가운데 큰 실험 접시에서 바이러스 봇이 2, 4, 8마리로 늘어난다. 하루는 피펫을, 모아는 정이십면체 종이 모형을, 시아는 돋보기를 들었다"
                 if cover.endswith("cover_virus.webp") else "3D 놀이터 화면: 숫자와 A·C·G·U 글자로 만든 바이러스 봇 무리가 실험 접시 위에 퍼져 있다")
    scenes = [s for s in SCENES if have(s[0])]
    crew = "".join(
        f'<figure><img src="{img}" alt="{E(alt)}" loading="lazy"><figcaption><b>{E(name)}</b>{E(role)}</figcaption></figure>' for img, name, role, alt in CREW)
    gallery = ('<h2>연구실 식구</h2><div class="crew">' + crew + '</div>' +
               (('<h2>바이러스 봇 개발 및 테스트 과정</h2><div class="cast">' + "".join(
                   f'<figure><img src="{a}" alt="{E(d)}" loading="lazy"><figcaption><b>{E(b)}</b> — {E(c)}</figcaption></figure>' for a, b, c, d in scenes) + "</div>") if scenes else
                '<p class="soon">식구들이 바이러스 봇과 노는 장면 그림(표지·장면 4장)은 만드는 중입니다. 그림이 오면 이 아래에 들어갑니다.</p>'))
    videos = ""
    if have("video/virus_build.mp4"):
        videos += f"""<h2>영상 — 코드 한 줄마다 완성되는 바이러스 봇 (40초)</h2>
  <video src="video/virus_build.mp4" poster="video/poster.webp" controls playsinline preload="none" style="width:100%;max-width:400px;display:block;margin:0 auto;border-radius:14px;border:1px solid var(--line)" aria-label="코드가 한 줄씩 늘어날 때마다 바이러스 봇이 꼭짓점, 껍질, 스파이크, 떠돌기, 두 배씩 증식, 접시의 한계, 번지는 고리 순서로 완성되는 40초 영상"></video>
  <p style="font-size:13px;color:var(--sub);text-align:center">화면 아래 코드는 장별 요약 코드입니다. 실제 계산은 <a href="js/virus-core.js">virus-core.js</a>와 장마다 실린 파이썬 코드에 있습니다. 영상은 <a href="video/render.html">video/render.html</a>로 한 장면씩 그렸습니다.</p>"""
    if have("video/ng_fruitfly.mp4"):
        sh = " · ".join(f'<a href="video/shorts/short_ch{c["num"]}.mp4">{c["num"]}장</a>' for c in CHAPTERS)
        videos += f"""
  <h2>영상 모음</h2>
  <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:14px">
    <figure style="margin:0"><video src="video/ng_fruitfly.mp4" controls playsinline preload="none" style="width:100%;border-radius:12px;border:1px solid var(--line)" aria-label="초파리의 NG 모음 30초: 각도 120도, 밀어내기 빼먹기, 한계 빼먹기, dt 너무 크게, 그리고 고친 모습"></video><figcaption style="font-size:13px;color:var(--sub)"><b>초파리의 NG 모음</b> (30초) — AI가 자주 빠뜨리는 한 줄과 고친 모습</figcaption></figure>
    <figure style="margin:0;grid-column:span 2"><video src="video/cinematic_16x9.mp4" controls playsinline preload="none" style="width:100%;border-radius:12px;border:1px solid var(--line)" aria-label="가로 30초 시네마틱: 실험 접시 위에서 바이러스 봇 한 마리가 수백 마리로 늘어나는 모습"></video><figcaption style="font-size:13px;color:var(--sub)"><b>가로 시네마틱</b> (16:9, 30초) — 한 마리에서 접시 가득까지</figcaption></figure>
  </div>
  <p style="font-size:14px;margin-top:12px">장별 15초 쇼츠: {sh} (각 장 페이지 실험 아래에도 있습니다)</p>"""
    if have("video/en/virus_build_en.mp4"):
        sh = " · ".join(f'<a href="video/en/shorts/short_ch{c["num"]}_en.mp4">ch.{c["num"]}</a>' for c in CHAPTERS)
        videos += f"""
  <p style="font-size:14px;margin-top:6px"><b>English videos</b>: <a href="video/en/virus_build_en.mp4">40-second build</a> · <a href="video/en/ng_fruitfly_en.mp4">Fruit Fly's Blooper Reel</a> · <a href="video/en/cinematic_16x9_en.mp4">16:9 cinematic</a> · shorts {sh}</p>"""
    return f"""<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>바이러스 수학 연구실 · creature_math_04_virus</title>
<meta name="author" content="{AUTHOR} ((주)M-Robo 대표)">
<meta name="ahnboat:skill" content="ai-lab-explainer-plain 1.6">
<meta property="og:title" content="바이러스 수학 연구실">
<meta property="og:image" content="{SITE}img/og_cover.jpg">
<meta property="og:description" content="숫자와 A·C·G·U로 만든 가상의 바이러스 봇 — 껍질부터 번지는 고리까지 수학 일곱 가지">
<link rel="icon" href="img/favicon.svg">
<meta name="description" content="정이십면체 껍질, 황금각 스파이크, 무작위 걸음, 지수·로지스틱 증식, 반응-확산 — 가상의 바이러스 봇으로 직접 바꿔 보며 확인하는 연구실 콘텐츠">
{STYLE}
</head>
<body>
<main>
  <div class="tag">creature_math_04 · 바이러스</div>
  <h1>바이러스 수학 연구실</h1>
  <p class="by">글 · {AUTHOR} ((주)M-Robo 대표)</p>

  <a class="hero" href="playground.html"><img src="{cover}" alt="{E(cover_alt)}"></a>

  <div class="cta">
    <a class="main" href="playground.html">3D 놀이터 열기</a>
    <a class="sub" href="playground.html?wide=1&td=1">접시 전체로 열기</a>
    <a class="sub" href="https://github.com/{REPO}">저장소 보기</a>
  </div>

  <p>이 바이러스 봇은 껍질이 숫자 0~9, 꼭짓점 12개가 금색 '5', 스파이크 끝이 A·C·G·U 글자로 되어 있습니다. 실제 병원체가 아니라 수학을 보여 주려고 만든 가상의 복제 봇입니다. 실험 접시 위에서 떠돌며 자기를 복제하고, 접시가 차면 느려지며, 가장자리부터 둥글게 번져 나갑니다. 이 모든 것이 몇 줄의 수학으로 계산됩니다.</p>

  <div class="three" style="border:1px solid var(--line);background:#f6f8fb;border-radius:14px;padding:18px 20px;margin:20px 0">
    <h3 style="margin:0 0 8px;font-size:15px">처음 오신 분께 — 이 연구실을 3줄로</h3>
    <ol style="margin:0;padding-left:20px">
      <li><b>무엇을:</b> 가상의 바이러스 봇이 생기고(모양), 떠돌고(움직임), 늘어나는(증식) 원리를 일곱 장으로 나눠 봅니다.</li>
      <li><b>왜 중요한가:</b> 대칭과 황금비, 무작위와 제곱근, 지수와 한계, 퍼짐의 속도 — '늘어나고 퍼지는 것'을 다루는 기본 수학이 모두 들어 있습니다.</li>
      <li><b>현장에서는:</b> 건축 돔, 식물의 잎차례, 브라운 운동, 복리, 생태계의 확산 모형에서 같은 계산을 씁니다.</li>
    </ol>
    <p style="font-size:13px;color:var(--sub);margin:8px 0 0">코드와 수식을 몰라도 됩니다. 장마다 그림 → 움직이는 실험 → 숫자 한 번 → 파이썬 코드(접기) → 그 코드를 만드는 프롬프트 순서로 갑니다.</p>
  </div>

  <h2 id="toc">목차 — 바이러스 봇 속 수학 일곱 가지</h2>
  {toc_cards}
  <p class="toc-more">수업 자료: 장별 인쇄용 활동지 {ws} / <a href="https://github.com/{REPO}/tree/main/python/notebooks">Colab 노트북</a> / <a href="python/check_ai.py">AI 코드 검사기</a></p>
  {videos}

  {gallery}


  <h2>실제 놀이터 화면</h2>
  <div class="cast">
    <figure><a href="playground.html"><img src="img/preview_zoom.webp" alt="3D 놀이터에서 바이러스 봇 한 마리를 가까이 본 화면. 껍질은 숫자, 꼭짓점은 금색 5, 스파이크 끝은 A·C·G·U" loading="lazy"></a><figcaption><b>한 마리 가까이</b> — 껍질 숫자, 금색 꼭짓점 '5', 스파이크 끝 A·C·G·U</figcaption></figure>
    <figure><a href="playground.html?wide=1&td=1"><img src="img/preview_colony.webp" alt="3D 놀이터에서 실험 접시 위에 퍼진 바이러스 봇 무리를 본 화면" loading="lazy"></a><figcaption><b>접시 전체</b> — 떠돌며 복제해 퍼진 무리</figcaption></figure>
  </div>

  <h2 id="more">참고 학습 — 함께 읽으면 좋은 글</h2>
  <p style="font-size:14px;color:var(--sub);margin:0 0 8px">같은 연구실의 다른 해설 가운데, 이 편의 장과 이어지는 글을 골랐습니다(목록 기준 2026-12-19).</p>
  <table>
    <tr><th>장</th><th>글</th><th>이어지는 점</th></tr><tr><td>1장</td><td><a href="https://adminmrobo.github.io/graph_theory_lab/06_planarity_coloring.html">그래프 이론 연구실 · 06 평면성과 색칠</a></td><td>겹치지 않게 그린 그래프에서 꼭짓점 − 모서리 + 면 = 2가 나오는 이유</td></tr><tr><td>1장</td><td><a href="https://adminmrobo.github.io/topology_ai_lab/appendix_gauss_bonnet.html">위상수학 교실 · 가우스–보네와 오일러 지표</a></td><td>공 모양이면 왜 늘 2인지, 휘어짐을 모두 더하는 관점</td></tr><tr><td>1·2장</td><td><a href="https://adminmrobo.github.io/discrete_topology_lab/27_mesh_holes.html">이산위상 연구실 · 3D 메시 — 구멍 났나, 찢어졌나</a></td><td>삼각형 그물(메시)에서 V − E + F로 구멍을 세는 실전</td></tr><tr><td>1·3장</td><td><a href="https://adminmrobo.github.io/greek_letters_lab/parts/part06.html">주판봇의 그리스 문자 특강 · 6부 φ χ ψ ω</a></td><td>황금비 φ = 1.618…이 무엇인지</td></tr><tr><td>2장</td><td><a href="https://adminmrobo.github.io/sphere_tag_lab/">구슬 행성 술래잡기</a></td><td>둥근 표면 위의 거리와 가장 짧은 길(큰 원)</td></tr><tr><td>4장</td><td><a href="https://adminmrobo.github.io/Stochastic_labs/04_brownian_motion.html">확률해석 교실 · 04 브라운 운동</a></td><td>동전 걸음을 잘게 쪼개면 거리가 √시간으로 늘어나는 이유</td></tr><tr><td>5장</td><td><a href="https://adminmrobo.github.io/graph_theory_lab/appendix_curvature.html">그래프 이론 연구실 · 부록 트리는 왜 말안장을 좋아할까</a></td><td>가지가 두 배씩 늘어나는 트리의 지수적 증가</td></tr><tr><td>5장</td><td><a href="https://adminmrobo.github.io/pacing_problem_lab/">페이싱 문제 연구실</a></td><td>기술·사회·정책의 성장 속도를 지수로 비교하기</td></tr><tr><td>4·7장</td><td><a href="https://adminmrobo.github.io/Stochastic_labs/09_sde.html">확률해석 교실 · 09 확률미분방정식</a></td><td>표류와 확산이 함께 미는 움직임, 한 걸음씩 푸는 법</td></tr><tr><td>7장</td><td><a href="https://adminmrobo.github.io/vector_calculus_lab/06_factory.html">∇ 특별편 · 공장 최적화</a></td><td>열이 라플라시안으로 퍼지는 모습 (7장의 떠돌기 항과 같은 꼴)</td></tr>
  </table>
  <p style="font-size:14px;margin-top:10px"><b>생물 수학 시리즈</b>: <a href="https://adminmrobo.github.io/creature_math_01_jellyfish/">해파리 수학 연구실</a> · <a href="https://adminmrobo.github.io/creature_math_02_slime/">슬라임 수학 연구실</a> · <a href="https://adminmrobo.github.io/creature_math_03_amoeba/">아메바 수학 연구실</a> · 바이러스(이 편)</p>
  <p style="font-size:14px;margin-top:4px"><b>더 보기</b>: <a href="https://adminmrobo.github.io/">adminmrobo.github.io 전체 해설</a> · <a href="https://ahnboat.xyz/articlestudy/">ahnboat.xyz 글 모음 (Article &amp; Study)</a></p>

  <section id="kg" style="margin-top:36px">
    <h2>지식 색인</h2>
    <dl style="display:grid;grid-template-columns:max-content 1fr;gap:4px 14px;font-size:14px">{kg}</dl>
  </section>
  <section id="export" style="margin-top:28px">
    <h2>꾸러미 (온톨로지·서지)</h2>
    <p style="font-size:14px">장·개념·관계(황금비 → 황금각, 지수 증가 → 로지스틱 성장, 무작위 걸음 + 로지스틱 → 반응-확산 등)와 참고 문헌을 JSON 하나로 묶었습니다. <a href="data/ontology.json" download>ontology.json 받기</a></p>
  </section>

  <footer>
    글 · {AUTHOR} (<a href="https://adminmrobo.github.io/who_am_i/who_am_i.html">소개</a>) · (주)M-Robo 대표<br>
    creature_math_04_virus · 엔진 <a href="js/virus-core.js">virus-core.js</a> · 그리기 Three.js (MIT) · 바이러스 봇은 실제 병원체가 아닌 가상의 봇이며, 이 콘텐츠는 감염 예측 모형이 아닙니다 · 시리즈 앞 편: <a href="https://adminmrobo.github.io/creature_math_01_jellyfish/">해파리 수학 연구실</a>
  </footer>
</main>
</body>
</html>
"""

if __name__ == "__main__":
    with open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8") as f: f.write(index_page().replace("  /*TOC*/", TC.CSS))
    import blueprint; blueprint.inject(ROOT)   # 첫 화면 설계도 + 부품별 수학 원리 카드(build/blueprint_conf.py)
    for c in CHAPTERS:
        with open(os.path.join(ROOT, c["slug"] + ".html"), "w", encoding="utf-8") as f: f.write(page(c))
        print("wrote", c["slug"] + ".html")
    os.makedirs(os.path.join(ROOT, "python", "notebooks"), exist_ok=True); os.makedirs(os.path.join(ROOT, "worksheet"), exist_ok=True)
    for c in CHAPTERS:
        nb = c["py"].replace(".py", ".ipynb")
        with open(os.path.join(ROOT, "python", "notebooks", nb), "w", encoding="utf-8") as f: json.dump(notebook(c), f, ensure_ascii=False, indent=1)
        with open(os.path.join(ROOT, "worksheet", c["slug"] + ".html"), "w", encoding="utf-8") as f: f.write(worksheet(c))
    print("wrote notebooks, worksheets")
    os.makedirs(os.path.join(ROOT, "data"), exist_ok=True)
    with open(os.path.join(ROOT, "data", "ontology.json"), "w", encoding="utf-8") as f: json.dump(ontology(), f, ensure_ascii=False, indent=1)
    print("wrote data/ontology.json")
