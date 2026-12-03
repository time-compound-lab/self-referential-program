# 第7章: 論理式を自然数にする
# 記号表（小さな算術の言語）。A は「すべての」、~ は否定
SYM = ["0", "S", "=", "(", ")", "~", ">",
       "A", "+", "*", "x", "y", "z"]
CODE = {s: i + 1 for i, s in enumerate(SYM)}

def primes(k):
    ps, n = [], 2
    while len(ps) < k:          # 説明用（下の注を参照）
        if all(n % p for p in ps):
            ps.append(n)
        n += 1
    return ps

# ---- ゲーデル流: 素数のべきの積 ----
def godel(s):
    g = 1
    for p, c in zip(primes(len(s)), s):
        g *= p ** CODE[c]
    return g

def exponent(p, g):
    # g を割り切る p の最大のべき（有界ループ）
    e = 0
    for k in range(1, g.bit_length() + 1):
        if g % p**k == 0:
            e = k
    return e

def ungodel(g):
    out = []
    for p in primes(g.bit_length()):
        e = exponent(p, g)
        if e == 0:
            break
        out.append(SYM[e - 1])
    return "".join(out)

print(godel("0=0"))
print(godel("S0=S0"))
print(ungodel(270), ungodel(808500))

# ---- 実用流: 基数 B の数として読む ----
B = len(SYM) + 1      # 桁 0 は使わない

def enc(s):
    n = 0
    for c in s:
        n = n * B + CODE[c]
    return n

def dec(n):
    out = []
    while n > 0:                # 説明用（下の注を参照）
        n, r = divmod(n, B)
        out.append(SYM[r - 1])
    return "".join(reversed(out))

f = "A x(x+0=x)"
f = f.replace(" ", "")
print(enc(f), dec(enc(f)) == f)
print(len(str(godel(f))), "桁 vs",
      len(str(enc(f))), "桁")
# 注: while は「上限が先に分かる」ので for に直せる
# （素数は 2^(k+1) 以下、桁数は n の桁数以下）

# ---- 実行結果 ----
# 270
# 808500
# 0=0 S0=S0
# 13002244435 True
# 55 桁 vs 11 桁
