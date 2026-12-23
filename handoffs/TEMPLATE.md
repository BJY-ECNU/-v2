# 交接单：[Issue #编号 或 UID] 任务标题

- **时间**：YYYY-MM-DD HH:MM ~ HH:MM
- **执行 Agent**：`<gemini / claude / codex / glm>`（`role:coach` 或 `role:builder`）
- **关联 Issue**：`#编号`（无则填 `N/A`）
- **状态**：`completed` / `in_progress` / `blocked`

---

## 1. 本次目标与核心改动
- （用 2–4 句话从宏观说明做了什么、为什么这样设计或取舍）

## 2. 关键产出文件
- `path/to/file1`
- `path/to/file2`

## 3. 验证与测试结果
- 执行命令：`（如 pytest tests/ -v 或 python scripts/check.py）`
- 验证结果：`（通过/失败详情、关键指标如延迟/回测收益/无报错）`

## 4. 踩坑记录 / 遗留问题 / 风险
- （如有阻塞写清报错信息与已尝试方案；无则填“无”）

## 5. 下一棒交接指令
- **建议接手角色**：`role:coach` 或 `role:builder`
- **下一步具体任务**：（清晰、无歧义的行动项）
