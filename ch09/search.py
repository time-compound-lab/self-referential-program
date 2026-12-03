# 第9章: 証明を探すプログラム（おもちゃ版）
# 理論の公理から出発し、MP で得られる式を
# 順に増やしていく。目標が出たら止まる。
def search(axioms, goal, budget):
    known = list(axioms)
    for step in range(budget):     # 手数の上限
        if goal in known:
            return f"{step} 手目で発見"
        new = [f[2] for f in known
               if isinstance(f, tuple)
               and f[1] in known
               and f[2] not in known]
        if not new:
            return "これ以上何も出てこない"
        known += new
    return "まだ見つからない（打ち切り）"

T = ["p", ("->", "p", "q"), ("->", "q", "r")]
print(search(T, "r", 100))
print(search(T, "s", 100))

# 本物の証明探索では公理図式の実例が無限にあるので
# 「これ以上何も出てこない」で止まることがない。
# 証明できない式を探すと、永遠に打ち切りを待つことになる。

# ---- 各インスタンスは計算で確かめられる ----
def is_prime(n):
    return n >= 2 and all(n % d
                          for d in range(2, n))

def goldbach(n):
    # 偶数 n を 2 つの素数の和に書く方法を探す
    for p in range(2, n):     # 有界な探索
        if is_prime(p) and is_prime(n - p):
            return (p, n - p)
    return None

print([goldbach(n) for n in range(4, 21, 2)])
ok = all(goldbach(n) for n in range(4, 3001, 2))
print("4 から 3000 までの偶数で成り立つ:", ok)
# 「すべての偶数」について言うには、この計算では足りない

# ---- 実行結果 ----
# 2 手目で発見
# これ以上何も出てこない
# [(2, 2), (3, 3), (3, 5), (3, 7), (5, 7), (3, 11), (3, 13), (5, 13), (3, 17)]
# 4 から 3000 までの偶数で成り立つ: True
