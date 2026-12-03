# =====================================================================
#  03 실습 · NumPy 센서 데이터와 이상 탐지
# =====================================================================
#  데이터 ① data/11_hydraulic_cooler.csv  (빈 칸 있음 → genfromtxt)
#     cool 열 번호: 0 cycle  1 oil_temperature  2 vibration  3 cooling_efficiency  4 cooling_power  5 status
#  데이터 ② data/11_diecasting_series.csv  (빈 칸 없음)
#     ser 열 번호:  0 시점  1 사이클타임  2 실린더압력  3 주조압력  4 형체력
import os
import numpy as np
import pandas as pd


def dp(name):
    """data 폴더를 위로 올라가며 찾아 주는 도우미 (어디서 실행해도 OK)"""
    here = os.path.dirname(os.path.abspath(__file__))
    for up in range(4):
        p = os.path.join(here, *[".."] * up, "data", name)
        if os.path.exists(p):
            return p
    return os.path.join("data", name)

np.set_printoptions(suppress=True, precision=4)

cool = np.genfromtxt(dp("11_hydraulic_cooler.csv"), delimiter=",", skip_header=1, encoding="utf-8-sig")
ser = np.loadtxt(dp("11_diecasting_series.csv"), delimiter=",", skiprows=1, encoding="utf-8-sig")
cycle, oil, vib = cool[:, 0], cool[:, 1], cool[:, 2]
ct = ser[:, 1]   # 사이클타임

# =====================================================================
# 문제 1. 빈 칸(nan) 세기
# =====================================================================
# [문제] cool 의 열별 nan 개수와 전체 nan 개수를 출력하세요.
# [힌트] np.isnan(cool).sum(axis=0)   ← cool == np.nan 은 항상 False!
# [예상 결과]
#   열별: [0 0 6 0 0 0]
#   전체: 6
print("\n[문제 1]")
print("열별:", np.isnan(cool).sum(axis=0))
print("전체:", np.isnan(cool).sum())

# =====================================================================
# 문제 2. nan 함정
# =====================================================================
# [문제] vibration(vib)의 평균을 vib.mean() 과 np.nanmean(vib) 두 방법으로 출력하고,
#        nanmean 이 몇 개로 나눈 평균인지(nan 이 아닌 개수)도 출력하세요.
# [힌트] (~np.isnan(vib)).sum()
# [예상 결과]
#   vib.mean()   : nan
#   np.nanmean() : 0.566
#   나눈 개수    : 44
print("\n[문제 2]")
print("vib.mean()   :", vib.mean())
print("np.nanmean() :", round(float(np.nanmean(vib)), 4))
print("나눈 개수    :", (~np.isnan(vib)).sum())

# =====================================================================
# 문제 3. Z-score 로 이상 찾기
# =====================================================================
# [문제] oil_temperature(oil)를 표준화(z)하고, |z| > 2 인 cycle 번호를 출력하세요.
# [힌트] z = (oil - oil.mean()) / oil.std(),  np.abs(z) > 2,  cycle[조건]
# [예상 결과]
#   |z|>2 인 cycle: [47 48 49 50]
print("\n[문제 3]")
z = (oil - oil.mean()) / oil.std()
print("|z|>2 인 cycle:", cycle[np.abs(z) > 2].astype(int))

# =====================================================================
# 문제 4. IQR 로 이상 찾기
# =====================================================================
# [문제] 사이클타임(ct)의 Q1, Q3, IQR, 아래·위 경계를 출력하고, 경계 밖 시점과 값을 출력하세요.
# [힌트] q1, q3 = np.percentile(ct, [25, 75]);  경계 = q1 - 1.5*iqr, q3 + 1.5*iqr;  "또는"은 |
# [예상 결과]
#   Q1 20.9000 / Q3 36.0000 / IQR 15.1000 / 경계 -1.7500 ~ 58.6500
#   경계 밖 시점: [43 46 48 50]
#   경계 밖 값  : [ 652.3   91.2 1885.3 6170. ]
print("\n[문제 4]")
q1, q3 = np.percentile(ct, [25, 75])
iqr = q3 - q1
low, high = q1 - 1.5 * iqr, q3 + 1.5 * iqr
print(f"Q1 {q1:.4f} / Q3 {q3:.4f} / IQR {iqr:.4f} / 경계 {low:.4f} ~ {high:.4f}")
far = (ct < low) | (ct > high)
print("경계 밖 시점:", ser[far, 0].astype(int))
print("경계 밖 값  :", ct[far])

# =====================================================================
# 문제 5. 차분으로 급변 찾기
# =====================================================================
# [문제] oil 의 차분(np.diff)을 구해 가장 크게 오른 곳과 가장 크게 내린 곳의
#        cycle 번호(변화가 "도착한" cycle)와 변화량을 출력하세요.
# [힌트] gap = np.diff(oil)  (개수가 1 줄어듦),  gap.argmax(),  도착 cycle = cycle[자리 + 1]
# [예상 결과]
#   최대 상승: cycle 47 (+18.90)
#   최대 하락: cycle 5 (-0.10)
print("\n[문제 5]")
gap = np.diff(oil)
up, down = gap.argmax(), gap.argmin()
print(f"최대 상승: cycle {int(cycle[up + 1])} ({gap[up]:+.2f})")
print(f"최대 하락: cycle {int(cycle[down + 1])} ({gap[down]:+.2f})")
