# 第3章: for だけで書く（while と自由な再帰は禁止）
# 使ってよいもの: 0, x + 1, 回数が先に決まる for

def succ(x):
    return x + 1

def add(x, y):
    r = x
    for _ in range(y):      # y 回だけ回る
        r = succ(r)
    return r

def mul(x, y):
    r = 0
    for _ in range(y):
        r = add(r, x)
    return r

def pred(x):
    # x - 1（ただし 0 の前は 0）
    r = 0
    for i in range(x):
        r = i
    return r

def monus(x, y):
    # 切り捨て引き算 max(x - y, 0)
    r = x
    for _ in range(y):
        r = pred(r)
    return r

def is_zero(x):
    return monus(1, x)      # x=0 なら 1、他は 0

def leq(x, y):
    return is_zero(monus(x, y))

def eq(x, y):
    return mul(leq(x, y), leq(y, x))

def divides(d, n):
    # d が n を割り切るか（有界な探索）
    r = 0
    for k in range(n + 1):
        r = add(r, eq(mul(d, k), n))
    return is_zero(is_zero(r))

def is_prime(n):
    # 2 <= n で、1 と n 以外に約数がない
    cnt = 0
    for d in range(n + 1):
        cnt = add(cnt, divides(d, n))
    return mul(leq(2, n), eq(cnt, 2))

def nth_prime(n):
    # n 番目の素数（0 番目は 2）
    # 探す範囲の上限は 2^(n+1)（ベルトランの仮説）
    bound = 2
    for _ in range(n):
        bound = mul(bound, 2)
    p, found = 0, 0
    for k in range(bound + 1):
        # hit は「k が n 番目の素数」のときだけ 1
        hit = mul(is_prime(k), eq(found, n))
        p = add(p, mul(hit, k))
        found = add(found, is_prime(k))
    return p

print(add(3, 4), mul(3, 4), monus(3, 5))
print([n for n in range(30) if is_prime(n)])
print([nth_prime(n) for n in range(4)])

# ---- 実行結果 ----
# 7 12 0
# [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
# [2, 3, 5, 7]
