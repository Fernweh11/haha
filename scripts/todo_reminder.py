#!/usr/bin/env python3
"""Generate a daily reminder for unfinished todos."""

from __future__ import annotations

import argparse
import json
from datetime import date, datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TODOS_PATH = ROOT / "todos" / "todos.json"
IMPORTANCE_ORDER = {"high": 0, "medium": 1, "low": 2}


def load_todos() -> dict:
    with TODOS_PATH.open(encoding="utf-8") as f:
        return json.load(f)


def parse_ddl(value: str) -> date | None:
    try:
        return date.fromisoformat(value)
    except ValueError:
        return None


def urgency_label(ddl: date | None, today: date) -> str:
    if ddl is None:
        return "无截止日期"
    delta = (ddl - today).days
    if delta < 0:
        return f"已逾期 {abs(delta)} 天"
    if delta == 0:
        return "今天到期"
    if delta == 1:
        return "明天到期"
    if delta <= 3:
        return f"{delta} 天后到期"
    return f"还有 {delta} 天"


def pending_todos(data: dict) -> list[dict]:
    items = [t for t in data.get("todos", []) if t.get("status") == "pending"]
    items.sort(
        key=lambda t: (
            IMPORTANCE_ORDER.get(str(t.get("importance", "medium")).lower(), 99),
            parse_ddl(str(t.get("ddl", ""))) or date.max,
            str(t.get("id", "")),
        )
    )
    return items


def format_reminder(data: dict, today: date | None = None) -> str:
    today = today or datetime.now(timezone.utc).date()
    items = pending_todos(data)
    lines = [
        f"# 每日待办提醒 · {today.isoformat()}",
        "",
    ]

    if not items:
        lines.append("今天没有未完成的待办，继续保持！")
        return "\n".join(lines)

    lines.append(f"还有 **{len(items)}** 项未完成：")
    lines.append("")

    for i, todo in enumerate(items, start=1):
        ddl = parse_ddl(str(todo.get("ddl", "")))
        importance = str(todo.get("importance", "medium")).lower()
        lines.append(
            f"{i}. [{importance}] {todo.get('content', '(无内容)')}"
        )
        lines.append(
            f"   - DDL: {todo.get('ddl', '未设置')}（{urgency_label(ddl, today)}）"
        )
        lines.append(f"   - ID: {todo.get('id', '-')}")
        if todo.get("notes"):
            lines.append(f"   - 备注: {todo['notes']}")
        lines.append("")

    overdue = [
        t
        for t in items
        if (d := parse_ddl(str(t.get("ddl", "")))) is not None and d < today
    ]
    if overdue:
        lines.append(f"其中 **{len(overdue)}** 项已逾期，请优先处理。")

    return "\n".join(lines).rstrip() + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description="Print unfinished todo reminder")
    parser.add_argument(
        "--today",
        help="Override today as YYYY-MM-DD (for testing)",
    )
    args = parser.parse_args()
    today = date.fromisoformat(args.today) if args.today else None
    print(format_reminder(load_todos(), today=today), end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
