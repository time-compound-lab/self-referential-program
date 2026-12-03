n = int.from_bytes("0=0".encode(), "big")
print(n)                                  # 3161392
print(n.to_bytes(3, "big").decode())      # 0=0

# ---- 実行結果 ----
# 3161392
# 0=0
