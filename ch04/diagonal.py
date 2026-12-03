# 第4章: 「必ず止まる関数のリスト」の外に出る
# 原始再帰関数を一列に並べたものの、最初の数個の代わり
fs = [
    lambda n: 0,
    lambda n: n + 1,
    lambda n: 2 * n,
    lambda n: n * n,
    lambda n: 2 ** n,
]

def d(n):
    # n 番目の関数に n を入れて、1 を足す
    return fs[n](n) + 1

for i, f in enumerate(fs):
    print(i, f(i), d(i), f(i) != d(i))

# ---- 実行結果 ----
# 0 0 1 True
# 1 2 3 True
# 2 4 5 True
# 3 9 10 True
# 4 16 17 True
