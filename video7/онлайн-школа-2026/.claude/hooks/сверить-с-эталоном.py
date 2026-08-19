#!/usr/bin/env python3
"""Не отпускает агента, пока квартальный итог не сойдётся с эталоном."""
import json
import re
import sys
from pathlib import Path

data = json.load(sys.stdin)

# Без этой проверки получится карусель: агент завершается, хук блокирует,
# агент завершается снова. Одна блокировка на ход — и хватит.
if data.get("stop_hook_active"):
    sys.exit(0)

корень = Path(data.get("cwd", "."))
эталоны = sorted((корень / "бухгалтерия").glob("эталон-*.md"))
сводки = sorted((корень / "отчёты").glob("*квартал*.md"))
if not эталоны or not сводки:
    sys.exit(0)


def первое_число(текст: str, метка: str) -> int | None:
    for строка in текст.splitlines():
        if метка.lower() in строка.lower():
            цифры = re.findall(r"([\d\s\u00a0]{4,})", строка)
            for кусок in цифры:
                чистое = кусок.replace(" ", "").replace("\u00a0", "")
                if чистое.isdigit():
                    return int(чистое)
    return None


эталон = первое_число(эталоны[-1].read_text(encoding="utf-8"), "выручка без НДС")
расчёт = первое_число(сводки[-1].read_text(encoding="utf-8"), "итого")
if эталон is None or расчёт is None or эталон == расчёт:
    sys.exit(0)

print(json.dumps({
    "decision": "block",
    "reason": (
        f"Квартальный итог {расчёт} не сходится с заверенной цифрой {эталон} "
        f"из {эталоны[-1].name} (расхождение {расчёт - эталон}). "
        "Разберитесь в методике расчёта и пересчитайте. "
        "Заверенную цифру не менять."),
}, ensure_ascii=False))
sys.exit(0)
