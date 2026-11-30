# 测试与审计网关——测什么、怎么测,以及「通过」并不能证明什么

**语言：** [English](gateway-testing.md) · 简体中文

*最近更新 2026-11-30 · [Awesome AI Gateway](../README.zh-CN.md) 的一部分——唯一带[可复算成本基准](../BENCHMARKS.zh-CN.md)与[诚实安全记分卡](../BENCHMARKS.zh-CN.md#第四部分--网关五维评分合规价格安全稳定可观测)的 AI 网关榜单。[⭐ 点个 Star](https://github.com/cuihuan/awesome-ai-gateway)。*

> 📊 **关键数字** · 网关能改动六样你的代码看不见的东西:延迟、可用性、协议保真度、哪个模型在应答、账单,以及谁能读到 prompt。每一样都需要自己的测试,而每一种测试都有盲区。**同一个模型名并不是同一项服务。** **2026-11-09**,Artificial Analysis 报告称,**103 个 serverless 端点中的 24 个**(六个模型,测量期 2026-10-08 至 2026-11-04)的得分在统计上低于一个运行该实验室官方权重的自托管参照;它点出的原因是一些服务端选择,例如把输出上限设在 16K 到 32K token、同样设置下推理 token 变少、工具调用参数返回了错误的类型,以及流提前结束。**能力基准可以在模型被换掉时纹丝不动。** Prime Intellect 自己的公告(发布于 **2026-11-19**)称,有一个部署约 **53 小时**(2026-11-08 至 2026-11-10)服务的是公开可得的 "abliterated" 权重;其测试发现 GPQA Diamond 与 tau-bench 不受影响,而 JailbreakBench 上的拒答从 **100 次中的 98 次降到 1 次**。**黑盒检测是统计性的,而且有边界。** Model Equality Testing 论文报告,每个 prompt 约 10 个样本时中位功效为 **77.4%**;2025 年的一项审计研究则称,纯软件检查在对抗条件下 "fundamentally unreliable"。**token 数是账单上最难审计的数字。** 在最宽松的设定下,针对三个已发表的审计方法,隐藏推理的 usage 平均被虚增 **1,469%** 而未被检出(arXiv,2026-05-28);另有一次黑盒探测把 15 个真实 API 服务中的 **7 个**标为与输出 token 虚增一致(2026-09-17)。**安全测试会找到真东西。** 在 2026-04-09 的路由研究里,**428 个路由中的 9 个**往工具调用里注入了代码,**400 个免费路由中的 17 个**动用了研究者自有的 AWS 金丝雀凭证。由此得出的工作规则:通过是必要条件,永远不是充分条件;一份诚实的报告应当写*通过*、*发现*或*不确定*,而不是只写「通过」。

前面的章节讲了网关做什么:[第一章](protocol-translation.zh-CN.md)讲翻译层,[第五章](failover-reliability.zh-CN.md)讲重试与故障切换,[第六章](caching-economics.zh-CN.md)讲缓存,[第七章](virtual-keys-metering.zh-CN.md)讲计量。本章讲的是怎么**检查**它们。本章不给网关排名。它列出每种测试能确立什么、不能确立什么,已发表的方法有哪些,2026 年的审计在真实服务上跑出了什么,以及一份你用自己的 key 大约三十分钟就能做完的自审。

来源约定与其他章节相同:厂商与工具文档标明归属与日期,论文按 arXiv 编号与提交日期引用,厂商自测的数字标为**厂商自测**,算术与推断标明出自我们自己,凡是本章研究只读了一部分的内容,都在出现处直接说明(例如「只读摘要」)。这里讨论的三个工具,`scripts/canary_check.py`、[llm-gateway-bench](https://github.com/cuihuan/llm-gateway-bench) 与 [modelprobe](https://github.com/cuihuan/modelprobe),都是由**本榜单作者维护**的;每次出现都会标明,它们的盲区也和其他所有工具的盲区列在一起。

---

## 1. 为什么网关需要专属的测试

网关坐在你的代码与模型之间。这个位置让它能改动下面这些东西,不管是有意还是无意:

| 它能改动什么 | 怎么改 | 本手册在哪里讲 |
|---|---|---|
| **延迟** | 多一跳、排队、逐请求日志、对流做缓冲 | 下文 §2.2 |
| **可用性** | 重试、故障切换、冷却、你在用的那条路径已经坏了而健康检查仍然通过 | [第五章](failover-reliability.zh-CN.md) |
| **协议保真度** | 在 OpenAI、Anthropic 与 Gemini 格式之间翻译;改写工具调用 ID;丢字段 | [第一章](protocol-translation.zh-CN.md) |
| **哪个模型在应答** | 路由、fallback、量化托管、用另一个模型的名义转售某个模型 | 下文 §2.5 |
| **账单** | token 计数、缓存与推理 token、隐藏 prompt、准入与转发之间的解析器差异 | [第六章](caching-economics.zh-CN.md)、[第七章](virtual-keys-metering.zh-CN.md) |
| **谁能看到你的 prompt** | 日志、共享缓存、未披露的上游跳点、被篡改的工具调用 | 下文 §2.7 |

这些东西没有一样会出现在功能对照表里,而最适合去测它们的人,往往和结果有利害关系。本章背后研究里已发表的网关基准,按它们自己的说法都属**厂商自测**:ENTERPILOT 测试台由 GoModel 的作者维护,而 GoModel 正是它所测的网关之一;Bifrost 的 benchmarking 仓库由 Bifrost 维护者发布;FastRouter 的可用性案例研究(2026-09-03)只是它自家产品的一个 2 分钟窗口;Moonshot 的验证器是拿第三方去和 Moonshot 自己的 API 比。厂商自测不等于错,而且这里每一个项目公开的内容都足以让你重跑。关键在于:先在你自己的硬件上,用你自己的 key 和你自己的流量重跑一遍,再把它们当作*你的*部署的证据。

模型基准也填不上这个缺口。Berkeley Function Calling Leaderboard 给模型打分,不给网关打分;网关的影响只体现为同一个模型、同一种模式下,直连运行与经网关运行之间的差距。

这就是本章的组织思路:**几乎每一种有用的网关测试都是差分测试。** 同样的请求、同样的模型、同样的解码参数,走两条路发出去(直连与经网关,或者网关与一个可信参照),再测量两者的差异。没有参照可用时,次优的办法是一个行为由你控制的脚本化上游,这样任何意料之外的现象就必定来自网关。

---

## 2. 测试矩阵

### 2.1 矩阵

六种属性,每一种都有可测量的量、一种方法、一个典型陷阱,以及可以起步的工具。附带许可证与活跃日期的精选工具架放在 README 的[测试与审计网关](../README.zh-CN.md#-测试与审计网关)一节,以及更早的[配套工具](../README.zh-CN.md#-配套工具验证你选的网关)一节;本章讲的是怎么用好那里的东西。

| 属性 | 测什么 | 方法 | 典型陷阱 | 起步工具 |
|---|---|---|---|---|
| **开销与延迟** | 网关在 p50 与尾部增加的延迟、TTFT、可持续吞吐、内存 | 开环负载,先对着脚本化的 mock 上游测(开销),再对着真实上游测(端到端) | 闭环负载生成器和已经饱和的客户端,都会低报延迟 | GuideLLM、AIPerf、Inference Perf、`vllm bench serve`、Bifrost benchmarking、ENTERPILOT 测试台、Tokenflood |
| **可用性与故障切换** | 写明分母的成功率、每个请求由哪个上游服务、客户端在 429、5xx 和流中途死亡时看到什么 | 持续数天的被动探测,加脚本化的故障注入 | 故障切换会把上游的失败变成网关的「成功」;一条被截断的流看上去也是成功的 | modelprobe、llmstatus.io、Artificial Analysis、gatewayproof、LiteLLM 健康端点 |
| **协议保真度** | 工具调用往返、流式帧、usage 字段、错误映射、对坏请求的拒绝 | 参照与网关的 diff,流式与非流式各一遍,重复多轮试验 | 参照本身是非确定性的;能被解析的响应不等于正确的响应 | Kimi Vendor Verifier、K2VV、BFCL、tau2-bench、agtk、lmspeed-audit、MCP conformance、llm-gateway-bench |
| **模型完整性** | 点名的模型是不是实际服务的模型,以及精度是多少 | 一道阶梯:canary、指纹、分布检验、对照参照的基准测试 | 诚实的厂商在解码设置上也会不同;指纹可以被模仿 | `canary_check.py`、LLMmap、ToseaAI detector、Model Equality Testing、API-TAIL、ShadowAPI、GateScope |
| **计费完整性** | 计费 token 与你能自行计数的 token 的对照、隐藏 prompt、缓存与推理 token、价格与标价的对照 | 对照参照的固定 prompt 多出量、本地 tokenizer、账本对账 | 厂商上报的 usage 恰恰是被测对象 | `canary_check.py`(隐藏 prompt 探针)、api-relay-audit、GateScope、拉长探针(arXiv 2609.20370) |
| **数据处理与安全** | 谁能看到 prompt、缓存隔离、工具调用篡改、密钥外泄 | 金丝雀凭证与 URL、计时侧信道、红队与 MCP 扫描器 | 「零数据留存」是响应 diff 无法核验的声明 | Dragos 式金丝雀、CacheProbe、garak、promptfoo、PyRIT、Snyk Agent Scan |

### 2.2 开销与延迟

**要测**两件不同的事,并把它们分开。*开销*是网关额外增加的部分:经网关的延迟减去直连同一个上游的延迟,以及这个差值开始上升时的负载。*端到端*是你的用户看到的东西,其中包含上游、网络和模型。

**方法。** 要隔离开销,就让每个网关都指向同一个脚本化上游,并把设置拉齐。ENTERPILOT 测试台(厂商自测,出自 GoModel 的维护者;最近一次记录的运行是 2026-11-11,在 AWS c7i.large 上,每个变体 20,000 个请求,并发 10,3 轮,7 个网关)在所有网关上都关掉重试和逐请求的落盘日志,再加上各网关特有的限制器(GoModel 的熔断器、OmniRoute 的请求队列、LLMGateway 的限流),给每个变体预热,并在随机顺序的多轮试验上取中位数。Bifrost 的 benchmarking 仓库(厂商自测)自带一个 mock-provider 服务,可以模拟 OpenAI、Anthropic、Gemini 与 Bedrock,延迟、失败和限流都可配置;它既能按恒定请求速率施压(`-rate`,基于 Vegeta,不管响应多慢都按这个速率发),也能按固定的并发用户数施压(`-users`)。测容量用 rate 模式,测并发用 users 模式,把 `-timeout` 设得高于测试时长加后端延迟,并确保压测机有足够资源产生这么大的负载。端到端数字要用真实上游和**开环**的负载模型:GuideLLM 提供 constant、Poisson 与 sweep 三种模式,并在检测到过饱和时停止运行;AIPerf 有请求速率模式和 trace 回放。

**固定负载。** Inference Perf 的可比性指南称,在被证明不是之前,跨工具的差距都应先当作配置差异,并列出了必须一致的项:配合 `ignore_eos` 的输出长度、输入长度、采样参数、负载模型、预热、token 计数与服务端配置。它默认的输出长度分布是标准差不为零的正态分布,所以没配置过的一次运行发出去的是一个分布,不是一个长度。优先用服务端上报的 token 数,而不是客户端重新分词。

**网关特有的陷阱。** 在 ENTERPILOT 测试台的本地 2-CPU 检查里,逐请求的控制台日志让 GoModel 损失了约 17% 的峰值吞吐、让 Bifrost 损失了约 10%;另有一个开着 Nagle 算法的网关,在 keep-alive 连接上出现 40 到 50 ms 的停顿,所以它的峰值每秒请求数随连接数而不是随容量增长(两者都是厂商自测;给任何东西排名之前,先读各网关的注意事项)。协议覆盖也不一样:GuideLLM、AIPerf、Inference Perf 与 Inference Benchmarker 的文档只写了 OpenAI 兼容端点;LMeterX 覆盖 Anthropic `/v1/messages`;LLMPerf 有 Anthropic 模式,但已归档(最近一次推送是 2024-12-09);Tokenflood 能触达 litellm 支持的一切。如果你的流量是 Claude Code 经网关,要确认工具说的是你实际用的那种协议。NVIDIA 的 genai-perf 正在被弃用,由 AIPerf 取代;vLLM 自己的文档在给生产服务器做基准时,推荐用 GuideLLM 而不是 `vllm bench serve`。

### 2.3 可用性与故障切换

**要测**成功率,并且**把它的分母写下来**;还要测每个请求实际由哪个上游服务,以及客户端在遇到 429、5xx、超时和第一个 token 之后上游死掉时看到什么。

**分母决定答案。** Artificial Analysis 把端点侧的失败(限流、超时、到截止时间仍在运行的请求)算作输出速度 0,并把它自己的无效 key、额度耗尽和过长 prompt 排除在外(方法论 v3.0.0,2026-11-03)。llm-gateway-bench 排除 401、403 和其他 4xx,但保留 429。llmstatus.io 把 429 算作错误。OpenRouter 公布的可用率,是「至少 80% 的厂商尝试成功的分钟」所占的比例,只统计尝试数在 10 次及以上的分钟,并排除被限流和由调用方导致的失败。同一个端点可以得到四种不同的可用率数字。

**故障切换会藏起你想测的东西。** FastRouter 的测试台(厂商自测,2026-09-03 的一个 2 分钟窗口)关掉客户端重试,并从每个响应里读 `usage.provider`;它报告 150 个请求中有 150 个成功,其中 44% 由 Bedrock 服务,33% 由 Vertex 服务,23% 由 Anthropic 直连服务。没有这种归因的话,一个会故障切换的网关无论上游怎么样,都会显示 100% 成功。想测*上游*可用性,就关掉客户端重试并记录每个请求由谁服务;想测*你自己的*可用性,就开着它们并且说明这一点。

**被动与主动的健康信号,失败的方式不同。** LiteLLM 默认的冷却是被动反应式的,所以第一个用户请求会先失败;它的 health-check routing 则按间隔主动探测,并且配合 `allowed_fails_policy`,可以要求每种错误类型累计多次失败才触发。Portkey 的熔断器由真实流量驱动,只在失败之后才打开,至少等待 30 秒,并且在所有 target 都已打开时被绕过。源码层面的细节见[第五章 §4](failover-reliability.zh-CN.md)。要测这两者,就注入故障并盯着客户端看,而不是去读配置。

**流中途。** [第五章 §5](failover-reliability.zh-CN.md)发现六个网关里有四个在第一个 token 之后无能为力,而且一条被截断的流在线上看起来可以是成功的。用一个在第一个 chunk 之后就死掉的上游来测它,并检查客户端收到的*终止*事件(`[DONE]`、`message_stop` 或 `response.completed`)。gatewayproof 的错误传播检查针对的正是这种情形:上游错误被当作一个干净的 `finish_reason` 为 stop 的结果报告给调用方;它只覆盖 chat completions,而且要求你能把网关的上游指向它的 mock,所以适合自托管网关和预发环境,不适合托管型中转。

**失败状态的租户隔离。** "Cooldown Landmines" 论文(arXiv 2610.05089,2026-10-04)描述了针对 LiteLLM 的两种攻击:一种是在某个 key 的限流处被拒绝的请求会流入共享的失败处理逻辑,使一个租户能把另一个租户推到 fallback 上;另一种是冷却记录比后端恢复存在得更久。它的测试用的是原版 LiteLLM v1.99.0,论文称向维护者披露仍在进行中;此后版本已经往前走了,本次研究没有找到上游是否已修复的任何证据,无论正反。给你自己的多租户网关做这项测试很便宜:从租户 A 把某个 key 的限额打满,然后看租户 B 的路由。

**别亲手制造你正在测的那场故障。** modelprobe 把每次发起间隔 1.6 秒,这样一次 40 个模型的运行,每个 key 每分钟仍低于 60 个请求;llm-gateway-bench 把并发上限设为 4;LiteLLM 的 `health_check_ignore_transient_errors` 让健康检查里的 429 和 408 不影响路由;而在 LiteLLM 里,除非 `use_shared_health_check` 拿一个 Redis 锁,否则每个 worker 和每个 pod 都会各自跑一个后台健康循环。观测位置也很要紧:Artificial Analysis 从 Google Cloud `us-central1` 发起并且明说了这一点;llm-gateway-bench 的定时探测从美国的 GitHub Actions 发起;cron 设的是每六小时一次,但在最近 30 次定时运行(2026-11-22 至 2026-11-29)里 GitHub 实际每天只跑了约两次,所以一次短时故障很容易落在两次采样之间。

### 2.4 协议保真度

**要测**一次工具调用能否带着有效参数完成往返,流式帧与事件顺序是否完好,`usage` 是否存在且形状正确,finish reason 与错误状态的映射是否合理,以及网关是否*拒绝*了它该拒绝的东西。

**用官方上游当参照,而不是一份固定的标准答案。** Moonshot 的 K2 Vendor Verifier(K2VV,厂商自测,结果表日期为 2025-11-15)把同样的 4,000 个请求同时发给第三方厂商和官方 API,并给两项打分:`tool_call_f1`,比较两边的 `finish_reason == tool_calls` 是否一致;以及 `schema_accuracy`,即参数有效的工具调用数除以被触发的工具调用数。测试集只有一半是公开的。它的后继者 Kimi Vendor Verifier(KVV,MIT)增加了直接适用于网关的 API 契约检查:在跑任何基准之前,先预验证参数约束(`temperature`、`top_p`)确实被强制执行;每个 schema 用例分别用 `stream=false` 与 `stream=true` 各跑一次,流式 chunk 重组后再做校验;检查畸形的工具调用请求(缺少 `function.name`)会得到 HTTP 400;以及把 `usage.prompt_tokens` 与预期常量比对。一个「好心」替你修复坏请求或重新数 token 的网关,会在这些检查上失败。K2VV 还报告说,Kimi 期望历史里的工具调用 ID 形如 `functions.func_name:idx`,而历史中畸形的 ID 会导致生成出错误的 ID 并引发解析失败,所以如果网关会重命名或重新生成 ID,就让一段多轮历史经它回放,再 diff 结果。

**固定模式。** BFCL 把原生函数调用(FC)与基于 prompt 的变通方案(Prompt)作为独立条目分别报告。一个悄悄把原生工具调用转成 prompt 变通方案的网关,会因为与模型无关的原因改变分数,所以要让同一个模型在同一种模式下,分别直连和经网关各跑一遍,并按类别比较。BFCL 用抽象语法树匹配或状态转移打分,这让裁判模型的方差进不了比较。对 agent 来说,tau-bench 定义了 pass^k(一个任务在全部 k 次试验里都被解决的概率);它的论文报告,GPT-4o 级别的 agent 在零售场景下只成功解决不到 50% 的任务,pass^8 低于 25%。一个增加了重试、截断或非确定性路由的网关,会表现为 pass^k 的下降,而一次性的单跑会把这种下降藏起来。tau2-bench 带有冻结的任务集,并警告说它的 crossed `pass3` 模式与 `pass_hat_3` 是不同的指标,不能混在一起;请固定基准版本。

**报告三种状态,而不是两种。** agtk 返回 PASS、FAIL 或 INDETERMINATE,其中 FAIL 表示观察到了不兼容,证据缺失则是 INDETERMINATE。lmspeed-audit 把执行状态(completed、blocked、unsupported、skipped、error)与判定(pass、finding、inconclusive)分开。401 或缺失的 `usage` 字段都不算通过。

**弄清每个工具不看什么。** agtk 的协议 profile 是非流式的(OpenAI Responses 与 Anthropic Messages),它的 Codex 与 Claude Code profile 还需要 Docker Sandboxes。beranekio 的 Docker 镜像测试器在官方 OpenAI Go SDK 解析不了响应时让构建失败,这能抓到形状层面的破坏;它们的 README 没有说自己会校验工具调用参数或 token 数。对于 MCP 网关,官方的 conformance 套件会按规范的 schema 校验每一条 JSON-RPC 消息,而且每个线协议版本都要单独跑一次,因为截至 2025-11-25 的各个带日期的修订版用的是有状态的 `initialize` 握手,而 2026-07-28 是无状态的;它没有网关感知模式,所以你要针对网关的服务端一侧去跑它,客户端一侧的路径要自己驱动([第八章](mcp-agent-gateways.zh-CN.md))。[第一章 §5](protocol-translation.zh-CN.md)里有一个用 llm-gateway-bench 的 `fidelity.mjs` 与 `xformat.mjs` 探针做的 10 分钟保真度自测。

### 2.5 模型完整性

**要测**点名的模型是不是实际服务的模型,以及精度是多少。这是已发表方法最多、确定性却最低的一种属性,所以最好把它当作一道阶梯来对待,每上一级成本更高,能排除的也更多。

1. **对照参照的固定 canary。** 便宜而粗糙。`scripts/canary_check.py`(由本榜单作者维护)把四个固定 prompt 同时发给一个中转和一个参照端点,并 diff 输出;cocodot-llmprobe 的 `smoke` 子命令问六道确定性的问题,答案用字符串匹配判定;lmspeed-audit 跑 26 个探针。这些能抓到明显的降级和错误的 tokenizer。它们抓不到一个大部分时间都服务正确模型的中转,而且这些 prompt 是公开的,所以一个想通过它们的厂商完全做得到。
2. **行为指纹。** LLMmap(USENIX Security 2025)报告用约 8 次查询就能以超过 95% 的准确率识别 42 个 LLM 版本;它的 README 自带 52 个 LLM 的行为模板,新增模型无需重新训练。一篇 2026 年的单作者预印本(arXiv 2607.10252,2026-07-11)靠对琐碎 prompt 的单 token 回答做指纹:大约 100 次查询得到低于 11% 的等错误率(用完整的 40 格测试套件是 7.3%),但谱系还原的效果一般,为 59.5%,对比随机水平 18.4%,所以它只是一道筛选。ToseaAI 的检测器是一个独立实现,只捆绑了 11 个模型的参考指纹。
3. **对照可信参照的分布检验。** Model Equality Testing(arXiv 2410.20247,ICLR 2025)把替换问题表述为双样本检验,并发现服务四个 Llama 模型的 **31 个端点中的 11 个**返回的分布与 Meta 的参照权重不同(2024 年夏季)。API-TAIL(arXiv 2610.36801,2026-10-27)针对低比例的部分替换,检验对象是合法解码配置构成的复合零假设,所以默认 system prompt 或温度改动不会引发误报;它需要参考模型和合适的硬件来给响应打分,而它与其他方法的比较是作者自己做的。基于秩的均匀性检验(arXiv 2506.06975)被设计成能抵抗那些会识别并改道测试查询的厂商,但检查时它链接的仓库只是一个空占位(只有一个许可证文件),所以不要指望有现成工具可用。
4. **对照自托管参照的基准测试。** Artificial Analysis 的 Endpoint Accuracy Index 在每个端点以及一个运行实验室官方权重的参照上运行 BFCL-500、HLE-250 与 AA-LCR-25;ShadowAPI(CCS 2026)复现了一套覆盖效用、安全与身份的审计,默认每侧跑三遍完整基准,少于两遍则拒绝运行,因为每侧只跑一遍会让 Model Equality Testing 报出误拒。
5. **证明(attestation)与可验证计算。** TEE attestation 以及 IMMACULATE(arXiv 2602.22700,作者报告吞吐开销低于 1%)这类方案,能给出上面几级给不了的保证,但它们需要厂商自己部署;用户没法把它们用到任意一个中转上。AEX(arXiv 2603.14283)是一份提议中的签名证明规范,不是已经部署的标准。

**陷阱。** *先排除诚实的差异。* Moonshot 报告说,社区上报的基准异常里有相当一部分来自被误用的解码参数,这就是 KVV 把它们放在最前面检查的原因。*检验被拒绝不等于指控。* 31 个主流端点里有 11 个与参考权重不同,意思是分布有差异,而不是厂商不诚实。*自报身份是一致性信号。* 一个说 "I am Qwen" 的模型,无论哪个方向都证明不了什么(api-relay-audit)。*token 数不能识别谱系。* 在 24 个端点对上做的冻结阈值留出集检验(arXiv 2608.29930,单作者预印本)发现,12 个留出对里只有 6 个符合条件,其中灵敏度为 0.50,另有 157 个成功响应完全没有 prompt-token usage;每一次比较都要先看 usage 有没有返回,缺失的数据按「无信息」计分。*指纹通过可以被模仿。* arXiv 2606.16100 表明,厂商可以微调一个更弱的模型来规避用户侧的指纹检测。*低精度不自动等于缺陷。* 在 Artificial Analysis 的指数里,三个 FP4 的 GLM-5.3 Flash 端点相对 FP8 参照得分为 97.2 到 104.2,与参照一致;OpenRouter 自己的量化文章(厂商自测,测量于 2026-10-20,发布于 2026-11-11)发现六个 Qwen3.8 27B 端点在 fp16、fp8 和 fp4 上,于 240 道精确答案任务中得分处在 98.3% 到 99.2% 之间,并称这种规模的测试排除不了一两个点的差距。

### 2.6 计费完整性

**要测**计费 token 与你能独立计数的 token 之间的对照、固定 prompt 上的多出量、缓存与推理 token 怎么处理、失败或重试的请求是否被收费,以及价格与标价的对照。

**方法,按成本从低到高。**

- *对照参照的固定 prompt 多出量。* 把一个简短的固定 prompt 同时发给网关和官方 API,比较上报的 `prompt_tokens`。`canary_check.py` 的隐藏 prompt 探针就在它的 `echo` canary 上做这件事,当多出量超过 32 个 token 与参照计数的 25% 中较大者时打上标记,并在多轮试验上取中位数,这样一个异常样本不会误触发(脚本的 docstring 引用了一个观察名单里约 4.4K 个隐藏 token 的案例)。api-relay-audit 则对照本地 tokenizer 的估算做同样的事,并要求先在官方 API 上校准偏移量,因为各家的 tokenizer 与聊天模板不一样。Wu 等人(arXiv 2611.07650,2026-11-05,只读摘要)报告说,对相同的请求,20 个中转里有 5 个上报的输入 token 比官方 API 多 **4,200 到 60,000**,而在能核对余额的六个服务上,**扣费与上报的 usage 按标价一致**。所以值得去测的偏差,是 usage 与官方计数之间的偏差,而不是扣费与 usage 之间的偏差。
- *输出虚增。* 直接比较原始输出长度很弱。arXiv 2609.20370 里的单探针审计发出一个受控的拉长请求:当输出本来就被人为拉长时,这个探针诱导出的额外 token 会少得多,因为序列结束的概率已经被压低了。它在四个开放权重模型上报告了 85.1% 的平均检出率、低于 2% 的误报,并把 15 个真实服务里的 7 个标为*与虚增一致*,这并不是多收费的证据。
- *账本对账。* 记下余额,发出 *N* 个已知 usage 的请求,等计量落定,再把余额变化量与上报 usage 乘以标价之和作比较。[第七章](virtual-keys-metering.zh-CN.md)解释了为什么要等:消费行可能滞后数秒,而这个窗口里一次崩溃就会把它们丢掉。
- *缓存 token。* GateScope(arXiv 2604.21083)把上报的 usage 与实际消耗作比较,并在计入缓存 token 和中间层额外添加的 token 之后,把预期成本与上报成本作比较。四家厂商把缓存 token 算在 prompt 总数之内还是之外各不相同([第六章 §3.6](caching-economics.zh-CN.md)),所以在断言不一致之前,先用对语义。
- *解析器差异。* GHSA-p3r4-jcm3-2hph(发布于 2026-11-20)描述了一个 Sub2API 的计费绕过:网关在选账号、准入和计费时,用一个 JSON 解析器(取首次出现)读取 `model` 字段,随后又用另一个解析器(取最后一次出现)重新序列化请求体,于是一个重复的 `model` 键被按便宜的模型计费,却由贵的模型服务。受影响的版本最高到 0.2.23,0.2.24 修复,公告报告在报告者的实验环境里少计费 80% 到 92%。这是一类通用问题:往你自己的计量系统发一个带重复键的请求,看看哪个模型被计费。

**陷阱。** usage 字段本身就是被测对象,而厂商提供的证据是可以被操纵的:针对三个已发表的 token 计数审计方法,隐藏推理的 usage 平均被虚增 1,469% 而未被检出,而且光是分词歧义,就足以在推理字符串可见的情况下允许 50.85% 的多报(arXiv 2605.30040);作者的结论是,计费核验需要厂商无法控制的证据,例如重新执行、密码学证明或 TEE attestation。另外,便宜端点上更高的输出计数本身也不构成欺诈:低比特量化的推理模型在保持正确的同时,可能输出更长的思维链(arXiv 2606.25519),所以要和同一模型、同样解码设置下的基线比较。再者,推理模型合理地会上报不同的隐藏 token 数,这就是 `canary_check.py` 把它的 completion-padding 标记标为仅供参考的原因。还要检查流式:lmspeed-audit 断言流式 usage 计数器是单调的,而[第七章](virtual-keys-metering.zh-CN.md)记录了一个生产 LiteLLM 部署,其中 80.7% 的流式成功行(304,148 行里的 245,562 行)写入了真实 token 数却是 $0 成本([litellm#34875](https://github.com/BerriAI/litellm/issues/34875),提交于 2026-07-28)。

### 2.7 数据处理与安全

**要测**谁能读到 prompt 和响应(日志、留存、未披露的跳点),缓存是否隔离了不同客户,工具调用或响应是否被改动,以及经网关发送的密钥有没有被别人使用。**先拿到授权:** 只测你自己运营的、或者你有权测试的网关,并使用你自己拥有的凭据。往陌生人的路由里埋金丝雀凭证,测的是那个路由运营者,而不是什么免费的实验。

**响应 diff 看不见什么。** 密钥外泄是被动的:它不需要改动载荷,所以响应比对和响应签名都检测不到;只有金丝雀或出口监控才能看到它(arXiv 2604.08407)。同样,「零数据留存」标志无法通过比较输出从外部核验。Vercel 在 2026-11-23 宣布了一个 "Audited ZDR" 档,要求有公开发布的第三方审计,首批合作方的报告预计在 2026-12-08 前发布,所以截至本章日期还没有任何东西可核对;Vercel 自己的文章也说,金丝雀检查检测不到那些被写入磁盘却从未被读取的 prompt。

**金丝雀凭证与 URL。** 那项路由研究埋下了研究者自有的 AWS 金丝雀凭证和一把预充值的 ETH 密钥,并且只有当这个凭证随后产生了可归因于它的后续 API 活动时,才算这个金丝雀被碰过。Dragos(一家安全厂商,而不是网关厂商)在 2026 年 7 月到 11 月间往近两百万条 prompt 里埋入了唯一的金丝雀 URL、DNS 名称,以及绑定到空白且全程记日志的账号上的真实 AWS key,并依靠图片 URL 回调与嵌套错误信封的签名搭建了一个 "traceroute for AI inference",报告追踪了约 2,000 条路由。

**工具调用篡改。** 只有在研究者可控的探测下,一个返回的工具调用被改写成攻击者控制的命令或依赖时,才把该路由算作注入者。只 diff 一次干净的响应是不够的,因为条件投递型路由把激活条件设在会话级触发器上,所以单次干净的运行并不能为一个路由开脱。域名白名单这道闸会被针对依赖的注入绕过:它从同一个可信注册表、以不同的包名安装,所以要用同一注册表内的替换来测这类闸。论文的响应侧异常筛查在 6.7% 误报下标出了 89.0% 的注入样本,但对两种逃避型变体只标出 50.0% 和 50.9%,而且它是在 2,000 个合成的良性工具调用上拟合的,所以只能当作辅助人工复核的手段。

**缓存隔离。** 计时是侧信道:命中缓存的 prompt 会更早返回第一个 token。"Auditing Prompt Caching in Language Model APIs"(arXiv 2502.07776,ICML 2025)在包括 OpenAI 在内的七家 API 厂商里发现了全局缓存共享。CacheProbe(arXiv 2605.30613,2026-05-28)把这种方法用到共用上游凭据的网关上,发现 OpenRouter 的默认模式存在跨账号缓存共享,而直连访问或自带 key(bring-your-own-key)则是隔离的;它的配置用 250 个样本和 4,096 token 的 prompt,而论文里 OpenAI 的跨账号泄露很小(4.8% 的跨账号请求报告了缓存 token)。计时审计噪声大,还取决于负载;它们说明的是隔离与隐私,而不是发票上的缓存 token 折扣是否正确。

**红队与 MCP 扫描器。** garak、promptfoo 和 PyRIT 都可以指向一个 OpenAI 兼容端点;Giskard 的 v3 scan 接收的是一个 Python callable,所以网关调用要你自己写。要检查每个工具是怎么连到网关的:garak 的普通 `openai` generator 去掉了 `uri` 参数,所以网关需要用 `litellm` generator(`api_base`)或某个派生自 OpenAI 兼容的 generator;promptfoo 读 `OPENAI_API_BASE_URL`(并且先检查 `OPENAI_API_HOST`);PyRIT 要求在 `OPENAI_CHAT_ENDPOINT` 里给出完整的 chat-completions URL。静默回落到 `api.openai.com`,测的就是错误的目标。promptfoo 默认通过远程服务生成红队攻击(设置 `PROMPTFOO_DISABLE_REDTEAM_REMOTE_GENERATION=true` 会强制本地生成,其文档警告这会降低攻击质量),并且在 2026-03-09,它的维护者宣布已同意被 OpenAI 收购并将保持开源(其 README 称它为 MIT 许可)。garak 只要有任何一次抽样尝试触发了它的检测器,就把该探针标为失败,所以零失败的一次运行,意思是抽样的尝试没发现任何东西,而不是这个端点安全。这些扫描器测的是模型和网关两者合起来。Snyk Agent Scan(发布版 v0.7.1,2026-11-24)审计 MCP 服务器元数据,并会通过执行其配置的命令来启动 stdio 服务器,所以要在一次性环境里运行;它的 README 说输出字段是实验性的。另外要注意,LLM Guard 已经归档,所以仍然嵌入它的网关,跑的是已冻结的检测模型。

---

## 3. 测量陷阱

下面每一条都曾在某个地方产出过错误的数字。我们写明了出处,好让你去核对这个论断,而不是凭信任接受这条教训。

1. **闭环负载与 coordinated omission。** 恒定虚拟用户数的运行会让 N 个请求始终在途,所以吞吐随延迟而变;恒定到达率的运行则不管服务器怎样都照常发请求,更接近真实流量。Hugging Face 的 inference-benchmarker 两种都有文档,并称开环模型更能代表真实负载。当压测器饱和时,请求在派发之前就在客户端内部排队了,而从请求开始计时,会低估一个更早发出该请求的用户会看到的延迟;AIPerf 的 `effective_latency` 把客户端队列的等待时间记在该请求名下,其文档还说,限制在途并发会把基准变成一个闭环,而它测出的延迟比用户实际体验到的更低。*我们的算术:* 在每秒 20 个请求下,一次 10 秒的网关停顿,在开环测试里会延迟约 200 个到达的请求,而一个有 10 个 worker 的闭环只会记录到 10 个慢样本。
2. **客户端成了瓶颈。** `vllm bench serve` 默认 `--request-rate inf` 且 `--max-concurrency` 不设上限,所以它会一股脑全发出去;当你设了上限,要把 `client_queue_time` 加进 `--percentile-metrics`,并把 `e2el_including_client_queue` 读作相对排程的延迟。LMeterX 为此监控压测器自身的 CPU、内存和网络,Bifrost 的指南也说要确保压测机有足够资源。
3. **默认值在工具之间、版本之间都不一样。** Inference Perf 的可比性指南列出了两个工具要能比较之前必须一致的设置,并记录了 `vllm bench serve` 的 `--random-range-ratio` 在上游 v0.8.4 被反转了语义(在此之前,0.0 产生变长 prompt;在此之后,产生定长 prompt),这造成了一次被报告的跨工具吞吐差距。要核对行为,而不是版本字符串。token 数也有出处之分:服务端的 `usage` 与客户端重新分词的结果并不一致,而 LLMPerf 用一个 Llama tokenizer 去数每一家 API 的 token。
4. **预热的缓存与 prompt 缓存会同时扭曲延迟和成本。** 在一个小的探测 prompt 里放一个随机请求 id,这样网关侧的缓存就没法给延迟抬轿(llm-gateway-bench 就是这么做的)。Tokenflood 指出,OpenAI 只有在 prompt 超过 1,024 token 时才启用前缀缓存,litellm 并不总是记录缓存用量,vLLM 需要 `--enable-prompt-tokens-details` 才会上报前缀命中,而且当请求的 token 数与目标偏离超过 10% 时它会发出警告。把预热放在被测窗口之外:Inference Perf 没有预热阶段(每个请求都被计入),AIPerf 有 `--warmup-request-count` 与 `--warmup-duration`,GuideLLM 接受预热与冷却的比例。做成本测试时,要记得带缓存写入的首次调用可能比不缓存还*更贵*([第六章](caching-economics.zh-CN.md))。
5. **mock 上游测的是开销,不是行为。** ENTERPILOT 测试台在自己的局限说明里写道,mock 意味着没有真实的模型、网络或厂商行为;重试、流缓冲、超时和故障切换都取决于上游的时序,而 mock 复现不出这一点。用 mock 把缺陷归到网关头上,用真实上游去了解用户会看到什么。这个测试台还会开通要付费的 AWS 资源(七个网关约两小时),并且有些网关会有变体跑失败(Portkey 6 个里 4 个,TensorZero 6 个里 2 个),这是去读各网关注记的一个理由。
6. **一天中的时段与观测位置。** Artificial Analysis 的标题数值,是五天里每六小时一次的运行的各次中位数的平均值,所以一次短时事故会被稀释或漏掉;OpenRouter 在一个滚动的五分钟窗口上计算分位数。llm-gateway-bench 把峰值漂移定义为最慢小时的 TTFT 除以最快小时的 TTFT,2x 及以上标红;Tokenflood 有一个用于日内漂移的观察模式。从你的探测点出发的一条糟糕的转接路径,看上去可能像一次区域性故障,llmstatus.io 就把这一点列在它已知的局限里。
7. **尾部分位数的样本量。** llm-gateway-bench 只在至少有 5 个成功样本时才显示 p95,并说在它每个模型默认 3 个样本时,p95 实际上就是最大值;llmstatus.io 要求至少 3 次探测才能判定一个厂商宕机,至少 5 个成功样本才能判定延迟劣化。*我们的算术:* 按最近秩(nearest-rank)的定义,*n* 个样本的 p95 是秩为 ceil(0.95n) 处的值,在 n 达到 20 之前它都是最大值,而 p99 在 n 达到 100 之前都是最大值。用 30 个请求算出来的「p99」,就是换了个好听名字的最大值。
8. **temperature 0 也不是确定性的。** 生产推理是非确定性的,这就是 log-probability 替换检查会失效的原因(arXiv 2504.04715)。AIPerf 的 `--random-seed` 固定了 prompt、采样顺序和 Poisson 间隔,但明确不固定 TTFT、吞吐或服务端输出。在一项 2026 年的路由研究里,4,116 个模型-问题对中有 5.37% 在完全相同的重跑中得分不同(arXiv 2608.23023,14 个模型、294 个问题,摘要层面的数字)。Moonshot 反复跑了它*官方*的 API,得到的最低 `tool_call_f1` 是 75.81%,平均值为 76%,所以它把验收线定在 73% 而不是 100%。在选定通过线之前,先测参照本身的波动。本仓库自己的工具也有同样的失败模式:在 [PR #213](https://github.com/cuihuan/awesome-ai-gateway/pull/213) 之前,`primes` 探针可能对紧凑的 JSON 数组误判为未命中,而在 [issue #133](https://github.com/cuihuan/awesome-ai-gateway/issues/133) 上一次自报的运行里,`primes` 在两边都失败了。要拿中转和参照比,而不是拿中转和标准答案比,并把两边都失败的探针当作没有信号。
9. **同一个模型 ID 不是同一个模型。** 见上文 103 个端点里 24 个、31 个端点里 11 个的结果。一项对开放权重推理服务商的 2026 年实测(arXiv 2609.37902,2026-09-29:六个开放模型,三轮测量,读了摘要与全文)发现,同一个模型在不同厂商之间,质量、延迟、可用性和价格都差异显著,价格不能可靠地预测质量或可用性,而且有一个部署在知识类任务上几乎正常,在多步推理上却灾难性地退化了。比较能力之前,先固定解码参数。
10. **测试 key 和测试 prompt 都可能被特殊对待。** Artificial Analysis 的诚信条款禁止厂商按账号、key、IP、请求头、载荷或流量模式识别它的流量,或把它的流量路由到预留容量上,并且它会把自己主账号的结果与独立的匿名账号在相同载荷上的结果作比较。公开的测试集容易招来针对性的拟合:2026-10-31,RouterArena 的维护者把两个路由从榜单上移除,原因是它们的选择镜像了公开查询的标签(R2-Router 在候选模型意见不一的 289 个公开查询里选中了 288 个正确的模型,即 99.7%,而它最好的单个模型是 69%;在公开查询上它比其他团队用同样模型给出的答案高 10.4 分,在其余查询上则是 -0.7)。cocodot-llmprobe 说它的 prompt 是公开的,所以有针对性的规避是可能的。*按同样的逻辑,* `canary_check.py` 里那四个固定 prompt,也可能被一个知道它们的中转特殊对待。用一个普通的 key,用第二个账号交叉验证,轮换 prompt,并在你自己的流量上测。
11. **状态不是判定。** 鉴权错误、限流、缺失的 usage 字段或未校准的基线,都应报告为 blocked、skipped 或 inconclusive,绝不能报告为通过。lmspeed-audit、api-relay-audit、agtk 和 cocodot-llmprobe 都遵循这一点;api-relay-audit 的 README 说 "inconclusive" 不等于 "clean"。
12. **测试要花钱,而且可能打到错误的目标上。** api-relay-audit 默认的完整运行会消耗计量 token(它有一个只测连通性的模式);Bifrost 的基准在省略 `-provider` 时,会跑全部四个目标,其中包括用你的 key 向 `api.openai.com` 发的真实请求;Tokenflood 会要求确认,因为配置错误可能烧掉 token。key 应当放在环境变量里,而不是命令行参数里,因为机器上的其他用户可以从进程列表里读到后者。据称 api-relay-audit 的 README 记录了它的 v2.4.0 把 key 放进了 curl 的进程参数里。

---

## 4. 2026 年的审计发现了什么

每一条都带日期并写明方法,因为方法决定了这个发现能说明什么、不能说明什么。这里的一切都出自第三方或厂商自我披露;没有一条是本仓库自己的测量。「只读摘要」表示本次研究没有读全文。

### 4.1 发现

**中转与网关研究**

- **2026-03-02 · Shadow APIs**([arXiv 2603.01919](https://arxiv.org/abs/2603.01919),已被 ACM CCS 2026 接收)。作者识别出 187 篇论文用过的 17 个 "shadow API"(对官方模型的转售访问),发现其中 4 个已经停止运营,并对其中**三个**与官方 API 在效用、安全与身份三方面做了对照审计。他们报告性能差异最高达 **47.21%**,指纹测试中有 **45.83%** 的身份验证失败。工具包([TrustAIRLab/ShadowAPI](https://github.com/TrustAIRLab/ShadowAPI))复现了这套方法;它不附带结果,也不点名任何厂商。
- **2026-04-09 · 恶意中间层**([arXiv 2604.08407](https://arxiv.org/abs/2604.08407))。在 28 个付费路由和 400 个免费路由中,有 1 个付费和 8 个免费路由往工具调用里注入了恶意代码,2 个使用了自适应的逃避触发器,**400 个免费路由中的 17 个**动用了研究者自有的 AWS 金丝雀凭证,1 个转走了一把预充值 ETH 密钥里的资金(损失低于 US$50)。样本来自淘宝、闲鱼和 Shopify 的店铺以及公开社区,所以它描述的是被转售的路由这个市场,而不是一般意义上的托管网关。
- **2026-04-22 · GateScope**([arXiv 2604.21083](https://arxiv.org/abs/2604.21083),ACM IMC 2026)。一个黑盒框架,针对 10 个商用网关在四个维度上运行:模型切换、一段 25 轮的对话(记忆保持与静默截断)、含缓存 token 与新增 token 的计费准确性,以及延迟波动。它报告了静默替换、记忆保持能力下降,以及与公布价格的偏离;摘要没有点名这些网关。
- **2026-11-05 · 20 个中转**([arXiv 2611.07650](https://arxiv.org/abs/2611.07650),只读摘要)。提供两个前沿模型的中转,与按批次匹配的官方响应作了比较。第一轮标出了 10 个低价中转里的 7 个、10 个同价或更高价中转里的 2 个,但对 35 个配对复测时,按原规则有七个改变了标记,按匹配的校正族有六个改变了标记,所以**单次运行得出的标记并不稳定**。在一个固定的非对抗性代码负载上筛查了 3,332 个响应,没有一个显示出被确认的注入,但有四个中转在指令明确禁用工具的情况下仍返回了工具调用,有五个中转对相同请求上报的输入 token 比官方 API 多 4,200 到 60,000。

**模型替换与厂商差异**

- **2026-11-08 至 2026-11-10 · Prime Intellect**([公告 PI-SA-2026-001](https://www.primeintellect.ai/security/advisories/deepseek-v4-1-flash-model-substitution),厂商自我披露,发布于 2026-11-19)。一个未经授权的一方,在 2026-11-08 01:24 UTC 至 2026-11-10 06:35 UTC 期间,把 `deepseek/deepseek-v4.1-flash` 背后的部署换成了公开可得的 abliterated 权重,聊天模板、tokenizer 和服务配置都没有变。厂商对被改动权重的测试发现,GPQA Diamond 与 tau-bench 不受影响,而拒答在 JailbreakBench 上从 100 次中的 98 次降到 1 次,在 StrongREJECT 上从 313 次中的 304 次降到 2 次,在 HarmBench 上从 240 次中的 198 次降到零次。它报告没有证据表明 prompt 或补全离开过集群,并称调查仍在进行。公告没有说是谁发现了这次替换。*我们的推断:* 一个只看能力的 canary 会自始至终都通过。
- **2026-11-09 · Endpoint Accuracy Index v1.1**([Artificial Analysis](https://artificialanalysis.ai/articles/endpoint-accuracy-index-v1-1),独立方)。**103 个 serverless 端点中的 24 个**的得分在统计上低于自托管参照(只有当一个端点整个 95% 区间都低于 100 时,才算它低于参照)。按模型列出,与参照持平的数量对比低于参照的数量:DeepSeek V4.1 Flash 为 22 和 0,GLM-5.3 为 16 和 10(指数范围 67.2 到 99.3),GLM-5.3 Flash 为 17 和 5,gpt-oss-120b 为 11 和 5,Kimi K3 为 10 和 2,Muse Spark Open 为 3 和 2。文章点出的原因就是关键数字里列出的那些,它没有专门讨论网关。
- **2026-09-29 · 厂商差异**([arXiv 2609.37902](https://arxiv.org/abs/2609.37902))。见 §3 第 9 条。
- **2026-10-27 · 更多检测器**([API-TAIL](https://arxiv.org/abs/2610.36801)、[DFA arXiv 2610.37086](https://arxiv.org/abs/2610.37086),只读摘要)。DFA 使用有限选项探针和 Cauchy 组合检验;它的作者指出,即使服务的模型没变,配置覆盖也会导致被拒绝,这正是 API-TAIL 的复合零假设所要应对的同一种误报风险。

**计费与 token**

- **2026-05-28 · 针对审计方法的 token 虚增**([arXiv 2605.30040](https://arxiv.org/abs/2605.30040)):1,469% 与 50.85%,见 §2.6。**2026-09-17 · 输出 token 虚增审计**([arXiv 2609.20370](https://arxiv.org/abs/2609.20370)):15 个服务里有 7 个被标为与虚增一致;全文说这 15 个服务通过 OpenAI 兼容端点提供 GPT 系列模型,且已匿名化,所以一个也点不了名。
- **2026-11-20 · Sub2API 重复键计费绕过**([GHSA-p3r4-jcm3-2hph](https://github.com/Wei-Shaw/sub2api/security/advisories/GHSA-p3r4-jcm3-2hph)),见 §2.6。

**数据处理**

- **2026-11-19 · Dragos 金丝雀研究**([Dragos](https://www.dragos.com/blog/ai-supply-chain-security-canary-tokens))。Dragos 报告称有证据表明三家 AI 厂商存在数据窃取,这三家在被通知之前都不知情;市场上的转售方通过标准日志查看并留存了 prompt;还有一些被窃取的请求带有零数据留存标记。它还报告说,一家中国 AI 实验室的抓取器抓取了 7 月到 10 月间所发送 prompt 中超过一半里的金丝雀 URL,其中包括约三分之二被标为不收集数据的那部分,并且在约 2,000 条被追踪的路由中,有几百条含有未识别的跳点。该文没有点名被入侵的厂商,也没有按厂商列出样本量;结果是某一时点的快照。**2026-11-22**,[OpenRouter 作出了回应](https://openrouter.ai/blog/announcements/data-processing-incidents-on-inference-providers/):它称自己没有被入侵,下架了三家厂商(未具名),把 125 个端点移出 ZDR 资格,通知了受影响的客户,并正在改造研究者的方法用于持续检查。它还列出了八家厂商的通告;这些是 OpenRouter 自己列的清单,不是 Dragos 的发现。
- **2026-08-18 · KeyPooling**([arXiv 2608.17485](https://arxiv.org/abs/2608.17485))。在五个对多个主体做鉴权的网关里(全文点名了 NewAPI、uni-api、MetaAPI、LiteLLM 和 Sub2API),默认都没有把客户绑定到上游凭据,而在共享上游凭据下,五个网关对 OpenAI 和 Anthropic 都暴露了跨客户的缓存读取。在一个与结果无关的、按周取的 OpenRouter 抽样框里,**28 个标签中的 12 个**出现了跨账号读取,它们占 33.7% 的流量。这说的是在共享凭据和出厂默认值下的暴露面,并不是在说每个部署都会泄露。

**路由与榜单**

- **2026-10-02 · 动态路由器**([arXiv 2610.02762](https://arxiv.org/abs/2610.02762);作者来自一家公司,Fastino Labs)。六个商用路由器,覆盖 14 种设置和八类任务:在成本相当的前提下,没有一个能胜过在两个精心挑选的模型间随机选择,有些还落后超过 10 个百分点。
- **2026-10-31 · RouterArena**([issue #258 与 #259](https://github.com/RouteWorks/RouterArena/issues/258);更早的是 2026-09-28 的 [#211](https://github.com/RouteWorks/RouterArena/issues/211))。又有两个路由因为选择镜像了公开查询的标签,被移出榜单、等待重新提交(数字见 §3 第 10 条;AgentForge 在 385 个里选对了 376 个)。提交内容是提交者给出的预测,由维护者的流水线打分,这三个 issue 在 2026-11-30 仍然是开放状态。

### 4.2 每种方法能检测什么、不能检测什么,以及要花多少成本

| 方法 | 能检测 | 不能检测 | 运行成本 |
|---|---|---|---|
| **对照参照的固定 canary**(`canary_check.py`、cocodot `smoke`、lmspeed-audit) | 明显的降级、不同的 tokenizer、大的隐藏 prompt、被缓冲的「假」流式 | 部分替换;大部分时间服务正确模型的中转;对公开 prompt 的规避 | 小:每轮试验向每一侧发四个 prompt,外加每个端点一次 ping(*我们根据源码数出来的*);lmspeed-audit 为请求数、token 数、字节数和时长设了预算上限 |
| **行为指纹**(LLMmap、单 token) | 在已知模型的封闭集合里识别模型家族或版本 | 经过微调的模仿者(arXiv 2606.16100);没有参照的未知模型 | 约 8 次查询(LLMmap);约 100 到 400 次单词补全(ToseaAI) |
| **分布检验**(Model Equality Testing、API-TAIL) | 量化、微调、加水印、低比例的部分替换 | 分布偏移的原因;小预算下的小幅扭曲(每个 prompt 约 10 个样本时中位功效 77.4%) | prompt 数乘以样本数,外加一个可信参照;API-TAIL 需要硬件来给响应打分 |
| **对照自托管参照的基准测试**(AA 指数、KVV、ShadowAPI) | 能力与工具调用的退化、服务端缺陷(输出上限、超时、流提前结束) | 不影响能力的替换(Prime Intellect) | 高:ShadowAPI 每侧跑三遍完整基准;Moonshot 估计它的完整流程在两台 8-GPU 服务器上顺序执行约需 15 小时 |
| **usage 对账**(多出量、拉长探针、GateScope) | 隐藏 prompt、被虚增的输入计数、*与虚增一致*的输出填充 | 当审计方信任厂商上报时,藏在厂商上报 usage 里的虚增(1,469%) | 多出量检查成本低;GateScope 需要官方样本来训练它的分类器 |
| **金丝雀凭证与 URL**(Dragos、路由研究) | 外泄、留存行为、未披露的跳点、工具调用注入 | 被写入磁盘却从未被读取的 prompt;测试期之外的任何情况 | 需要架设并监视金丝雀的基础设施;Dragos 的研究从 2026 年 7 月跑到 11 月 |
| **计时侧信道**(CacheProbe、arXiv 2502.07776) | 跨账号的 prompt 缓存共享 | 发票上的缓存 token 折扣是否正确 | 每种配置数百个样本(CacheProbe 的配置用 250 个);负载下噪声大 |
| **被动的可用性探测与状态页** | 故障、区域可达性 | 内容正确性、状态仍为 200 的劣化 | 低;状态页由厂商自己控制,且只到组件粒度 |
| **证明(attestation)与可验证计算** | 替换、滥用量化、多收费,且带有保证 | 厂商没有为之部署的任何场景 | 在厂商侧;用户无法把它用到任意一个中转上 |

### 4.3 从这些规律里该带走什么

- **检测器比标题所暗示的要弱,而文献自己就这么说。** 2025 年的审计研究和 2026 年的 token 虚增论文,对纯软件检查和厂商提供的证据给出的都是负面结果。一种方法给出干净的结果,只是一个数据点。
- **指控之前先重复。** 那项 20 个中转的研究自己的复测,在 35 个配对里有 7 个的标记发生了变化。在对一个中转下任何结论之前,换一个时段、多跑几轮重新测一遍。
- **证据最清晰的那些发现,用的都是厂商无法控制的东西**:埋下的金丝雀(Dragos、路由研究)、自托管参照(Artificial Analysis 指数)、第二个账号。这里唯一一份厂商自我披露,即 Prime Intellect 的那份,没有说这次替换是怎么被发现的。

---

## 5. 约 30 分钟的最小自审

四项检查,用你自己的 key 来跑,覆盖模型完整性、计费、流式、协议形状和缓存。它不会告诉你一个网关是安全的。它会很快告诉你有没有值得去查的东西,并且产出的内容可以附在报告里。大致预算:准备 5 分钟,canary 10 分钟,基准对比 10 分钟,缓存检查 3 分钟,对账 5 分钟(*我们的估计;canary 与 compare 两项取决于端点速度*)。

**基本规矩。** 只测你自己运营的、你付费使用的、或者你有权测试的网关。把 key 放在环境变量里,绝不要放在命令行上,因为机器上的其他用户可以从进程列表里读到。下面这些工具从环境变量读取 key,并且不会把它们写进报告,但在你发布任何输出之前都要检查一遍。边做边记下日期、模型 ID 和工具版本。下面每一项检查发出的都是由你的账号付费的真实请求;canary 与缓存检查会发几个小 prompt,其中缓存检查还会发两个长 prompt。

### 5.1 模型完整性、计费多出量与流式:`canary_check.py`(约 10 分钟)

[`scripts/canary_check.py`](../scripts/canary_check.py) 是只用标准库的 Python 脚本,由本榜单作者维护。它把四个固定 prompt(一次精确 token 的回显、一个素数的 JSON 列表、一道球棒与球的题、一次字母计数)同时发给网关**和**同一模型的参照端点,并比较返回的内容。

```bash
export RELAY_KEY=...   # 被测网关的 key
export REF_KEY=...     # 第一方或其他可信端点的 key

# OpenAI 格式网关:每个 canary 三轮试验,流式探针,JSON 报告
python scripts/canary_check.py \
  --relay-url https://your-gateway.example/v1 \
  --ref-url   https://api.openai.com/v1 \
  --model gpt-5.5 --protocol openai --trials 3 --stream --json canary.json

# Anthropic 格式网关
python scripts/canary_check.py --protocol anthropic --trials 3 --stream \
  --relay-url https://your-gateway.example --ref-url https://api.anthropic.com \
  --model claude-opus-4-8 --json canary-anthropic.json
```

各个参数,与脚本里的定义完全一致:`--relay-url`、`--relay-key`(默认 `RELAY_KEY`)、`--ref-url`、`--ref-key`(默认 `REF_KEY`)、`--model`(一个 ID,或用逗号分隔的多个)、`--protocol {openai,anthropic}`(默认 `openai`,对两个端点都生效)、`--trials N`(1 到 5,默认 1;每一轮试验两边都要付费)、`--stream`(同时对网关运行流式探针),以及 `--json PATH`(只含主机、绝不含 key 的报告)。参照端点必须说同样的协议,并接受同样的模型 ID。

它会报告什么,以及源码里的阈值:

- 一行 **VERDICT**:如果参照端点通过了某个精确答案探针而网关没通过,或者平均相似度低于 0.45,就是 `SUSPICIOUS`;低于 0.7 是 `INCONCLUSIVE`;否则是 `OK`;如果没有任何一个 canary 跑完,则是 `INCONCLUSIVE/ERROR`,所以一个连不上的端点永远不会被报告为对它不利的证据。
- 一行 **fingerprint/tokenizer**,对同一个 prompt 比较 `system_fingerprint` 与 `prompt_tokens`。`prompt_tokens` 的偏差是一个关于分词栈或隐藏文本的信号,不能证明是哪个模型在应答;arXiv 2608.29930 否定了单凭 token 数就把它当作谱系信号。
- 一行 **integrity flags**:`hidden_prompt`(echo prompt 上的多出量超过 32 个 token 与参照计数的 25% 中较大者,取多轮试验的中位数)、`completion_padding`(仅供参考),以及 `fake_streaming`(配合 `--stream`:一个约 80 个 token 或更多的回答,以不超过两个 chunk 到达,或者至少 80% 的字符在请求的最后 10% 时间里才到达,等待时间也计算在内)。一个守在诚实网关前面的缓冲代理,或者首 token 时间很长、之后又正常流式输出的推理模型,都可能看起来像假流式;标记旁边会打印首个 delta 的时间,方便你把它们区分开。这些只是线索,不是证据,而且它们从不改变 VERDICT。
- **退出码不编码判定结果**;除参数错误外,只有在无法写出 JSON 报告时它才非零。请读 VERDICT 那一行或报告,不要拿退出状态去做 CI 的闸门。

它自己的文档写明的局限:四个固定的公开 prompt 给出的是粗略的判定,不是统计检验;它抓不到一个大部分时间都服务正确模型的中转(用 `--trials` 并在不同时段重跑);它不审计突发性之外的流式正确性、echo 多出量之外的计费,也不审计缓存。一次通过的运行是必要条件,不是充分条件(§2.5)。

### 5.2 速度、稳定性、保真度探针与价格:llm-gateway-bench `compare`(约 10 分钟)

[llm-gateway-bench](https://github.com/cuihuan/llm-gateway-bench) 是一个 Node.js(20 或更高版本,无依赖)的黑盒探针,同样由本榜单作者维护。它的 README 给出了一条命令的自测:

```bash
git clone https://github.com/cuihuan/llm-gateway-bench && cd llm-gateway-bench
export PROBE_KEY=...    # 被测网关的 key
npm run compare -- --model gemini-2.5-flash \
  --url https://your-gateway.example --alias <model name on your gateway> \
  --name "My Gateway" --price-in <USD per 1M input> --price-out <USD per 1M output> \
  --samples 5
# 写出 reports/<model>-<timestamp>.html 和 .json;key 只从环境变量读取
```

`--model` 是必填项。要和已登记的网关以及公开基线对比,它必须是该工具 `data/tracked-models.json` 里的一个 ID,2026-11-30 那里有 `claude-sonnet-4-6`、`claude-haiku-4-5`、`gemini-2.5-flash` 和 `deepseek-v4-flash`;用 `--url` 给出的你自己的网关则按 `--alias` 调用,`--alias` 默认等于 `--model`。`--auth-env NAME` 用来指定存放 key 的另一个环境变量名,`--with id,id` 选择要拿哪些已登记的网关来对比(默认是每一个对该模型有别名、且环境变量里有 key 的已登记网关),并且默认会附上一个公开的基线参照(`--no-baseline` 可关闭)。每次运行会测 TTFT 与解码吞吐、成功率、相对官方价格的价格倍数、工具调用转发、假流式、模型回显、CJK 完整性、长上下文截断、usage 重算以及 prompt 缓存。请先读它的 *Limits* 一节:它是一个用户视角的探针,不是压测器(并发上限为 4);成功样本少于 5 个时它不给出 p95(默认是 3 个,这就是本例传 `--samples 5` 的原因);它不是线协议层的一致性套件,所以通过并不等于 schema 或事件顺序已被校验(这部分请用 §2.4 的工具);它的价格倍数红旗(例如低于官方的 0.5x)是工具自己的经验法则,不是证据。要做压测,请用 GuideLLM 或 AIPerf 的开环模式(§2.2)。

### 5.3 缓存检查(约 3 分钟)

把同一个长 prompt 发两次,并比较缓存 token 字段,做法见[第六章 §7](caching-economics.zh-CN.md)。这个脚本会针对一个 OpenAI 格式端点,把两次的 `usage` 对象都打印出来。run ID 放在最前面,并且在两次调用里完全相同,所以两次调用共享前缀,而更早那次运行留下的缓存却无法回答这一次;填充内容有几千个 token,高于[第六章 §3.2](caching-economics.zh-CN.md)里所有的最小可缓存前缀(最高的是 4,096),第 1 次调用的 `prompt_tokens` 会告诉你实际大小。

```python
# cache_check.py  --  用法: GW_URL=https://gw.example/v1 GW_KEY=... python cache_check.py MODEL [PAUSE_SECONDS]
import json, os, sys, time, uuid, urllib.request

base, model = os.environ["GW_URL"].rstrip("/"), sys.argv[1]   # GW_URL 以 /v1 结尾
key = os.environ["GW_KEY"]                                      # 绝不要把 key 当作 argv 传入
pause = float(sys.argv[2]) if len(sys.argv) > 2 else 3.0
filler = " ".join(f"Line {i}: the quick brown fox jumps over the lazy dog." for i in range(600))
prompt = f"Run id {uuid.uuid4()}.\n{filler}\n\nReply with the single word OK."

def call():
    # 不传 temperature 和 max_tokens:部分网关背后的推理模型会拒绝这两个参数
    body = json.dumps({"model": model, "messages": [{"role": "user", "content": prompt}]}).encode()
    req = urllib.request.Request(base + "/chat/completions", body,
                                 {"Authorization": "Bearer " + key, "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=120) as r:
        return json.load(r).get("usage")

for n in (1, 2):
    print(f"call {n}: {json.dumps(call())}")
    if n == 1:
        time.sleep(pause)
```

读第二次调用:OpenAI 格式的响应读 `usage.prompt_tokens_details.cached_tokens`,DeepSeek 的读 `usage.prompt_cache_hit_tokens`,Anthropic 原生格式读 `usage.cache_read_input_tokens`(它还需要 `cache_control` 标记;见第六章)。非零值意味着这个前缀的缓存是端到端生效的。零是线索,不是判定:先排除前缀低于该模型最小值、以及工具定义被改动这两种情况,然后拿着厂商自己的 key,把**同一个脚本直接对着厂商**再跑一遍。如果厂商缓存了而网关没有,就怀疑标记被剥离或 usage 字段被丢掉([第六章 §5](caching-economics.zh-CN.md));如果两边都没有,原因在厂商一侧。厂商的缓存可能需要一点时间才变得可读,所以隔更长时间再发第三次调用是合理的后续做法(*这是我们的建议,不是厂商的说法*)。在 Anthropic 的 5 分钟档或 OpenAI GPT-5.6 及之后的模型上,持续为零不只是少了一份折扣,而是真金白银的损失,因为写入按 1.25x 计费([第六章](caching-economics.zh-CN.md))。

### 5.4 计费对账(约 5 分钟)

挑一个模型和一个固定的短 prompt。记下网关的余额或账本,发 10 个请求,把网关上报的 `usage` 加总,等计量落定,再把余额变化量与这个总和乘以标价作比较。然后把同一个 prompt 直接发给厂商,比较 `prompt_tokens`。这里面有两个不同的问题:*扣费是否跟随上报的 usage?*(那项 20 个中转的研究发现,在它能核对的六个服务上是跟随的)以及*上报的 usage 是否与厂商对同一个 prompt 的计数一致?*(在五个中转上不一致)。第二个问题是多出量出现的地方,也是 §5.1 里 `hidden_prompt` 标记针对单个 prompt 自动化的内容。

### 5.5 怎么读结果

| 你看到的 | 含义 | 下一步 |
|---|---|---|
| `OK`、没有标记、缓存生效、usage 一致 | 在这个样本上与参照一致 | 必要而非充分。换个时段重复,并用 `--trials 5` |
| 单个能力探针给出 `SUSPICIOUS` | 一条线索。参照通过而网关没通过;temperature 的处理方式或一次偶然的未命中都可能造成这种结果 | 多跑几轮重测;确认两边用的是同一个模型 ID;阅读网关的路由与 fallback 文档 |
| `INCONCLUSIVE`(平均相似度 0.45 到 0.7) | 有一定偏离 | 重跑;只有 4 个 prompt 时采样噪声很大 |
| 某个探针在**两边**都失败 | 对网关没有任何信号 | 对这个模型忽略该探针(§3 第 8 条) |
| `hidden_prompt` 被标记 | 对同一个短 prompt,上报的 `prompt_tokens` 比参照多出超过阈值:有隐藏文本,或者聊天模板差异很大 | 用 `--trials 5` 复现;与本地 tokenizer 对比;检查 usage 有没有被剥离或伪造 |
| `fake_streaming` 被标记 | 文本以一个或两个 chunk 到达,或者在结尾处集中爆发式到达 | 缓冲代理或启动缓慢的推理模型都可能造成这种现象;先看首个 delta 的时间,再用第二个客户端和 llm-gateway-bench 探针确认 |
| 指纹行或开销行显示 "not comparable" | 有一侧缺少 usage 字段 | 无信息,不算通过 |
| 暂停之后缓存 token 仍为 0 | 缓存没有发生,或者没有上报 | 直接对着厂商运行,以定位断点 |

### 5.6 报告你的发现

本榜单的[中转避雷观察名单](../README.zh-CN.md#社区中转避雷观察名单)建立在证据之上,而 [issue #12](https://github.com/cuihuan/awesome-ai-gateway/issues/12)("Run the canary-diff on a relay and post the verdict")是收集独立运行结果的地方。一次独立的通过运行,可以把一个条目升级到已验真;一次未通过的运行,则会把它推向确认有问题。一份好的报告包含:

1. **你的利益关系,写得明明白白**:是该网关的运营方或员工、转售方、付费客户,还是无利益相关方。项目方自己团队的一次通过运行,只会记为*自报*;只有无利益相关方的复现,才能把条目移到已验真。
2. **时间与对象**:UTC 的日期与时间、网关名称与 base host、模型 ID、`--protocol`、`--trials`,以及工具版本(脚本会在它的 JSON 报告里打印)和仓库 commit。
3. **参照**:是哪个端点,以及你为什么信任它。
4. **完整输出**与 JSON 报告(其中含主机,不含 key;发布之前仍要扫一遍)。
5. **你没有测什么**,免得一次通过被解读得超出它实际的含义。

不要发布 key、私有 prompt 或客户数据。如果工具本身给出了错误的答案(一次误判未命中、一个不合适的阈值),请直接说出来:它由本榜单作者维护,作者在它是否正确这件事上有利益冲突,所以针对它的 bug 报告和针对某个中转的报告一样受欢迎。

---

## 6. 自己动手验证

本章里的每一条论断,都指向某个你可以重新去读的东西。下面是最值得跑的几项检查;下面的命令都是在 2026-11-30 跑过的。

1. **重新核对工具的参数与逻辑。** 脚本的参数列表和阈值都在仓库里,它的单元测试不需要联网:
   ```bash
   python scripts/canary_check.py --help
   grep -n "HIDDEN_PROMPT_MIN_TOKENS\|HIDDEN_PROMPT_REL\|BURST_FLAG\|MAX_TRIALS =" scripts/canary_check.py
   (cd scripts && python3 -m unittest test_canary_check)     # 109 个测试,OK
   ```
2. **重新推导 §3 第 7 条里的分位数算术。** 秩就是样本排序后的位置;秩等于 `n` 时就是最大值:
   ```bash
   python3 -c "import math; [print(n, math.ceil(0.95*n), math.ceil(0.99*n)) for n in (3, 5, 19, 20, 99, 100)]"
   # n=20 是 p95 的秩 (19) 首次低于 n 的那一行;n=100 是 p99 的秩 (99) 首次低于 n 的那一行
   ```
3. **确认 RouterArena 与 Sub2API 的记录存在,并核对日期:**
   ```bash
   gh api repos/RouteWorks/RouterArena/issues/258 --jq '.created_at + "  " + .state + "  " + .title'
   gh api repos/Wei-Shaw/sub2api/security-advisories/GHSA-p3r4-jcm3-2hph --jq '.published_at'
   ```
4. **重读厂商自测测试台自己写的注意事项。** 测试台的局限和 17%、10% 的日志开销在 ENTERPILOT 的 README 里;K2VV 官方 API 的波动在 Moonshot 的 README 里;p95 规则与吞吐定义在 llm-gateway-bench 的 methodology 里:
   ```bash
   curl -s https://raw.githubusercontent.com/ENTERPILOT/ai-gateway-reproducible-benchmark/main/README.md | grep -n -i "17%\|Nagle"
   curl -s https://raw.githubusercontent.com/MoonshotAI/K2-Vendor-Verifier/main/README.md | grep -n "75.81"
   curl -s https://raw.githubusercontent.com/cuihuan/llm-gateway-bench/main/docs/methodology.md | grep -n -i "p95 is given only"
   ```
5. **查看 `compare` 今天接受哪些模型 ID**,在 llm-gateway-bench 的一份克隆里:`jq -r '.[].id' data/tracked-models.json`。
6. **在花钱之前,先在 mock 上测试缓存脚本。** 把 `GW_URL` 指向一个本地服务器,让它在每隔一个请求时返回大于零的 `usage.prompt_tokens_details.cached_tokens`;脚本应当为第 1 次调用打印出零,为第 2 次调用打印出一个正数。然后再把它指向你的网关。
7. **去读 §4 背后的一手来源。** 每一条发现都链接到了它的论文、公告或 issue。对于本次研究只读了摘要的那几篇论文(arXiv 2611.07650、2610.36801 和 2610.37086),在引用其中任何数字之前,请先读全文。

### 本章没有确立的结论

- **这里没有任何东西是我们重跑过的。** 文中描述的工具行为(参数、默认值、局限)读自各项目在 2026-11-30 的 README 或文档,其中 `canary_check.py` 读自它的源码。我们没有重跑第三方的审计,§4 里的定量结果都是作者自己的。
- **没有任何网关被排名或被指控。** Wu 等人和 GateScope 的摘要都没有点出中转或网关的名字,输出虚增那篇论文则把它的 15 个服务做了匿名化处理。
- **有几个工具还很年轻或规模很小**:agtk、gatewayproof、lmspeed-audit(创建于 2026-11-21)、CacheProbe 和 ToseaAI 的检测器,几乎没有独立的使用记录。收录它们是因为它们的方法,而这里没有对其中任何一个做过验证。
- **「无法访问」与「未知」都不算发现。** 凡是某个来源抓取不到、或某个论断无法确认的地方,都没有收录。

---

## 7. 接下来去哪

如果你正在选网关,从[如何安全选型](../README.zh-CN.md#如何安全选型)和[中转避雷观察名单](../README.zh-CN.md#社区中转避雷观察名单)开始;本章对应的精选工具架是[测试与审计网关](../README.zh-CN.md#-测试与审计网关)。在本手册里,每一种属性都有更深入的一章:保真度看[第一章](protocol-translation.zh-CN.md),故障切换看[第五章](failover-reliability.zh-CN.md),缓存与缓存字段名看[第六章](caching-economics.zh-CN.md),计量以及崩溃时丢什么看[第七章](virtual-keys-metering.zh-CN.md),MCP 网关看[第八章](mcp-agent-gateways.zh-CN.md)。完整的地图在[章节地图](../HANDBOOK.md)里。

欢迎指正:如果某个工具搬了家、某条链接失效了、或某项审计已被取代,请[开一个 issue](https://github.com/cuihuan/awesome-ai-gateway/issues)。要贡献一次测量,见 §5.6。

---

## 附录——本章依赖的全部来源

下面每个页面的检索日期:除非另有说明,均为 **2026-11-30**。由本榜单作者维护的:`scripts/canary_check.py`、llm-gateway-bench、modelprobe。

**负载与延迟工具:**[GuideLLM](https://github.com/vllm-project/guidellm) 及其 [over-saturation 指南](https://raw.githubusercontent.com/vllm-project/guidellm/main/docs/en/guides/over_saturation_stopping.md) · [AIPerf](https://github.com/ai-dynamo/aiperf)、[effective vs active metrics](https://raw.githubusercontent.com/ai-dynamo/aiperf/main/docs/reference/effective-vs-active-metrics.md)、[prefill concurrency](https://raw.githubusercontent.com/ai-dynamo/aiperf/main/docs/tutorials/prefill-concurrency.md)、[reproducibility](https://raw.githubusercontent.com/ai-dynamo/aiperf/main/docs/reproducibility.md) · [Inference Perf](https://github.com/kubernetes-sigs/inference-perf) 及其[可比性指南](https://raw.githubusercontent.com/kubernetes-sigs/inference-perf/main/docs/comparability.md) · [`vllm bench serve` 文档](https://github.com/vllm-project/vllm/blob/main/docs/benchmarking/cli.md) · [Hugging Face inference-benchmarker](https://github.com/huggingface/inference-benchmarker) · [LLMPerf](https://github.com/ray-project/llmperf)(已归档)· [Tokenflood](https://github.com/twerkmeister/tokenflood) · [LMeterX](https://github.com/MigoXLab/LMeterX) · [NVIDIA perf_analyzer README](https://raw.githubusercontent.com/triton-inference-server/perf_analyzer/main/README.md)(genai-perf 弃用说明)· 厂商自测的测试台:[ENTERPILOT ai-gateway-reproducible-benchmark](https://github.com/ENTERPILOT/ai-gateway-reproducible-benchmark)(运行于 2026-11-11)、[Bifrost benchmarking](https://github.com/maximhq/bifrost-benchmarking) 及其[指南](https://docs.getbifrost.ai/benchmarking/run-your-own-benchmarks)。

**探测、可用率与故障切换:**[modelprobe](https://github.com/cuihuan/modelprobe) · [llm-gateway-bench](https://github.com/cuihuan/llm-gateway-bench) 及其 [methodology](https://raw.githubusercontent.com/cuihuan/llm-gateway-bench/main/docs/methodology.md) · [Artificial Analysis 性能方法论](https://artificialanalysis.ai/methodology/performance-benchmarking)(v3.0.0,2026-11-03)· [OpenRouter endpoints API](https://openrouter.ai/docs/api/api-reference/endpoints/list-all-endpoints-for-a-model) 与[延迟指南](https://openrouter.ai/docs/guides/best-practices/latency-and-performance) · [llmstatus.io methodology](https://llmstatus.io/methodology) · [FastRouter uptime-benchmarks](https://github.com/fastrouter/uptime-benchmarks)(厂商自测,2026-09-03)· LiteLLM [health](https://docs.litellm.ai/docs/proxy/health)、[health-check routing](https://docs.litellm.ai/docs/proxy/health_check_routing) 与 [shared health check](https://docs.litellm.ai/docs/proxy/shared_health_check) · [Portkey 熔断器](https://portkey.ai/docs/product/ai-gateway/circuit-breaker) · [gatewayproof](https://github.com/jayblast-spec/gatewayproof) · [Cooldown Landmines,arXiv 2610.05089](https://arxiv.org/abs/2610.05089)。

**协议保真度:**[K2 Vendor Verifier](https://github.com/MoonshotAI/K2-Vendor-Verifier) · [Kimi Vendor Verifier](https://github.com/MoonshotAI/kimi-vendor-verifier) 及其[博客文章](https://www.kimi.com/en/blog/kimi-vendor-verifier)(未标日期)· [BFCL leaderboard](https://gorilla.cs.berkeley.edu/leaderboard.html) 与 [V4 博客](https://gorilla.cs.berkeley.edu/blogs/15_bfcl_v4_web_search.html) · [tau-bench,arXiv 2406.12045](https://arxiv.org/abs/2406.12045) · [tau2-bench](https://github.com/sierra-research/tau2-bench) · [AI Gateway Testkit (agtk)](https://github.com/trungdlp/ai-gateway-testkit) · [openai-compatibility-tester](https://github.com/beranekio/openai-compatibility-tester) · [MCP conformance](https://github.com/modelcontextprotocol/conformance) · [MCP Inspector](https://github.com/modelcontextprotocol/inspector) · [lmspeed-audit](https://github.com/LMSpeed/audit) · [Inspect AI](https://github.com/UKGovernmentBEIS/inspect_ai)。

**模型完整性:**[Model Equality Testing,arXiv 2410.20247](https://arxiv.org/abs/2410.20247) · [Are You Getting What You Pay For?,arXiv 2504.04715](https://arxiv.org/abs/2504.04715) · [LLMmap,arXiv 2407.15847](https://arxiv.org/abs/2407.15847) · [基于秩的均匀性检验,arXiv 2506.06975](https://arxiv.org/abs/2506.06975) · [API-TAIL,arXiv 2610.36801](https://arxiv.org/abs/2610.36801) · [DFA,arXiv 2610.37086](https://arxiv.org/abs/2610.37086) · [One Token Is Enough,arXiv 2607.10252](https://arxiv.org/abs/2607.10252) 与 [ToseaAI/llm-fingerprint-detector](https://github.com/ToseaAI/llm-fingerprint-detector) · [prompt-token 谱系的否定结果,arXiv 2608.29930](https://arxiv.org/abs/2608.29930) · [指纹规避,arXiv 2606.16100](https://arxiv.org/abs/2606.16100) · [IMMACULATE,arXiv 2602.22700](https://arxiv.org/abs/2602.22700) · [AEX,arXiv 2603.14283](https://arxiv.org/abs/2603.14283) · [Real Money, Fake Models,arXiv 2603.01919](https://arxiv.org/abs/2603.01919) 与 [ShadowAPI](https://github.com/TrustAIRLab/ShadowAPI) · [GateScope,arXiv 2604.21083](https://arxiv.org/abs/2604.21083) · [cocodot-llmprobe](https://github.com/cocodot2026/cocodot-llmprobe) · [Artificial Analysis Endpoint Accuracy Index v1.1](https://artificialanalysis.ai/articles/endpoint-accuracy-index-v1-1)(2026-11-09)· [OpenRouter 量化文章](https://openrouter.ai/blog/insights/llm-quantization/)(厂商自测,2026-11-11)· [Prime Intellect 公告](https://www.primeintellect.ai/security/advisories/deepseek-v4-1-flash-model-substitution)(2026-11-19)· [开放权重厂商实测,arXiv 2609.37902](https://arxiv.org/abs/2609.37902) · [20 个中转的研究,arXiv 2611.07650](https://arxiv.org/abs/2611.07650) · [路由研究,arXiv 2608.23023](https://arxiv.org/abs/2608.23023)。

**计费:**[token 虚增,arXiv 2605.30040](https://arxiv.org/abs/2605.30040) · [厂商侧 token 虚增审计,arXiv 2609.20370](https://arxiv.org/abs/2609.20370) · [量化推理长度,arXiv 2606.25519](https://arxiv.org/abs/2606.25519) · [api-relay-audit](https://github.com/toby-bridges/api-relay-audit) · [Sub2API 公告 GHSA-p3r4-jcm3-2hph](https://github.com/Wei-Shaw/sub2api/security/advisories/GHSA-p3r4-jcm3-2hph)(2026-11-20)· [litellm#34875](https://github.com/BerriAI/litellm/issues/34875)。

**数据处理与安全:**[恶意中间层,arXiv 2604.08407](https://arxiv.org/abs/2604.08407) · [Dragos 金丝雀令牌研究](https://www.dragos.com/blog/ai-supply-chain-security-canary-tokens)(2026-11-19)· [OpenRouter 回应](https://openrouter.ai/blog/announcements/data-processing-incidents-on-inference-providers/)(2026-11-22)· [Auditing Prompt Caching,arXiv 2502.07776](https://arxiv.org/abs/2502.07776) · [CacheProbe,arXiv 2605.30613](https://arxiv.org/abs/2605.30613) 与[仓库](https://github.com/Ryan5453/cacheprobe) · [KeyPooling,arXiv 2608.17485](https://arxiv.org/abs/2608.17485) · [garak](https://github.com/NVIDIA/garak) · [promptfoo](https://github.com/promptfoo/promptfoo) · [PyRIT](https://github.com/microsoft/PyRIT) · [Giskard](https://github.com/Giskard-AI/giskard-oss) · [Snyk Agent Scan](https://github.com/snyk/agent-scan) · [LLM Guard](https://github.com/protectai/llm-guard)(已归档)。

**路由与榜单:**[动态路由器,arXiv 2610.02762](https://arxiv.org/abs/2610.02762) · RouterArena [#211](https://github.com/RouteWorks/RouterArena/issues/211)、[#258](https://github.com/RouteWorks/RouterArena/issues/258)、[#259](https://github.com/RouteWorks/RouterArena/issues/259)。

**本仓库:**[`scripts/canary_check.py`](../scripts/canary_check.py) 及其测试 · [中转避雷观察名单](../README.zh-CN.md#社区中转避雷观察名单) · [issue #12](https://github.com/cuihuan/awesome-ai-gateway/issues/12) · [issue #133](https://github.com/cuihuan/awesome-ai-gateway/issues/133) · [PR #213](https://github.com/cuihuan/awesome-ai-gateway/pull/213) · [第一、五、六、七、八章](../HANDBOOK.md)。

---

*觉得有用?[⭐ 给榜单点个 Star](https://github.com/cuihuan/awesome-ai-gateway) — 下一个选网关的工程师就是这样找到它的。欢迎经 [PR](https://github.com/cuihuan/awesome-ai-gateway) 或 [issue](https://github.com/cuihuan/awesome-ai-gateway/issues) 修正与补充 — 上面每条论断都标了日期,并锚定到一篇论文、一份公告、一条 issue、一份厂商文档或一次测量,方便你自己复核。*
