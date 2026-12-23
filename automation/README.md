# Stage 0.5 · 本地自动交接

在仓库根目录用 Python 3.11 运行。只需 Python 标准库、Codex CLI 与 DSH CLI。Windows 优先使用桌面版内置的 dsh.cmd。CLI 进程独立于桌面会话，按任务单和上一轮审查意见传递上下文。不会操作桌面聊天窗口。

## 首次验证

- 离线测试：`python automation/test_relay.py`。不调用模型。
- 混合测试：`python automation/test_relay.py --live-review`。本地固定样例先做减法再改加法，真实 Codex 负责两轮审查。
- 双端测试：`python automation/relay.py smoke --ask-key`。在本机终端隐藏输入 DeepSeek API Key，脚本仅在当前进程使用，调用 Codex 前移除该变量。已配置 DSH headless 凭据或环境变量时可省去 --ask-key。不要把密钥放进任务单、仓库或聊天。会产生真实模型调用，缺少凭据和余额不足分别处理。
- smoke 单独运行 D000，不改变课业状态。看到 accepted 表示工程审查通过。失败看 blocked 原因，不会自动重试扣费。证据保存在 .relay/ 下，默认不进版本库。

## 日常使用

1. Codex 02 在首课验收后准备 D001.md，补齐基线、验收样例，设“状态：ready”。确认只包含授权给两个模型的非敏感信息。最后将 D001.json 的 status 改为 ready。JSON 为自动调度依据，Markdown 为业务要求，两个都需放行。
2. 每个任务启动一次 `python automation/relay.py D001 --watch`，可在 draft 时提前启动。未配置凭据则加 --ask-key。每两秒检查任务，就绪后执行，终态退出。没有 Windows 自启动或后台服务。若两份文件都已就绪可省略 --watch。
3. 仅限小型独立 Python 任务。调度器复制指定文件至临时工作区，DSH 执行开发和自测，Codex 只读审查源码及自测报告。审查者不独立运行生成的代码。自动模式下任务单由调度器更新 JSON，禁止同时手动派单。每轮最多各调用一次，至多三轮，每次 CLI 超时 30 分钟。轮数不等于费用上限。
4. 在 .relay/<run>/<轮次>/ 检查源码、builder.json 和 review.json。02 核对差异与测试证据，获认可后再纳入 src/ 和 tests/，独立复测。accepted 仅指候选实现通过审查，不等于合并、学员掌握或允许交易。00 负责进度归档。
5. 异常、凭据缺失、输出不合规、超过轮次均停机。强制中断若状态停在 building/review，先确认没有在运行的 CLI，核对 .relay 证据后由 02 重新放行。新运行会分配新目录，从原始文件重新开始。无自动提交、推送、安装依赖或账户操作。

## 边界

临时目录和输出路径校验仅约束工作区及回收的文件，系统隔离仍依赖 CLI 自身权限。只处理可信任务，不放置敏感数据。会话连续性由文件快照与审查意见实现，未接入桌面消息提醒或会话 ID 复用。跨机交接前把已确认的产出和结论写入正式文件，本地 .relay 不同步。
