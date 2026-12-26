from pathlib import Path
import os


entry_path = Path(__file__).with_name("entry.txt")
entry = entry_path.read_text(encoding="utf-8")
assert entry.endswith("\n") and entry.count("\n") == 1
line = entry[:-1]
assert 1 <= len(line) <= 200

output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")
print(len(line))
