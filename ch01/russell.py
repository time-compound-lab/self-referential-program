# 第1章: ラッセルの R をプログラムで真似る
# r(f) = 「f は自分自身に当てはまらない」
r = lambda f: not f(f)

# 普通の関数には問題なく使える
always_true = lambda f: True
print(r(always_true))   # f(f) が True なので False

# r を r 自身に食わせる
try:
    print(r(r))
except RecursionError as e:
    print("RecursionError:", e)

# ---- 実行結果 ----
# False
# RecursionError: maximum recursion depth exceeded
