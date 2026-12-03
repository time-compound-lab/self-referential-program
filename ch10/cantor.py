# 第10章: 対角線論法
# [0, 1) の実数のリスト（小数点以下の桁の列で表す）
table = [
    "1415926535",
    "5000000000",
    "2857142857",
    "7182818284",
    "0999999999",
    "4142135623",
]

def flip(c):
    # 5 なら 4、それ以外なら 5（0 と 9 を避ける）
    return "4" if c == "5" else "5"

d = "".join(flip(row[i]) for i, row in
            enumerate(table))
print("0." + d)
for i, row in enumerate(table):
    print(i, "0." + row, row[i], "!=", d[i])

# 同じ型: 関数のリストから、どれとも違う関数を作る
def diagonalize(fs, change):
    return lambda n: change(fs[n](n))

fs = [lambda n: n, lambda n: n * n,
      lambda n: 0, lambda n: n + 7]
g = diagonalize(fs, lambda v: v + 1)
print([(f(i), g(i)) for i, f in enumerate(fs)])

# ---- 実行結果 ----
# 0.554555
# 0 0.1415926535 1 != 5
# 1 0.5000000000 0 != 5
# 2 0.2857142857 5 != 4
# 3 0.7182818284 2 != 5
# 4 0.0999999999 9 != 5
# 5 0.4142135623 3 != 5
# [(0, 1), (1, 2), (0, 1), (10, 11)]
