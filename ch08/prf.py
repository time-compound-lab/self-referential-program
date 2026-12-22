# 第8章: 整数の上で動く証明チェッカー Prf(x, y)
# 言語: 原子 p q r、否定 ~、含意 (A>B)、区切り ,
SYM = "pqr~>(),"
B = len(SYM) + 1          # 9 進数（桁 0 は使わない）

# ---- 層2: 文字列の操作を算術で書く ----
def length(n):
    # n の B 進の桁数（上限は n 自身）
    k = 0
    for i in range(n.bit_length() + 1):
        if B**i <= n:
            k = i + 1
    return k

def cat(a, b):
    # 文字列の連結 = a * B^len(b) + b
    return a * B**length(b) + b

def digit(n, i):
    # 左から i 番目の記号（0 始まり）
    return n // B**(length(n) - 1 - i) % B

def sym(c):
    return SYM.index(c) + 1

def code(s):
    n = 0
    for c in s:
        n = cat(n, sym(c))
    return n

def text(n):
    return "".join(SYM[digit(n, i) - 1]
                   for i in range(length(n)))

# ---- 論理式の木への分解 ----
def split(n):
    # 論理式 n を (種類, 部分...) に分ける
    L = length(n)
    if L == 1 and digit(n, 0) <= 3:
        return ("atom", n)
    if digit(n, 0) == sym("~"):
        return ("not", n % B**(L - 1))
    if digit(n, 0) != sym("("):
        return None
    if digit(n, L - 1) != sym(")"):
        return None
    depth = 0
    for i in range(1, L - 1):     # 有界ループ
        c = digit(n, i)
        depth += (c == sym("(")) - (c == sym(")"))
        if depth == 0 and c == sym(">"):
            left = n // B**(L - i) % B**(i - 1)
            right = n // B % B**(L - 2 - i)
            return ("imp", left, right)
    return None

def is_code(n):
    # 記号列のコードか（どの桁も 0 でないか）
    return n > 0 and all(digit(n, i) > 0
                         for i in range(length(n)))

def is_formula(n):
    # 長さが必ず縮む再帰（累積再帰で書き直せる）
    t = split(n) if is_code(n) else None
    if t is None:
        return False
    return all(is_formula(m) for m in t[1:]
               if t[0] != "atom")

def imp(a, b):
    return cat(cat(cat(sym("("), a), sym(">")),
               cat(b, sym(")")))

def neg(a):
    return cat(sym("~"), a)

# ---- 層3: 公理の判定 ----
def is_axiom(n):
    t = split(n)
    if not t or t[0] != "imp":
        return False
    _, x, y = t
    ty = split(y)
    # A1: (a > (b > a))
    if ty[0] == "imp" and ty[2] == x:
        return True
    # A2: ((a>(b>c)) > ((a>b) > (a>c)))
    tx = split(x)
    if tx[0] == "imp" and split(tx[2])[0] == "imp":
        a = tx[1]
        b, c = split(tx[2])[1:]
        if y == imp(imp(a, b), imp(a, c)):
            return True
    # A3: ((~b > ~a) > (a > b))
    if tx[0] == "imp" and ty[0] == "imp":
        a, b = ty[1:]
        if x == imp(neg(b), neg(a)):
            return True
    return False

# ---- 層4: 証明の検査 ----
def lines(x):
    # 区切り , で論理式のコードの列に分ける
    out, cur = [], 0
    for i in range(length(x)):
        d = digit(x, i)
        if d == sym(","):
            out.append(cur)
            cur = 0
        else:
            cur = cat(cur, d)
    return out + [cur]

def prf(x, y):
    if not is_code(x):
        return 0
    ls = lines(x)
    for i, f in enumerate(ls):
        ok = is_formula(f) and (
            is_axiom(f) or any(
                ls[k] == imp(ls[j], f)
                for j in range(i)
                for k in range(i)))
        if not ok:
            return 0
    return int(ls[-1] == y)

proof = ",".join([
    "((p>((p>p)>p))>((p>(p>p))>(p>p)))",
    "(p>((p>p)>p))",
    "((p>(p>p))>(p>p))",
    "(p>(p>p))",
    "(p>p)",
])
x, y = code(proof), code("(p>p)")
print("x の桁数:", len(str(x)))
print("y =", y, text(y))
print("Prf(x, y) =", prf(x, y))
print("Prf(x, (q>q)) =", prf(x, code("(q>q)")))
print("Prf(x+1, y) =", prf(x + 1, y))

# ---- 実行結果 ----
# x の桁数: 78
# y = 40516 (p>p)
# Prf(x, y) = 1
# Prf(x, (q>q)) = 0
# Prf(x+1, y) = 0
