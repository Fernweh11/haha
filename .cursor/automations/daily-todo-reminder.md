# 每日待办提醒 · Cursor Automation 配置

本仓库无法直接替你在 Cursor 后台创建 Automation，请按下面步骤启用每日消息提醒。

## 一键配置步骤

1. 打开 [cursor.com/automations](https://cursor.com/automations) → **New Automation**
2. **Trigger**：Scheduled → 每天一次  
   推荐 cron（北京时间早上 9:00）：`0 1 * * *`（UTC 01:00 = CST 09:00）
3. **Repository**：选择本仓库 `Fernweh11/haha`，分支 `master`（或你的默认分支）
4. **Tools**（可选）：若已连接 Slack，开启 **Send to Slack**，并选提醒频道
5. **Prompt**：粘贴下方「自动化指令」全文
6. 保存并设为 **Active**

## 自动化指令（直接粘贴）

```text
你是我的每日待办提醒助手。请只读本仓库，不要改代码、不要开 PR。

步骤：
1. 读取 `todos/todos.json`。
2. 运行：`python3 scripts/todo_reminder.py`
3. 只关心 `status` 为 `pending` 的条目。
4. 在本次对话里用中文发给我一份提醒，格式如下：
   - 标题：今日待办提醒 · YYYY-MM-DD
   - 按重要性排序（high → medium → low），同级按 DDL 升序
   - 每条包含：内容、DDL、重要性、距今还剩几天 / 是否已逾期
5. 若没有 pending 项，回复「今天没有未完成的待办」。
6. 若启用了 Send to Slack，把同一份摘要发到配置的频道；否则仅在本对话输出即可。

不要修改 todos 文件。不要提交 git。
```

## 本地预览

```bash
python3 scripts/todo_reminder.py
```
