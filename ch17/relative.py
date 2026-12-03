# 第17章: おもちゃの相対無矛盾性
# 理論 A = {p}、理論 B = A + {q}（q は新しい記号）
# g: B の証明を A の証明に書き換える関数
import sys
sys.path.append("../appA")
from checker import check

A = ["p"]
B = ["p", "q"]
# q を (p -> p) と読み替え、q を使った所に
# (p -> p) の 5 行の証明を差し込む
PP = [
    "(p -> ((p -> p) -> p))"
    " -> ((p -> (p -> p)) -> (p -> p))",
    "p -> ((p -> p) -> p)",
    "(p -> (p -> p)) -> (p -> p)",
    "p -> (p -> p)",
    "p -> p",
]

def g(proof):
    out = []
    for line in proof:
        t = line.replace("q", "(p -> p)")
        if line == "q":
            out += PP           # 公理 q の代わり
        else:
            out.append(t)
    return out

# B での証明の例: q -> (p -> q) などを経て p -> q
proof_B = ["q", "q -> (p -> q)", "p -> q"]
ok, _ = check(proof_B, theory=B)
print("B の証明として正しい:", ok)

proof_A = g(proof_B)
ok, rep = check(proof_A, theory=A)
print("書き換え後は A の証明:", ok)
print("\n".join(rep[-3:]))
# B から矛盾が証明できたなら、g で A の矛盾の
# 証明に書き換えられる。だから Con(A) -> Con(B)。

# ---- 実行結果 ----
# B の証明として正しい: True
# 書き換え後は A の証明: True
# 5: (p -> p)  [MP 4,3]
# 6: ((p -> p) -> (p -> (p -> p)))  [A1]
# 7: (p -> (p -> p))  [A1]
