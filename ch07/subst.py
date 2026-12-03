# 第7章: 代入を「コードの上で」行う
SYM = "0S=()~>Axyz"
B = len(SYM) + 1

def code(s):
    n = 0
    for c in s:
        n = n * B + SYM.index(c) + 1
    return n

def text(n):
    out = ""
    while n > 0:                # 桁数は n の桁数以下
        n, r = divmod(n, B)
        out = SYM[r - 1] + out
    return out

def num_code(k):
    # 数項 S(S(...S(0)...)) のコード（ここでは S..S0）
    c = code("0")
    for _ in range(k):          # k 回の for ループ
        c = code("S") * B ** len(text(c)) + c
    return c

def sub(n, v, t):
    # コード n の式の変数 v を、コード t の項で置き換える
    out = 0
    for ch in text(n):          # 記号の数だけ回る
        if ch == v:
            out = out * B ** len(text(t)) + t
        else:
            out = out * B + SYM.index(ch) + 1
    return out

phi = code("x=x")
print(phi, text(phi))
print(num_code(2), text(num_code(2)))
r = sub(phi, "x", num_code(2))
print(r, text(r))

# ---- 実行結果 ----
# 1341 x=x
# 313 SS0
# 6495865 SS0=SS0
