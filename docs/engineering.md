# Codex 与 DeepSeekHarness 的仓库交接

启动时先遵守 AGENTS.md，读取 STATUS.md 指定的当前任务单。没有自动唤醒或共享对话，切换工具时请用下方口令。只有任务单状态和允许范围同时匹配才开始工作。

## 接力

1. Codex 02 填写目标、基线提交、可改路径、输入输出、验收样例和测试命令。draft 仅供讨论，依赖满足后由 02 标为 ready。
2. DeepSeekHarness 确认基线为 HEAD 祖先，任务未被认领且目标路径无冲突。标记 building，写明执行者。只修改指定代码、测试和本单。不得接触凭证、真实账户或自行扩大范围。
3. DeepSeekHarness 运行测试，回填实际命令、结果、修改路径、未解决风险，标为 review。无法继续时写 blocked 和原因。仅交差异和证据，不转贴大段源码。
4. Codex 02 对照目标检查实际文件、未跟踪文件与差异，复跑关键用例，讲解并提问。需修订时列出具体失败场景，退回 ready。验收后标记 accepted。00 汇总 STATUS.md 和新增交接单。

## 同步

本机 Codex 和 VSCode 使用桌面下的 `codexworkplace\-v2`。DeepSeekHarness 的 `dsh\v2` 是指向它的 Windows 目录联接。两个入口下的编辑、删除、分支切换和暂存立即共享。只打开一个入口，切换角色前保存并刷新文件，不要同步两入口或在旧备份中开发。其他电脑直接让两个客户端打开同一克隆即可。

同机优先让两工具打开同一仓库根目录，按顺序操作，不并发编辑。不同副本必须确认远程、工作区、提交和任务版本。交出方经用户确认提交推送，接收方在干净工作区 fetch 后用 git pull --ff-only 同步。发现分叉、同名未跟踪文件或未提交改动，先保留并核对差异，禁止直接覆盖。提交与交接按 AGENTS.md 执行。

## DeepSeekHarness 启动口令

> 你是 role:builder。按 AGENTS.md 接手，读 PROFILE.md、STATUS.md、最新交接单、docs/engineering.md 与当前工程任务单。先报告根目录、HEAD 和任务状态。仅 ready 可认领，按范围实现、测试并回填。其他状态仅报告，未经确认不提交推送。

## 自动运行

详见 [Stage 0.5 调度器](../automation/README.md)。手动与自动模式二选一。自动模式只允许调度器写任务 JSON，DSH 在临时目录中产出候选代码，02 审完再纳入项目。
