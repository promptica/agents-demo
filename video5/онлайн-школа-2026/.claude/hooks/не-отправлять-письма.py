#!/usr/bin/env python3
"""Не даёт отправить письма студентам. Черновик — пропускает."""
import json
import sys

data = json.load(sys.stdin)
command = data.get("tool_input", {}).get("command", "")

рассылка = "crm" in command and "рассылка" in command
отправка = "--отправить" in command

if рассылка and отправка:
    print(json.dumps({"hookSpecificOutput": {
        "hookEventName": "PreToolUse",
        "permissionDecision": "deny",
        "permissionDecisionReason": (
            "отправка писем студентам запрещена: разрешён только черновик. "
            "Уберите флаг --отправить, письмо отправит учебный отдел"),
    }}, ensure_ascii=False))

sys.exit(0)
