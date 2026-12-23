# 当前项目状态快照（STATUS.md）

> 覆盖更新，严控在 100 行以内。新 Agent 接手时必读此文件 + 最新交接单。

- **当前阶段**：Stage 0（仓库与多 Agent 协作骨架初始化完成，即将启动 Stage 1）
- **最新交接单**：`handoffs/ag-20261223-001.md`
- **当前活跃 Issue**：暂无（待 Stage 1 启动时创建 `#1`）
- **下一棒建议角色**：`role:coach`（Gemini / Claude）

---

## 当前生效的核心约定
1. 一个仓库统管：量化学习笔记放 `docs/notes/`，核心交易与回测代码放 `src/`，单测与压测放 `tests/`。
2. 交接单采用纯 Markdown 固定模板（见 `handoffs/TEMPLATE.md`），Issue 关闭后移入 `handoffs/archive/YYYY-MM/`。
3. Git 提交保留用户真实账号，使用 Trailer 标明 `Agent` 和 `Handoff` 路径。
4. 实盘与仿真账号密码、API Key 严禁入库（已配 `.gitignore` 忽略 `.env` 和本地配置）。

---

## 下一棒明确任务（Next Task）
1. 结合 `PROFILE.md` 制定 **3–6 个月分阶段学习与落地项目路线图**，写入 `docs/roadmap.md`（把金融常识、事件驱动回测、DolphinDB、SimNow 仿真盘、几百元小额实盘体验穿插进各阶段）。
2. 为 Stage 1 第 1 课确定目标（如建议在 GitHub 创建 Issue `#1`），并直接开启 **第 1 阶段第 1 课** 的互动教学与练习。

---

## 当前已知风险 / 卡点
- 无。
