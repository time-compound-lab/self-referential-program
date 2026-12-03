# 第16章: 証明探索で「止まるか」を判定しようとする
# プログラムは 1 手ずつ進むジェネレータで表す
def count10():
    for i in range(10):
        yield

def forever():
    while True:
        yield

def collatz_hunt():
    # 1 に落ちない数（コラッツ予想の反例）を探す
    n = 1
    while True:
        n += 1
        m = n
        while m != 1:
            m = m // 2 if m % 2 == 0 else 3 * m + 1
            yield
        yield

PROGS = {"count10": count10, "forever": forever,
         "collatz_hunt": collatz_hunt}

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

def halts(name, budget=10**6):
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
# collatz_hunt 決着がつかない（打ち切り）
