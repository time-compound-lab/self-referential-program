# 第12章: クワインを組み立てる手順
# 手順1: 設計図 t。%r の位置に「引用した何か」が入る
t = 'print(%r)'
print(t % 'hello')        # 設計図に hello を差し込む

# 手順2: 設計図に「設計図そのもの」を差し込む
print(t % t)

# 手順3: 差し込みの操作も設計図に書いておく
t = 't = %r\nprint(t %% t)'
print(t % t)

# ---- 実行結果 ----
# print('hello')
# print('print(%r)')
# t = 't = %r\nprint(t %% t)'
# print(t % t)
