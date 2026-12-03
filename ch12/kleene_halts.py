s = ('s = %r\nme = s %% s\n'
     'if halts(me):\n    while True: pass')
me = s % s
print(me)

# ---- 実行結果 ----
# s = 's = %r\nme = s %% s\nif halts(me):\n    while True: pass'
# me = s % s
# if halts(me):
#     while True: pass
