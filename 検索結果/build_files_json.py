import json
from pathlib import Path

BASE = Path(__file__).resolve().parent
# siki-site が txtファイル の中にある場合（必要に応じて変更）
txt_files = sorted(
    p.name for p in BASE.glob("*.txt")
    if not p.name.startswith("検索結果")
)
(BASE / "files.json").write_text(
    json.dumps(txt_files, ensure_ascii=False, indent=2),
    encoding="utf-8"
)
print(f"files.json を更新しました（{len(txt_files)}件）")