#!/usr/bin/env python3
"""Проверяет, что суммы по строкам сводки сходятся с итогом."""
import json
import re
import sys
from pathlib import Path

data = json.load(sys.stdin)
path = Path(data.get("tool_input", {}).get("file_path", ""))

if "отчёты" not in path.parts or path.suffix != ".md":
    sys.exit(0)
if not path.exists():
    sys.exit(0)

ЧИСЛО = re.compile(r"([\d\s\u00a0]{4,})")


def числа(строка: str) -> list[int]:
    out = []
    for кусок in ЧИСЛО.findall(строка):
        цифры = кусок.replace(" ", "").replace("\u00a0", "")
        if цифры.isdigit():
            out.append(int(цифры))
    return out


строки, итог = [], None
for строка in path.read_text(encoding="utf-8").splitlines():
    if not строка.strip().startswith("|"):
        continue
    найдено = числа(строка)
    if not найдено:
        continue
    if "итого" in строка.lower():
        итог = max(найдено)
    else:
        строки.append(max(найдено))

if итог is None or not строки:
    sys.exit(0)

сумма = sum(строки)
if сумма != итог:
    разница = итог - сумма
    print(f"{path.name}: сумма по строкам {сумма} не сходится с итогом {итог} "
          f"(разница {разница}). Пересчитайте таблицу и исправьте файл.",
          file=sys.stderr)
    sys.exit(2)

sys.exit(0)
