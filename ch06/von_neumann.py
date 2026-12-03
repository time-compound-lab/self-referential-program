# 第6章: 空集合から自然数を作る（フォン・ノイマン流）
empty = frozenset()

def succ(x):
    # S(x) = x | {x}（対の公理と和集合の公理）
    return x | frozenset([x])

def show(x):
    # 集合を {} の入れ子で表示する
    if not x:
        return "{}"
    items = sorted((show(e) for e in x), key=len)
    return "{" + ", ".join(items) + "}"

nums = [empty]
for _ in range(4):
    nums.append(succ(nums[-1]))
for i, n in enumerate(nums):
    print(i, show(n))

# 大小関係は「要素であること」で表せる
print(nums[1] in nums[3], nums[3] in nums[1])
# n の要素の個数はちょうど n
print([len(n) for n in nums])

# 分出: 既存の集合 A の中からしか切り出せない
A = frozenset(nums)
R = frozenset(x for x in A if x not in x)
print(R == A, R in A)
# R は A の部分集合だが、A の要素ではない

# ---- 実行結果 ----
# 0 {}
# 1 {{}}
# 2 {{}, {{}}}
# 3 {{}, {{}}, {{}, {{}}}}
# 4 {{}, {{}}, {{}, {{}}}, {{}, {{}}, {{}, {{}}}}}
# True False
# [0, 1, 2, 3, 4]
# True False
