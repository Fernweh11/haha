# haha · 待办记事本

个人 todos：记录内容、DDL、重要性；支持对话添加；可配置每日提醒。

## 快速使用

### 对话添加

直接对我说，例如：

> 帮我记个 todo：周五前交周报，很重要

我会写入 `todos/`，并确认内容、DDL、重要性。

### 命令行添加

```bash
python3 scripts/add_todo.py \
  --content "请洋哥吃饭：5.30号之前要发出邀约" \
  --ddl 2027-05-30 \
  --importance high
```

### 预览每日提醒

```bash
python3 scripts/todo_reminder.py
```

## 每日消息提醒

Cursor Automation 无法在仓库里自动开通，请按  
[`.cursor/automations/daily-todo-reminder.md`](.cursor/automations/daily-todo-reminder.md)  
到 [cursor.com/automations](https://cursor.com/automations) 创建「每天一次」的定时任务。  
启用后，云端 agent 会每天读未完成 todos 并给你发提醒（可选发到 Slack）。

## 文件结构

```
todos/todos.json          # 结构化数据
todos/TODOS.md            # 可读记事本
scripts/add_todo.py       # 添加待办
scripts/todo_reminder.py  # 生成提醒文案
.cursor/rules/todos.mdc   # 对话添加规则
.cursor/automations/      # 每日提醒配置说明
```
