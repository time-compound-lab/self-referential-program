# 第13章: 対角化補題を文字列の上で実行する
# 論理式を文字列で、コード（ゲーデル数）を文字列リテラルで、
# 原始再帰関数 d を Python の関数で代用する。

def d(s):
    # 対角化: 式 s の自由変数 x に、s 自身の引用を入れる
    return s.replace("x", repr(s))

def fixed_point(P):
    psi = P + "(d(x))"      # psi(x) := P(d(x))
    G = d(psi)              # G := psi(psi のコード)
    return psi, G

psi, G = fixed_point("P")
print("psi =", psi)
print("G   =", G)

# G の中の項 d('...') を実際に計算すると…
term = G[len("P("):-1]
print("項  =", term)
print("値  =", eval(term))
print("値は G そのもの:", eval(term) == G)

# どんな P でもよい
for P in ["Short", "Even", "NotProv"]:
    _, G = fixed_point(P)
    inner = eval(G[len(P) + 1:-1])
    print(P, inner == G)

# ---- 実行結果 ----
# psi = P(d(x))
# G   = P(d('P(d(x))'))
# 項  = d('P(d(x))')
# 値  = P(d('P(d(x))'))
# 値は G そのもの: True
# Short True
# Even True
# NotProv True
