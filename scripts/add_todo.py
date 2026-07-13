#!/usr/bin/env python3
"""Add a todo and sync todos/TODOS.md."""

from __future__ import annotations

import argparse
import json
import re
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TODOS_JSON = ROOT / "todos" / "todos.json"
TODOS_MD = ROOT / "todos" / "TODOS.md"
VALID_IMPORTANCE = {"high", "medium", "low"}
VALID_STATUS = {"pending", "done", "cancelled"}


def now_iso() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat()


def load_data() -> dict:
    if not TODOS_JSON.exists():
        return {"version": 1, "updated_at": now_iso(), "todos": []}
    with TODOS_JSON.open(encoding="utf-8") as f:
        return json.load(f)


def next_id(todos: list[dict]) -> str:
    nums = []
    for todo in todos:
        match = re.fullmatch(r"todo-(\d+)", str(todo.get("id", "")))
        if match:
            nums.append(int(match.group(1)))
    return f"todo-{(max(nums) if nums else 0) + 1:03d}"


def write_markdown(data: dict) -> None:
    rows = [
        "# 待办记事本",
        "",
        "最近未完成 / 进行中的 todos。可通过对话添加；每日自动化会提醒未完成项。",
        "",
        "| ID | 内容 | DDL | 重要性 | 状态 | 创建时间 |",
        "| ---- | ---- | ---- | ---- | ---- | ---- |",
    ]
    for todo in data.get("todos", []):
        created = str(todo.get("created_at", ""))[:10]
        rows.append(
            "| {id} | {content} | {ddl} | {importance} | {status} | {created} |".format(
                id=todo.get("id", ""),
                content=str(todo.get("content", "")).replace("|", "\\|"),
                ddl=todo.get("ddl", ""),
                importance=todo.get("importance", "medium"),
                status=todo.get("status", "pending"),
                created=created,
            )
        )
    rows.extend(
        [
            "",
            "## 字段说明",
            "",
            "- **内容**：要做的事",
            "- **DDL**：截止日期（`YYYY-MM-DD`）",
            "- **重要性**：`high` / `medium` / `low`",
            "- **状态**：`pending` / `done` / `cancelled`",
            "",
        ]
    )
    TODOS_MD.write_text("\n".join(rows), encoding="utf-8")


def save_data(data: dict) -> None:
    data["updated_at"] = now_iso()
    TODOS_JSON.parent.mkdir(parents=True, exist_ok=True)
    with TODOS_JSON.open("w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
        f.write("\n")
    write_markdown(data)


def add_todo(
    content: str,
    ddl: str,
    importance: str = "medium",
    notes: str = "",
    status: str = "pending",
) -> dict:
    importance = importance.lower()
    status = status.lower()
    if importance not in VALID_IMPORTANCE:
        raise ValueError(f"importance must be one of {sorted(VALID_IMPORTANCE)}")
    if status not in VALID_STATUS:
        raise ValueError(f"status must be one of {sorted(VALID_STATUS)}")
    # Validate DDL format
    datetime.strptime(ddl, "%Y-%m-%d")

    data = load_data()
    todo = {
        "id": next_id(data.get("todos", [])),
        "content": content.strip(),
        "ddl": ddl,
        "importance": importance,
        "status": status,
        "created_at": now_iso(),
        "notes": notes.strip(),
    }
    data.setdefault("todos", []).append(todo)
    save_data(data)
    return todo


def main() -> int:
    parser = argparse.ArgumentParser(description="Add a todo item")
    parser.add_argument("--content", required=True, help="Todo content")
    parser.add_argument("--ddl", required=True, help="Deadline YYYY-MM-DD")
    parser.add_argument(
        "--importance",
        default="medium",
        choices=sorted(VALID_IMPORTANCE),
        help="Importance level",
    )
    parser.add_argument("--notes", default="", help="Optional notes")
    args = parser.parse_args()
    todo = add_todo(args.content, args.ddl, args.importance, args.notes)
    print(json.dumps(todo, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
