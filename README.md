# creature_math_04_virus · 바이러스 수학 연구실

> 숫자와 A·C·G·U 글자로 만든 가상의 바이러스 봇이 실험 접시 위에서 떠돌고, 복제하고, 둥글게 번져 나갑니다. 껍질 모양부터 번지는 속도까지, 그 안에 든 수학 일곱 가지를 값을 바꿔 보며 확인하는 연구실 콘텐츠입니다.

글 · 안상선 ((주)M-Robo 대표) · Ahn Sangsun

사이트: https://adminmrobo.github.io/creature_math_04_virus/

![3D 놀이터: 바이러스 봇 한 마리](img/preview_zoom.webp)

**주의**: 바이러스 봇은 수학을 보여 주려고 만든 가상의 봇입니다. 실제 병원체의 모양·증식·확산을 예측하는 모형이 아니며, 방역이나 의료 판단의 근거로 쓸 수 없습니다.

## 바이러스 봇 속 수학 (해설 7개 장)

| 장 | 엔진 속 이름 | 하는 일 | 수학 |
|---|---|---|---|
| 1 | `icosahedron()` | 꼭짓점 (0, ±1, ±φ) 12개로 껍질 뼈대 | 정이십면체, 황금비, 오일러 공식 |
| 2 | `geodesic()`, `freq` | 면을 n칸씩 쪼개고 구 위로 밀어내기 → 점 10n² + 2개 | 측지 분할, 단위벡터 |
| 3 | `spiral()`, `angle` | 137.5°씩 돌며 스파이크를 고르게 꽂기 | 황금각, 피보나치 구 |
| 4 | `D` | 장면마다 √(2·D·dt)씩 무작위로 떠돌기 | 무작위 걸음, √n 법칙 |
| 5 | `td` | 복제 간격마다 두 배 (r = ln2 ÷ 간격) | 지수 증가, 로그 |
| 6 | `K`, `logistic` | 접시가 찰수록 복제가 느려짐 r·(1 − N/K) | 로지스틱 성장 |
| 7 | (해설 7장 실험) | 떠돌기 + 복제 → 속도 2√(rD)로 번지는 고리 | 반응-확산(피셔-KPP), 안정 조건 |

## 직접 열어 보기

```bash
python3 -m http.server 8000
# 브라우저에서 http://localhost:8000/
```

놀이터 주소 뒤에 값을 붙여 미리 정할 수 있습니다: `playground.html?angle=120`, `playground.html?wide=1&td=1&logistic=0`.

## 구성

1. 엔진 + 3D 놀이터 — `js/virus-core.js`(계산만), `js/virus-render.js`(Three.js로 글자 점 그리기), `playground.html`
2. 해설 7개 장 `ch01.html` ~ `ch07.html` — 상황 대화 → 왜/조수 수식 → 다이어그램 → 실험 애니메이션(`js/anim/`) → 일상·현장·한계 → 파이썬 코드(접기)와 실제 출력 → 코드를 만드는 프롬프트와 AI 판단 코너 → 확인 질문 3개
3. 마지막 장 실전 연습장 `practice/` — 껍질 설계실 · 배양실 · 번짐 관찰실, 미션 9개
4. 수업 자료 — `worksheet/ch01~07.html` 인쇄용 활동지, `python/notebooks/` Colab 노트북, `python/check_ai.py` AI 코드 검사기
5. 지식 색인·꾸러미 `data/ontology.json`(개념·관계·서지), 페이지 빌드 `python3 build/build.py`
6. 그림 — `img/jobs/gpt_jobs_r1.jsonl`(GPT 이미지 요청 목록: 설정 시트·픽셀 표지·장면 4장). 연구실 공통 수위 기준을 따릅니다.

Three.js r187 (MIT)을 `js/vendor/three/`에 함께 넣어 인터넷 연결 없이도 열립니다.

시리즈: [01 해파리](https://github.com/adminmrobo/creature_math_01_jellyfish) · 02 슬라임 · 03 아메바 · **04 바이러스**
