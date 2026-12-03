# =====================================================================
#  04 실습 · Pandas 표 열기와 구조 보기
# =====================================================================
#  데이터: data/12_metro_compressor.csv            (지하철 공기압축기 로그)
#          data/12_metro_compressor_semicolon.csv  (같은 내용, 구분자가 ; )
#  ★ 문제 1 에서 만든 df 를 문제 2~5 가 그대로 씁니다.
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


# =====================================================================
# 문제 1. 읽고 바로 shape
# =====================================================================
# [문제] 12_metro_compressor.csv 를 df 로 읽고 shape 와 열 이름 리스트를 출력하세요.
# [힌트] pd.read_csv(dp("..."), encoding="utf-8-sig"),  df.shape,  list(df.columns)
# [예상 결과]
#   (200, 7)
#   ['측정시각', '압축압력', '배출압력', '저장압력', '오일온도', '모터전류', '가동상태']
print("\n[문제 1]")
df = pd.read_csv(dp("12_metro_compressor.csv"), encoding="utf-8-sig")
print(df.shape)
print(list(df.columns))

# =====================================================================
# 문제 2. 빈 칸 세기
# =====================================================================
# [문제] 열별 빈 칸 개수를 출력하고, 표 전체 빈 칸 수도 출력하세요.
# [힌트] df.isna().sum(),  .sum().sum()
# [예상 결과]
#   측정시각    0
#   압축압력    0
#   배출압력    0
#   저장압력    0
#   오일온도    1
#   모터전류    0
#   가동상태    0
#   dtype: int64
#   전체 빈 칸: 1
print("\n[문제 2]")
print(df.isna().sum())
print("전체 빈 칸:", int(df.isna().sum().sum()))

# =====================================================================
# 문제 3. 평균 vs 중앙값
# =====================================================================
# [문제] 모터전류의 평균과 중앙값을 소수 둘째 자리로 출력하고, 평균이 중앙값의 몇 배인지 출력하세요.
# [힌트] df["모터전류"].mean(),  .median()
# [예상 결과]
#   평균 2.06 / 중앙값 0.04 / 51.5배
print("\n[문제 3]")
m, md = df["모터전류"].mean(), df["모터전류"].median()
print(f"평균 {m:.2f} / 중앙값 {md:.2f} / {m / md:.1f}배")

# =====================================================================
# 문제 4. 글자 열은 센다
# =====================================================================
# [문제] 가동상태 값별 개수와 비율(%)을 출력하세요.
# [힌트] value_counts(),  value_counts(normalize=True) * 100
# [예상 결과]
#   가동상태
#   정지    104
#   가동     96
#   Name: count, dtype: int64
#   가동상태
#   정지    52.0
#   가동    48.0
#   Name: proportion, dtype: float64
print("\n[문제 4]")
print(df["가동상태"].value_counts())
print((df["가동상태"].value_counts(normalize=True) * 100).round(1))

# =====================================================================
# 문제 5. 구분자 함정
# =====================================================================
# [문제] 세미콜론 파일을 ① 그냥 읽었을 때와 ② sep=";" 로 읽었을 때의 shape 를 출력하고,
#        ②가 df 와 완전히 같은지 equals 로 확인하세요.
# [힌트] pd.read_csv(..., sep=";"),  a.equals(b)
# [예상 결과]
#   그냥 읽기: (200, 1) / sep=';': (200, 7)
#   df 와 같은가: True
print("\n[문제 5]")
wrong = pd.read_csv(dp("12_metro_compressor_semicolon.csv"), encoding="utf-8-sig")
right = pd.read_csv(dp("12_metro_compressor_semicolon.csv"), encoding="utf-8-sig", sep=";")
print("그냥 읽기:", wrong.shape, "/ sep=';':", right.shape)
print("df 와 같은가:", right.equals(df))
