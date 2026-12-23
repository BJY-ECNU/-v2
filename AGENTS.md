# 多 Agent 协作手册（AGENTS.md v2.0）

本仓库用于 **量化从 0 到 1 学习 + 真实交易与回测系统落地**，并支持在**多台电脑（公司 / 宿舍）**及**多个 AI 智能体**之间无缝接力。

核心原则：**Git 承载代码与文件的精确变更，`STATUS.md` 承载当前全局热状态，`handoffs/` 与 GitHub Issue 承载宏观沟通、设计权衡与交接细节**，通过 Issue 编号（或 UID）一一绑定。

---

## 一、接手任务前置流程（每次必做）

1. **双机远程同步**：先执行 `git fetch` 与 `git status`，确认本地不落后于远程且无未清理冲突；如落后远程，先提示用户执行 `git pull --rebase`。
2. **加载上下文（O(1) 轻量读取）**：
   - 必读根目录 `PROFILE.md`（了解用户背景、真实薄弱点与教学风格）；
   - 必读根目录 `STATUS.md`（了解当前阶段、生效架构约定、最新交接指针与待办）；
   - 按 `STATUS.md` 指向，仅打开**最新 1 份** `handoffs/<id>.md`（禁止遍历读取历史归档目录）。
   - 若环境已配置 `gh` CLI，可按需查看对应 GitHub Issue 评论区补充上下文。
3. **确认当前角色**：明确向用户说明本轮扮演的角色（见第二节），再开始执行任务。

---

## 二、轻度角色分工

本仓库支持多模型按强项轻度分工（单人手头只有某一个模型时也可兼任，交接单中注明即可）：

| 角色 | 常见适用模型 | 核心职责 | 建议 Issue 标签 |
| :--- | :--- | :--- | :--- |
| **`role:coach`**（教练 / 架构师） | Gemini / Claude | 量化知识讲解、拆解路线与开 Issue、系统架构设计、Code Review、私募面试级追问、交易复盘 | `role:coach`, `type:learning` |
| **`role:builder`**（研发 / 测试） | Codex / Claude Code | 按架构编写 Python / C++ / DolphinDB 代码、对接 SimNow 接口、编写单元测试与压测脚本、排查 Bug | `role:builder`, `type:dev`, `type:bug` |

---

## 三、中间大脑与文档维护规范

### 3.1 `STATUS.md`（热内存快照）
- **更新方式**：**覆盖更新**，永远保持 **1 个文件且不超过 100 行**。
- **内容边界**：只保留当前阶段、正在推进的活跃任务（1–3 项）、当前仍生效的架构/规则约定、最新交接单路径、下一棒角色与明确指令。已关闭的旧任务直接移除。

### 3.2 `handoffs/`（纯 Markdown 冷日志）
- **命名规则**：
  - 关联 GitHub Issue 时：`handoffs/issue-001.md`（三位补零，与 Issue 编号严格一致）；
  - 离线/未建 Issue 的轻量任务：`handoffs/ag-YYYYMMDD-001.md`（单日递增；并行分支可加模型名防撞号，如 `ag-20261223-claude-001`）。
- **只增不改与归档**：历史交接单严禁篡改；一旦对应 Issue 关闭或阶段彻底完结，将文件移入 `handoffs/archive/YYYY-MM/` 保持目录整洁。
- **格式要求**：统一使用 `handoffs/TEMPLATE.md` 的纯 Markdown 固定模板，**必须填写验证命令与结果**，杜绝“带病交接”。

### 3.3 GitHub Issue 联动（联网推荐）
- 一个完整模块 / 一节核心课程 / 一个 Bug 对应 1 个 GitHub Issue；
- 写完本地 `handoffs/issue-XXX.md` 后，若当前环境装有 `gh` CLI 且用户确认同步，可执行：
  ```bash
  gh issue comment <编号> --body-file handoffs/issue-XXX.md
  ```
  实现“写一次交接单，本地离线文件 + GitHub 网页/手机端双向同步”。

---

## 四、Git 提交与身份规范

1. **保留用户真实 Git 身份**：**禁止**修改用户的 `user.name` 和 `user.email`（保护用户 GitHub 贡献记录）。改用标准 **Git Trailer** 标明执行本次任务的智能体与角色。
2. **被动提交原则**：完成阶段性成果后，向用户汇报成果与验证结果，**经用户确认后再执行 `git commit` 与 `git push`**；禁止碎片化逐行提交。
3. **强制提交信息格式**：
   ```text
   <type>: <50字以内的核心变更描述> (Refs #<Issue编号> 或 [UID: <序号>])

   Agent: <模型名，如 gemini / claude / codex / glm> (role:coach 或 role:builder)
   Handoff: handoffs/<交接单文件名>.md
   ```
   - 常用 `<type>`：`feat`、`fix`、`docs`、`refactor`、`test`、`chore`。
   - 关闭对应 Issue 时可用 `(Closes #1)`，GitHub 将自动关联并关闭该 Issue。

---

## 五、协作红线
1. 禁止未经用户确认直接 `git commit` / `git push` 或修改用户全局 Git 配置。
2. 禁止修改历史交接单内容（如需纠偏，新增交接单说明）。
3. 禁止跳过 `STATUS.md` 更新或遗漏测试验证结果直接交接代码。
4. 涉及实盘交易代码或几百元小额实盘操作时，必须优先明确风险边界、绝不加杠杆、严禁在代码中硬编码任何账号密码或 API Key（统一放入 `.gitignore` 忽略的本地配置文件）。
