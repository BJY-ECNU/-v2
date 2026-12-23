# Quant Learning & Trading System (-v2)

面向 2027 届量化开发 / 全栈 Quant 的 **从 0 到 1 量化学习 + 真实落地交易与回测系统** 统一仓库，内置多电脑（公司/宿舍）与多 AI 智能体协作机制。

## 目录结构
- `AGENTS.md`：多 Agent 协作核心规范（唯一真值规则）
- `CLAUDE.md` / `.agents/rules/collab.md`：多客户端自动加载入口指针
- `PROFILE.md`：个人背景画像、薄弱点与 3–6 个月学习/实盘目标
- `STATUS.md`：当前全局热状态快照（<100 行，覆盖更新）
- `handoffs/`：纯 Markdown 交接单（与 Git Commit / GitHub Issue 双向绑定，关闭后归档至 `archive/`）
- `docs/notes/`：量化学习笔记、金融规则整理与私募面试复盘
- `src/`：真实落地交易与回测系统源码（数据层 / 回测层 / 交易风控层 / 对账层）
- `tests/`：单元测试、回测账本校验与延迟压测脚本

## 跨电脑 / 新会话 3 步使用法
1. 拉取最新进度：`git pull --rebase`
2. 打开任意 AI 智能体，若未自动加载规则，发送固定口令：
   > `请先阅读根目录 AGENTS.md、PROFILE.md 和 STATUS.md，按规范接手任务。`
3. 每次收尾经你确认后，由 AI 更新 `handoffs/` 与 `STATUS.md` 并执行 `git commit && git push`（联网装有 `gh` 时可同步评论到对应 GitHub Issue）。
