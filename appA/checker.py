# 命題論理（ヒルベルト流）の証明チェッカー
# 論理式: 原子 'p' / 否定 ('~', A) / 含意 ('->', A, B)

# ---- 構文解析 ----
def tokenize(s):
    s = s.replace("->", " -> ")
    for c in "()~":
        s = s.replace(c, f" {c} ")
    return s.split()

def parse(s):
    toks = tokenize(s)
    f, rest = parse_imp(toks)
    if rest:
        raise SyntaxError(f"余分な記号: {rest}")
    return f

def parse_imp(t):
    # 含意は右結合: a -> b -> c = a -> (b -> c)
    left, t = parse_un(t)
    if t and t[0] == "->":
        right, t = parse_imp(t[1:])
        return ("->", left, right), t
    return left, t

def parse_un(t):
    if not t:
        raise SyntaxError("式が途中で終わった")
    if t[0] == "~":
        a, t = parse_un(t[1:])
        return ("~", a), t
    if t[0] == "(":
        a, t = parse_imp(t[1:])
        if not t or t[0] != ")":
            raise SyntaxError(") がない")
        return a, t[1:]
    if t[0].isalnum():
        return t[0], t[1:]
    raise SyntaxError(f"不明な記号: {t[0]}")

def show(f):
    if isinstance(f, str):
        return f
    if f[0] == "~":
        return "~" + show(f[1])
    return f"({show(f[1])} -> {show(f[2])})"

# ---- 公理図式 ----
# 大文字 A, B, C はメタ変数（任意の式が入る）
SCHEMAS = {
    "A1": parse("A -> (B -> A)"),
    "A2": parse("(A -> (B -> C))"
                " -> ((A -> B) -> (A -> C))"),
    "A3": parse("(~B -> ~A) -> (A -> B)"),
}

def match(pat, f, env):
    # pat に f が当てはまるか（env に代入を記録）
    if isinstance(pat, str) and pat.isupper():
        if pat in env:
            return env[pat] == f
        env[pat] = f
        return True
    if isinstance(pat, str) or isinstance(f, str):
        return pat == f
    if pat[0] != f[0] or len(pat) != len(f):
        return False
    return all(match(p, g, env)
               for p, g in zip(pat[1:], f[1:]))

def axiom_name(f):
    for name, pat in SCHEMAS.items():
        if match(pat, f, {}):
            return name
    return None

# ---- 証明の検査 ----
def check(proof, theory=()):
    # proof: 論理式の列。各行は次のどれか:
    #  (1) 公理図式の実例 (2) 理論の公理
    #  (3) それより前の2行から MP で得られる
    lines = [parse(s) for s in proof]
    axioms = [parse(s) for s in theory]
    report = []
    for i, f in enumerate(lines):
        why = axiom_name(f)
        if why is None and f in axioms:
            why = "理論の公理"
        if why is None:
            why = find_mp(lines, i)
        if why is None:
            return False, report + [
                f"{i+1}: {show(f)}  <-- 不正"]
        report.append(f"{i+1}: {show(f)}  [{why}]")
    return True, report

def find_mp(lines, i):
    # 前の行 j: A と 行 k: A -> f があるか
    f = lines[i]
    for j in range(i):
        for k in range(i):
            g = lines[k]
            if (not isinstance(g, str)
                    and g[0] == "->"
                    and g[1] == lines[j]
                    and g[2] == f):
                return f"MP {j+1},{k+1}"
    return None
