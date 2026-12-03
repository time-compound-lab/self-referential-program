# 第15章: D1〜D3 だけで  ~Box(bot) -> G  を導く
# 論理式: "G", "bot", ("~", A), ("->", A, B),
#         ("Box", A)  Box(A) は「A は証明できる」の略記
from itertools import product

def imp(a, b): return ("->", a, b)
def neg(a): return ("~", a)
def box(a): return ("Box", a)

def atoms(f, acc):
    # 命題論理から見て「中身の見えない」部分
    if f == "bot":
        return acc
    if isinstance(f, str) or f[0] == "Box":
        acc.add(f)
        return acc
    for g in f[1:]:
        atoms(g, acc)
    return acc

def value(f, v):
    if f == "bot":
        return False
    if isinstance(f, str) or f[0] == "Box":
        return v[f]
    if f[0] == "~":
        return not value(f[1], v)
    return (not value(f[1], v)) or value(f[2], v)

def follows(premises, f):
    # premises から f が命題論理だけで出るか（真理表）
    fs = list(premises) + [f]
    at = sorted(set().union(
        *(atoms(g, set()) for g in fs)), key=str)
    for bits in product([False, True],
                        repeat=len(at)):
        v = dict(zip(at, bits))
        if (all(value(p, v) for p in premises)
                and not value(f, v)):
            return False
    return True

def check(steps):
    done = []
    for f, rule, *refs in steps:
        prev = [done[i - 1] for i in refs]
        if rule == "given":
            ok = True
        elif rule == "taut":    # 命題論理で出る
            ok = follows(prev, f)
        elif rule == "D1":      # A が定理なら Box(A)
            ok = f == box(prev[0])
        elif rule == "D2":
            ok = (f[0] == "->" and f[1][0] == "Box"
                  and f[1][1][0] == "->"
                  and f == imp(f[1], imp(
                      box(f[1][1][1]),
                      box(f[1][1][2]))))
        elif rule == "D3":
            ok = (f[0] == "->" and f[1][0] == "Box"
                  and f[2] == box(f[1]))
        print(len(done) + 1, rule, refs,
              "OK" if ok else "NG")
        if not ok:
            return False
        done.append(f)
    return True

G, bot = "G", "bot"
bG = box(G)
steps = [
    (imp(G, neg(bG)), "given"),           # 1
    (box(imp(G, neg(bG))), "D1", 1),      # 2
    (imp(box(imp(G, neg(bG))),
         imp(bG, box(neg(bG)))), "D2"),   # 3
    (imp(bG, box(neg(bG))), "taut", 2, 3),  # 4
    (imp(bG, box(bG)), "D3"),             # 5
    (imp(bG, imp(neg(bG), bot)), "taut"),   # 6
    (box(imp(bG, imp(neg(bG), bot))),
     "D1", 6),                            # 7
    (imp(box(imp(bG, imp(neg(bG), bot))),
         imp(box(bG),
             box(imp(neg(bG), bot)))), "D2"),  # 8
    (imp(box(imp(neg(bG), bot)),
         imp(box(neg(bG)), box(bot))), "D2"),  # 9
    (imp(bG, box(bot)), "taut",
     4, 5, 7, 8, 9),                      # 10
    (imp(neg(bG), G), "given"),           # 11
    (imp(neg(box(bot)), G), "taut", 10, 11),  # 12
]
print("Con(T) -> G を導けた:", check(steps))

# 間違った導出はちゃんと NG になる
print(check([(neg(box(bot)), "taut")]))

# ---- 実行結果 ----
# 1 given [] OK
# 2 D1 [1] OK
# 3 D2 [] OK
# 4 taut [2, 3] OK
# 5 D3 [] OK
# 6 taut [] OK
# 7 D1 [6] OK
# 8 D2 [] OK
# 9 D2 [] OK
# 10 taut [4, 5, 7, 8, 9] OK
# 11 given [] OK
# 12 taut [10, 11] OK
# Con(T) -> G を導けた: True
# 1 taut [] NG
# False
