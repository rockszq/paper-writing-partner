"""Validate skill integrity and rule-card sync. Run with Python 3."""

import hashlib
import sys
from pathlib import Path

skill_dir = Path(__file__).resolve().parent.parent
cards = skill_dir / "references" / "cards.md"
repo_root = skill_dir.parent.parent
source = repo_root / "\u8bba\u6587\u53bbAI\u5473\u63d0\u793a\u8bcd.md"

checks = []


def check(name, ok):
    checks.append((name, bool(ok)))


if not cards.exists():
    print("ERROR: cards.md missing")
    sys.exit(1)

text = cards.read_text(encoding="utf-8")

check("fences paired", text.count("```") % 2 == 0)
check("text blocks == 14", text.count("```text") == 14)
check("no corner brackets", not any(c in text for c in "\u300c\u300d\u300e\u300f"))
check("no NUL bytes", "\x00" not in text)
check("no stale terms", not any(t in text for t in ("\u515a\u6cd5", "\u7ea2\u7ebf", "\u88c1\u5b9a", "\u8d8a\u6743")))
check("has 8 sections", all(f"## {i}." in text for i in range(8)))

if source.exists():
    src_hash = hashlib.md5(source.read_bytes()).hexdigest()
    card_hash = hashlib.md5(cards.read_bytes()).hexdigest()
    check("cards synced with source", src_hash == card_hash)
else:
    print("INFO: source doc not found; skipped sync check")

failed = [name for name, ok in checks if not ok]
for name, ok in checks:
    print(("PASS  " if ok else "FAIL  ") + name)
if failed:
    print("FAILED: " + ", ".join(failed))
    sys.exit(1)
print("ALL PASS (%d)" % len(checks))
