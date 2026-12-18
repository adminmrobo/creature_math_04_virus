# -*- coding: utf-8 -*-
"""AI가 만든 코드 검사기 — 장 페이지의 프롬프트로 AI가 만든 코드를 실행해, 출력 숫자가 기준값과 맞는지 확인합니다.

사용법:
    python check_ai.py ch03 ai_pulse.py

- AI 코드를 따로 만든 빈 폴더에서 실행하고(최대 120초), 화면에 찍힌 숫자를 모읍니다.
- 기준값(이 저장소의 python/ch0N_*.py가 낸 값)이 출력에 있는지 허용 오차 안에서 찾습니다.
- '흔한 실수 신호'에 해당하는 숫자가 보이면 따로 알려 줍니다.
- 결과는 판정을 돕는 참고입니다. 출력 형식이 다르면 숫자를 못 찾을 수 있으니, 이상하면 출력을 직접 읽어 보세요.
"""
import os, re, shutil, subprocess, sys, tempfile

# 장별 기준값: (설명, 값, 허용 오차)
EXPECT = {
    "ch01": [("황금비", 1.618, 0.001), ("모서리 수", 30, 0), ("오일러 V − E + F", 2, 0), ("(0, 1, φ)까지 거리", 1.902, 0.002), ("반지름 1로 줄인 z", 0.851, 0.002)],
    "ch02": [("n=3 점 수", 92, 0), ("n=5 점 수", 252, 0), ("n=6 점 수", 362, 0), ("평평한 면 가운데 거리", 0.795, 0.002)],
    "ch03": [("황금각", 137.508, 0.01), ("3번째 각도", 52.5, 0.1), ("황금각 고른 정도 (N=60)", 0.933, 0.003), ("120° 고른 정도", 0.760, 0.003)],
    "ch04": [("100걸음 이론", 10.0, 0.01), ("100걸음 실제", 10.0, 0.5), ("400걸음 이론", 20.0, 0.01)],
    "ch05": [("180분 뒤", 512, 0), ("200분 뒤", 1024, 0), ("log2(1,000,000)", 19.93, 0.01), ("성장률 r", 0.0347, 0.0002)],
    "ch06": [("첫 결과", 14.95, 0.01), ("N=500 증가량", 125, 0.01), ("20번 뒤", 997.0, 0.2), ("한계 없이 20번 뒤", 33253, 2)],
    "ch07": [("이론 속도", 2.0, 0.001), ("측정 속도 (칸 간격 1)", 1.7, 0.05), ("안정 조건", 0.25, 0.001)],
}
# 흔한 실수 신호: (설명, 판정 함수(숫자 목록) → 참이면 경고)
FLAGS = {
    "ch01": [("모서리가 60개로 나옴 → 한 모서리를 두 번 셌을 수 있음", lambda xs: 60 in xs)],
    "ch02": [("n=3에서 점이 200개 근처 → 모서리에서 겹치는 점을 합치지 않았을 수 있음", lambda xs: any(x in (180, 200) for x in xs) and 92 not in xs)],
    "ch03": [("황금각이 2.4(라디안)로만 나옴 → 도와 라디안을 섞었을 수 있음", lambda xs: any(abs(x - 2.4) < 0.01 for x in xs) and not any(abs(x - 137.5) < 0.1 for x in xs))],
    "ch04": [("100걸음 결과가 약 8.9 → 거리를 제곱하지 않고 평균 냈을 수 있음", lambda xs: any(abs(x - 8.9) < 0.3 for x in xs)),
             ("100걸음 결과가 약 14.1 → x, y를 따로 ±1씩 움직여 걸음 길이가 √2일 수 있음", lambda xs: any(abs(x - 14.1) < 0.4 for x in xs))],
    "ch05": [("180분 결과가 18 → 지수 대신 곱셈을 썼을 수 있음", lambda xs: 18 in xs and 512 not in xs),
             ("e^(r×180)이 8,103 → 성장률을 1/20로 썼을 수 있음", lambda xs: any(abs(x - 8103) < 2 for x in xs))],
    "ch06": [("첫 결과가 14.95가 아님 → (1 − N/K) 대신 다른 식을 썼을 수 있음", lambda xs: not any(abs(x - 14.95) < 0.01 for x in xs))],
    "ch07": [("값이 1을 크게 넘음 → dt가 안정 조건을 넘었거나 4u를 빼지 않았을 수 있음", lambda xs: any(x > 1e3 for x in xs))],
}

def numbers(text):
    return [float(m) for m in re.findall(r"-?\d+(?:\.\d+)?", text.replace(",", ""))]

def main():
    if len(sys.argv) != 3 or sys.argv[1] not in EXPECT:
        print(__doc__); print("장 이름:", ", ".join(EXPECT)); sys.exit(1)
    ch, code = sys.argv[1], os.path.abspath(sys.argv[2])
    d = tempfile.mkdtemp(); shutil.copy(code, d)
    try:
        r = subprocess.run([sys.executable, os.path.basename(code)], cwd=d, capture_output=True, text=True, timeout=120)
    except subprocess.TimeoutExpired:
        print("✗ 120초 안에 끝나지 않았습니다. 그래프 창(plt.show)을 띄우는 코드라면 닫거나 저장만 하게 바꿔 보세요."); sys.exit(2)
    out = r.stdout
    print("── AI 코드 출력 ──────────────"); print(out.strip() or "(출력 없음)")
    if r.returncode:
        print("── 오류 ──"); print(r.stderr.strip()[-800:])
    xs = numbers(out)
    print("── 기준값 대조 ──────────────")
    ok = 0
    for label, val, tol in EXPECT[ch]:
        hit = any(abs(x - val) <= tol + 1e-12 for x in xs)
        ok += hit
        print(f"{'✓' if hit else '✗'} {label}: 기준 {val}" + ("" if hit else "  ← 출력에서 찾지 못함"))
    for label, f in FLAGS.get(ch, []):
        if f(xs): print("⚠", label)
    print(f"── {ok}/{len(EXPECT[ch])} 일치 ──")
    print("숫자가 다르면 장 페이지의 'AI 판단 코너'에서 무엇을 빼먹었는지 찾아보세요.")

if __name__ == "__main__":
    main()
