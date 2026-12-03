# 第11章: どんな halts の候補も trouble に負ける
# 「止まらない」を本当に起こすと終わらないので、
# 実行は手数の上限つきで模擬する。
LIMIT = 10_000

class Loop(Exception):
    pass

def run(prog, arg):
    # prog(arg) を実行。上限を超えたら Loop
    steps = [0]
    def tick():
        steps[0] += 1
        if steps[0] > LIMIT:
            raise Loop
    try:
        prog(arg, tick)
        return "止まった"
    except Loop:
        return "止まらない"

def make_trouble(halts):
    def trouble(p, tick):
        if halts(p, p):        # 止まると言われたら
            while True:        # わざと止まらない
                tick()
        return                 # 止まらないなら止まる
    return trouble

# halts の候補たち（どれも必ず答えを返す）
candidates = {
    "いつも True": lambda p, x: True,
    "いつも False": lambda p, x: False,
    "名前で推測": lambda p, x:
        "loop" not in p.__name__,
}

for name, h in candidates.items():
    t = make_trouble(h)
    said = "止まる" if h(t, t) else "止まらない"
    print(f"{name}: 予言={said}, "
          f"実際={run(t, t)}")

# ---- 実行結果 ----
# いつも True: 予言=止まる, 実際=止まらない
# いつも False: 予言=止まらない, 実際=止まった
# 名前で推測: 予言=止まる, 実際=止まらない
