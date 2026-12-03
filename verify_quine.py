# クワインの検査: 実行結果がソースと1バイトも違わないか
# 使い方: python verify_quine.py ソース 実行コマンド...
# （Windows の標準出力は改行を CRLF にするので LF に戻して比べる）
import subprocess
import sys

src = open(sys.argv[1], "rb").read()
out = subprocess.run(sys.argv[2:], capture_output=True).stdout
out = out.replace(b"\r\n", b"\n")
print(sys.argv[1], "OK" if out == src else "NG")
if out != src:
    print(repr(src))
    print(repr(out))
