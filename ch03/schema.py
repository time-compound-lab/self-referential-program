# 原始再帰の「形」: g と h を与えると f が決まる
def g(y):
    return y

def h(i, acc, y):
    return acc + 1

def f(x, *y):
    acc = g(*y)              # f(0, y) の値
    for i in range(x):       # x 回だけ回る
        acc = h(i, acc, *y)  # f(i, y) から f(i+1, y)
    return acc

print(f(3, 4))   # g, h を上のように選ぶと足し算になる

# ---- 実行結果 ----
# 7
