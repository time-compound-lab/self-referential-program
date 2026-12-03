# 第19章: グッドスタイン列と、その裏の順序数
def bump(n, b):
    # n を「遺伝的 b 進表記」で書き、b を b+1 に置換
    r, e = 0, 0
    while n:
        n, d = divmod(n, b)
        if d:
            r += d * (b + 1) ** bump(e, b)
        e += 1
    return r

def ordinal(n, b):
    # 同じ表記の b を ω に置き換えた順序数（文字列）
    terms, e = [], 0
    while n:
        n, d = divmod(n, b)
        if d:
            x = ordinal(e, b)
            if x == "0":
                w = ""          # ω^0 = 1
            elif x == "1":
                w = "ω"
            else:
                w = f"ω^({x})"
            if not w:
                terms.append(str(d))
            elif d == 1:
                terms.append(w)
            else:
                terms.append(f"{w}·{d}")
        e += 1
    return " + ".join(reversed(terms)) or "0"

def goodstein(n, steps):
    b = 2
    for _ in range(steps):
        print(f"b={b}: {n}  |  {ordinal(n, b)}")
        if n == 0:
            return
        n = bump(n, b) - 1
        b += 1

goodstein(3, 10)
print()
goodstein(4, 6)

# ---- 実行結果 ----
# b=2: 3  |  ω + 1
# b=3: 3  |  ω
# b=4: 3  |  3
# b=5: 2  |  2
# b=6: 1  |  1
# b=7: 0  |  0
#
# b=2: 4  |  ω^(ω)
# b=3: 26  |  ω^(2)·2 + ω·2 + 2
# b=4: 41  |  ω^(2)·2 + ω·2 + 1
# b=5: 60  |  ω^(2)·2 + ω·2
# b=6: 83  |  ω^(2)·2 + ω + 5
# b=7: 109  |  ω^(2)·2 + ω + 4
