// 실험 화면 글자의 영어판 (영상 영어판에 쓰임: window.__LANG = 'en')
export const EN = {
  // 1장
  '도는 빠르기': 'Spin speed', '짚어 볼 꼭짓점 (1~12)': 'Pick a corner (1–12)', '황금 직사각형 3장 보기': 'Show the 3 golden rectangles', '면 칠하기': 'Shade the faces',
  '꼭짓점 12 · 모서리 30 · 면 20': '12 corners · 30 edges · 20 faces', '분홍 꼭짓점에 모이는 모서리: 5개': 'Edges meeting at the pink corner: 5',
  '세 직사각형 모두 긴 변 : 짧은 변 = 1.618 : 1': 'Every rectangle: long side : short side = 1.618 : 1',
  // 2장
  '한 변을 쪼갠 칸 수 n': 'Splits per edge, n', '구로 밀어내지 않기 (평평한 면 그대로)': "Don't push to the sphere (keep flat faces)",
  '모든 점이 거리 1 — 둥근 공': 'Every dot at distance 1 — a round ball', '주황 = 움푹 들어간 점 (면 가운데일수록 0.795까지)': 'orange = sunken dots (down to 0.795 at face centers)',
  // 3장
  '하나마다 도는 각도 (°)': 'Turn per spike (°)', '스파이크 개수': 'Number of spikes', '해바라기 씨앗 300개': '300 sunflower seeds',
  '(가장 가까운 이웃 거리:': '(nearest-neighbor distance:', ' 최솟값 ÷ 평균)': ' smallest ÷ average)',
  // 4장
  '한 걸음 길이': 'Step length', '1초에 걷는 걸음 수': 'Steps per second', '비교: 모두 똑바로 걷기': 'Compare: everyone walks straight',
  '멀어진 거리 (파랑 = 실제, 주황 = √n 법칙)': 'Distance (blue = actual, orange = √n rule)', '걸음 수 →': 'steps →',
  // 5장
  '복제 간격 (분)': 'Copy interval (min)', '세로축을 로그 눈금으로': 'Log scale on the vertical axis', '4,096마리까지만 그림': 'drawing up to 4,096 bots',
  '로그 눈금: 곧은 직선': 'Log scale: a straight line', '보통 눈금: 한참 바닥에 붙어 있다가 솟구침': 'Normal scale: flat for a long time, then shoots up',
  // 6장
  '한 번에 늘어나는 비율 r': 'Growth per round, r', '접시가 품는 최대 수 K': 'Dish capacity, K', '한계 빼기 (AI가 자주 하는 실수)': 'Drop the limit (a common AI mistake)',
  '봇 수 (복제 차례마다)': 'Bots (each copy round)', '차례 →': 'round →',
  // 7장
  '떠도는 세기 D': 'Wandering strength, D', '복제 빠르기 r': 'Copy rate, r', '한 번에 넘기는 시간 dt': 'Time per step, dt',
  '고리 반지름 (파랑 = 실제, 주황 = 2√(rD) 속도)': 'Ring radius (blue = actual, orange = speed 2√(rD))', '시간 →': 'time →',
  '← 화면을 옆으로 밀면 나머지가 보입니다 →': '← swipe sideways to see the rest →',
};
export const RULES = [
  [/^분홍 꼭짓점 = (.+)$/, 'pink corner = $1'],
  [/^가운데까지 거리 √\(1 \+ φ²\) = (.+)$/, 'distance to center √(1 + φ²) = $1'],
  [/^반지름 1로 줄이면 (.+)$/, 'scaled to radius 1: $1'],
  [/^점 10 × (\d+)² \+ 2 = ([\d,]+)개$/, 'dots 10 × $1² + 2 = $2'],
  [/^작은 삼각형 20 × (\d+)² = ([\d,]+)개$/, 'small triangles 20 × $1² = $2'],
  [/^모서리 30 × (\d+)² = ([\d,]+)개$/, 'edges 30 × $1² = $2'],
  [/^확인: (.+)$/, 'check: $1'],
  [/^가운데까지 거리: 가장 짧은 (.+) ~ 가장 긴 (.+)$/, 'distance to center: shortest $1 ~ longest $2'],
  [/^고른 정도 (.+)$/, 'evenness $1'],
  [/^황금각 = (.+)$/, 'golden angle = $1'],
  [/^주황 점선 = 반지름 (.+) × √(\d+)$/, 'orange dashes = radius $1 × √$2'],
  [/^(\d+)분 →$/, '$1 min →'],
  [/^접시: K = ([\d,]+)이면 1,500점이 가득$/, 'dish: full at 1,500 dots when K = $1'],
  [/^dt (.+) > 1 ÷ \(4D\) = (.+) → 계산이 터짐 \(분홍 칸\)$/, 'dt $1 > 1 ÷ (4D) = $2 → the math blows up (pink cells)'],
];
