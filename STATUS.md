# 当前项目状态快照

- 当前阶段为 Stage 1 Day 1，Stage 0.5 双端验证已通过，工程摸底已完成，首课待学员作答。12 周路线见 docs/roadmap.md。
- 最新交接单为 handoffs/ag-20261223-007.md。宿舍端先由 00 总控完成本机初始化，再交 01 课堂。
- 同机共享一个工作区，执行 docs/roadmap.md 的 12 周主线。docs/archive/ 下是历史资料，不能据此认领任务。
- D000 在公司端真实双端首轮通过，宿舍端待验证。自动模式按 automation/README.md 每任务启动一次，未配置常驻服务。
- 工程任务单 tasks/D001.md 当前为 draft。双方先读 docs/engineering.md。仅在 02 确认课堂通过并改为 ready 后开工。
- 先用两档卖单说明限价和成交价，再让学员手算跨档成交数量、余量和均价。回答前不公布答案。追问快照能否确定排队位置。
- 通过后由 02 工程出任务单，DeepSeekHarness（role:builder）实现 Python 简化撮合器和测试。学员解释执行路径及边界条件。03 交易仅观察盘口。
- 00 总控协调验收。遵循 AGENTS.md，单人更新状态，保留 Git 身份，提交和推送前确认。笔记在 docs/notes/，源码在 src/，测试在 tests/。凭证不入库，实盘不加杠杆。
