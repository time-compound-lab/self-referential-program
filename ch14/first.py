# 第14章: G = 「G は証明できない」を組み立てる
def d(s):
    return s.replace("x", repr(s))

psi = "NotProv(d(x))"
G = d(psi)
print("G =", G)
print("G の中の項の値は G:",
      eval(G[len("NotProv("):-1]) == G)

# G の真偽は「G が定理に入っているか」で決まる。
# 定理の集合をいろいろに仮定して、どうなるか見る。
def truth_of_G(theorems):
    return G not in theorems    # G の主張そのもの

for name, thms in [
    ("G を証明する理論", {G}),
    ("G を証明しない理論", set()),
]:
    t = truth_of_G(thms)
    print(f"{name}: G は {'真' if t else '偽'}, "
          f"証明 {'あり' if G in thms else 'なし'}")
# 前者は偽の文を証明している（健全でない）。
# 後者では G は真なのに証明がない。

# ---- 実行結果 ----
# G = NotProv(d('NotProv(d(x))'))
# G の中の項の値は G: True
# G を証明する理論: G は 偽, 証明 あり
# G を証明しない理論: G は 真, 証明 なし
