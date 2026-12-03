# 付録A: チェッカーの使い方
from checker import check

# p -> p の証明（5行）
proof = [
    "(p -> ((p -> p) -> p))"
    " -> ((p -> (p -> p)) -> (p -> p))",
    "p -> ((p -> p) -> p)",
    "(p -> (p -> p)) -> (p -> p)",
    "p -> (p -> p)",
    "p -> p",
]
ok, rep = check(proof)
print(ok)
print("\n".join(rep))

# 理論 {p, p -> q} から q を証明する
ok, rep = check(["p", "p -> q", "q"],
                theory=["p", "p -> q"])
print(ok)
print("\n".join(rep))

# 間違った証明は止まって「不正」と言う
ok, rep = check(["p -> q", "q"])
print(ok)
print("\n".join(rep))

# ---- 実行結果 ----
# True
# 1: ((p -> ((p -> p) -> p)) -> ((p -> (p -> p)) -> (p -> p)))  [A2]
# 2: (p -> ((p -> p) -> p))  [A1]
# 3: ((p -> (p -> p)) -> (p -> p))  [MP 2,1]
# 4: (p -> (p -> p))  [A1]
# 5: (p -> p)  [MP 4,3]
# True
# 1: p  [理論の公理]
# 2: (p -> q)  [理論の公理]
# 3: q  [MP 1,2]
# False
# 1: (p -> q)  <-- 不正
