# 第18章: 「どの自然数より大きい数」のおもちゃ
# 多項式 a0 + a1*c + a2*c^2 + ... を数とみなす。
# 大小は「次数の高い係数から比べる」。c は無限大役。
class Num:
    def __init__(self, *coef):     # 低次から順に
        cs = list(coef)
        while cs and cs[-1] == 0:
            cs.pop()
        self.cs = tuple(cs)
    def __add__(self, o):
        n = max(len(self.cs), len(o.cs))
        a = self.cs + (0,) * (n - len(self.cs))
        b = o.cs + (0,) * (n - len(o.cs))
        return Num(*(x + y for x, y in zip(a, b)))
    def __mul__(self, o):
        r = [0] * (len(self.cs) + len(o.cs))
        for i, x in enumerate(self.cs):
            for j, y in enumerate(o.cs):
                r[i + j] += x * y
        return Num(*r)
    def __lt__(self, o):
        n = max(len(self.cs), len(o.cs))
        a = self.cs + (0,) * (n - len(self.cs))
        b = o.cs + (0,) * (n - len(o.cs))
        return a[::-1] < b[::-1]
    def __eq__(self, o):
        return self.cs == o.cs
    def __repr__(self):
        ts = [str(a) if i == 0 else
              f"{a}c^{i}" for i, a in
              enumerate(self.cs) if a]
        return " + ".join(ts) or "0"

c = Num(0, 1)
print(all(Num(n) < c for n in range(10**5)))
print(c + Num(1), c * c, Num(5) < c * c)

# c - 1 もある: (c - 1) + 1 = c
cm1 = Num(-1, 1)
print(cm1 + Num(1) == c, Num(10**9) < cm1)

# しかし c は偶数でも奇数でもない
two = Num(2)
found = [y for a in range(-50, 51)
         for b in range(0, 3)
         for y in [Num(a, b)]
         if two * y == c or two * y + Num(1) == c]
print("c = 2y または 2y+1 となる y:", found)

# ---- 実行結果 ----
# True
# 1 + 1c^1 1c^2 True
# True True
# c = 2y または 2y+1 となる y: []
