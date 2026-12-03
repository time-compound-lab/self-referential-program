# 第5章: 原始再帰関数を「データ」として書き、評価する
# 関数の定義そのものがタプルの木になる
#   ("Z",)           ゼロ関数
#   ("S",)           後者関数
#   ("P", i)         i 番目の引数を返す射影
#   ("C", f, g1..gk) 合成 f(g1(x..), .., gk(x..))
#   ("R", g, h)      原始再帰
#        f(0, y..)   = g(y..)
#        f(x+1, y..) = h(x, f(x, y..), y..)

def run(f, args):
    tag = f[0]
    if tag == "Z":
        return 0
    if tag == "S":
        return args[0] + 1
    if tag == "P":
        return args[f[1]]
    if tag == "C":
        inner = [run(g, args) for g in f[2:]]
        return run(f[1], inner)
    if tag == "R":
        x, ys = args[0], args[1:]
        acc = run(f[1], ys)
        for i in range(x):          # 回数が決まった for
            acc = run(f[2], [i, acc, *ys])
        return acc
    raise ValueError(tag)

# add(x, y): add(0, y) = y, add(x+1, y) = S(add(x, y))
add = ("R", ("P", 0), ("C", ("S",), ("P", 1)))
# mul(x, y): mul(0, y) = 0, mul(x+1, y) = add(y, mul)
mul = ("R", ("Z",),
       ("C", add, ("P", 2), ("P", 1)))
# pred(x): pred(0) = 0, pred(x+1) = x
pred = ("R", ("Z",), ("P", 0))

print(run(add, [3, 4]), run(mul, [3, 4]))
print(run(pred, [0]), run(pred, [5]))

# 量化子なし式 「x + y = y + x」 の真偽は
# どの具体的な x, y でも計算で決まる
ok = all(run(add, [x, y]) == run(add, [y, x])
         for x in range(20) for y in range(20))
print("400 個の場合を計算で確認:", ok)
# ただし「すべての x, y」はこの計算では言えない
# それを言うのが PRA の帰納法規則の役目

# ---- 実行結果 ----
# 7 12
# 0 4
# 400 個の場合を計算で確認: True
