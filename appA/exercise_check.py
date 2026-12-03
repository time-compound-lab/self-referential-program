# 付録A 練習1・2の検算: 演繹定理で ~~p -> p の証明を作る
from checker import check, parse, show, axiom_name

def imp(a, b):
    return ("->", a, b)

def deduce(hyp, lines):
    # 仮定 hyp のもとの証明 lines を hyp -> ... の証明に変える
    out = []
    for i, c in enumerate(lines):
        if c == hyp:
            # hyp -> hyp の5行
            h = hyp
            hh = imp(h, h)
            out += [imp(imp(h, imp(hh, h)),
                        imp(imp(h, hh), hh)),
                    imp(h, imp(hh, h)),
                    imp(imp(h, hh), hh),
                    imp(h, hh), hh]
        elif axiom_name(c):
            out += [c, imp(c, imp(hyp, c)), imp(hyp, c)]
        else:
            # MP: 前の行 a と a -> c
            a = next(x for x in lines[:i]
                     if imp(x, c) in lines[:i])
            out += [imp(imp(hyp, imp(a, c)),
                        imp(imp(hyp, a), imp(hyp, c))),
                    imp(imp(hyp, a), imp(hyp, c)),
                    imp(hyp, c)]
    return out

H = parse("~~p")
L = [parse(s) for s in [
    "~~p",
    "~~p -> (~~~~p -> ~~p)",
    "~~~~p -> ~~p",
    "(~~~~p -> ~~p) -> (~p -> ~~~p)",
    "~p -> ~~~p",
    "(~p -> ~~~p) -> (~~p -> p)",
    "~~p -> p",
    "p",
]]
ok, _ = check([show(x) for x in L], theory=["~~p"])
print("仮定つきの証明:", ok, len(L), "行")
P = deduce(H, L)
ok, rep = check([show(x) for x in P])
print("~~p -> p の証明:", ok, len(P), "行")
print(rep[-1])

# ---- 実行結果 ----
# 仮定つきの証明: True 8 行
# ~~p -> p の証明: True 26 行
# 26: (~~p -> p)  [MP 5,25]
