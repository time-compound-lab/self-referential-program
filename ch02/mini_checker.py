# 第2章: 証明チェッカーの最小版
# 論理式は文字列のかわりに入れ子のタプルで書く
# ("->", A, B) は A -> B
def imp(a, b):
    return ("->", a, b)

def is_A1(f):
    # A -> (B -> A) の形か
    return (f[0] == "->" and f[2][0] == "->"
            and f[2][2] == f[1])

def is_A2(f):
    # (A->(B->C)) -> ((A->B) -> (A->C)) の形か
    try:
        l, r = f[1], f[2]
        a, b, c = l[1], l[2][1], l[2][2]
        return f == imp(imp(a, imp(b, c)),
                        imp(imp(a, b), imp(a, c)))
    except (IndexError, TypeError):
        return False

def check(proof):
    for i, f in enumerate(proof):
        ok = (isinstance(f, tuple)
              and (is_A1(f) or is_A2(f)))
        # MP: 前に A と A -> f がある
        ok = ok or any(
            imp(a, f) in proof[:i]
            for a in proof[:i])
        print(i + 1, "OK" if ok else "NG")
        if not ok:
            return False
    return True

p = "p"
pp = imp(p, p)
proof = [
    imp(imp(p, imp(pp, p)),
        imp(imp(p, pp), pp)),   # A2
    imp(p, imp(pp, p)),         # A1
    imp(imp(p, pp), pp),        # MP 2,1
    imp(p, pp),                 # A1
    pp,                         # MP 4,3
]
print("証明として正しい:", check(proof))

# ---- 実行結果 ----
# 1 OK
# 2 OK
# 3 OK
# 4 OK
# 5 OK
# 証明として正しい: True
