# 第4章: アッカーマン関数
import sys
sys.setrecursionlimit(100000)

def A(m, n):
    if m == 0:
        return n + 1
    if n == 0:
        return A(m - 1, 1)
    return A(m - 1, A(m, n - 1))

# 段 m ごとに、n を増やしたときの伸び方
for m in range(4):
    print(m, [A(m, n) for n in range(5)])

# A(4, n) は n=1 でもう 65533
# (A(4,1) は 2^16 - 3)
print(2**16 - 3)

# 対角線 A(n, n)
print([A(n, n) for n in range(4)])
# A(4, 4) は 2^2^2^65536 - 3 で、桁数すら書けない

# ---- 実行結果 ----
# 0 [1, 2, 3, 4, 5]
# 1 [2, 3, 4, 5, 6]
# 2 [3, 5, 7, 9, 11]
# 3 [5, 13, 29, 61, 125]
# 65533
# [1, 3, 7, 61]
