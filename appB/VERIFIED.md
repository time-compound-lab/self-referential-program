# 付録B クワインの実行確認記録（2026-10-01）

検査方法: `python verify_quine.py <ソース> <実行コマンド>` で、実行結果がソースとバイト単位で一致するかを比較（Windows の CRLF は LF に正規化）。

| ファイル | 処理系 | 結果 |
| --- | --- | --- |
| quine.py | Python 3.13.14 | OK |
| quine.js | Node.js v24.11.1 | OK |
| quine.go | go version go1.27.1 windows/amd64 | OK |
| quine.c | zig cc 0.16.0（clang、-std=c99 -Wall で警告なし） | OK |
