# =====================================================================
#  10 실습 · 시각화 리포트 (fig, ax 방식)
# =====================================================================
#  데이터: data/18_열처리.csv  (라인, 소입로온도, 제어출력, 건조출력, 세정기, CP값, 판정)
#  ★ 칸(ax)에서는 set_ 가 붙습니다:  plt.title → ax.set_title,  plt.xlabel → ax.set_xlabel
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

df = pd.read_csv(dp("18_열처리.csv"), encoding="utf-8-sig")
NUM = ["소입로온도", "제어출력", "건조출력", "세정기", "CP값"]
lines = ["주간", "야간", "특근"]

# =====================================================================
# 문제 1. bins 가 바꾸는 그림
# =====================================================================
# [문제] fig, axes = plt.subplots(1, 3) 로 소입로온도 히스토그램을 bins 8 / 10 / 24 로 나란히 그려
#        "10_1_bins.png" 로 저장하세요. 각 bins 에서 개수가 0 인 칸이 몇 개인지 출력하세요.
# [힌트] for ax, b in zip(axes, [8, 10, 24]):  /  np.histogram(값, bins=b) 는 그림 없이 (counts, edges) 를 줍니다
# [예상 결과]
#   bins=8: 0개인 칸 0개
#   bins=10: 0개인 칸 0개
#   bins=24: 0개인 칸 4개
print("\n[문제 1]")
temp = df["소입로온도"]
fig, axes = plt.subplots(1, 3, figsize=(13, 4))
for ax, b in zip(axes, [8, 10, 24]):
    ax.hist(temp, bins=b, edgecolor="white")
    ax.set_title(f"bins={b}")
    counts, _ = np.histogram(temp, bins=b)
    print(f"bins={b}: 0개인 칸 {int((counts == 0).sum())}개")
fig.tight_layout()
fig.savefig(os.path.join(OUT, "10_1_bins.png"))
plt.close(fig)

# =====================================================================
# 문제 2. 박스플롯으로 라인 비교
# =====================================================================
# [문제] 라인(주간·야간·특근)별 세정기 값을 박스플롯으로 그려 "10_2_박스.png" 로 저장하고,
#        라인별 중앙값·평균(소수 2자리)을 출력하세요.
# [힌트] data = [df.loc[df["라인"] == n, "세정기"] for n in lines],  ax.boxplot(data),  ax.set_xticks([1, 2, 3], lines)
# [예상 결과]
#       median   mean
#   라인
#   주간   67.25  67.03
#   야간   66.40  66.28
#   특근   66.95  67.63
print("\n[문제 2]")
data = [df.loc[df["라인"] == n, "세정기"] for n in lines]
fig, ax = plt.subplots(figsize=(6, 4))
ax.boxplot(data)
ax.set_xticks([1, 2, 3], lines)
ax.set_title("라인별 세정기")
fig.savefig(os.path.join(OUT, "10_2_박스.png"))
plt.close(fig)
print(df.groupby("라인")["세정기"].agg(["median", "mean"]).reindex(lines).round(2))

# =====================================================================
# 문제 3. 상관 히트맵
# =====================================================================
# [문제] NUM 열의 상관 행렬을 히트맵으로 그려(vmin=-1, vmax=1) "10_3_히트맵.png" 로 저장하고,
#        자기 자신을 뺀 쌍 중 |상관|이 가장 큰 쌍과 값을 출력하세요.
# [힌트] cm = df[NUM].corr(),  ax.imshow(cm.values, cmap="coolwarm", vmin=-1, vmax=1),  이중 for 로 i < j 만
# [예상 결과]
#   가장 강한 쌍: 소입로온도 - 제어출력 (-0.736)
print("\n[문제 3]")
cm = df[NUM].corr()
fig, ax = plt.subplots(figsize=(6, 5))
im = ax.imshow(cm.values, cmap="coolwarm", vmin=-1, vmax=1)
ax.set_xticks(range(len(NUM)), NUM, rotation=30)
ax.set_yticks(range(len(NUM)), NUM)
fig.colorbar(im, ax=ax)
fig.tight_layout()
fig.savefig(os.path.join(OUT, "10_3_히트맵.png"))
plt.close(fig)
best = ("", "", 0.0)
for i in range(len(NUM)):
    for j in range(i + 1, len(NUM)):
        r = cm.iloc[i, j]
        if abs(r) > abs(best[2]):
            best = (NUM[i], NUM[j], r)
print(f"가장 강한 쌍: {best[0]} - {best[1]} ({best[2]:+.3f})")

# =====================================================================
# 문제 4. 판정별 비교
# =====================================================================
# [문제] 판정(정상/이상)별 줄 수와 소입로온도의 평균·표준편차·최소·최대를 출력하세요. (소수 2자리)
# [힌트] df.groupby("판정")["소입로온도"].agg(["count", "mean", "std", "min", "max"])
# [예상 결과]
#       count    mean   std    min    max
#   판정
#   이상     12  856.88  6.91  851.4  869.3
#   정상    285  859.53  1.42  855.3  865.4
print("\n[문제 4]")
print(df.groupby("판정")["소입로온도"].agg(["count", "mean", "std", "min", "max"]).round(2))

# =====================================================================
# 문제 5. 2×2 리포트 한 장
# =====================================================================
# [문제] plt.subplots(2, 2) 로 ① 소입로온도 히스토그램 ② 라인별 줄 수 막대
#        ③ 제어출력-건조출력 산점도 ④ 판정별 CP값 박스플롯 을 그리고
#        전체 제목을 달아 "10_5_리포트.png" 로 저장하세요. 저장 여부를 출력하세요.
# [힌트] axes[0, 0], axes[0, 1], axes[1, 0], axes[1, 1],  fig.suptitle(),  fig.tight_layout()
# [예상 결과]
#   저장됨: True
print("\n[문제 5]")
fig, axes = plt.subplots(2, 2, figsize=(11, 8))
axes[0, 0].hist(df["소입로온도"], bins=10, edgecolor="white")
axes[0, 0].set_title("① 소입로온도 분포")
cnt = df["라인"].value_counts().reindex(lines)
axes[0, 1].bar(cnt.index, cnt.values)
axes[0, 1].set_title("② 라인별 줄 수")
axes[1, 0].scatter(df["제어출력"], df["건조출력"], alpha=0.4)
axes[1, 0].set_title("③ 제어출력-건조출력")
axes[1, 1].boxplot([df.loc[df["판정"] == "정상", "CP값"], df.loc[df["판정"] == "이상", "CP값"]])
axes[1, 1].set_xticks([1, 2], ["정상", "이상"])
axes[1, 1].set_title("④ 판정별 CP값")
fig.suptitle("열처리 공정 리포트")
fig.tight_layout()
path = os.path.join(OUT, "10_5_리포트.png")
fig.savefig(path, dpi=120)
plt.close(fig)
print("저장됨:", os.path.exists(path))
