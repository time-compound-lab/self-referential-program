# 第16章: 証明探索で「止まるか」を判定しようとする
# プログラムは 1 手ずつ進むジェネレータで表す
def count10():
    for i in range(10):
        yield

def forever():
    while True:
        yield

def is_prime(n):
    return n >= 2 and all(
        n % d for d in range(2, int(n**0.5) + 1))

def goldbach(n):
    # 偶数 n は二つの素数の和に書けるか
    return any(is_prime(p) and is_prime(n - p)
               for p in range(2, n))

def goldbach_hunt():
    # 二つの素数の和に書けない偶数を探し、
    # 見つけたら止まる
    n = 4
    while goldbach(n):
        yield
        n += 2

PROGS = {"count10": count10, "forever": forever,
         "goldbach_hunt": goldbach_hunt}

def theorems():
    # おもちゃの理論が証明する文を、順に列挙する
    # (1) 止まるプログラムは、実行をなぞれば証明できる
    # (2) 中身が while True: yield だけなら止まらない
    yield ("not_halt", "forever")
    runs = {k: f() for k, f in PROGS.items()}
    while True:
        yield ("step", None)    # 何も出なかった 1 手
        for name in list(runs):
            try:
                next(runs[name])
            except StopIteration:
                del runs[name]
                yield ("halt", name)

def halts(name, budget=10**5):
    for i, (kind, p) in enumerate(theorems()):
        if p == name:
            return kind == "halt"
        if i >= budget:
            return "決着がつかない（打ち切り）"

for name in PROGS:
    print(name, halts(name))

# ---- 実行結果 ----
# count10 True
# forever False
# goldbach_hunt 決着がつかない（打ち切り）
