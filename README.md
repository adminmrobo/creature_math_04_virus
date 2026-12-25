**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# creature_math_04_virus · 바이러스 수학 연구실

> 숫자와 A·C·G·U 글자로 만든 가상의 바이러스 봇이 실험 접시 위에서 떠돌고, 복제하고, 둥글게 번져 나갑니다. 껍질 모양부터 번지는 속도까지, 그 안에 든 수학 일곱 가지를 값을 바꿔 보며 확인하는 연구실 콘텐츠입니다.

글 · 안상선 ((주)M-Robo 대표) · Ahn Sangsun

사이트: https://adminmrobo.github.io/creature_math_04_virus/

![3D 놀이터: 바이러스 봇 한 마리](img/preview_zoom.webp)

**주의**: 바이러스 봇은 수학을 보여 주려고 만든 가상의 봇입니다. 실제 병원체의 모양·증식·확산을 예측하는 모형이 아니며, 방역이나 의료 판단의 근거로 쓸 수 없습니다.

## 언어

이 시리즈는 한국어 원본과 외국어판 6개로 볼 수 있다.

- 고르는 방법: 화면 최상단 메뉴의 🌐 언어 선택 상자나 오른쪽 아래 🌐 배너에서 고른다. 고른 언어는 브라우저에 기억된다.
- 자동 전환: 한국어 페이지에 처음 들어오면, 브라우저 언어가 지원 언어일 때 그 언어판으로 옮겨 간다. 번역판 주소로 들어오면 그대로 연다.
- 주소 끝에 `?lang=en`처럼 붙이면 그 언어로 바로 연다.
- 언어판 파일은 `이름.언어코드.html` 꼴이다.

<!-- i18n:langtable -->
| 언어 | 파일 이름 | 바로 보기 |
|---|---|---|
| 한국어 | `index.html` | [바로 보기](https://adminmrobo.github.io/creature_math_04_virus/index.html) |
| English | `index.en.html` | [바로 보기](https://adminmrobo.github.io/creature_math_04_virus/index.en.html) |
| 中文 | `index.zh.html` | [바로 보기](https://adminmrobo.github.io/creature_math_04_virus/index.zh.html) |
| 日本語 | `index.ja.html` | [바로 보기](https://adminmrobo.github.io/creature_math_04_virus/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [바로 보기](https://adminmrobo.github.io/creature_math_04_virus/index.uz.html) |
| Русский | `index.ru.html` | [바로 보기](https://adminmrobo.github.io/creature_math_04_virus/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [바로 보기](https://adminmrobo.github.io/creature_math_04_virus/index.vi.html) |
<!-- /i18n:langtable -->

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

---

<a id="en"></a>

# creature_math_04_virus · Virus Math Lab

> A fictional virus bot made of numbers and the letters A, C, G, U wanders, copies, and spreads in a ring across a lab dish. From the shell shape to the spread speed, this lab content lets you check seven math ideas by changing the values.

Written by Ahn Sangsun (CEO, M-Robo Inc.) · Ahn Sangsun

Site: https://adminmrobo.github.io/creature_math_04_virus/index.en.html

![3D playground: one virus bot](img/preview_zoom.webp)

**Note**: The virus bot is a fictional bot made to show math. It is not a model that predicts the shape, growth, or spread of any real pathogen, and it must not be used as a basis for public health or medical decisions.

## Language

This series is available in the Korean original and six foreign-language editions.

- How to choose: pick from the 🌐 language selector in the top menu or the 🌐 banner at the bottom right. Your choice is remembered by the browser.
- Automatic switch: on your first visit to a Korean page, if your browser language is supported, it moves you to that language edition. If you open a translated address, it opens as is.
- Add `?lang=en` (or another code) to the end of the address to open that language directly.
- Language edition files are named `name.language-code.html`.

<!-- i18n:langtable -->
| Language | File name | Open |
|---|---|---|
| 한국어 | `index.html` | [Open](https://adminmrobo.github.io/creature_math_04_virus/index.html) |
| English | `index.en.html` | [Open](https://adminmrobo.github.io/creature_math_04_virus/index.en.html) |
| 中文 | `index.zh.html` | [Open](https://adminmrobo.github.io/creature_math_04_virus/index.zh.html) |
| 日本語 | `index.ja.html` | [Open](https://adminmrobo.github.io/creature_math_04_virus/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open](https://adminmrobo.github.io/creature_math_04_virus/index.uz.html) |
| Русский | `index.ru.html` | [Open](https://adminmrobo.github.io/creature_math_04_virus/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open](https://adminmrobo.github.io/creature_math_04_virus/index.vi.html) |
<!-- /i18n:langtable -->

## The math inside the virus bot (7 commentary chapters)

| Chapter | Name inside the engine | What it does | Math |
|---|---|---|---|
| 1 | `icosahedron()` | 12 vertices (0, ±1, ±φ) form the shell skeleton | Icosahedron, golden ratio, Euler's formula |
| 2 | `geodesic()`, `freq` | Split each face into n cells and push outward to the sphere → 10n² + 2 points | Geodesic subdivision, unit vectors |
| 3 | `spiral()`, `angle` | Turn by 137.5° each time to place spikes evenly | Golden angle, Fibonacci sphere |
| 4 | `D` | Each scene wanders randomly by √(2·D·dt) | Random walk, √n law |
| 5 | `td` | Doubles at each copy interval (r = ln2 ÷ interval) | Exponential growth, logarithm |
| 6 | `K`, `logistic` | Copying slows as the dish fills, r·(1 − N/K) | Logistic growth |
| 7 | (Chapter 7 experiment) | Wandering + copying → a ring spreading at speed 2√(rD) | Reaction-diffusion (Fisher-KPP), stability condition |

## Open directly

```bash
python3 -m http.server 8000
# 브라우저에서 http://localhost:8000/
```

You can preset values by adding them after the playground address: `playground.html?angle=120`, `playground.html?wide=1&td=1&logistic=0`.

## Components

1. Engine + 3D playground — `js/virus-core.js` (calculations only), `js/virus-render.js` (draws the letter dots with Three.js), `playground.html`
2. Seven commentary chapters `ch01.html` to `ch07.html` — situation dialogue → why / assistant's formulas → diagram → experiment animation (`js/anim/`) → everyday, field, and limits → Python code (collapsed) with real output → prompts to write the code and an AI judgment corner → three check questions
3. Final practice room `practice/` — shell design room, culture room, spread observation room, 9 missions
4. Class materials — `worksheet/ch01~07.html` printable worksheets, `python/notebooks/` Colab notebooks, `python/check_ai.py` AI code checker
5. Knowledge index and bundle `data/ontology.json` (concepts, relations, bibliography), page build `python3 build/build.py`
6. Pictures — `img/jobs/gpt_jobs_r1.jsonl` (list of GPT image requests: setting sheet, pixel cover, four scenes). Follows the lab's common safety standard.

Three.js r187 (MIT) is included in `js/vendor/three/`, so it opens without an internet connection.

Series: [01 Jellyfish](https://github.com/adminmrobo/creature_math_01_jellyfish) · 02 Slime · 03 Amoeba · **04 Virus**

---

<a id="zh"></a>

# creature_math_04_virus · 病毒数学实验室

> 由数字与 A·C·G·U 字母构成的虚构病毒虫子在实验培养皿上游走、分裂，并向外扩散成环。从外壳形状到扩散速度，通过改变数值来确认其中的七种数学，是一个实验室式的内容。

文：安相善（(株)M-Robo 代表） · Ahn Sangsun

网站：https://adminmrobo.github.io/creature_math_04_virus/index.zh.html

![3D 游乐场：一只病毒虫子](img/preview_zoom.webp)

**注意**：病毒虫子是为展示数学而虚构的虫子。它不是预测真实病原体形态、增殖或传播的模型，不能作为防疫或医疗判断的依据。

## 语言

本系列可以用韩语原版及 6 种外语译本阅读。

- 选择方法：在页面顶部菜单的 🌐 语言选择框或右下角的 🌐 横幅中选择。所选语言会记录在浏览器中。
- 自动切换：首次访问韩语页面时，若浏览器语言受支持，会切换到对应语言版本。若通过译本地址访问，则直接打开。
- 在地址末尾添加 `?lang=en` 等参数，即可直接以该语言打开。
- 语言版文件名格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/creature_math_04_virus/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/creature_math_04_virus/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/creature_math_04_virus/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/creature_math_04_virus/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/creature_math_04_virus/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/creature_math_04_virus/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/creature_math_04_virus/index.vi.html) |
<!-- /i18n:langtable -->

## 病毒虫子中的数学（7 个讲解章节）

| 章 | 引擎中的名称 | 作用 | 数学 |
|---|---|---|---|
| 1 | `icosahedron()` | 12 个顶点 (0, ±1, ±φ) 构成外壳骨架 | 正二十面体、黄金比、欧拉公式 |
| 2 | `geodesic()`, `freq` | 把面切成 n 格后推到球面 → 10n² + 2 个点 | 测地线分割、单位向量 |
| 3 | `spiral()`, `angle` | 每次旋转 137.5° 均匀插入刺突 | 黄金角、斐波那契球 |
| 4 | `D` | 每个时间步随机游走 √(2·D·dt) | 随机游走、√n 规律 |
| 5 | `td` | 每个分裂间隔翻倍（r = ln2 ÷ 间隔） | 指数增长、对数 |
| 6 | `K`, `logistic` | 培养皿越满分裂越慢 r·(1 − N/K) | 逻辑斯蒂增长 |
| 7 | （第 7 章实验） | 游走 + 分裂 → 以速度 2√(rD) 扩散的环 | 反应-扩散（费舍尔-KPP）、稳定条件 |

## 直接打开

```bash
python3 -m http.server 8000
# 브라우저에서 http://localhost:8000/
```

可在游乐场地址后附加数值进行预设：`playground.html?angle=120`，`playground.html?wide=1&td=1&logistic=0`。

## 组成

1. 引擎 + 3D 游乐场 — `js/virus-core.js`（仅计算），`js/virus-render.js`（用 Three.js 绘制文字点），`playground.html`
2. 7 个讲解章节 `ch01.html` ~ `ch07.html` — 情景对话 → 为什么/助手公式 → 示意图 → 实验动画（`js/anim/`）→ 日常·现场·局限 → Python 代码（可折叠）与实际输出 → 生成代码的提示词与 AI 判断角 → 3 个确认问题
3. 最后一章的实战练习场 `practice/` — 外壳设计室 · 培养室 · 扩散观察室，共 9 个任务
4. 课堂资料 — `worksheet/ch01~07.html` 打印用活动单，`python/notebooks/` Colab 笔记本，`python/check_ai.py` AI 代码检查器
5. 知识索引与数据包 `data/ontology.json`（概念·关系·文献），页面构建 `python3 build/build.py`
6. 图像 — `img/jobs/gpt_jobs_r1.jsonl`（GPT 图像请求清单：设定表·像素封面·4 张场景）。遵循实验室统一的分级标准。

Three.js r187 (MIT) 已放入 `js/vendor/three/`，无需联网即可打开。

系列：[01 水母](https://github.com/adminmrobo/creature_math_01_jellyfish) · 02 史莱姆 · 03 变形虫 · **04 病毒**

---

<a id="ja"></a>

# creature_math_04_virus · ウイルス数学研究室

> 数字と A·C·G·U の文字でできた仮想のウイルスボットが、実験皿の上でさまよい、複製し、丸く広がっていきます。殻の形から広がる速さまで、その中に隠れた数学7つを値を変えながら確かめる研究室コンテンツです。

文 · アン・サンソン（(株)M-Robo 代表） · Ahn Sangsun

サイト: https://adminmrobo.github.io/creature_math_04_virus/index.ja.html

![3D遊び場：ウイルスボット1匹](img/preview_zoom.webp)

**注意**: ウイルスボットは数学を見せるために作った仮想のボットです。実際の病原体の形・増殖・拡散を予測するモデルではなく、防疫や医療の判断の根拠にはできません。

## 言語

このシリーズは韓国語の原本と外国語版6つで見られます。

- 選び方: 画面上部メニューの🌐言語選択ボックス、または右下の🌐バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切り替え: 韓国語ページに初めて来たとき、ブラウザの言語が対応言語ならその言語版へ移ります。翻訳版のアドレスで来た場合はそのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語ですぐ開きます。
- 言語版のファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/creature_math_04_virus/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/creature_math_04_virus/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/creature_math_04_virus/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/creature_math_04_virus/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/creature_math_04_virus/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/creature_math_04_virus/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/creature_math_04_virus/index.vi.html) |
<!-- /i18n:langtable -->

## ウイルスボットの中の数学（解説7章）

| 章 | エンジン内の名前 | する仕事 | 数学 |
|---|---|---|---|
| 1 | `icosahedron()` | 頂点 (0, ±1, ±φ) 12個で殻の骨組み | 正二十面体、黄金比、オイラーの公式 |
| 2 | `geodesic()`, `freq` | 面を n マスずつ分けて球の表面へ押し出す → 点 10n² + 2 個 | 測地線分割、単位ベクトル |
| 3 | `spiral()`, `angle` | 137.5°ずつ回してスパイクを均等に刺す | 黄金角、フィボナッチ球 |
| 4 | `D` | 場面ごとに √(2·D·dt) ずつランダムにさまよう | ランダムウォーク、√n の法則 |
| 5 | `td` | 複製の間隔ごとに倍 (r = ln2 ÷ 間隔) | 指数的増加、対数 |
| 6 | `K`, `logistic` | 皿が埋まるほど複製が遅くなる r·(1 − N/K) | ロジスティック成長 |
| 7 | （解説7章の実験） | さまよい + 複製 → 速さ 2√(rD) で広がるリング | 反応拡散（フィッシャー-KPP）、安定条件 |

## 直接開いて見る

```bash
python3 -m http.server 8000
# 브라우저에서 http://localhost:8000/
```

遊び場のアドレスの後ろに値を付けて、あらかじめ設定できます: `playground.html?angle=120`、`playground.html?wide=1&td=1&logistic=0`。

## 構成

1. エンジン + 3D遊び場 — `js/virus-core.js`（計算だけ）、`js/virus-render.js`（Three.js で文字の点を描画）、`playground.html`
2. 解説7章 `ch01.html` ～ `ch07.html` — 場面の会話 → なぜ/助手の式 → ダイアグラム → 実験アニメーション（`js/anim/`） → 日常・現場・限界 → Pythonコード（折りたたみ）と実際の出力 → コードを作るプロンプトとAI判断コーナー → 確認問題3つ
3. 最後の章の実践練習場 `practice/` — 殻の設計室 · 培養室 · 広がり観察室、ミッション9つ
4. 授業資料 — `worksheet/ch01~07.html` 印刷用の活動シート、`python/notebooks/` Colab ノートブック、`python/check_ai.py` AIコード検査機
5. 知識索引・データ束 `data/ontology.json`（概念・関係・書誌）、ページビルド `python3 build/build.py`
6. 画像 — `img/jobs/gpt_jobs_r1.jsonl`（GPT画像リクエスト一覧：設定シート・ピクセル表紙・場面4枚）。研究室共通の表現基準に従います。

Three.js r187（MIT）を `js/vendor/three/` に同梱し、インターネット接続なしでも開けます。

シリーズ: [01 クラゲ](https://github.com/adminmrobo/creature_math_01_jellyfish) · 02 スライム · 03 アメーバ · **04 ウイルス**

---

<a id="uz"></a>

# creature_math_04_virus · Virus matematikasi laboratoriyasi

> Raqamlar va A·C·G·U harflaridan yasalgan virus botining sun'iy modeli sinov likopchasi ustida adashadi, koʻpayadi va dumaloq boʻlib tarqaladi. Qobiq shaklidan tarqalish tezligigacha — ichidagi yetti matematik gʻoyani qiymatlarni oʻzgartirib tekshiradigan laboratoriya materiali.

Muallif — Ahn Sangsun (M-Robo kompaniyasi rahbari) · Ahn Sangsun

Sayt: https://adminmrobo.github.io/creature_math_04_virus/index.uz.html

![3D oʻyin maydoni: bitta virus boti](img/preview_zoom.webp)

**Eslatma**: virus boti matematikani koʻrsatish uchun yaratilgan sun'iy bot. Bu haqiqiy patogenning shakli, koʻpayishi yoki tarqalishini bashorat qiladigan model emas va epidemiyaga qarshi kurash yoki tibbiy qarorlar uchun asos boʻla olmaydi.

## Til

Bu seriya koreyscha asl nusxa va 6 ta chet tilidagi variantda koʻriladi.

- Tanlash usuli: sahifaning yuqori menyusidagi 🌐 til tanlash katagi yoki pastki oʻng burchakdagi 🌐 banner orqali tanlang. Tanlangan til brauzerda saqlanadi.
- Avtomatik oʻtish: koreyscha sahifaga birinchi kirganingizda, brauzer tili qoʻllab-quvvatlanadigan boʻlsa, oʻsha tildagi variantga oʻtiladi. Tarjima manzili orqali kirilsa, shu holicha ochiladi.
- Manzil oxiriga `?lang=en` kabi qoʻshsangiz, oʻsha tilda toʻgʻridan-toʻgʻri ochiladi.
- Til fayllari `nom.tilkodi.html` shaklida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Ochish |
|---|---|---|
| 한국어 | `index.html` | [Ochish](https://adminmrobo.github.io/creature_math_04_virus/index.html) |
| English | `index.en.html` | [Ochish](https://adminmrobo.github.io/creature_math_04_virus/index.en.html) |
| 中文 | `index.zh.html` | [Ochish](https://adminmrobo.github.io/creature_math_04_virus/index.zh.html) |
| 日本語 | `index.ja.html` | [Ochish](https://adminmrobo.github.io/creature_math_04_virus/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Ochish](https://adminmrobo.github.io/creature_math_04_virus/index.uz.html) |
| Русский | `index.ru.html` | [Ochish](https://adminmrobo.github.io/creature_math_04_virus/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Ochish](https://adminmrobo.github.io/creature_math_04_virus/index.vi.html) |
<!-- /i18n:langtable -->

## Virus botidagi matematika (7 ta sharh bobi)

| Bob | Dvigatel nomi | Vazifasi | Matematika |
|---|---|---|---|
| 1 | `icosahedron()` | 12 ta uch (0, ±1, ±φ) qobiq skeleti | Ikosaedr, oltin nisbat, Eyler formulasi |
| 2 | `geodesic()`, `freq` | Yuzlarni n katakka boʻlib, sferaga itarish → 10n² + 2 nuqta | Geodezik boʻlinish, birlik vektorlar |
| 3 | `spiral()`, `angle` | Tikanlarni har 137.5° burib, teng qadash | Oltin burchak, Fibonachchi sferasi |
| 4 | `D` | Har kadrda √(2·D·dt) tasodifiy adashish | Tasodifiy yurish, √n qonuni |
| 5 | `td` | Har nusxalash oraligʻida ikki barobar (r = ln2 ÷ oraliq) | Eksponensial oʻsish, logarifm |
| 6 | `K`, `logistic` | Likopcha toʻlgani sari koʻpayish sekinlashadi r·(1 − N/K) | Logistik oʻsish |
| 7 | (7-bob tajribasi) | Adashish + koʻpayish → 2√(rD) tezlikda kengayadigan halqa | Reaksiya-diffuziya (Fisher-KPP), barqarorlik sharti |

## Toʻgʻridan-toʻgʻri ochish

```bash
python3 -m http.server 8000
# 브라우저에서 http://localhost:8000/
```

Oʻyin maydoni manzili oxiriga qiymat qoʻshib oldindan belgilash mumkin: `playground.html?angle=120`, `playground.html?wide=1&td=1&logistic=0`.

## Tarkib

1. Dvigatel + 3D oʻyin maydoni — `js/virus-core.js` (faqat hisob), `js/virus-render.js` (Three.js bilan harflar nuqtalarini chizish), `playground.html`
2. 7 ta sharh bobi `ch01.html` ~ `ch07.html` — vaziyat suhbati → nega/yordamchi formulasi → diagramma → tajriba animatsiyasi (`js/anim/`) → kundalik/dala/chegaralar → Python kodi (yashirilgan) va haqiqiy chiqish → kodni yaratish prompti va AI hukm burchagi → 3 ta tekshiruv savoli
3. Oxirgi bob amaliy mashq maydoni `practice/` — qobiq loyihalash xonasi · ekish xonasi · tarqalishni kuzatish xonasi, 9 ta topshiriq
4. Dars materiallari — `worksheet/ch01~07.html` chop etiladigan ish varaqlari, `python/notebooks/` Colab daftarlari, `python/check_ai.py` AI kod tekshiruvchisi
5. Bilimlar indeksi va toʻplam `data/ontology.json` (tushunchalar, bogʻlanishlar, adabiyot), sahifa yigʻish `python3 build/build.py`
6. Rasmlar — `img/jobs/gpt_jobs_r1.jsonl` (GPT rasm soʻrovlari roʻyxati: sozlama varaqlari, piksel muqova, 4 ta sahna). Laboratoriyaning umumiy tasvir mezonlariga amal qilinadi.

Three.js r187 (MIT) `js/vendor/three/` ichiga qoʻshib joylangan, internetsiz ham ochiladi.

Seriya: [01 Medúza](https://github.com/adminmrobo/creature_math_01_jellyfish) · 02 Slaym · 03 Ameba · **04 Virus**

---

<a id="ru"></a>

# creature_math_04_virus · Лаборатория вирусной математики

> Виртуальный вирусный бот, собранный из цифр и букв A·C·G·U, блуждает по чашке, размножается и расползается кругом. Это лабораторный материал: от формы оболочки до скорости распространения вы проверяете семь математических идей, меняя значения.

Текст · Ahn Sangsun (генеральный директор M-Robo) · Ahn Sangsun

Сайт: https://adminmrobo.github.io/creature_math_04_virus/index.ru.html

![3D-площадка: один вирусный бот](img/preview_zoom.webp)

**Внимание**: вирусный бот — вымышленный персонаж, созданный для показа математики. Это не модель формы, размножения или распространения реальных патогенов и не может служить основанием для мер по защите от инфекций или медицинских решений.

## Языки

Этот цикл доступен на корейском оригинале и на шести иностранных языках.

- Как выбрать: в верхнем меню выберите поле 🌐 Язык или баннер 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автопереход: при первом открытии корейской страницы, если язык браузера поддерживается, откроется его версия. Если вы зашли по адресу перевода, страница открывается как есть.
- Чтобы открыть сразу на нужном языке, добавьте к адресу `?lang=en` (или другой код).
- Файлы переводов называются `имя.код_языка.html`.

<!-- i18n:langtable -->
| Языки | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/creature_math_04_virus/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/creature_math_04_virus/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/creature_math_04_virus/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/creature_math_04_virus/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/creature_math_04_virus/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/creature_math_04_virus/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/creature_math_04_virus/index.vi.html) |
<!-- /i18n:langtable -->

## Математика внутри вирусного бота (7 глав разбора)

| Глава | Имя в движке | Что делает | Математика |
|---|---|---|---|
| 1 | `icosahedron()` | 12 вершин (0, ±1, ±φ) — каркас оболочки | Икосаэдр, золотое сечение, формула Эйлера |
| 2 | `geodesic()`, `freq` | Делим грани на n клеток и выталкиваем на сферу → 10n² + 2 точек | Геодезическое деление, единичные векторы |
| 3 | `spiral()`, `angle` | Поворот на 137,5° и равномерная посадка шипов | Золотой угол, числа Фибоначчи на сфере |
| 4 | `D` | В каждом кадре случайный сдвиг на √(2·D·dt) | Случайное блуждание, закон √n |
| 5 | `td` | Удвоение каждый интервал деления (r = ln2 ÷ интервал) | Экспоненциальный рост, логарифмы |
| 6 | `K`, `logistic` | Чем заполненнее чашка, тем медленнее деление r·(1 − N/K) | Логистический рост |
| 7 | (опыт из главы 7) | Блуждание + деление → кольцо, расползающееся со скоростью 2√(rD) | Реакция-диффузия (Фишер-КПП), условие устойчивости |

## Открыть самостоятельно

```bash
python3 -m http.server 8000
# 브라우저에서 http://localhost:8000/
```

К адресу площадки можно добавить значения заранее: `playground.html?angle=120`, `playground.html?wide=1&td=1&logistic=0`.

## Состав

1. Движок + 3D-площадка — `js/virus-core.js` (только расчёты), `js/virus-render.js` (рисует точки букв через Three.js), `playground.html`
2. Семь глав разбора `ch01.html` ~ `ch07.html` — диалог в ситуации → почему и формулы → схема → анимация опыта (`js/anim/`) → бытовые примеры, поле, ограничения → код на Python (сворачивается) с реальным выводом → промпт для написания кода и уголок суждения ИИ → 3 контрольных вопроса
3. Последняя глава — практическая мастерская `practice/`: мастерская оболочки · инкубатор · наблюдение за расползанием, 9 заданий
4. Материалы для занятий — `worksheet/ch01~07.html` рабочие листы для печати, `python/notebooks/` блокноты Colab, `python/check_ai.py` проверка кода ИИ
5. Индекс знаний и пакет данных `data/ontology.json` (понятия, связи, библиография), сборка страниц `python3 build/build.py`
6. Иллюстрации — `img/jobs/gpt_jobs_r1.jsonl` (список заданий для GPT-изображений: таблица настроек, пиксельная обложка, 4 сцены). Следуем общим требованиям лаборатории по уровню детализации.

Three.js r187 (MIT) включён в `js/vendor/three/`, поэтому открывается и без интернета.

Серия: [01 Медуза](https://github.com/adminmrobo/creature_math_01_jellyfish) · 02 Слайм · 03 Амёба · **04 Вирус**

---

<a id="vi"></a>

# creature_math_04_virus · Phòng thí nghiệm Toán học Virus

> Bot virus giả định làm từ số và các chữ A·C·G·U lang thang, nhân bản và lan thành vòng tròn trên đĩa thí nghiệm. Đây là nội dung phòng thí nghiệm để xem và thử các giá trị toán học bên trong, từ hình dạng vỏ đến tốc độ lan.

Bài viết · Ahn Sangsun (Giám đốc điều hành M-Robo) · Ahn Sangsun

Trang: https://adminmrobo.github.io/creature_math_04_virus/index.vi.html

![Sân chơi 3D: một con bot virus](img/preview_zoom.webp)

**Lưu ý**: Bot virus là nhân vật giả định để minh họa toán học. Đây không phải mô hình dự đoán hình dạng, sự nhân lên hay lan truyền của mầm bệnh thật, và không được dùng làm căn cứ cho phòng chống dịch hay quyết định y tế.

## Ngôn ngữ

Loạt bài này có bản gốc tiếng Hàn và 6 bản ngoại ngữ.

- Cách chọn: chọn ở hộp 🌐 Ngôn ngữ trên thanh menu đầu trang hoặc biểu ngữ 🌐 phía dưới bên phải. Ngôn ngữ đã chọn được trình duyệt ghi nhớ.
- Tự chuyển: khi vào trang tiếng Hàn lần đầu, nếu ngôn ngữ trình duyệt là ngôn ngữ được hỗ trợ thì chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng bản đó.
- Thêm `?lang=en` vào cuối địa chỉ để mở thẳng ngôn ngữ đó.
- Tệp bản ngôn ngữ có dạng `tên.mãngôn ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem trực tiếp |
|---|---|---|
| 한국어 | `index.html` | [Xem trực tiếp](https://adminmrobo.github.io/creature_math_04_virus/index.html) |
| English | `index.en.html` | [Xem trực tiếp](https://adminmrobo.github.io/creature_math_04_virus/index.en.html) |
| 中文 | `index.zh.html` | [Xem trực tiếp](https://adminmrobo.github.io/creature_math_04_virus/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem trực tiếp](https://adminmrobo.github.io/creature_math_04_virus/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem trực tiếp](https://adminmrobo.github.io/creature_math_04_virus/index.uz.html) |
| Русский | `index.ru.html` | [Xem trực tiếp](https://adminmrobo.github.io/creature_math_04_virus/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem trực tiếp](https://adminmrobo.github.io/creature_math_04_virus/index.vi.html) |
<!-- /i18n:langtable -->

## Toán học trong bot virus (7 chương giải thích)

| Chương | Tên trong động cơ | Việc làm | Toán học |
|---|---|---|---|
| 1 | `icosahedron()` | 12 đỉnh (0, ±1, ±φ) làm khung vỏ | Icosahedron, tỉ lệ vàng, công thức Euler |
| 2 | `geodesic()`, `freq` | Chia lưới từng mặt rồi đẩy ra mặt cầu → 10n² + 2 điểm | Chia lưới geodesic, vector đơn vị |
| 3 | `spiral()`, `angle` | Xoay 137,5° để cắm gai đều | Góc vàng, cầu Fibonacci |
| 4 | `D` | Lang thang ngẫu nhiên mỗi khung cảnh √(2·D·dt) | Bước ngẫu nhiên, quy luật √n |
| 5 | `td` | Nhân đôi mỗi khoảng nhân bản (r = ln2 ÷ khoảng) | Tăng trưởng mũ, logarit |
| 6 | `K`, `logistic` | Đĩa càng chật càng chậm r·(1 − N/K) | Tăng trưởng logistic |
| 7 | (Thí nghiệm chương 7) | Lang thang + nhân bản → vòng lan với tốc độ 2√(rD) | Phản ứng-khuếch tán (Fisher-KPP), điều kiện ổn định |

## Mở trực tiếp

```bash
python3 -m http.server 8000
# 브라우저에서 http://localhost:8000/
```

Có thể đặt sẵn giá trị bằng cách thêm vào sau địa chỉ sân chơi: `playground.html?angle=120`, `playground.html?wide=1&td=1&logistic=0`.

## Cấu trúc

1. Động cơ + sân chơi 3D — `js/virus-core.js` (chỉ tính toán), `js/virus-render.js` (vẽ điểm chữ bằng Three.js), `playground.html`
2. 7 chương giải thích `ch01.html` ~ `ch07.html` — hội thoại tình huống → lý do/công thức của trợ lý → sơ đồ → hoạt ảnh thí nghiệm (`js/anim/`) → đời sống/hiện trường/giới hạn → mã Python (gập lại) và kết quả thật → góc lời nhắc tạo mã và phán đoán AI → 3 câu hỏi kiểm tra
3. Phòng luyện tập thực hành ở chương cuối `practice/` — phòng thiết kế vỏ · phòng nuôi cấy · phòng quan sát lan truyền, 9 nhiệm vụ
4. Tài liệu lớp học — `worksheet/ch01~07.html` phiếu hoạt động in được, sổ tay Colab `python/notebooks/`, công cụ kiểm tra mã AI `python/check_ai.py`
5. Chỉ mục tri thức và gói dữ liệu `data/ontology.json` (khái niệm·quan hệ·thư mục), xây trang `python3 build/build.py`
6. Hình ảnh — `img/jobs/gpt_jobs_r1.jsonl` (danh sách yêu cầu ảnh GPT: bảng thiết lập·bìa pixel·4 cảnh). Tuân theo tiêu chuẩn mức độ chung của phòng thí nghiệm.

Three.js r187 (MIT) được đặt kèm trong `js/vendor/three/` nên mở được cả khi không có Internet.

Loạt bài: [01 Sứa](https://github.com/adminmrobo/creature_math_01_jellyfish) · 02 Slime · 03 Amip · **04 Virus**
