# =====================================================================
#  05 실습 · Pandas 고르기 · 정렬 · 합치기
# =====================================================================
#  데이터: data/13_diecasting_shot.csv   (샷 로그 200줄)
#          data/13_diecasting_master.csv (설비 대장 5줄)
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

shot = pd.read_csv(dp("13_diecasting_shot.csv"), encoding="utf-8-sig")
master = pd.read_csv(dp("13_diecasting_master.csv"), encoding="utf-8-sig")

# =====================================================================
# 문제 1. loc 과 iloc 의 끝
# =====================================================================
# [문제] shot.loc[0:4] 와 shot.iloc[0:4] 의 줄 수를 각각 출력하세요. 왜 다를까요?
# [힌트] len(...)
# [예상 결과]
#   loc[0:4] : 5 줄 (끝 포함)
#   iloc[0:4]: 4 줄 (끝 제외)
print("\n[문제 1]")
print("loc[0:4] :", len(shot.loc[0:4]), "줄 (끝 포함)")
print("iloc[0:4]:", len(shot.iloc[0:4]), "줄 (끝 제외)")

# =====================================================================
# 문제 2. 조건 두 개로 거르기
# =====================================================================
# [문제] 형체력 > 300 이면서 품질등급이 "양품"이 아닌 줄 수를 출력하고,
#        그 줄들의 품질등급별 개수를 출력하세요.
# [힌트] (조건1) & (조건2)  ← 괄호 필수!   != "양품"
# [예상 결과]
#   줄 수: 24
#   품질등급
#   주의    16
#   불량     8
#   Name: count, dtype: int64
print("\n[문제 2]")
mask = (shot["형체력"] > 300) & (shot["품질등급"] != "양품")
print("줄 수:", mask.sum())
print(shot.loc[mask, "품질등급"].value_counts())

# =====================================================================
# 문제 3. isin 과 between
# =====================================================================
# [문제] ① 품질등급이 "불량" 또는 "주의"인 줄 수
#        ② 사이클타임이 20 이상 21 이하인 줄 수 를 출력하세요.
# [힌트] .isin([...]),  .between(20, 21)
# [예상 결과]
#   ① 불량/주의: 38
#   ② 사이클타임 20~21: 70
print("\n[문제 3]")
print("① 불량/주의:", shot["품질등급"].isin(["불량", "주의"]).sum())
print("② 사이클타임 20~21:", shot["사이클타임"].between(20, 21).sum())

# =====================================================================
# 문제 4. 정렬과 상위 N개
# =====================================================================
# [문제] 형체력이 큰 순서로 상위 5줄의 샷·설비ID·형체력을 출력하세요. (같은 값이면 먼저 나온 줄 우선)
# [힌트] sort_values("형체력", ascending=False, kind="stable").head(5)
# [예상 결과]
#     샷     설비ID   형체력
#   172 DIE-A-01 384.0
#   163 DIE-A-01 382.0
#   167 DIE-B-01 382.0
#   169 DIE-A-01 382.0
#   170 DIE-A-01 382.0
print("\n[문제 4]")
top = shot.sort_values("형체력", ascending=False, kind="stable").head(5)
print(top[["샷", "설비ID", "형체력"]].to_string(index=False))

# =====================================================================
# 문제 5. merge 와 줄 수 검산
# =====================================================================
# [문제] shot 에 master 를 설비ID 기준으로 how="left" 와 how="inner" 로 붙여 줄 수를 비교하고,
#        left 결과에서 형체력이 정격형체력을 넘는 줄 수를 출력하세요.
# [힌트] pd.merge(shot, master, on="설비ID", how="left")
# [예상 결과]
#   left: 200 줄 / inner: 185 줄
#   정격 초과: 74 줄
print("\n[문제 5]")
left = pd.merge(shot, master, on="설비ID", how="left")
inner = pd.merge(shot, master, on="설비ID", how="inner")
print("left:", len(left), "줄 / inner:", len(inner), "줄")
print("정격 초과:", (left["형체력"] > left["정격형체력"]).sum(), "줄")
