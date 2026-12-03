# =====================================================================
#  09 실습 · 시각화 기초
# =====================================================================
#  데이터: data/17_열처리.csv  (측정시각, 배치, 온도, OP값, CP값, 상태)
#  그림은 이 파일 옆 outputs 폴더에 저장됩니다. (창을 띄우지 않고 저장만 합니다)
#  ★ 순서: 펴고(figure) → 그리고 → 달고(title/label) → 찍고(savefig) → 닫고(close)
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

import matplotlib.pyplot as plt

plt.rcParams["font.family"] = "Malgun Gothic"   # 한글 깨짐 방지 (윈도우 기본 글꼴)
plt.rcParams["axes.unicode_minus"] = False      # 마이너스 기호 깨짐 방지
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "outputs")
os.makedirs(OUT, exist_ok=True)                 # 그림 저장 폴더 (이미 있어도 OK)

df = pd.read_csv(dp("17_열처리.csv"), encoding="utf-8-sig")

# =====================================================================
# 문제 1. 선 그래프
# =====================================================================
# [문제] 로트A 의 측정시각(x)·온도(y) 선 그래프를 빨간 점선 + 동그라미 마커로 그리고,
#        제목·축 이름을 달아 "09_1_선.png" 로 저장하세요. 점 개수도 출력하세요.
# [힌트] a = df[df["배치"] == "로트A"],  plt.plot(x, y, color="red", linestyle="--", marker="o")
# [예상 결과]
#   점 개수: 15
print("\n[문제 1]")
a = df[df["배치"] == "로트A"]
plt.figure(figsize=(10, 4))
plt.plot(a["측정시각"], a["온도"], color="red", linestyle="--", marker="o")
plt.title("로트A 온도 변화")
plt.xlabel("측정시각")
plt.ylabel("온도(℃)")
plt.xticks(rotation=45)
plt.savefig(os.path.join(OUT, "09_1_선.png"))
plt.close()
print("점 개수:", len(a))

# =====================================================================
# 문제 2. 막대 그래프
# =====================================================================
# [문제] 배치별 평균 온도를 막대로 그리고, 막대 위에 값(소수 1자리)을 적어 "09_2_막대.png" 로 저장하세요.
#        평균값(소수 2자리)도 출력하세요.
# [힌트] m = df.groupby("배치")["온도"].mean(),  plt.bar(m.index, m.values),  plt.text(x, y, 글자, ha="center")
# [예상 결과]
#   배치
#   로트A    858.42
#   로트B    859.81
#   로트C    860.42
#   Name: 온도, dtype: float64
print("\n[문제 2]")
m = df.groupby("배치")["온도"].mean()
plt.figure(figsize=(6, 4))
plt.bar(m.index, m.values)
for name, value in m.items():
    plt.text(name, value, round(value, 1), ha="center", va="bottom")
plt.title("배치별 평균 온도")
plt.ylabel("온도(℃)")
plt.savefig(os.path.join(OUT, "09_2_막대.png"))
plt.close()
print(m.round(2))

# =====================================================================
# 문제 3. 히스토그램
# =====================================================================
# [문제] 온도 히스토그램(bins=8)을 그려 "09_3_히스토그램.png" 로 저장하고,
#        칸별 개수(counts)와 합계를 출력하세요.
# [힌트] counts, edges, _ = plt.hist(df["온도"], bins=8, edgecolor="white")
# [예상 결과]
#   칸별 개수: [1, 1, 2, 8, 21, 9, 1, 1] / 합계: 44
print("\n[문제 3]")
plt.figure(figsize=(6, 4))
counts, edges, _ = plt.hist(df["온도"], bins=8, edgecolor="white")
plt.title("온도 분포")
plt.xlabel("온도(℃)")
plt.ylabel("개수")
plt.savefig(os.path.join(OUT, "09_3_히스토그램.png"))
plt.close()
print("칸별 개수:", counts.astype(int).tolist(), "/ 합계:", int(counts.sum()))

# =====================================================================
# 문제 4. 산점도 + 기준선
# =====================================================================
# [문제] 온도(x)·OP값(y) 산점도를 그리고 OP값 90 에 빨간 기준선을 그어 "09_4_산점도.png" 로 저장하세요.
#        상관계수(소수 4자리)와 OP값 > 90 인 점 개수를 출력하세요.
# [힌트] plt.scatter(x, y, alpha=0.6),  plt.axhline(y=90, color="red", linestyle="--"),  .corr()
# [예상 결과]
#   상관계수: -0.7827
#   OP값 > 90: 10 개
print("\n[문제 4]")
plt.figure(figsize=(6, 4))
plt.scatter(df["온도"], df["OP값"], alpha=0.6)
plt.axhline(y=90, color="red", linestyle="--")
plt.title("온도와 OP값")
plt.xlabel("온도(℃)")
plt.ylabel("OP값")
plt.savefig(os.path.join(OUT, "09_4_산점도.png"))
plt.close()
print(f"상관계수: {df['온도'].corr(df['OP값']):+.4f}")
print("OP값 > 90:", int((df["OP값"] > 90).sum()), "개")

# =====================================================================
# 문제 5. subplot 으로 한 장에
# =====================================================================
# [문제] 1행 2열 그림에 왼쪽은 온도 히스토그램, 오른쪽은 온도-OP값 산점도를 그리고
#        전체 제목을 달아 "09_5_요약.png" 로 저장하세요. 저장된 파일이 있는지 출력하세요.
# [힌트] plt.subplot(1, 2, 1) ... plt.subplot(1, 2, 2) ...,  plt.suptitle(),  plt.tight_layout(),  os.path.exists()
# [예상 결과]
#   저장됨: True
print("\n[문제 5]")
plt.figure(figsize=(10, 4))
plt.subplot(1, 2, 1)
plt.hist(df["온도"], bins=8, edgecolor="white")
plt.title("온도 분포")
plt.subplot(1, 2, 2)
plt.scatter(df["온도"], df["OP값"], alpha=0.6)
plt.title("온도-OP값")
plt.suptitle("열처리 요약")
plt.tight_layout()
path = os.path.join(OUT, "09_5_요약.png")
plt.savefig(path)
plt.close()
print("저장됨:", os.path.exists(path))
