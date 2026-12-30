# Awesome AI Gateway [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

[![GitHub stars](https://img.shields.io/github/stars/cuihuan/awesome-ai-gateway?style=social)](https://github.com/cuihuan/awesome-ai-gateway/stargazers)
[![Evaluation set](https://img.shields.io/badge/📊-评测集-orange)](BENCHMARKS.zh-CN.md)
[![Snapshot freshness](https://img.shields.io/github/actions/workflow/status/cuihuan/awesome-ai-gateway/daily-update.yml?label=snapshot%20freshness)](.github/workflows/daily-update.yml) [![CI](https://img.shields.io/github/actions/workflow/status/cuihuan/awesome-ai-gateway/ci.yml?label=tests)](https://github.com/cuihuan/awesome-ai-gateway/actions/workflows/ci.yml)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md) [![License: CC0](https://img.shields.io/badge/license-CC0-lightgrey.svg)](LICENSE)

> **约 10 秒选对，弄懂为什么，每个数字都能自己复核。** 一棵覆盖 325+ 网关的决策树、一本讲清它们如何工作与如何失效的手册，加上可复现的成本评测与每条主张背后带日期的证据——包括我们排除了什么、为什么排除。CC0，无厂商赞助，无返利链接。

_这清单是被账单逼出来的：**我一天在 AI 写代码上烧了 $788**——一个旗舰模型就吃掉 78%，只因为我把所有请求都默认打给了最贵的那个。于是我把整个网关生态摸了一遍。→ [完整故事](#为什么做这个) · [完整对比](compare/coding-agent-routers-2026.zh-CN.md)_

**语言：** [English](README.md) · 简体中文


<p align="center">
<a href="#我该用哪个网关"><kbd> &nbsp; 🧭 选一个 &nbsp; </kbd></a> &nbsp;
<a href="LANDSCAPE.zh-CN.md"><kbd> &nbsp; 🌍 赛道现状 &nbsp; </kbd></a> &nbsp;
<a href="#-学ai-网关是怎么工作的"><kbd> &nbsp; 📖 学它怎么工作 &nbsp; </kbd></a> &nbsp;
<a href="BENCHMARKS.zh-CN.md"><kbd> &nbsp; 📊 自己验数字 &nbsp; </kbd></a> &nbsp;
<a href="https://cuihuan.github.io/awesome-ai-gateway/"><kbd> &nbsp; 🚀 在线交互页 &nbsp; </kbd></a>
</p>

<p align="center">
  <a href="#诉求速查表"><img src="assets/hero-demo.gif" alt="本清单的四步用法：按诉求选（路由、成本、可观测、合规、供应链、缓存、K8s、MCP/Agent、保真），按数据敏感度匹配信任层级，查证据化的五维评分，并留意 42–55 倍的模型成本差（同一份 10 万 token 报告 $0.12 vs $5.02）。" width="840"></a>
</p>

## 目录

- **先决策——10 秒答案层**
  - [我该用哪个网关](#我该用哪个网关) · [⚡ 10 秒答案](#-10-秒答案)
  - [给 Claude Code / Cursor / 编码 Agent 省钱](compare/coding-agent-routers-2026.zh-CN.md)
- [🔥 最高星网关（按 Star 排序）](#-最高星网关按-star-排序)
- **按需浏览**
  - [💰 性价比优先——最省钱的多模型接入](#-性价比优先) · [🆓 还活着的免费额度](#-哪些免费额度还活着-核实限额表)
  - [🔓 自托管开源](#-自托管开源)
  - [🏢 企业合规](#-企业合规)
  - [🌐 原厂直连（云厂商/模型厂商）](#-原厂直连云厂商模型厂商)
  - [🇨🇳 国内生态](#-国内生态)
  - [🤖 MCP 与 Agent 网关](#-mcp-与-agent-网关)
  - [🔧 更多按能力分](#-更多按能力分横切关注点) —— [路由](#-智能路由与模型选择) · [缓存](#-缓存过网关钱的问题) · [可观测](#-可观测与成本核算) · [K8s](#-kubernetes-原生与推理基础设施)
- **对比与甄别**
  - [快速对比](#快速对比) · [诉求速查表](#诉求速查表)
  - [如何安全选型](#如何安全选型) —— [数据留存矩阵](#-谁看得到你的-prompt-数据留存矩阵) · [🔐 供应链矩阵](#-供应链安全谁给发布签名谁真被打穿过) · [中转避雷观察名单](#社区中转避雷观察名单)
  - [🧪 测试与审计网关](#-测试与审计网关)
- **动态与参考**
  - [📊 评测速递](#-评测速递) · [📰 行业动态](#-行业动态) · [🚀 最新版本发布](#-最新版本发布自动更新)
  - [📚 必读精选](#-必读精选) · [指南与对比](#指南与对比)
  - [常见问题 FAQ](#常见问题-faq) · [术语表](#术语表) · [为什么做这个](#为什么做这个) · [谁在维护](#谁在维护以及利益冲突声明) · [🔌 直接用数据](#-直接用数据它就是-api)

## 我该用哪个网关？

<p align="center">
  <img src="assets/decision-tree.zh-CN.png" alt="决策树：我该用哪个 AI 网关？托管（OpenRouter、Vercel、Cloudflare、Bedrock、Azure、Vertex、Portkey）vs 自托管开源（LiteLLM、Bifrost、new-api、one-api、GPT-Load、Kong、Higress、APISIX、Envoy AI Gateway、agentgateway），按你的需求来选。" width="840">
</p>

**⚡ 快速答案** —— 每个需求一个稳妥默认项（备选见各分区链接）：

| 我要…                               | 首选                                                                                       | 细读                                                           |
| --------------------------------- | ---------------------------------------------------------------------------------------- | ------------------------------------------------------------ |
| 最低成本接入多模型、零运维                     | **OpenRouter**                                                                           | [性价比优先](#-性价比优先)                                             |
| 用自己的 Key、0 加价                     | **Vercel** / **Cloudflare**                                                              | [性价比优先](#-性价比优先)                                             |
| 自托管、功能最全                          | **LiteLLM**                                                                              | [自托管开源](#-自托管开源)                                             |
| 自托管、开销低                          | **Bifrost**（Go）                                                                          | [自托管开源](#-自托管开源)                                             |
| 把 Claude Code / Codex 路由到别的模型     | **LiteLLM** / **Bifrost**（均实测 3/3）                                                       | [智能路由](#-智能路由与模型选择)                                          |
| 给 Claude Code / Cursor 省钱——还不想被封号 | **claude-code-router**（自带 API key，零封号记录）                                                 | [编码 Agent 路由器对比](compare/coding-agent-routers-2026.zh-CN.md) |
| 不换模型、不换厂商，只想少花 token              | **headroom**（压缩代理——攻击上下文长度而非单价）                                                          | 自托管                                                          |
| 国产模型 + 团队 Key 计费                  | **new-api**                                                                              | [国内生态](#-国内生态)                                               |
| 企业 K8s + 审计                       | **Kong** / **Higress**——两者的审计日志均在付费/云版档([档位明细](BENCHMARKS.zh-CN.md#第七部分--身份与治理sso-税对照表)) | [企业合规](#-企业合规)                                               |
| 最强合规（HIPAA/FedRAMP）               | **Azure** / **Bedrock**                                                                  | [原厂直连](#-原厂直连云厂商模型厂商)                                        |
| 敏感 prompt——谁看得到/记录/拿去训练？          | **自托管** 或 **默认零留存**（Vercel / Eden AI）                                                   | [谁看得到你的 prompt](#-谁看得到你的-prompt-数据留存矩阵)                      |
| 治理 Agent / MCP 流量                 | **agentgateway**                                                                         | [MCP 与 Agent](#-mcp-与-agent-网关)                              |

<details>
<summary>📋 完整决策树 —— 每条分支、可复制</summary>

```text
要不要自己部署？
│
├─ 不部署 — 托管服务，省运维
│   ├─ 最低成本接入多模型 ──────────▶ OpenRouter · Vercel AI Gateway（0 加价）
│   ├─ 用自己的 Key + 免费控制面 ───▶ Cloudflare AI Gateway
│   ├─ 在意欧盟数据合规 ────────────▶ Requesty · Eden AI · nexos.ai
│   └─ 已绑定某朵云 ────────────────▶ AWS Bedrock · Azure APIM · Vertex AI
│
└─ 要部署 — 自托管 / 开源
    ├─ Python 技术栈、功能最全 ─────▶ LiteLLM
    ├─ 追求极致性能（Go/Rust/TS）──▶ Bifrost（实测 0.57 ms，2026-11-30）· Portkey Gateway（1.27 ms，2026-11-30；保真度 1/3）
    ├─ 自带评测 + 可观测 ───────────▶ LiteLLM · Bifrost · Helicone（维护模式）
    ├─ 多用户 Key + 预算 + 管理面板 ─▶ LiteLLM · new-api（家庭/小团队）
    ├─ 国产模型、人民币计费 ────────▶ new-api · one-api · GPT-Load
    ├─ 企业 K8s、审计、护栏 ────────▶ Kong · Higress · APISIX · Envoy AI Gateway
    └─ 治理 Agent / MCP 流量 ───────▶ agentgateway · Lunar.dev
```

</details>

### ✅ 为什么可信
- **独立——不收厂商钱、无返利链接、CC0。** 不像那些靠返利的中转"榜单"，这里没人花钱就能上榜。
- **可复现，而非口说。** 每个成本数字都由[带单测的脚本](scripts/cost_calc.py)从[公开定价数据](data/models.json)算出；星数由 CI 每日刷新。
- **对风险诚实。** 我们披露 CVE、标注已归档/停更项目、并[排除灰产中转](#如何安全选型)——且有研究佐证。

---

> **为什么重要：** 同一个任务，取决于网关背后用哪个模型，成本最高能差 **约 55 倍**（2026-11-30 成本表）。**AI 网关**位于你的代码与大模型厂商之间——一个端点、一把 Key、打通所有模型——负责路由、故障转移、缓存、限流、成本核算与护栏，你只需改一个 `base_url`，而非为每家厂商重写应用。先在这里选对网关，[评测集](BENCHMARKS.zh-CN.md)再告诉你该路由到哪个模型。

<p align="center">
  <a href="BENCHMARKS.zh-CN.md"><img src="assets/cost-spread.png" alt="写一份 10 万 token 报告在所有收录模型上的成本：最便宜 $0.12，最贵 $5.02——42 倍价差，由带单测的脚本计算" width="760"></a>
</p>

⭐ **觉得有用就点个 [Star](https://github.com/cuihuan/awesome-ai-gateway)** —— 下一个在选网关的工程师就是这样找到它的。CC0 授权，无需注册、无追踪、不收厂商一分钱。

## 🌍 赛道现状（2026）

独立 AI 网关正被上下两头挤压。下面，云厂商已把路由与消费上限做进自家平台;上面，编码 Agent 浪潮催生出一类增长更快的网关，而多数盘点根本没收录它们。真正整合掉的，是中间那层——整个产品就是网关的公司。

| 2026                                                                    | 发生了什么                            | 现状                        |
| ----------------------------------------------------------------------- | -------------------------------- | ------------------------- |
| TensorZero <!--s:tensorzero/tensorzero-->⭐ 11.7k<!--/s-->               | VC 支持的开源网关归档仓库（6/11）             | 只读;Apache-2.0 代码与 fork 仍在 |
| Pydantic AI Gateway <!--s:pydantic/pydantic-ai-gateway-->⭐ 192<!--/s--> | 归档（3/30），并入 Logfire              | 网关变成平台的一个功能               |
| Helicone <!--s:Helicone/helicone-->⭐ 6.3k<!--/s-->                      | 被 Mintlify 收购（3 月）               | 仍在提交——是路线图风险，不是存活风险       |
| Portkey                                                                 | 被 Palo Alto Networks 收购（5/29 完成） | 成了安全平台的控制面                |
| OpenRouter                                                              | **Stripe 已达成收购协议**（8 月 19 日宣布）；条款未披露，媒体报道 >70 亿美元     | 已签协议、交割未获独立确认——OpenRouter 承诺产品与 API 不变            |
| BricksLLM、Glide                                                         | 2025-01 / 2024-08 起无提交           | 从未归档;失败形态是沉默              |

但这不是崩塌——同一年，LiteLLM <!--s:BerriAI/litellm-->⭐ 66.4k<!--/s--> 继续复利增长，Bifrost <!--s:maximhq/bifrost-->⭐ 10.8k<!--/s--> 靠性能卖点增长，独立测试测得的开销在亚毫秒级，Envoy AI Gateway 于 6/23 发布 v1.0 成为首个 CNCF 背书的生产级稳定选项，而编码 Agent 档与 token 压缩代理成了本清单里增长最快的品类。

**这改变了你的三件事:** 先看最后提交日期再看功能矩阵;优先选你能留住的代码而不是留不住的控制面;如果你的流量本来就在某一朵云上，那朵云的原生网关现在是真答案。

📉 **完整版——整合的证据链、六项衡量标准、以及三个带证伪条件的预测:[LANDSCAPE.zh-CN.md](LANDSCAPE.zh-CN.md)**

## ⚡ 10 秒答案

大家真正在问的问题（[出处见真实帖子](#-必读精选)）——先回答：

| 你在问…                                    | 答案                                                                                                                                                                                                                                                  |
| --------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| "现在最便宜地打通一堆模型？"                         | **OpenRouter**（~5.5% 充值费、<!--omc-->~480<!--/omc--> 模型）——或**自己的 key 0 加价**：Vercel / Cloudflare AI Gateway → [性价比优先](#-性价比优先)                                                                                                                         |
| "哪些免费额度还活着，真实限流是多少？"                    | OpenRouter `:free`：**50 次/天**（充值 <$10）或 **1,000 次/天**（充值 $10+），20 次/分钟（[官方限流文档](https://openrouter.ai/docs/api-reference/limits)）。免费额度表保留 8 家仍有免费档的厂商（Mistral 与 Hugging Face 于 2026-11 移入已取消名单），逐行核实见[免费额度表](#-哪些免费额度还活着-核实限额表)。"免费"的代价：你的 prompt 可能被拿去训练——看清条款                                          |
| "选*模型*到底差多少钱？"                          | **25×**——同一份 10 万 token 报告，DeepSeek $0.12 vs GPT-5.5 $3.01 → [脚本算的表](BENCHMARKS.zh-CN.md) · [计算器](https://cuihuan.github.io/awesome-ai-gateway/cost-calculator.html)                                                                         |
| "网关本身加多少延迟？"                            | **独立实测**（全网仅此一家）：每请求 Kaeso **0.22 ms**（关闭了请求日志）· GoModel **0.41 ms** · Bifrost **0.57 ms** · Portkey OSS **1.27 ms** · LiteLLM **6.62 ms**（2026-11-30 同一次跑批；不同跑机的绝对值会漂移，只在同一次跑批内比较） → [数据](https://github.com/cuihuan/llm-gateway-bench/blob/main/data/overhead.json)                                                                          |
| "缓存折扣过了网关还在吗？"                          | **经常不在——而且悄无声息。** 多数账单里最大的一笔没领的折扣 → [缓存过网关](#-缓存过网关钱的问题)                                                                                                                                                                                            |
| "谁看得到我的 prompt？"                        | 网关永远看得到——而且路由从**默认 ZDR**到**按 ToS 拿去训练**都有。见[数据留存矩阵](#-谁看得到你的-prompt-数据留存矩阵)                                                                                                                                                                         |
| "受够 LiteLLM 了，还有啥？"                     | [LiteLLM 替代品诚实对比](compare/litellm-alternatives-2026.md)（2026-11-30 同一次跑批的开销实测：LiteLLM 6.62 ms（带上了它现在要求的 master key），Bifrost 0.57 ms，约 12×）                                                                                                                                                                      |
| "会不会弄坏我的 Claude Code / Codex / Cursor？" | **头号故障——但我们实测过了。** 把 Claude Code 指向 OpenAI 模型，**LiteLLM 与 Bifrost 都能干净翻译（3/3），Portkey OSS 不提供这条路** → [独立实测](https://cuihuan.github.io/llm-gateway-bench/article.html?slug=does-your-gateway-break-claude-code)。仍建议拿你自己的 Agent（带工具 + 流式）过一遍，并**锁版本** |

## 📖 学：AI 网关是怎么工作的

_清单告诉你**选哪个**网关；这几章教你**它们如何工作、为何失效**——同一套证据标准（有日期、有来源、可复现）。章节地图与阅读顺序：[HANDBOOK.md](HANDBOOK.md)。_

- 📕 [兼容性表面](docs/protocol-translation.zh-CN.md) — 为什么网关会弄坏 Claude Code：三大 wire 协议逐字段对照、五种翻译失效模式（每种都锚定一个已验证的真实 issue）、实测保真度结果、以及给你自己网关的 10 分钟自检。
- 📗 [路由与模型选择：研究全景](docs/routing-landscape.zh-CN.md) — 成本感知级联、学习型路由器、模型集成与自路由——以及"路由什么时候不划算"的诚实反面证据。
- 📘 [可观测性：测什么、为什么](docs/observability-landscape.zh-CN.md) — OTel GenAI 约定、区分"有仪表"与"裸奔"的指标分层、静默模型漂移。
- 📙 [网关解剖](docs/gateway-anatomy.zh-CN.md) — 在固定 commit 上直读七个网关的源码还原请求生命周期：缓存、预算校验与重试边界到底落在哪一环，为什么计量很少能挺过一次崩溃，以及“不该上网关”的六个条件。
- 📕 [故障切换与可靠性](docs/failover-reliability.zh-CN.md) — 厂商在请求中途挂掉时到底发生什么：六个网关里只有一个默认重试、流在首个 token 之后断掉时客户端看到什么、重试会不会被计两次费，以及三家厂商互不兼容的 429 契约。
- 📗 [缓存经济学](docs/caching-economics.zh-CN.md) — 读缓存 0.1× 但写缓存要 1.25–2×，所以命中率低于 21.7% 时开缓存反而亏钱：省钱公式、四家厂商互不通用的规则、语义缓存误命中的实证，以及 30 秒自检。
- 📘 [虚拟 Key、预算与计量](docs/virtual-keys-metering.zh-CN.md) — 网关如何给你算钱：虚拟 Key 到底约束了什么、并发下预扣与事后计量的区别、流式/推理/缓存 token 是怎么被算错的，以及进程崩溃时哪些消费会凭空消失。
- 📕 [MCP 与 Agent 网关](docs/mcp-agent-gateways.zh-CN.md) — 为什么 Agent 流量不是补全流量：六个属性同时改变、MCP 于 2026-07-28 转向无状态、工具级授权与凭证代持，以及打中五个代码库的 DNS rebinding CVE 家族。
- 📗 [测试与审计网关](docs/gateway-testing.zh-CN.md) — 网关能改变哪六样你的代码看不见的东西（延迟、可用性、协议保真度、实际应答的模型、账单、谁能看到 prompt），每一样对应的差分测试，十二个测量陷阱，2026 年的审计发现了什么，以及用你自己的 key 约 30 分钟完成的自审。
- ✅ 九章全部上线（第 1–8 章 2026-07-29，第 9 章 2026-11-30）——完整地图见 [`HANDBOOK.md`](HANDBOOK.md)。

## 🔥 最高星网关（按 Star 排序）

清单中星标能进入末行门槛的全部项目，按 Star 排序——快速定位。已归档项目不进此表（TensorZero 于 2026 年 6 月转为只读），以保证这里列的都是你现在还能落地采用的东西。Star 每天自动刷新；完整信息（功能、许可、注意事项）见各自所在小节。⚠️ 标记的项目，其订阅号/账号池路由可能触碰厂商 ToS 或封号风险。

<!-- TOP-GATEWAYS:START -->
| 网关                                                                     | Star                                                 | 是什么                                  | 跳转                            |
| ---------------------------------------------------------------------- | ---------------------------------------------------- | ------------------------------------ | ----------------------------- |
| [OmniRoute](https://github.com/cheaper-inference/OmniRoute) ⚠️              | <!--s:cheaper-inference/OmniRoute-->⭐ 97.8k<!--/s-->      | 编码 Agent 省 token，231+ 家上游            | [自托管](#-自托管开源)                |
| [headroom](https://github.com/headroomlabs-ai/headroom)                | <!--s:headroomlabs-ai/headroom-->⭐ 82.8k<!--/s-->      | 上下文压缩代理，不是路由——每次调用少发 token           | [自托管](#-自托管开源)                |
| [freellmapi](https://github.com/tashfeenahmed/freellmapi) ⚠️           | <!--s:tashfeenahmed/freellmapi-->⭐ 70.6k<!--/s-->    | 把 28 家的免费额度叠在一个端点后面                  | [性价比优先](#-性价比优先)              |
| [LiteLLM](https://github.com/BerriAI/litellm)                          | <!--s:BerriAI/litellm-->⭐ 66.4k<!--/s-->             | 事实标准的开源代理 + SDK，OpenAI 格式接 100+ 家    | [自托管](#-自托管开源)                |
| [CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI) ⚠️         | <!--s:router-for-me/CLIProxyAPI-->⭐ 61.5k<!--/s-->   | 把编码 CLI 订阅（Claude Code、Codex…）包成 API | [自托管](#-自托管开源)                |
| [new-api](https://github.com/QuantumNous/new-api)                      | <!--s:QuantumNous/new-api-->⭐ 54.4k<!--/s-->         | 最活跃的中转/计费面板                          | [国内](#-国内生态)                  |
| [LocalAI](https://github.com/mudler/LocalAI)                           | <!--s:mudler/LocalAI-->⭐ 51.2k<!--/s-->              | 本地推理服务，提供 OpenAI 兼容 API（MIT，Go）          | [自托管](#-自托管开源)                |
| [sub2api](https://github.com/Wei-Shaw/sub2api) ⚠️                      | <!--s:Wei-Shaw/sub2api-->⭐ 48.4k<!--/s-->            | 把订阅账号拼车池化到一个端点                       | [国内](#-国内生态)                  |
| [Kong](https://github.com/Kong/kong)                                   | <!--s:Kong/kong-->⭐ 44.6k<!--/s-->                   | 成熟 API 网关 + AI 插件（语义缓存、护栏）           | [企业](#-企业合规)                  |
| [Claude Code Router](https://github.com/musistudio/claude-code-router) | <!--s:musistudio/claude-code-router-->⭐ 38.8k<!--/s--> | 把 Claude Code 及各 Agent CLI 路由到任意模型   | [智能路由](#-智能路由与模型选择)           |
| [one-api](https://github.com/songquanpeng/one-api)                     | <!--s:songquanpeng/one-api-->⭐ 37.6k<!--/s-->        | 最早的 LLM API 管理/分发系统                  | [国内](#-国内生态)                  |
| [9router](https://github.com/decolua/9router) ⚠️                       | <!--s:decolua/9router-->⭐ 33.8k<!--/s-->             | BYOK 本地代理，订阅→便宜→免费兜底                 | [自托管](#-自托管开源)                |
| [MLflow AI Gateway](https://github.com/mlflow/mlflow)                  | <!--s:mlflow/mlflow-->⭐ 30.9k<!--/s-->               | MLflow 平台内的统一端点 + 治理                 | [可观测](#-可观测与成本核算)             |
| [opencodex](https://github.com/lidge-jun/opencodex)                    | <!--s:lidge-jun/opencodex-->⭐ 19.3k<!--/s-->         | 把 Codex 的 Responses API 转译到任意厂商      | [智能路由](#-智能路由与模型选择)           |
| [Apache APISIX](https://github.com/apache/apisix)                      | <!--s:apache/apisix-->⭐ 17.5k<!--/s-->               | 云原生 API + AI 网关（ai-proxy 插件）         | [企业](#-企业合规)                  |
| [aisuite](https://github.com/andrewyng/aisuite)                        | <!--s:andrewyng/aisuite-->⭐ 16.5k<!--/s-->           | 吴恩达的统一多厂商客户端（是个库）                    | [自托管](#-自托管开源)                |
| [Portkey Gateway](https://github.com/Portkey-AI/gateway)               | <!--s:Portkey-AI/gateway-->⭐ 13.6k<!--/s-->          | 高性能 TypeScript 网关，1600+ 模型、50+ 护栏    | [自托管](#-自托管开源)                |
| [Bifrost](https://github.com/maximhq/bifrost)                          | <!--s:maximhq/bifrost-->⭐ 10.8k<!--/s-->              | Go 网关，实测开销 0.57 ms（2026-11-30）                         | [自托管](#-自托管开源)                |
| [Higress](https://github.com/higress-group/higress)                    | <!--s:higress-group/higress-->⭐ 10.1k<!--/s-->        | 阿里的 AI 原生网关，基于 Envoy/Istio           | [国内](#-国内生态)                  |
| [Chat Nio (CoAI)](https://github.com/coaidev/coai)                     | <!--s:coaidev/coai-->⭐ 9.3k<!--/s-->                 | 多租户网关，自带额度/订阅计费面板                    | [自托管](#-自托管开源)                |
| [NVIDIA Dynamo](https://github.com/ai-dynamo/dynamo)                   | <!--s:ai-dynamo/dynamo-->⭐ 8.8k<!--/s-->             | 数据中心级、KV-cache 感知的推理路由               | [K8s](#-kubernetes-原生与推理基础设施) |
| [Manifest](https://github.com/mnfst/manifest) ⚠️                       | <!--s:mnfst/manifest-->⭐ 7.7k<!--/s-->               | 自托管 TS 路由，一个 `/auto` 端点接 300+ 模型     | [自托管](#-自托管开源)                |
<!-- TOP-GATEWAYS:END -->

> **托管型头部**（SaaS，无 GitHub star）：[OpenRouter](https://openrouter.ai)（<!--omc-->~480<!--/omc--> 模型，约 5.5% 费）· [Vercel AI Gateway](https://vercel.com/ai-gateway) 与 [Cloudflare AI Gateway](https://developers.cloudflare.com/ai-gateway/)（0 加价）→ [性价比优先](#-性价比优先)。
>
> _Star 衡量的是人气，不是它适不适合**你**的需求——后者交给下面的分类小节和有据可查的[评分卡](BENCHMARKS.md)。_


### 🩺 维护信号——星数掩盖了什么

_星数是累计的:项目停更了它也不会往下掉。下面这些被跟踪的仓库，要么已归档，要么半年内没有任何提交。每天随星数刷新一并从 GitHub API 更新——所以它不会在星数保持新鲜的同时悄悄过期。_

<!-- MAINTENANCE:START -->
| 项目 | 最后提交 | 状态 |
|---|---|---|
| `pydantic/pydantic-ai-gateway` | 2026-03-30 | ⛔ 仓库已归档（只读） |
| `tensorzero/tensorzero` | 2026-06-11 | ⛔ 仓库已归档（只读） |
| `metatool-ai/metamcp` | 2026-11-12 | ⛔ 仓库已归档（只读） |
| `docker/mcp-gateway` | 2026-11-19 | ⛔ 仓库已归档（只读） |
| `lm-sys/RouteLLM` | 2024-08-10 | ⚠️ 已静默约 29 个月 |
| `EinStack/glide` | 2024-08-12 | ⚠️ 已静默约 28 个月 |
| `bricks-cloud/BricksLLM` | 2025-01-05 | ⚠️ 已静默约 24 个月 |
| `pasquini-dario/LLMmap` | 2025-07-24 | ⚠️ 已静默约 17 个月 |
| `Helicone/ai-gateway` | 2025-11-21 | ⚠️ 已静默约 13 个月 |
| `songquanpeng/one-api` | 2026-01-09 | ⚠️ 已静默约 11 个月 |
| `lasso-security/mcp-gateway` | 2026-01-22 | ⚠️ 已静默约 11 个月 |
| `VoAPI/VoAPI` | 2026-01-27 | ⚠️ 已静默约 11 个月 |
| `telagod/llm-probe` | 2026-02-14 | ⚠️ 已静默约 10 个月 |
| `MartialBE/one-hub` | 2026-02-19 | ⚠️ 已静默约 10 个月 |
| `coaidev/coai` | 2026-03-12 | ⚠️ 已静默约 9 个月 |
| `Nexus-Router/nexus` | 2026-03-16 | ⚠️ 已静默约 9 个月 |
| `CyberAINet/GateScope` | 2026-04-12 | ⚠️ 已静默约 8 个月 |
| `CommonstackAI/UncommonRoute` | 2026-06-26 | ⚠️ 已静默约 6 个月 |
| `vllora/vllora` | 2026-06-30 | ⚠️ 已静默约 6 个月 |
<!-- MAINTENANCE:END -->

> 静默不等于不能选——一个稳定的代理可能只是"做完了"，也可能把工作挪到了别处。它是你依赖它之前该问的一个问题，不是判决。

## 💰 性价比优先

*痛点："用最少的钱接入最多的模型，还不想搞运维。"*

**收录边界：** 盗刷额度 / 逆向接入的中转一律不收；透明转售可以上榜——但在通过独立保真度验证之前，一律标注**新且未经核实**并折叠在下方。

**从这里开始——有真实履历的选项：**

- [OpenRouter](https://openrouter.ai) — 最大的模型市场：一个 OpenAI 兼容 API 背后 <!--omc-->~480<!--/omc--> 模型（按其 API 实时列表），按量付费、自动故障转移；充值约收 5.5% 手续费。2026 年 5 月完成 1.13 亿美元 B 轮，约 800 万用户。**Stripe 已于 2026-08-19 达成收购协议**（条款未披露，交割未获独立确认）——OpenRouter 称产品、API 与路线图均不变，这句话该被拿来盯，而不是被拿来假定。
- [Vercel AI Gateway](https://vercel.com/ai-gateway) — 数百模型按**厂商原价（0 加价）**计费，每月 $5 免费额度，可选零数据保留；与 AI SDK 天然搭配。
- [Cloudflare AI Gateway](https://developers.cloudflare.com/ai-gateway/) — 免费控制面套在你自己的厂商 Key 之上：缓存、动态路由、统一账单、美元计价的预算上限（2026 公测）。
- [Requesty](https://requesty.ai) — 面向欧盟的 OpenRouter 替代：400+ 模型、20ms 内故障转移、约 5% 加价。
- [Eden AI](https://www.edenai.co) — 统一 API 接入 500+ 模型及视觉/OCR/语音；欧盟公司，平台费约 5.5%。
- [Helicone AI Gateway（云版）](https://www.helicone.ai) — **0 加价**直通计费，可观测能力打包赠送。
- [GPT-Load](https://github.com/tbphp/gpt-load) <!--s:tbphp/gpt-load-->⭐ 7.3k<!--/s--> — Go 写的高性能多渠道密钥轮询代理，把每把 Key 的额度榨干。
- [freellmapi](https://github.com/tashfeenahmed/freellmapi) <!--s:tashfeenahmed/freellmapi-->⭐ 70.6k<!--/s--> — OpenAI 兼容代理（MIT），把 28 家厂商的免费额度叠加在一个 `/v1` 端点之后——智能路由、自动故障转移、按 Key 额度追踪、密钥加密存储。⚠️ 把各家免费额度池化到一个端点可能触碰厂商 ToS / 封号风险——仓库自己就标注"仅供个人实验"——运营方另售付费实时模型目录订阅（$19/年；路由器本体始终 MIT、自托管、用自己的 Key）。
- [freelm](https://github.com/shihabshahrier/freelm) <!--s:shihabshahrier/freelm-->⭐ 43<!--/s--> — MIT 开源路由器，可作为 Python / TypeScript 库嵌入进程内，也可用 `freelm serve` 作为本地端点运行，同时支持 OpenAI Chat Completions、OpenAI Responses 与 Anthropic Messages 三种协议：用你自己的 Key 汇聚 Gemini、Groq、OpenRouter、Cloudflare Workers AI、NVIDIA NIM 等官方免费额度，按模型追踪配额，并在某家厂商变慢时并行请求下一家、先返回者胜出。`freelm claude` 与 `freelm codex` 可直接用它启动 Claude Code 或 Codex CLI。 ⚠️ 聚合厂商免费额度存在服务条款与额度耗尽风险。（来源核对于 2026-12-28）。
- [AIMLAPI](https://aimlapi.com) — 一个 OpenAI/Anthropic 兼容端点打通 400+ 模型（对话/图像/视频/音频/向量）；预付费，OpenRouter 式聚合器。
- [Novita AI](https://novita.ai) — 统一 API 接入 200+ 开源模型（DeepSeek/Qwen/Llama…），自带负载均衡、弹性扩缩与故障转移；另有 GPU 云。
- [Glama Gateway](https://glama.ai/ai/gateway) — OpenAI 兼容网关，接入 100+ 模型，统一账单、缓存与日志（开源内核 [glama-ai/lightport](https://github.com/glama-ai/lightport)）。
- [FreeAITokens](https://github.com/timchosen/freeaitokens) <!--s:timchosen/freeaitokens-->⭐ 5<!--/s--> — MIT 本地端点（`npx freeaitokens`，绑定 127.0.0.1）与桌面应用，把每个请求路由到各家 AI 厂商的免费额度，厂商需要 Key 时使用你自己的 Key。提供 OpenAI Chat Completions、OpenAI Responses、Anthropic Messages、Gemini 与 Ollama 格式，按能力选择模型、遇限流自动故障转移，并按厂商追踪额度。其厂商列表也包含第三方转售商，README 主要将其作为兜底；部分注册链接可能是推广链接，CLI 会加以标注。桌面应用的密钥与对话加密同步是可选付费项，路由本身免费。⚠️ 聚合厂商免费额度可能触碰厂商 ToS、也可能耗尽额度；项目自身规则要求不得转售访问或在免费额度上运行生产服务。项目较新（仓库创建于 2026-11），依据其 README 与仓库内容描述，未做运行测试。（来源核对于 2026-11-30）。

<details>
<summary><b>新且未经核实的中转（100 家）</b>——等待独立保真度验证的透明转售；先读<a href="#社区中转避雷观察名单">中转避雷观察名单</a></summary>

- [Appmo](https://appmo.com/llm-api) — 托管的 OpenAI 兼容 API，一个密钥访问多个模型；`model: appmo/auto` 会把每个请求路由到达到质量门槛的最便宜模型。预付额度，按 token 计费。**新且未经核实**（运营方提交）；模型保真度与计费未经独立测试。（来源核对于 2026-12-29；[文档](https://appmo.com/llm-api)）。
- [Loop Gateway](https://api.loopxxi.com) — OpenAI 兼容代理，每个请求以比特币 sats（而非美元）计费。经 OpenRouter 接入 311 个模型、加价 15%。无需账号/邮箱/银行卡；用闪电网络充值即得 bearer token。三种鉴权（预付 bearer、L402、Cashu）。线上托管于 [api.loopxxi.com](https://api.loopxxi.com)。 **新且未经核实**（匿名；其公开 GitHub 仓库现已删除，按闭源托管中转看待）——它*通过运营者自己的 OpenRouter 账号*转售前沿模型并加价 15%，无账号+加密货币预付意味着一旦偷换模型或跑路都无从追索；投产前请用 [canary_check.py](scripts/canary_check.py) 验证保真度，且只充值你能承受损失的金额。
- [nullsink](https://nullsink.is) ([仓库](https://github.com/nullsink/nullsink)) — 无账号的前沿模型 API 计费代理，用门罗币（Monero）或比特币（Bitcoin）付费。无需账号/邮箱/银行卡；生成 bearer token、链上预付，改一个 base URL 即可用官方 SDK 调用。加价约 10%，仅在充值时收取一次；不记录 IP、不记录请求日志；付款与 token 不可关联。单文件可执行、可自托管（TypeScript/Bun，AGPL-3.0），线上服务 [nullsink.is](https://nullsink.is)。⚠️ 源码仓库截至 2026-12-01 已归档（只读），代码不再维护；托管服务本次未复查。 **新且未经核实**（仓库 2026-06 新建、<!--s:nullsink/nullsink-->⭐ 12<!--/s-->）——无账号+加密货币预付+无日志，一旦偷换模型或跑路都无从追索；投产前请用 [canary_check.py](scripts/canary_check.py) 验证保真度，且只充值你能承受损失的金额。
- [RunAPI](https://runapi.ai) — 托管 OpenAI 兼容中转（`https://runapi.ai/v1`），一个开发者账户覆盖 LLM + 媒体生成（图像、视频、音乐/音频）；提供活跃的 CLI 与 SDK（[runapi-ai](https://github.com/runapi-ai)），但网关本身闭源/托管。较新且未经核实（自荐）——投产前请先用 [canary_check.py](scripts/canary_check.py) 验证模型保真度。
- [TeamoRouter](https://teamorouter.com)（[中国大陆站](https://teamorouter.cn)）— 托管 OpenAI / Anthropic / Gemini 兼容中转，提供国际与中国大陆 API 域名，预付费，支持银行卡与 USDT，同一密钥可生成图片。路由与质量检测能力为运营方自述。**新且未经核实**（运营方提交），投产前需核对保真度。（[来源](https://teamorouter.com/docs/api-integration)，核对于 2026-10-22）。
- [KeepRouter](https://keeprouter.com) — OpenAI 与 Anthropic 双兼容网关：一个密钥聚合 50+ 模型（Claude、GPT、Gemini、Mistral、Qwen、Kimi、GLM、DeepSeek、MiMo、MiniMax）。原生 /v1/messages，可直接用于 Claude Code 和 Anthropic SDK，不止 OpenAI SDK。预付费按量计费、按成本 **0% token 加价**（充值费 8%+$0.35）；含一个真正 $0 的免费模型，新账户另有试用额度。中英双语，收单方 Paddle；中国大陆不可用。**新服务，尚未验证** — 投产前请用 [canary_check.py](scripts/canary_check.py) 核实真伪。
- [AI快站 (aifast.club)](https://www.aifast.club) — 运营方自荐的 OpenAI/Anthropic 兼容中转，面向国内市场（提供 Cursor / Claude Code / Codex / Dify 集成文档）。实时模型清单与倍率见 [`/api/ratio_config`](https://www.aifast.club/api/ratio_config)，运行状态见 [`/api/status`](https://www.aifast.club/api/status)——以这两处为准，不引用固定快照。**新服务，尚未验证**（闭源、自荐）— 投产前请用 [canary_check.py](scripts/canary_check.py) 核实真伪。
- [ApiFlux](https://apiflux.ai) — 托管的 OpenAI / Anthropic / Gemini 兼容网关，提供 Claude Code、Codex CLI、OpenCode 的专门接入指南，控制台按 Key 提供用量与请求日志；运营方宣称全部模型按官方定价的 85% 计费。**新服务，尚未验证**（自荐；低于官方定价更需独立核实模型保真度）— 投产前请用 [canary_check.py](scripts/canary_check.py) 核实真伪。**站点检查 2026-12-01：`apiflux.ai` 两次独立检查均返回 HTTP 522（Cloudflare）——托管站点无法访问；条目暂留并标注，下次链接检查再定去留。**
- [XiuRouter](https://router.xiu.ai/) — 托管的按量计费网关，在一个账户下提供 OpenAI Chat Completions、OpenAI Responses、Anthropic Messages 和 Gemini GenerateContent，并支持受限 Key、逐请求用量与费用记录，以及 14 个开发工具和 Agent 的接入指引。实时价格页并列展示服务分组价格和厂商参考价。**新服务，尚未验证**（自荐；模型保真度和所宣称的节省比例尚未经过独立核实）——投产前请用 [canary_check.py](scripts/canary_check.py) 核实。
- [NovAI](https://aiapi-pro.com) — 托管 OpenAI 兼容中转，一个 key 接入国产前沿模型（DeepSeek、Qwen、GLM、Kimi、MiniMax、Doubao、Hunyuan）；与此处其它国产模型中转不同，它在同一端点上还提供图像（Doubao Seedream）与视频（Doubao Seedance）生成，按 token 计费，新账户赠体验额度。**新且未经核实**（自荐）；投产前请先验证模型保真度（可用 [canary_check.py](scripts/canary_check.py)）。一位第三方开发者曾直连并通过自己的 LiteLLM 代理对该网关做过测试（2026-10-17/18；[提交 4b625c3 的原始数据](https://github.com/danilogmoura/ecollm-stack/tree/4b625c3/NovAI)，现已不在该仓库默认分支），报告了七项 API 行为缺陷；[#216](https://github.com/cuihuan/awesome-ai-gateway/issues/216) 的运营方关联提交者称其中三项在 2026-11-19 仍存在。该测试报告的是 API 行为，而非逐路由的模型保真度。运营方自跑的 `deepseek-v4-pro` 对比官方 DeepSeek 的 canary 均为自报：[2026-10-21](https://github.com/cuihuan/awesome-ai-gateway/issues/144)（平均相似度 0.75；在 [#213](https://github.com/cuihuan/awesome-ai-gateway/pull/213) 修复之前，质数题遇到无空格的紧凑 JSON 数组可能误判未通过）与 [2026-11-05](https://github.com/vvvvking/novai-canary)（7 项探针 x 3 次，无降级标记）。仍需无关联方复现。
- [FlintAPI](https://flintapi.ai) ([仓库](https://github.com/moozechen/flintapi)) — 托管 OpenAI 兼容中转，覆盖国产大模型（DeepSeek、Qwen、Kimi、GLM、MiniMax）；运营方现称其为"智能路由"引擎——把每个 prompt 分派给最适合的模型，而非单纯聚合，新账户赠体验额度。较新且未经核实（"智能路由"为运营方自述）——投产前请先验证模型保真度（可用 [canary_check.py](scripts/canary_check.py)）。
- [FlowBar](https://flowbarai.com) — 托管 OpenAI 兼容中转，转售数十个模型（GPT、Claude、Gemini、DeepSeek、Qwen、GLM、Kimi），定价低于 OpenRouter。其差异点在支付覆盖面（面向没有美国信用卡的买家）：支付宝/微信、USDT/USDC、PayPal，以及经本地收单方接入的 Apple/Google Pay。较新且未经核实——投产前请先验证模型保真度（可用 [canary_check.py](scripts/canary_check.py)）。
- [CoderPlan](https://coderplan.ai) — 托管 OpenAI 兼容中转，面向国内开发者，一个 key 接入 Claude/GPT/Gemini/DeepSeek/Grok，按 token 计费、¥10 起充，支持支付宝/微信；香港/新加坡节点（API 基址 `api.coderplan.ai/v1`，返回 `new_api_error`，疑似基于 [new-api](https://github.com/QuantumNous/new-api)）。较新且未经核实——投产前请先验证模型保真度（可用 [canary_check.py](scripts/canary_check.py)）。
- [lxg2it ModelRouter](https://api.lxg2it.com) ([repo](https://github.com/lxg2it/modelrouter-core)) — 个人开发者打造的 OpenAI 兼容路由，覆盖 7+ 厂商（Anthropic、OpenAI、Google、Cerebras、Groq、Grok、GLM），分层自动回退、自动选用当前最便宜的可用模型。提供免费档与付费档，自称对 Anthropic 模型 0% 加价（可能另收充值手续费——请核实当前定价）。较新且未经核实——其公开仓库是一个精简、无协议的核心占位，2026-06 仍有新提交（路由逻辑在闭源托管服务里；无协议文件）——投产前请先验证模型保真度（可用 [canary_check.py](scripts/canary_check.py)）。
- [OpenPaths](https://openpaths.io) ([仓库](https://github.com/lee101/openpaths)) — 托管 OpenAI 兼容路由，一个 API 跨 15+ 厂商（OpenAI、Anthropic、Gemini、Groq、xAI、DeepSeek、Mistral）自动路由，覆盖对话、图像、视频、音乐、语音、向量与转写。较新且未经核实——尽管自称"开源"，其 GitHub 仓库实为无代码、无协议的展示镜像（真正的源码托管在第三方平台 [Codex Infinity](https://codex-infinity.com/lee101/openpaths) 且由 AI agent 维护），故应视作闭源托管中转；投产前请先验证模型保真度（可用 [canary_check.py](scripts/canary_check.py)）。
- [RouterPlex](https://routerplex.com) — 托管 OpenAI / Anthropic 兼容网关，公开[模型与价格目录](https://routerplex.com/api/models)，预付费按 token 扣款，运营方称按厂商标价收费；支持 Key 硬预算，按量余额不过期，银行卡最低充值 $5、加密货币 $15。可选月套餐另有账户级消费窗口。公开页面对注册赠金说法不一，不应默认有赠金。**新且未经核实**（运营方提交）。（[来源](https://docs.routerplex.com/billing)，核对于 2026-10-22）。
- [TierUp](https://tierup.ai) — 托管的 OpenAI 兼容网关，用四个固定性能档位（tier-1…tier-4）取代模型名，每个档位在服务端映射到当前性价比最高的模型；底层通过 OpenRouter 路由，定价约为底层模型零售价的 50%，在早期产品市场契合阶段内透明补贴（个人开发、生产用户约为零、tier 1 目前免费）。较新且未经核实——投产前请先验证模型保真度（可用 [canary_check.py](scripts/canary_check.py)）。
- [AllRouter](https://allrouter.ai) — 托管的 OpenAI / Anthropic 双兼容中转：一个 key 接入约 25 个模型（Kimi K3、Claude、GPT、Gemini、DeepSeek、GLM、Grok），宣称按各厂商官方标价计费、不加价；另有 GLM/Gemma 免费档，运营方称跑在自有 GPU 上；支持支付宝/微信支付，并提供 MCP 入口（`npx @allrouter/mcp-server`）。其 `/v1` 端点返回 `new_api_error`，疑似基于 [new-api](https://github.com/QuantumNous/new-api)。**新服务，尚未验证**（自荐；其给出的 GitHub 仓库是文档/宣传镜像而非网关源码，故应视作闭源托管中转）——按官方标价转售意味着没有可见毛利，更值得做一次独立保真度验证；投产前请用 [canary_check.py](scripts/canary_check.py) 核实。
- [SayGM](https://saygm.com) — 即插即用的 OpenAI 兼容网关，接入前沿模型与开源模型；请求经 Intel TDX 机密计算 enclave 路由，并提供公开的硬件认证（attestation），使 SayGM 与宿主方都无法在传输过程中读取你的 prompt。按 token 计费，价格不高于各模型官方公开定价，无订阅。**新且未经核实**（自荐；其机密性声明依赖的 attestation 尚无人在此独立复现）——请先用 [canary_check.py](scripts/canary_check.py) 确认模型保真度；在能自行复跑的 attestation 验证方法公开之前，enclave 保证视为未经核实。 [自报 canary OK](https://github.com/cuihuan/awesome-ai-gateway/issues/133)：2026-10-15 对比官方 OpenAI 的 `gpt-5.4-mini`、`gpt-6-luna`，相似度 1.0，质数题两侧均未通过；仅覆盖 OpenAI 路由，保真度与 enclave 证明均未独立验证。
- [EidosStack AI Gateway](https://www.eidosstack.com/en/ai-gateway) — 托管式 OpenAI 兼容网关：48+ 模型（DeepSeek、Anthropic、OpenAI、Google、Qwen、Kimi、GLM 七家厂商），令牌价格表（输入/输出/缓存）每 30 秒刷新，按量计费并支持按 Key 消费上限。**新且未经核实**（自荐）——运营方[自测 canary 通过](https://github.com/cuihuan/awesome-ai-gateway/issues/70)（`gpt-5.5` 对比 OpenAI 官方端点，平均相似度 1.0，2026-08-30），但其自行标注了 `prompt_tokens` 偏差；仍需第三方独立复现。
- [go2llm](https://go2llm.tech) — 托管网关，一个 key、一个美元余额同时提供 OpenAI `/v1/chat/completions` 与 Anthropic `/v1/messages`。它把完整价目表与模型目录都做成免鉴权 JSON（[`/api/pricing`](https://go2llm.tech/api/pricing)、[`/v1/models`](https://go2llm.tech/v1/models)）——带版本号与时间戳、逐模型给出输入/输出/缓存单价——每次响应还带 `usage.cost_usd`。这种透明度确实少见，而它也正好让下面这件事变得可核查:**其公开价格只相当于 Anthropic 官网价的 0.15×–0.45×**（Claude Fable 5 为 $4/$20，官网 $10/$50;Haiku 4.5 为 $0.15/$0.75，官网 $1/$5——数据取自它自己的 JSON，2026-09-14），而其文档中没有任何关于补贴、自建算力或量级协议的机制说明。值得肯定的一点是:它从未声称这些模型是厂商官方端点。**新且未经核实**（自荐）——这个价差已跌破[如何安全地选](#如何安全选型)中的毛利下限，因此请把"模型是否为真"当作未决问题,投产前务必用 [canary_check.py](scripts/canary_check.py) 与官方端点做对比。
- [AIgateway](https://aigateway.sh) — 托管的 OpenAI 兼容聚合网关，目录格外宽:1,000+ 模型覆盖文本、图像、视频、音频与嵌入（[实时目录](https://api.aigateway.sh/v1/models)，另有每小时重新生成的 [`llms-full.txt`](https://aigateway.sh/llms-full.txt)，含逐模型上下文与价格），并同时提供原生 Anthropic Messages 端点。按上游成本**加 5% 平台费**计费，缓存读取打 5 折，最低充值 $5;抽查其价目表与 Anthropic 官网价一致。**新且未经核实**（自荐;网关本身闭源托管——提交中给出的 GitHub 仓库无法解析）——投产前请先用 [canary_check.py](scripts/canary_check.py) 核实模型保真度。
- [HeFu](https://hefu.hk) — 托管中转（`https://api.hefu.hk/v1`，在线），聚合十家厂商的模型（OpenAI、Anthropic、Google、阿里、字节、DeepSeek、MiniMax、月之暗面…；118 个模型，据 2026-12-08 实时目录），提供 OpenAI 与 Anthropic 兼容端点，宣称按官网原价、零加价，并带成本/延迟/健康度打分的故障转移、团队子账号与逐笔充值 PDF 收据。运营主体已在网站页脚及 JSON-LD 结构化数据中披露（香港合富寶科技有限公司 / Hong Kong Hefubao Technology Co., Limited）。**新且未经核实**（自荐；按原价转售没有可见毛利——这是"该去验保真度"的理由，而不是"该假定它有问题"的理由）——投产前请先用 [canary_check.py](scripts/canary_check.py) 核实。
- [Standard Compute](https://standardcompute.com) — 固定月费订阅（$19–$2,499/月），背后是**公开且具名**的模型目录（[`/models`](https://standardcompute.com/models):Claude Fable 5.1、GPT-6 Astra、Gemini 3.1 Pro、GLM 5.3、Kimi K3、DeepSeek V4 Flash…），OpenAI 兼容并带 Anthropic Messages 端点（`api.stdcmpt.com/v1`，在线）。路由用哪些模型由你决定——最多选五个，或锁定单个模型让全部请求都走它。⚠️ 套餐价买到的是**每月算力预算，不是无限吞吐**:用完即停到下个计费周期，不超额计费——这一点是厂商自己的定价页与 FAQ 写明的，而[如何安全地选](#如何安全选型)里那类固定费率套餐通常正是隐瞒这一点。**新且未经核实**——运营方[自测 canary 通过](https://gist.github.com/henrikdukefoss/4f92ba7849a6378c834864be26794a2e)（锁定 `deepseek/deepseek-v4-pro`，以 OpenRouter 为参照，2026-09-09）;仍需第三方独立复现。
- [Gonka Broker](https://gonkabroker.com) — 接入去中心化 Gonka GPU 网络的 OpenAI / Anthropic 兼容端点，**只提供开源权重模型**（[实时目录](https://proxy.gonkabroker.com/v1/models):MiniMax-M2.7、Kimi-K2.6、DeepSeek-V4-Flash，以及 BGE-M3 嵌入）。两点足够特殊、也正是值得一看的理由:**输入与输出同价**，且单价在**充值时锁定**、覆盖该笔余额全程，上游调价不会重新定价你已买的额度。刷卡支付，无需加密钱包。**新且未经核实**（自荐）——由于它自托管开源权重而非转售前沿模型额度，这里的保真度问题是**量化精度，而非模型替换**:请用 [canary_check.py](scripts/canary_check.py) 与同一权重的官方托管方做对比。
- [InferAll](https://inferall.ai) — 托管 OpenAI Chat Completions / Responses 与 Anthropic Messages 网关。运营方文档称 NVIDIA NIM 开源权重模型在每日限额内每 token $0：先有无需付款的 25 次调用，之后需一次性 $5 激活并计入余额；付费厂商调用消耗套餐或预付额度。**新且未经核实**（自荐），模型保真度尚未独立验证。（[来源](https://inferall.ai/pricing)，核对于 2026-10-22）。
- [Obscurify.ai](https://obscurify.ai) — 闭源托管服务，Pro 套餐（$45/月）提供 OpenAI 兼容 API，另有游客网页聊天与预付用量。以账号编号代替邮箱身份，运营方文档列出加密货币与盲券支付。**新且未经核实**（自荐），API 保真度与隐私主张尚未独立验证。（[来源](https://obscurify.ai/pricing)，核对于 2026-10-22）。
- [APIGOTO](https://www.china-aiapi.com) — 托管多模型网关，公开文档介绍 OpenAI Responses、Anthropic Messages、BYOK 密钥托管与用量计费。运营方说明国际端点为 `https://api.china-aiapi.com/v1`，中国大陆端点为 `https://api.apigoto.com/v1`；公开首页仍展示后者。**新且未经核实**（运营方提交），地区路由及协议保真度未经独立测试（[运营方更正](https://github.com/cuihuan/awesome-ai-gateway/pull/147)，核对于 2026-10-28）。
- [Jev Agent](https://jev-agent.com/api-access) — Jev 决策模型托管中转，以一个密钥和额度余额提供 SystemOne、分类及 Decisions 格式端点。**新且未经核实**（作者提交），独立于 TypeSafe AI，模型保真度未经独立验证。（[来源](https://jev-agent.com/docs)，核对于 2026-10-22）。
- [JZS Token](https://jzstoken.com) — 托管的 OpenAI 与 Anthropic 兼容 API 网关（Base URL `https://jzstoken.com/api/v1`），提供 OpenAI、Anthropic、Google、DeepSeek、Qwen、Kimi、GLM、MiniMax、xAI 等厂商的模型，按 token 从预付美元余额扣费，最低充值 $1.50，官网称余额不过期；按模型价格以公开 JSON 接口发布。**新且未经核实**（运营方提交）；模型保真度与计费未经独立测试。（来源核对于 2026-12-29；[文档](https://jzstoken.com/docs)、[定价](https://jzstoken.com/model-pricing)）。
- [ModelRush](https://modelrush.ai/docs) — 按预付费额度计费的托管多模态 API，提供兼容 OpenAI 的对话接口，以及独立的图像、视频和音频接口；**新服务，尚未验证（自荐）**，不声称已通过独立模型保真度测试。（来源核对于 2026-10-22）。
- [codai](https://codai.ro) — 托管编程任务网关，客户端使用统一模型名，在允许的 Claude 部署间路由，并通过响应头报告实际模型。经确认成功的任务收取固定成功费；失败请求仍可能产生原始 token 费用。**新且未经核实**（自荐）。（[来源](https://codai.ro)，核对于 2026-10-22）。
- [DemonRoute](https://demonroute.com) — 预付费 OpenAI 兼容中转，侧重开源权重微调与去对齐模型，公开模型目录，可选匿名账户与加密货币充值。运营方文档称余额归零即停止；隐私页区分本网关日志与上游处理。**新且未经核实**（运营方提交），模型身份、量化与隐私主张仍需独立核实。（[来源](https://demonroute.com/privacy)，核对于 2026-10-22）。
- [ZergRouter](https://zergrouter.com) — 为编程客户端提供已配置模型路由的托管端点，带逐 Key 每日预算与已连接 Codex 账户的额度监控。实际可用性取决于凭据、权限和协议支持。**新且未经核实**（自荐），自有订阅账户接入可能涉及厂商条款与封号风险。（[来源](https://zergrouter.com)，核对于 2026-10-22）。
- [deCloud](https://macdecloud.com) — 托管 OpenAI 兼容多模态网关，提供客户端接入文档、逐模型上游标签和用量价格。**新且未经核实**（自荐），投产前需检查所选上游并验证保真度。（[来源](https://macdecloud.com/docs)，核对于 2026-10-22）。
- [APIClaw](https://apiclaw.biz) — 托管 OpenAI 兼容中转，月套餐按每日请求额度分档，而非逐 token 计费。**新且未经核实**（自荐）；订阅前应检查当前套餐上限并独立验证模型保真度。（[来源](https://apiclaw.biz)，核对于 2026-10-22）。
- [TideLink](https://tidelink.xyz) — 面向国产模型厂商的托管 OpenAI 兼容网关，以美元按量结算，支持国际银行卡。**新且未经核实**（运营方提交），免费额度可用性与模型保真度未经独立测试。（[来源](https://tidelink.xyz)，核对于 2026-10-22）。
- [AICraft](https://aicraftapi.net) — 托管 OpenAI 兼容聚合网关，以预付美元余额按量计费，可选自动模型路由，也可直接指定模型名。**新且未经核实**（运营方提交），路由、节省费用与模型保真度尚未独立测试。（[来源](https://aicraftapi.net/docs)，核对于 2026-10-22）。
- [onomeo](https://onomeo.com) — 单人运营的托管 OpenAI 兼容网关，结合有调用限额的厂商免费层与付费模型。最低充值 $5，余额不过期、不自动续费，较长的免费模型请求消耗更多调用次数。公开测试中，需注意上游服务条款、数据使用政策及共享额度耗尽。**新且未经核实**（运营方提交）。（[来源](https://onomeo.com/integrations#docs)，核对于 2026-10-22）。
- [Infere](https://infere.com) — 托管 OpenAI 兼容网关，使用预付余额，可明确指定模型，也可按 Token 配置、Prompt 复杂度与路由模式自动选择，支持 Git 原生 Prompt 管理。**新且未经核实**（厂商提交），本清单未独立验证模型保真度、节省费用或预算执行。（[入门文档](https://infere.com/documentation/getting-started/)，核对于 2026-10-22）。
- [System One API](https://system-one.dev/en/api) — 托管结构化决策 API，将分类、评分和提取请求路由至模型目录，使用预付积分计费。**新且未经核实**（社区提交）；属于决策模型网关，非通用聊天 API。公开文档核对于 2026-10-28。
- [Gisoo](https://gisoo.pro) — 波斯语 AI 服务，提供托管 OpenAI 兼容 API（`https://gisoo.pro/api/v1`），文档另述 Anthropic/Claude Code 接入方式。**新且未经核实**（运营方提交）；模型目录规模、模型保真度和计费未经独立测试。（[文档](https://gisoo.pro/docs)，核对于 2026-10-28）。
- [Roteo](https://roteo.ai) — 托管 OpenAI 兼容网关，提供文本、图片和视频模型，按请求从钱包以稳定币支付；文档中的 Anthropic Messages 路径目前面向 Claude Code。**新且未经核实**（社区提交），未独立测试上游身份、模型保真度和结算。（[概览](https://www.roteo.ai/docs/overview)，核对于 2026-10-28）。
- [TeapotRouter](https://teapotrouter.com) — 托管网关，公开介绍 GPT 与 Claude Code 接入，提供 JSON 模型定价端点。**新且未经核实**（运营方提交）；最低充值、故障转移和模型保真度未获独立确认。（[价格目录](https://teapotrouter.com/api/pricing)，核对于 2026-10-28）。
- [CloudGPU Model API](https://cloudgpu.app/api) — 托管 OpenAI 兼容模型 API（`https://cloudgpu.app/v1`），提供公开模型目录与 Anthropic Messages 支持，预付余额可同时用于 GPU 租赁。公开测试阶段，无 SLA。**新且未经核实**（运营方提交）；目录可见不代表已验证实际模型身份。（[API 文档](https://cloudgpu.app/api/docs)，核对于 2026-10-28）。
- [TokenLab](https://tokenlab.sh) — 托管 OpenAI 兼容网关，提供文本与媒体生成请求及预付按量计费；其“Verified”交付标签为运营方主张，不代表本清单独立验证。**新且未经核实**（运营方提交）。（来源核对于 2026-11-02）。
- [GenZi AI](https://ai.genzicorp.com) — 托管 OpenAI 兼容网关，提供公开模型目录及按量积分计费；价格页说明支持印尼盾充值、余额不过期。**新且未经核实**（运营方提交）；支付条款、计费和模型身份未经独立测试。（来源核对于 2026-11-02；[文档](https://ai.genzicorp.com/pricing)）。
- [SinoGate](https://sinogate.ai) — 面向中国模型系列的托管网关，公开文档介绍 OpenAI、Anthropic 与 Gemini 兼容 API，以及预付美元积分。**新且未经核实**（运营方提交）；公开目录与协议文档不代表模型保真度已验证。（来源核对于 2026-11-02；[文档](https://sinogate.ai/llms.txt)）。
- [Vectoree](https://vectoree.ai) — 托管 OpenAI 兼容网关（`https://vectoree.ai/api/v1`），以项目密钥接入，并为编程 Agent 提供托管鉴权、Postgres 和对象存储。**新且未经核实**（运营方关联提交）；模型保真度和计费未经独立测试。（来源核对于 2026-11-02）。
- [Septor Labs](https://septorlabs.com) — 托管模型网关，提供预付积分、订阅档位，以及文档所述的按 key 预算和请求记录。**新且未经核实**（运营方提交）；路由、预算执行及计费未经独立测试。（来源核对于 2026-11-02；[文档](https://septorlabs.com/pricing)）。
- [FastSubs](https://fastsubs.org) — 俄语托管中转，提供 OpenAI 兼容 API（`https://api.fastsubs.org/v1`）、文本与媒体模型、套餐额度和余额计费。**新且未经核实**（运营方提交）；上游身份、模型保真度及计费未经独立测试。（来源核对于 2026-11-02；[文档](https://fastsubs.org/docs)）。
- [HopBase](https://hop-base.com) — 托管网关，公开文档介绍 OpenAI Chat Completions、Responses 与 Anthropic Messages，以及异步图片/视频生成和公开价格。**新且未经核实**（运营方提交）；模型保真度、故障转移和单次费用未经独立测试。（来源核对于 2026-11-02；[文档](https://hop-base.com/llms.txt)）。
- [BestLLM](https://bestllm.dev) — 托管 OpenAI 兼容网关，接入中国模型系列，文档介绍美国/欧盟路由策略、工作区消费控制及按 token 计费。提交时名为 Maridian Gateway，当前官网使用 BestLLM。**新且未经核实**（运营方提交）；区域策略执行、计费和模型保真度未经独立测试。（来源核对于 2026-11-02；[文档](https://bestllm.dev/)）。
- [Code By AI](https://www.codebyai.net) — 面向 AI 编码工具的托管网关：一个 Key、一个预付余额调用 Claude、GPT/Codex、Gemini、Grok 与 DeepSeek 模型，按 token 计费、无订阅。文档列出 Anthropic Messages、OpenAI Responses、OpenAI Chat Completions 与 Gemini 端点（OpenAI 兼容 base `https://www.codebyai.net/api/agent/v1`），但每个端点只接受部分模型家族，例如 Anthropic 格式只服务 Claude。站点页脚署名 Fomalhaut Labs，站点称请求会转发至未具名的第三方模型供应商渠道。**新且未经核实**（运营方提交）；价格远低于官方标价（见观察名单），模型保真度与计费未经独立验证。（来源核对于 2026-11-30；[文档](https://www.codebyai.net/docs)）。
- [TheRouter.ai](https://therouter.ai/) — 托管 OpenAI 兼容网关，文档说明了路由与回退能力，提供按量付费的模型定价和可选的自带密钥（BYOK）路由；运营主体为 Wrise, LLC（美国特拉华州）。**新且未经核实**（运营方提交）；模型保真度、计费及 BYOK 平台费用均未经独立测试。（来源核对于 2026-11-30；[文档](https://therouter.ai/docs/)）。
- [cheapaimodel](https://cheapaimodel.ai) — 托管 OpenAI 兼容 API（`https://api.cheapaimodel.ai/v1`），提供 DeepSeek、GLM、Kimi 与 Grok 模型，从预付美元余额按 token 计费、无订阅；运营主体为新加坡 LINKOVA PTE. LTD.。**新且未经核实**（运营方提交）；其“Verified”模型徽标为运营方主张，Grok 4.7 的定价远低于运营方自述的官方标价（见观察名单），模型保真度和计费未经独立测试。（来源核对于 2026-11-30；[文档](https://cheapaimodel.ai/docs)）。
- [AnyAPI.ai](https://anyapi.ai) — 托管 OpenAI 兼容网关，接入多家供应商的模型。其文档称还在 `https://api.anyapi.ai` 提供 Anthropic Messages API，并给出无需本地代理的 Claude Code 配置方式。用量以运营方自有的 ₳nytoken 单位计量（按量付费或月付方案），而非按美元计 token；运营主体为 AnyAPI Inc.（美国）。**新且未经核实**（运营方提交）；₳nytoken 与美元的换算、模型保真度、计费、隐私与可用性主张均未经独立测试。（来源核对于 2026-11-30；[文档](https://docs.anyapi.ai/get-started/faq)）。
- [MartLLM](https://martllm.com) — 托管 OpenAI 与 Anthropic 兼容网关（原名 UberLLM），地址 `https://api.martllm.com/v1`。文档介绍面向文本模型的 Chat Completions、Responses 和 Messages 路由，同时提供媒体生成模型，并提供 Streamable HTTP MCP 服务器（`https://api.martllm.com/mcp`），其 `quote` 工具可在执行前返回 `cost_usd` 与 `max_cost_usd`，调用消费工具时传入 `max_cost` 可拒绝可能超出预算的请求。采用卖家市场模式：每个请求转给第三方卖家的报价，经卖家在上游厂商处的自有账号提供服务，按该报价从预付余额扣费，MartLLM 对请求本身不另收费。**新且未经核实**（运营方提交）；容量来自卖家，模型保真度、上游身份及计费未经独立测试。（来源核对于 2026-12-28；[机制说明](https://martllm.com/how-it-works)，[MCP 文档](https://martllm.com/docs/mcp)）。
- [Atlas Cloud](https://www.atlascloud.ai) — 托管的按量付费聚合网关（`https://api.atlascloud.ai/v1`），一个密钥、一份预付余额即可调用 LLM、图像、视频、音频和 3D 模型。文档介绍 LLM 的 OpenAI Chat Completions、Responses 与 Anthropic Messages 路由，以及媒体模型的异步任务接口，并有公开目录列出每个模型的价格及对应官网价格。**新且未经核实**（运营方提交；提交者任职于 Atlas Cloud）；模型保真度、故障转移和单次费用未经独立测试。（来源核对于 2026-11-30；[文档](https://www.atlascloud.ai/docs)）。
- [GEN202](https://gen202.com) — 俄语托管网关，一个密钥覆盖图像、视频、音频和文本模型。文档介绍面向文本模型的 OpenAI Chat Completions、OpenAI Responses 与 Anthropic Messages 路由（位于 `https://api.gen202.com/v1`）、媒体模型的异步任务接口和 MCP 服务器（`https://api.gen202.com/mcp`）。以卢布预付积分，使用俄罗斯银行卡支付；运营方为在俄罗斯注册的个体经营者，其服务条款称服务是对第三方模型提供方请求的技术代理。**新且未经核实**（运营方提交）；模型保真度和单次费用未经独立测试。（来源核对于 2026-11-30；[文档](https://gen202.com/docs/)）。
- [Outer Labs](https://outerlabs.ai) — 托管网关，仅提供 Anthropic 与 OpenAI 模型，在 `https://api.outerlabs.ai/v1` 提供 OpenAI Chat Completions 与原生 Anthropic Messages 接口，预付费计费；公开价目表并列展示各模型的厂商官方价与自身统一折扣价。其技术说明页列出所采用的请求改写（部分对每个请求生效，其余需向运营方申请开启，并在 `x-outerlabs-techniques` 响应头中标明）。**新且未经核实**（运营方提交）；低于官方定价、模型保真度及其所述的节省技术未经独立测试。（来源核对于 2026-11-30；[文档](https://outerlabs.ai/docs)）。
- [Wiro AI](https://wiro.ai/llm) — 托管网关（`https://llm.wiro.ai/v1`），用同一个项目密钥提供 OpenAI Chat Completions、OpenAI Responses 与 Anthropic Messages 接口，属于更广的模型与 Agent 平台的一部分，采用预付钱包计费；模型 ID 为 `owner/model` 形式，`GET /v1/models` 无需密钥即可查看模型目录与按 token 价格。**新且未经核实**（运营方提交）；模型保真度、计费及上游厂商身份未经独立测试。（来源核对于 2026-11-30；[文档](https://wiro.ai/docs/completions-api)）。
- [Velobase](https://velobase.io) — 托管网关，一个 key、一个美元预付余额同时提供 OpenAI Chat Completions、OpenAI Responses 和 Anthropic Messages 接口，API 风格类似 OpenRouter（模型回退列表、`:floor` 与 `:nitro` 路由后缀），每次响应都附带该请求的费用。逐模型价格公开（[实时模型列表](https://velobase.io/api/v1/models)、[llms.txt](https://velobase.io/llms.txt)）。**新且未经核实**（运营方提交）；模型保真度、厂商路由和计费未经独立测试。（来源核对于 2026-11-30；[文档](https://velobase.io/docs)）。
- [Phase Router](https://router.phase.xyz) — 托管 OpenAI 兼容路由，另提供 Anthropic Messages 端点，涵盖开源与闭源对话模型，以及图像、语音、向量与重排序。预付 API key 按各模型 token 价格计费（[公开价格](https://router.phase.xyz/models)）；`model: "auto"` 逐请求选择模型，每个响应在 `usage.cost` 中给出实际运行的模型与费用。文档还介绍了通过 x402 在 Phase L1 上以 USDT 免账户按请求付费（另加单次结算费）以及远程 MCP 服务。**新且未经核实**（运营方提交）；模型保真度、路由质量与收据行为未经独立测试。（来源核对于 2026-11-30；[文档](https://router.phase.xyz/docs)）。
- [Powerspring](https://powerspring.eu) — 托管中转，提供 OpenAI 兼容 API（Chat Completions，另支持 Responses 与 Anthropic Messages 格式），接入 DeepSeek、Z.ai（GLM）、阿里（Qwen）、OpenAI（gpt-oss）和 Google（Gemma）的开放权重模型，以欧元预付额度按 token 计费。文档称每个请求会路由到欧盟内可用的最低价服务器并支持故障转移，且可按密钥或请求设置 `max_price` 上限。**新且未经核实**（运营方提交）；仅在欧盟处理、零留存及不存储内容的说法均为运营方自述，模型保真度和计费未经独立测试。（来源核对于 2026-11-30；[文档](https://powerspring.eu/docs)）。
- [Rapid Router](https://rapidrouter.ai) — 托管 OpenAI 兼容网关，运营于印度（同时支持 Anthropic Messages）；公开文档介绍一个 key 接入 Claude、GPT、Gemini、DeepSeek 等模型系列，每个请求路由到提供该模型的最便宜的健康供应商并自动故障转移，支持每个 key 的月度上限，预付余额可用印度卢比通过 UPI 或银行卡充值，每次充值开具 GST 发票。按供应商公开价格计费，充值时一次性收取平台费。**新且未经核实**（运营方提交）；模型保真度、故障转移和计费未经独立测试。（来源核对于 2026-11-30；[文档](https://rapidrouter.ai/llms.txt)）。
- [HiAPI](https://hiapi.ai) — 托管网关：文本模型提供 OpenAI 兼容的 Responses 与 Chat Completions 接口（Claude 模型另提供 Anthropic Messages），图片、视频、音频走统一的异步任务接口；使用美元预付余额，各模型价格公开，任务失败时预留额度自动退还。**新且未经核实**（提交者未披露与项目的关系）；上游路由、模型保真度及计费未经独立测试。（来源核对于 2026-11-30；[文档](https://hiapi.ai/llms.txt)、[模型索引](https://hiapi.ai/docs/models.json)）。
- [SmarToken](https://thesmartoken.com) — 托管的 OpenAI 兼容 Chat Completions 网关，接入 DeepSeek、Kimi、GLM、MiniMax 等国产模型系列，使用美元预付余额，支持按密钥的每日/每月预算、模型系列范围限制、控制台用量记录和流式输出。**新且未经核实**（运营方提交）；路由来源、模型保真度及计费未经独立测试。（来源核对于 2026-11-30；[文档](https://thesmartoken.com/docs)）。
- [AI Code With](https://aicodewith.ai/en) — 面向编程 Agent 的托管统一 API（页脚标注运营方为 FLOWMIND LTD），文档介绍 OpenAI Chat Completions/Responses（`https://api.aicodewith.ai/v1`）、Anthropic Messages（`https://api.aicodewith.ai`，不带 `/v1`）与 Gemini（`https://api.aicodewith.ai/gemini_cli`），不做跨协议转换。预付费按量计费的余额，而非月度订阅。**新且未经核实**（运营方提交）；上游来源、模型保真度及计费未经独立测试。（来源核对于 2026-11-30；[文档](https://docs.aicodewith.ai/en/docs/quickstart)、[定价](https://aicodewith.ai/en/pricing)）。
- [CrowLLM](https://crowllm.com) — 托管网关，一个密钥、一个钱包：OpenAI 风格客户端使用 `https://crowllm.com/v1`，Anthropic 风格客户端使用根域名，Gemini 风格客户端使用 `/v1beta`。公开无需密钥的 JSON 模型列表（[`/v1/models`](https://crowllm.com/v1/models)）与价格表（[`/api/pricing`](https://crowllm.com/api/pricing)，含运营方自述的厂商费率字段），并在付费模型旁列出零价格的 `:free` 模型。**新且未经核实**（运营方提交）；模型保真度、计费、厂商费率对照及零价格模型的来源未经独立测试。（来源核对于 2026-11-30；[文档](https://crowllm.com/llms.txt)）。
- [ModelFold](https://modelfold.ai) — 托管 API，预付费点数（定价页：1 点 = 0.005 美元）及可选的对话模型月度订阅。文档介绍 OpenAI 兼容端点 `https://modelfold.ai/v1`、面向 Claude Code 的 Anthropic 格式端点 `https://modelfold.ai/anthropic`，以及使用 Responses 接口的 Codex 配置指南，另有独立的图像、视频和音频端点。**新且未经核实**（运营方提交）；模型保真度、计费及其定价页上的“官方价”对照未经独立测试。（来源核对于 2026-11-30；[文档](https://modelfold.ai/docs/)、[定价](https://modelfold.ai/pricing)）。
- [LLMTR](https://llmtr.com) — 托管 OpenAI 兼容网关（`https://llmtr.com/v1`），以一个密钥提供土耳其托管模型和全球供应商模型，提供无需密钥即可读取的公开 `/v1/models` 目录与预付费余额计费，文档中另有 Responses API 与 Anthropic Messages 页面。计费文档称平台仅在充值时一次性加收 8% 费用，每次请求按目录 token 价格扣费。**新且未经核实**（运营方提交）；模型保真度、计费及土耳其托管说法未经独立测试。（来源核对于 2026-11-30；[文档](https://llmtr.com/docs/en/)、[定价](https://llmtr.com/en/pricing)）。
- [Aimyria](https://aimyria.com) — 托管的 OpenAI 与 Anthropic 兼容 LLM API 中转，按量付费，公开目录列出各模型倍率（截至 2026-12-10：GPT 系列 0.088× 起、DeepSeek 0.28×、Claude 旗舰组 1.8×）。**新且未经核实**（运营方提交）；上游来源、模型保真度与计费未经独立测试，且部分倍率低于官方 API 典型成本（见中转避雷观察名单）。（来源核对于 2026-12-13；[官网](https://aimyria.com)）。
- [321AI](https://321ai.cc) — 托管的 OpenAI 与 Anthropic 兼容集市式网关：同一模型由多家独立供货商渠道报价，Key 可固定供货商，也可使用自动选商档位。文档载明文本按 token 计费、部分图像与视频模型按次计费、失败请求不计费，并提供免鉴权的公开价格 JSON。**新且未经核实**（运营方提交）；供货商仅以编号商家显示，所审阅页面也未显示运营主体，公开价格远低于厂商官方价（见中转避雷观察名单），供货商身份、模型保真度及计费未经独立测试。（来源核对于 2026-11-30；[文档](https://321ai.cc/about)）。
- [Latentide](https://latentide.com) — 托管的多模型网关，一个 Key 同时支持 OpenAI Chat Completions、OpenAI Responses 与 Anthropic Messages，预付美元余额按 token 计费，可用银行卡、支付宝或 USDC/USDT 充值。Claude 模型仅提供 Anthropic Messages 协议，经 Chat Completions 或 Responses 调用会被拒绝。其自述为经上游聚合服务供货的第三方网关，并非厂商官方直连。**新且未经核实**（运营方提交）；公开价格远低于厂商官方价（见中转避雷观察名单），上游身份、模型保真度及计费未经独立测试。（来源核对于 2026-11-30；[文档](https://latentide.com/facts)）。
- [Bridge by Wekoya](https://bridge.wekoya.tech) — 面向尼日利亚开发者的托管 OpenAI 兼容网关（支持 Chat Completions 与 Responses API），对话按 token 计费，使用奈拉预付余额并可通过银行转账充值，支持按 Key 与按终端用户设置消费上限。厂商在首个 token 之前失败时会换用其他路由重试，也可接入你自己的厂商 Key。**新且未经核实**（运营方提交）；上游厂商身份、模型保真度及计费未经独立测试。（来源核对于 2026-11-30；[文档](https://bridge.wekoya.tech/docs)）。
- [AstraPro](https://astrapro.shop) — 俄语托管中转，提供 Claude 与 GPT 模型，余额以卢布预付。其公开的 new-api 价格 JSON（`/api/pricing`）列出 OpenAI 兼容的 `/v1/chat/completions` 与 Anthropic 风格的 `/v1/messages` 端点。**新且未经核实**（运营方提交）；运营方在 [#220](https://github.com/cuihuan/awesome-ai-gateway/issues/220) 中称上游为单一未具名的中转供应商，公开价格低于毛利下限（见观察名单），供应来源、模型保真度及计费未经独立测试。（来源核对于 2026-11-30；[文档](https://astrapro.shop/docs)）。
- [Shenme API（什么AI）](https://shenmeai.vip) — 托管的 OpenAI 兼容中转（API 基址 `https://shenmeai.vip/v1`，基于 new-api 搭建），以图片与视频生成为主，另有少量大语言模型；其公开站点列出模型目录与按模型的人民币定价，接入文档见 [shenmeai.vip/api-docs](https://shenmeai.vip/api-docs)。**新且未经核实**（运营方提交）；运营方称域名注册于 2026-11-21（本环境未核实），其”关于”页称整合未具名的上游渠道、且不声称与模型厂商有任何官方合作，上游身份、模型保真度与计费均未经独立测试。（来源核对于 2026-12-02；[文档](https://shenmeai.vip/api-docs)）。
- [Buzz](https://buzzai.cc) — 托管的 OpenAI 兼容网关，一个密钥即可使用 Claude、GPT、Gemini、DeepSeek 等模型，同时支持 Anthropic Messages 请求，按 token 从预付余额扣费，价格公开。**新且未经核实**（自行提交）——投产前请先用 canary_check.py 确认模型保真度。（[定价](https://buzzai.cc/models)，来源核对于 2026-12-13）。
- [Brocoding](https://brocod.ing) — 面向 AI 编码 Agent 的托管网关，提供 OpenAI 兼容 API（`https://brocod.ing/v1`）与面向 Claude Code 的 Anthropic Messages 端点（`https://brocod.ing`），覆盖 Claude、GPT、Gemini、Grok、DeepSeek、GLM、Kimi、MiMo、MiniMax 等模型，从预付美元余额按 token 计费（加密货币、支付宝、微信支付）。它在 `/models` 公布按模型价格，并提供 JSON 价格端点 `/api/pricing`；请求经由第三方上游渠道转发。**新且未经核实**（运营方提交）；其公开价格远低于厂商官网价，模型保真度与计费未经独立核实。（来源核对于 2026-12-22；[文档](https://brocod.ing/docs)，[价格 JSON](https://brocod.ing/api/pricing)）。
- [AimRoute](https://aimroute.ai) — 托管的 OpenAI 兼容 API 网关，覆盖 OpenAI、Anthropic、Google、xAI 与 Mistral 模型，支持有序兜底列表、BYOK、工作区预算与支出控制，从预付余额按额度计费（充值收 $0.50 手续费加 7.5% 佣金；自动路由选用比可用最高质量模型更便宜的模型时，平台保留节省额的 25%）。无订阅制。**新且未经核实**（运营方提交）；模型保真度与计费未经独立测试。（来源核对于 2026-12-22；[文档](https://aimroute.ai/docs)，[价格](https://aimroute.ai/pricing)）。
- [ycore-api](https://sub.nyoru.com) — 托管的 OpenAI 兼容中转（API 基址 `https://sub.nyoru.com/v1`，基于 [sub2api](https://github.com/Wei-Shaw/sub2api) 搭建），整合未具名的第三方上游渠道。它提供机器可读价格文件 [`/pricing.json`](https://sub.nyoru.com/pricing.json)（`ycore.pricing/v1`）与 new-api 风格的 `/api/pricing`，并有公开状态页。**新且未经核实**（运营方提交）；运营方称站点于 2026 年 10 月上线（本环境未核实），价格远低于厂商官网价，上游身份、模型保真度与计费均未经独立测试。（来源核对于 2026-12-22；[价格](https://sub.nyoru.com/pricing)）。
- [Vitrie](https://vitrie.com.tr) — 托管的 OpenAI 与 Anthropic 兼容中转，从预付美元余额按 token 计费（$1 约合 1500 万基础 token；倍率大于 1 的模型消耗更快），并提供每日免费抽取与若干免费模型供起步使用。**新且未经核实**（运营方提交）；此处信息来自落地页文案，上游身份、模型保真度与计费均未经独立测试。（来源核对于 2026-12-22；落地页）。
- [Kitool](https://kitool.ai) — 托管的按量付费 AI API 网关（基础月费 $0，运营主体 Kitool, Inc.，美国特拉华州 Dover），通过单个 API Key 接入 OpenAI、Anthropic、Google Gemini、xAI Grok、DeepSeek、Qwen、GLM 与 Kimi，支持多渠道优先级路由。站内公开免鉴权模型与价格 JSON（[`/api/v1/models`](https://kitool.ai/api/v1/models)）与实时价格广场（[`/model-plaza`](https://kitool.ai/model-plaza)），并提供 MIT 协议开源 MCP 服务器（[`Kitool-Inc/kitool-mcp-server`](https://github.com/Kitool-Inc/kitool-mcp-server)）。**新且未经核实**（运营方提交）；上游身份、模型保真度与计费均未经独立测试。（来源核对于 2026-12-24；[模型广场](https://kitool.ai/model-plaza)，[价格 JSON](https://kitool.ai/api/v1/models)）。
- [MixAI](https://imixai.xyz/) — 提供 OpenAI 兼容接口（基址 `https://imixai.xyz/v1`）的托管网关，可在[模型目录](https://imixai.xyz/pricing)查看各模型支持的接口格式和不同分组的价格。**新且未经核实**（运营方提交）。上游身份、模型保真度与计费均未经独立测试。（[目录数据](https://imixai.xyz/api/pricing)核对于 2026-12-24）。
- [Veselo](https://veselo.ai) — 由 VSL Corp LLC 运营的托管网关，提供 OpenAI 兼容端点（`/v1`）、Anthropic Messages（`/v1/messages`）及远程 Streamable HTTP MCP 服务（`/mcp`，支持 OAuth 2.1）；以卢布预付余额（支持 SBP、俄罗斯银行卡及对公发票）覆盖 210+ 个文本、视频、图像、语音、音乐与向量模型，并提供公开的 `/v1/models` 目录、CLI（`npx veselo-ai`）及 TypeScript、Go、PHP SDK。**新且未经核实**（运营方提交）；模型保真度、路由与计费未经独立测试。（来源核对于 2026-12-26；[仓库](https://github.com/KOLAYDER69/veselo-ai)，[模型目录](https://veselo.ai/models)）。
- [FreeTheAI](https://freetheai.org) — 由独立卖家上架模型的托管市场，通过统一的 OpenAI、Anthropic 与 Gemini 兼容 API 提供服务，从预付美元余额按 token 计费；每个模型上架前须经 FreeTheAI 审核，定价通过 [`/api/public/prices`](https://freetheai.org/api/public/prices) 公开，每个模型页面列出可用卖家。**新且未经核实**（运营方提交）；卖家审核与计费未经独立测试。（来源核对于 2026-12-26；[卖家条款](https://freetheai.org/seller-terms)）。
- [PiCode AI](https://picode.ai) — 托管网关（api.picode.ai），以人民币预付余额（按渠道折扣计费）接入 Anthropic Claude、OpenAI GPT 与 Google Gemini 模型，提供 Claude Code 与 Codex 接入指南；部分渠道通过运营方持有的厂商账号路由，存在厂商 ToS / 封号风险。**新且未经核实**（运营方提交）；模型保真度、上游供应商身份与计费未经独立测试。（来源核对于 2026-12-26；[价格](https://picode.ai/pricing)，[文档](https://picode.ai/docs)）。
- [Routara](https://routara.ai) — 托管的 OpenAI 兼容中转（`https://api.routara.ai/v1`），按预付额度计费；非流式文本请求若首选渠道在首个 token 返回前拒绝，系统可自动切换到同一模型的其他可用渠道，也支持通过 `X-Fallback-Models` 头指定备用模型。**新且未经核实**（运营方提交，2026-12-27）；模型保真度与计费未经独立测试。（[API 指南](https://routara.ai/guides/openai-sdk-provider-failover)，核对于 2026-12-27）。
- [Wopally](https://api.wopally.cn) — 托管的中文 AI API 网关，以人民币预付余额接入 OpenAI GPT、Anthropic Claude、Google Gemini、Grok 与 DeepSeek；提供 OpenAI Chat Completions、Responses、图像端点及带 Prompt Caching 的 Anthropic Messages，并通过 `/api/v1/model-plaza` 发布机器可读的模型与价格目录（15 个路由分组共 112 条模型记录，部分分组价格远低于厂商官价）。**新且未经核实**（运营方提交，2026-12-27）；模型保真度与计费未经独立测试。（来源核对于 2026-12-27；[模型目录](https://api.wopally.cn/model-plaza)）。
- [DropRouter](https://droprouter.com) — 托管的 OpenAI 与 Anthropic 兼容网关，提供机器可读实时目录（`/v1/models`，750+ 个模型）；按每次请求将流量路由到所请求模型最低价的合规批发供应商，无额外路由费（利润已含在价格中）。部分模型价格远低于厂商官价。**新且未经核实**（运营方提交，2026-12-27）；模型保真度与计费未经独立测试。（[文档](https://droprouter.com/docs)，核对于 2026-12-27）。
- [Nodecode](https://nodecode.ai/docs/cyber) — 托管多协议 API（基址 `https://api.nodecode.ai/v1`，单个 Key 同时支持 OpenAI Chat Completions、Responses 与 Anthropic Messages），由荷兰 Foresight Labs 运营，提供自有模型端点（`nodecode-cyber-v1`、`nodecode-decide-v1`、`nodecode-image-v1`）、无需密钥的公开 [`/v1/models`](https://api.nodecode.ai/v1/models) 目录及预付美元余额（最低 $5，支持银行卡、门罗币或 Pix）。其零数据留存文档说明采用纯内存提示词处理及按账户加盐、空闲 30 分钟过期的 KV 缓存。**新且未经核实**（运营方提交）；模型保真度、计费与 ZDR 声明均未经独立测试。（来源核对于 2026-12-28；[ZDR 文档](https://nodecode.ai/zero-data-retention)，[定价](https://nodecode.ai/pricing)）。
- [GetAPI（getapi.trade）](https://getapi.trade) — 托管多模型网关，通过单一密钥和美元预付余额提供 23 个 GPT、Claude、DeepSeek 与 Grok 模型，文档说明支持 OpenAI Chat Completions/Responses（`https://direct.getapi.trade:8443/v1`）与原生 Anthropic Messages（`https://direct.getapi.trade:8443/anthropic`），提供按密钥美元预算上限、免鉴权实时价格（[`/data/pricing.json`](https://getapi.trade/data/pricing.json)）与状态（[`/data/service-status.json`](https://getapi.trade/data/service-status.json)）；运营方声明不存储提示词内容。**新且未经核实**（运营方提交）；公开价格较厂商官方价低 50%–88%（见中转避雷观察名单），上游路由、模型保真度、隐私声明与计费未经独立测试。（来源核对于 2026-12-28；[文档](https://getapi.trade/docs)，[llms.txt](https://getapi.trade/llms.txt)）。
- [Outrun](https://outrun.to) — 托管预付费 OpenAI 兼容中转（`https://api.outrun.to/v1`）：一个密钥、一个美元余额覆盖 117+ 文本、图像、视频与语音模型，无月费订阅，最低 $5 起充（支持银行卡或加密货币）。**新且未经核实**（运营方提交）；公开价格较厂商官方价低 16%–97%（见中转避雷观察名单），上游来源、模型保真度与计费未经独立测试。（来源核对于 2026-12-28；[定价](https://outrun.to/pricing)，[文档](https://outrun.to/docs/)）。
- [Nbility](https://nbility.ai) — 托管预付费多模型中转，一个 API Key 提供 OpenAI Chat Completions、OpenAI Responses、Anthropic Messages 与 Gemini 兼容端点（`https://api.nbility.ai`，返回 `new_api_error`，基于 new-api），公开实时分组倍率定价、逐 Key 额度上限与模型白名单、请求级用量日志、机器可读价格源（[`/pricing.md`](https://nbility.ai/pricing.md)），并在 [`/free-api`](https://nbility.ai/free-api) 列出 15 个 `0x` 免费分组开源权重模型。**新且未经核实**（运营方提交；独立第三方中转）；公开分组倍率远低于官方标价（OpenAI 低至 0.08×、Claude 低至 0.65×；见中转避雷观察名单），模型保真度、计费与上游身份未经独立测试。（来源核对于 2026-12-28；[文档](https://nbility.ai/docs/api)，[价格](https://nbility.ai/pricing)）。
- [01gate](https://01gate.com) — 托管多模型中转，在一个预付费按量余额下提供 OpenAI Chat Completions（`/v1/chat/completions`）、OpenAI Responses（`/v1/responses`）与 Anthropic Messages（`/v1/messages`）接口（基址 `https://api.01gate.com/v1`，Anthropic SDK 与 Claude Code 使用 `https://api.01gate.com`），实时 [`/v1/models`](https://api.01gate.com/v1/models) 目录含 22 个模型（OpenAI、Anthropic、Google、xAI、DeepSeek、智谱 GLM、阿里 Qwen、StepFun），支持稳定币充值并附 MIT 协议 CLI 配置模板（[01gate-cli-configs](https://github.com/01gate-dev/01gate-cli-configs)）。**新且未经核实**（运营方提交）；其 [`llms.txt`](https://01gate.com/llms.txt) 宣称按官方标价 30%（7 折减免 / 3 折）计费（见中转避雷观察名单），上游来源、模型保真度及计费未经独立测试。（来源核对于 2026-12-28；[定价](https://01gate.com/guides/llm-api-pricing/)，[计算器](https://01gate.com/guides/calculator/)）。
- [Straitly](https://straitly.ai) — 托管 OpenAI 兼容网关：一个密钥、一个 base URL（`https://api.straitly.ai/v1`）接入 Anthropic、OpenAI、Google、xAI、DeepSeek 等实验室的 118 个模型，支持 OpenAI Chat Completions、Responses 与 Anthropic Messages，按 token 从预付额度扣费（最低 $5 起充，无订阅，0 充值手续费；失败请求不计费）；运营方宣称价格最多比各实验室官方价低 20%。**新且未经核实**（运营方提交）；低于官方标价更值得先跑独立验证（见中转避雷观察名单），模型保真度与计费未经独立测试。（来源核对于 2026-12-28；[文档](https://straitly.ai/agents.md)，[定价](https://straitly.ai/pricing)）。
- [nRouter](https://nrouter.ai) — 托管 OpenAI 兼容网关（`https://api.nrouter.ai/v1`），采用预付额度按服务商标价计费且 0% 平台费（$5 起充，创建首个密钥前需通过 $0 Stripe 银行卡验证），另提供 $20/月可选 BYOK 附加包（含 5 亿 token/月），并具备按密钥预算、故障回退链、护栏与 7 天请求日志。**新且未经核实**（运营方提交）；零加价且零平台费的按量转售无可见毛利空间（见中转避雷观察名单），模型保真度、护栏与计费未经独立测试。（来源核对于 2026-12-28；[定价](https://nrouter.ai/pricing)，[文档](https://nrouter.ai/docs)）。
- [Heli](https://getheli.ru) — 俄语托管 OpenAI 兼容网关（`https://getheli.ru/v1`），公开目录列出 478 个文本与多媒体模型（[`/models`](https://getheli.ru/models)），面向俄罗斯用户无需 VPN 访问；预付余额以卢布计费，支持俄罗斯银行卡、SBP 或企业/个体户账单充值。**新且未经核实**（运营方提交）；上游来源、模型保真度与计费未经独立测试。（来源核对于 2026-12-28）。
- [RunAIAPI](https://runaiapi.com) — 托管按量付费多模态网关（运营主体 Brightmorrow Labs LLC，美国怀俄明州 Sheridan），以单一密钥与美元预付余额覆盖 Anthropic、OpenAI、Google、DeepSeek、字节跳动等厂商的文本、图像、视频与音频模型（Stripe 最低 $5 起充、0% 充值手续费、无月费订阅、支持按密钥美元消费上限，服务条款写明已购预付额度不过期，失败的异步媒体任务自动退款）。提供 OpenAI Chat Completions 与 Responses（`https://runaiapi.com/api/v1`）、原生 Anthropic Messages（`https://runaiapi.com/api`，适配 Claude Code 与 Anthropic SDK）以及远程 Streamable HTTP MCP 端点（`https://runaiapi.com/api/mcp`），另附可选的 MIT 协议本地 MCP 桥接仓库（[`xiaosanpao/runaiapi-mcp`](https://github.com/xiaosanpao/runaiapi-mcp)；托管网关本体闭源）。公开发布免鉴权实时价格 [`/pricing.json`](https://runaiapi.com/pricing.json) 与 [`/llms.txt`](https://runaiapi.com/llms.txt)；运营方宣称费率比所列官方标价低 5%–25%。**新且未经核实**（运营方提交）；低于官方标价更值得先跑独立验证（见中转避雷观察名单），上游来源、模型保真度与计费均未经独立测试。（来源核对于 2026-12-29；[定价](https://runaiapi.com/pricing)，[价格 JSON](https://runaiapi.com/pricing.json)，[MCP 文档](https://runaiapi.com/mcp)，[条款](https://runaiapi.com/terms)）。


</details>

> 💡 任何网关都能再省一笔：开**语义缓存**（Kong、Bifrost、Zuplo），设**消费上限**（Cloudflare、Zuplo、Pydantic/Logfire），简单请求路由到便宜模型（见[智能路由](#-智能路由与模型选择)）。

### 💳 最低充值与余额有效期

于 2026-11-30 核对运营方公开文档；这是条款对照，未独立测试计费。“未写明”仅指所查页面未找到。预付余额、月度预算与自有密钥的厂商账单是不同产品。逐行保留来源和核对日期；[原始数据](data/topup_terms.json)与[收录规范](docs/curation-policy.md)公开可查。

<!-- TOPUP_TERMS:START -->
| 网关 / 计费方式 | 最低充值 / 起步费用 | 手续费 | 余额有效期 / 周期 | 退款 | 来源与核对日期 |
| --- | --- | --- | --- | --- | --- |
| OpenRouter / 预付费 | 每笔交易 $5（上限 $25,000），依据服务条款第 4.1 节 | Standard 套餐购买额度收取 5.5% 手续费（最低 $0.80）；加密货币付款 5%；Business 套餐 8%；token 价格零加价 | 保留在购买一年（365 天）后使未使用额度过期的权利；不是保证一年有效 | 未使用余额须在购买后 24 小时内申请退款；平台手续费不退；加密货币付款一律不退 | [1](https://openrouter.ai/docs/faq), [2](https://openrouter.ai/terms), [3](https://openrouter.ai/pricing) · 2026-12-24 |
| Vercel AI Gateway / 预付费 | 所查定价页未写明；充值金额在控制台对话框中自选 | token 零加价、无平台费；支付处理费（如有）由客户承担；企业发票结算无此费用 | 已购买额度自购买起一年后过期（FAQ）；定价页本身未写明；每月赠金另算，购买额度后不再适用 | 所查定价页和 FAQ 未写明 | [1](https://vercel.com/docs/ai-gateway/pricing), [2](https://vercel.com/docs/ai-gateway/faq) · 2026-12-24 |
| RouterPlex / 预付费 | 银行卡 $5；加密货币 $15 | 充值零手续费、token 零加价（运营方所述） | 已购买额度不过期（条款，2026-11-06 更新）；可选套餐另有 4 小时、每周、每月消费窗口；促销额度无现金价值，滥用时可被收回 | 额度一经售出不退：充值与套餐付款无论是否已用均不可退款，法律要求或支付服务商按其买家条款退款的情形除外 | [1](https://routerplex.com/pricing.md), [2](https://docs.routerplex.com/billing), [3](https://routerplex.com/terms) · 2026-12-24 |
| Standard Compute / 订阅 | 不适用：套餐 $39/月起（Economy） | 不适用：购买订阅而非充值；套餐价格即计算预算、无额外费用；另有按量付费充值，个人版（Economy 及以上）用量 +5%，Enterprise 10% | 每月计算预算，用尽后等待续期 / 升级；所查页面未写明结转 | 仅限首次订阅：7 天内取消，退还当月款项扣除已用计算量；此后及续订不退当期剩余部分 | [1](https://standardcompute.com/pricing), [2](https://standardcompute.com/terms) · 2026-12-24 |
| INFRO / 自有密钥 | 不适用：厂商直接向客户收费；INFRO 套餐 $35/月起，含 14 天试用（需绑卡） | 模型用量零加价；另收软件订阅费（Developer $35、Startup $79、Team $199、Business $599，按月） | 网关侧不适用；以各厂商的额度条款为准；付费订阅在已付周期结束时到期 | 厂商余额退款依厂商条款；INFRO 订阅：未用周期不按比例退，仅在重复或错误扣费、取消后仍扣费及经核实的服务缺陷时退款 | [1](https://infro.io/llms.txt), [2](https://infro.io/pricing), [3](https://infro.io/refund-policy) · 2026-12-24 |
<!-- TOPUP_TERMS:END -->

### 🆓 哪些免费额度还活着？—— 核实限额表

_生态里被问得最多的问题之一，而网上的答案大多已过期。下表每一行都对照厂商**自己的**文档重新核实（[机器可读](data/free_tiers.json)，2026-12-27 核验，CI 强制 ≤30 天复审）。标注"未公开"表示厂商已把数字藏进登录后台——我们如实说明，而不是转抄三手数字。_

| 厂商                                                                                                  | 免费内容（核实限额）                                                                                                                         | 代表性免费模型                                                      | 要卡？      | 代价                                          |
| --------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------ | -------- | ------------------------------------------- |
| [OpenRouter `:free`](https://openrouter.ai/docs/api-reference/limits) | **50 次/天**（累计充值 <$10）→ **1,000 次/天**（一次性充 $10+）；`:free` 模型 20 次/分 | 轮换的 `:free` 池（2026-12-27 共 14 个） | ❌ | 免费线路打到的第三方**可能拿你的数据训练**（按各家政策；账号设置里付费与免费模型有各自独立的关闭开关） |
| [Google Gemini API](https://ai.google.dev/gemini-api/docs/rate-limits) | Flash、Flash-Lite 与 Gemma 系列免费；多数模型的 RPM/RPD**未公开**（登录 AI Studio 才可见；Gemini Decision 1 为 200 RPM / 1 万 RPD）；每日配额太平洋时间午夜重置 | Gemini 3.8 Flash · 3.6 Flash · 3.5 Flash-Lite · Gemma 4（2.5 Pro 与 2.5 Flash 已弃用，API 请求自 2026-12-01 起改道） | ❌ | 免费档内容_"用于改进我们的产品"_（定价页原话） |
| [Groq](https://console.groq.com/docs/rate-limits) | 逐模型：GPT-OSS-120B/20B **10 次/分 / 100 次/天 / 8K TPM / 20 万 token/天** · Qwen3.8-27B 同上 · Whisper 10 次/分 / 100 次/天（较 2026-11-30 的 30 次/分 / 1K 次/天下调） | GPT-OSS-120B/20B · Qwen3.8-27B（预览）· Whisper Large V3 | ❌（升级才要卡） | 每天 100 次请求和 20 万 token 上限烧得很快；Llama-3.3-70B 与 Llama-3.1-8B 于 2026-08-16 退出免费档；限额按组织计 |
| [Cerebras](https://inference-docs.cerebras.ai/support/rate-limits) | **一次性 $5 额度，发放后 30 天过期**；gpt-oss-120b 5 次/分 / 3 万 TPM / 每天 100 万 token，Qwen3.8-27B 300 次/分 / 15 万 TPM | GPT-OSS-120B · Qwen3.8-27B | ✅ 领额度需绑定支付方式 | 这是试用而非免费档：额度用完或过期后访问即停；gpt-oss-120b 的 5 RPM 只够单人交互 |
| [Cloudflare Workers AI](https://developers.cloudflare.com/workers-ai/platform/pricing/) | **每天 10,000 neurons**（按官方费率折算：Llama-3.2-1B 约 400 万输入 token/天，GPT-OSS-120B 约 31.4 万——除法是我们做的） | Llama-3.3-70B · GPT-OSS-120B/20B · DeepSeek-R1-distill | ❔ 未说明 | neurons 按算力计——输出每 token 比输入多耗约 1.5 到 14 倍 neurons，视模型而定 |
| [Cohere](https://docs.cohere.com/docs/rate-limits) | 试用 key：**每月 1,000 次调用**；Chat 20 次/分 | Command A · Command R+ | ❔ 未说明 | 只够评估用 |
| [SambaNova](https://docs.sambanova.ai/docs/en/models/rate-limits) | **20 次/分 / 每天 20 次 / 每天 20 万 token** | GPT-OSS-120B · Gemma-4-31B（全部为预览模型） | ❌ | 每天 20 次 = 只够演示（推理速度倒是很快） |
| [Z.ai（GLM）](https://docs.z.ai/guides/overview/pricing)                                              | GLM Flash 系列**输入输出全 $0**；限流未公开（按 key，登录可见）。GLM-5.3-Flash 为付费（每百万 token $0.15/$0.50）                                                                        | GLM-4.7-Flash · GLM-4.5-Flash · GLM-4.6V-Flash（视觉；2026-12-27 确认免费） | ❔ 未说明    | 并发限制不透明且多变；中国大陆厂商——自行权衡数据敏感度                |

**已退役:** GitHub Models 已于 **2026-07-30 完全退役**——playground、模型目录、推理 API 与 BYOK 全部下线（[GitHub 公告](https://docs.github.com/en/github-models/use-github-models/prototyping-with-ai-models)；2026-11-30 实测推理域名对任何路径都只回裸 HTTP 200 "OK"，`github.com/marketplace/models` 返回 404，两者都不是可用 API）。GitHub 建议新项目改用 Azure AI Foundry。**另有两家 2026-11 起移出免费名单：** Mistral 文档现称免费模式"不含 API 访问"（创建 API Key 需开通计费），Hugging Face 免费账号不再有每月 Inference Providers 额度（PRO 仍为每月 $2）。

**试用额度 ≠ 免费档**（会过期）：NVIDIA [build.nvidia.com](https://docs.api.nvidia.com/nim/docs/faq)（注册送 1,000 次请求，企业邮箱 +4,000——数字来自官方论坛员工答复；仅限原型用途）、阿里云 [Model Studio 国际版](https://www.alibabacloud.com/help/en/model-studio/new-free-quota)（逐模型额度，激活后 90 天硬性过期，仅新加坡区）。**近期已取消——别信过期榜单：** Together AI 已下线全部 `-free` 模型（现在首次至少充 $15，官方原话 _"doesn't currently offer free trials"_），Moonshot/Kimi 需先充 $1 才能用，xAI 广为流传的数据共享额度已从所有公开页面消失。逐行证据：[`data/free_tiers.json`](data/free_tiers.json)。发现哪行过期了？[提 issue](https://github.com/cuihuan/awesome-ai-gateway/issues/new)。

## 🔓 自托管开源

*痛点："Key 在我手里、跑在我机器上，不交按量过路费。"*

- [LiteLLM](https://github.com/BerriAI/litellm) <!--s:BerriAI/litellm-->⭐ 66.4k<!--/s--> — 默认之选：Python SDK + 代理服务，以 OpenAI 格式打通 100+ 厂商（含本地 Ollama），带虚拟 Key、预算、负载均衡与护栏；管理界面/虚拟 Key 需要 Postgres 数据库。
- [Portkey Gateway](https://github.com/Portkey-AI/gateway) <!--s:Portkey-AI/gateway-->⭐ 13.6k<!--/s--> — 高速 TypeScript 网关（1600+ 模型、50+ 护栏），同时是 Portkey 商业 LLMOps 平台的底座。
- [CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI) <!--s:router-for-me/CLIProxyAPI-->⭐ 61.5k<!--/s--> — Go 网关，把各家编码 Agent 的 CLI 订阅（Claude Code、Codex、Gemini、Grok、Antigravity）包装成 OpenAI/Gemini/Claude/Codex 兼容 API，带多账号池、轮询负载均衡与管理 API；本领域星数最高的开源网关之一。自带账号——但把 OAuth 编码订阅档通过 API 转发可能违反厂商 ToS，需权衡封号风险。配套工具：[CPA-Manager-Plus](https://github.com/seakee/CPA-Manager-Plus) <!--s:seakee/CPA-Manager-Plus-->⭐ 4.2k<!--/s--> — 它的自托管管理面板 + 可观测仪表盘（请求、用量、成本、额度、失败、账号健康）；同样适用上述 ToS 注意事项。
- [9router](https://github.com/decolua/9router) <!--s:decolua/9router-->⭐ 33.8k<!--/s--> — MIT 自托管 BYOK 本地代理，在 40+ 厂商间按「订阅→便宜→免费」自动回退路由，带多账号负载均衡与 token 压缩；性价比优先、非常热门。两条提醒，安全那条更重要：**已公布 19 条安全公告——6 条 critical、11 条 high，其中 12 条集中在 2026 年 7 月**，问题类型集中在「未认证即可访问代理及其持有的厂商密钥」，且**有 3 条未登记修复版本、其中 2 条是 critical**（详见下方供应链矩阵）。要用就跑在你自己可控的网络里，并锁定到最新版本。另外，它把免费/OAuth 编码档路由（Claude Code、Codex、Kiro）接进来，仍有厂商 ToS/封号风险。
- [OmniRoute](https://github.com/cheaper-inference/OmniRoute) <!--s:cheaper-inference/OmniRoute-->⭐ 97.8k<!--/s--> — MIT 自托管 TypeScript 网关：一个端点接入 231+ 厂商（50+ 免费），把 Claude Code / Codex / Cursor / Cline / Copilot 接到免费的 Claude/GPT/Gemini，叠加 token 压缩（省 15–95%）、17 种路由策略、智能自动回退与 MCP/A2A。2026 编码 Agent「省 token」浪潮的黑马——是真实代码（非中转农场），但其免费/OAuth 编码档路由存在厂商 ToS/封号风险。
- [Chat Nio (CoAI)](https://github.com/coaidev/coai) <!--s:coaidev/coai-->⭐ 9.3k<!--/s--> — 多租户「一站式」网关，内置管理后台 + 积分/订阅计费面板，聚合 200+ 模型 / 35+ 厂商，带优先级负载均衡与模型缓存——与本清单已收录的 new-api / one-api / VoAPI 属同一商业面板品类。
- [TensorZero](https://github.com/tensorzero/tensorzero) <!--s:tensorzero/tensorzero-->⭐ 11.7k<!--/s--> — ⚠️ **2026 年 6 月已归档**（公司关停；仓库只读，Apache-2.0 代码与社区分支尚存）。Rust 网关 + 可观测 + 评测 + 实验优化一体。
- [Bifrost](https://github.com/maximhq/bifrost) <!--s:maximhq/bifrost-->⭐ 10.8k<!--/s--> — Maxim AI 出品的 Go 网关，号称比 LiteLLM 快约 50 倍；支持 MCP，内置 Web 管理界面（自适应负载均衡与集群仅企业版），官方文档支持本地 Ollama——`npx` 或 Docker 零配置起步。
- [Otari](https://github.com/mozilla-ai/otari) <!--s:mozilla-ai/otari-->⭐ 1.2k<!--/s--> — **Mozilla AI** 出品的自托管网关（Apache-2.0，Python）：一个端点同时兼容 OpenAI 与 Anthropic 协议，经 [any-llm](https://github.com/mozilla-ai/any-llm) 覆盖 40+ 厂商；虚拟 Key、按用户/按 Key 的预算在请求执行**前**拦截、`/v1/usage` 消费查询；单 Docker 起步，可选托管平台（otari.ai）。2026 年 4 月发布，7 月增速最快的新网关之一。
- [Traceloop Hub](https://github.com/traceloop/hub) <!--s:traceloop/hub-->⭐ 236<!--/s--> — [Traceloop](https://www.traceloop.com/) 团队（OpenLLMetry / LLM 版 OTel）出品的 Rust 高并发网关，内置 OpenTelemetry 原生可观测性。
- [Helicone](https://github.com/Helicone/helicone) <!--s:Helicone/helicone-->⭐ 6.3k<!--/s--> — 可观测优先的平台（YC W23），配套 Rust [ai-gateway](https://github.com/Helicone/ai-gateway) <!--s:Helicone/ai-gateway-->⭐ 653<!--/s--> ⚠️ 该 ai-gateway 仓库自 2025-11-21 起无提交（可观测平台本体仍在开发）。
- [Plano](https://github.com/katanemo/plano) <!--s:katanemo/plano-->⭐ 7.2k<!--/s--> — 面向 Agent 的 AI 原生代理/数据面（原名 Arch Gateway / archgw）。
- [AxonHub](https://github.com/looplj/axonhub) <!--s:looplj/axonhub-->⭐ 5.6k<!--/s--> — Go 网关：用任意 SDK 通过一个 OpenAI/Anthropic 兼容端点调用 100+ 大模型，内置故障转移、负载均衡、成本控制与端到端追踪。自带 Key 自托管。
- [Manifest](https://github.com/mnfst/manifest) <!--s:mnfst/manifest-->⭐ 7.7k<!--/s--> — 自托管 TypeScript 路由器（MIT）：一个 OpenAI 兼容的 `/auto` 端点（外加给 Anthropic 客户端的 `/v1/messages`）接入 300+ 模型 / 31+ 厂商，可混用 API Key、本地模型（Ollama/LM Studio）与订阅号，按复杂度/请求头路由，带成本追踪、预算与故障转移。自带账号——把 OAuth 订阅号经 API 路由可能触碰厂商 ToS 风险。
- [LLM Gateway](https://github.com/theopenco/llmgateway) <!--s:theopenco/llmgateway-->⭐ 1.8k<!--/s--> — 开源版 OpenRouter：跨厂商路由、管理与分析。
- [APIPark](https://github.com/APIParkLab/APIPark) <!--s:APIParkLab/APIPark-->⭐ 1.8k<!--/s--> — 云原生 LLM API 管理与分发平台。
- [Pydantic AI Gateway](https://github.com/pydantic/pydantic-ai-gateway) <!--s:pydantic/pydantic-ai-gateway-->⭐ 192<!--/s--> — BYOK 网关，带成本上限与 OTel；⚠️ 仓库已归档，现已并入 Pydantic Logfire。
- [OptiLLM](https://github.com/algorithmicsuperintelligence/optillm) <!--s:algorithmicsuperintelligence/optillm-->⭐ 4.4k<!--/s--> — 优化型推理代理，用测试时计算技术提升准确率。
- [aisuite](https://github.com/andrewyng/aisuite) <!--s:andrewyng/aisuite-->⭐ 16.5k<!--/s--> — 吴恩达的统一多厂商客户端。是库而非代理服务，适合不想加网络一跳的场景。
- [Shepherd Model Gateway (SMG)](https://github.com/lightseekorg/smg) <!--s:lightseekorg/smg-->⭐ 799<!--/s--> — Rust 写的引擎无关网关：一个 OpenAI/Anthropic 兼容端点统管 vLLM/SGLang/TRT-LLM 与云厂商，带 KV 缓存感知路由与 WASM 插件。
- [RelayPlane](https://github.com/RelayPlane/proxy) <!--s:RelayPlane/proxy-->⭐ 211<!--/s--> — MIT、本地优先的代理（npm）：6 家厂商一个端点（Anthropic、OpenAI、Google、xAI、OpenRouter、本地 Ollama），逐请求成本归因 + 硬性日/时预算上限。
- [SentryNode Gateway](https://github.com/nehadangwal/sentrynode-gateway) <!--s:nehadangwal/sentrynode-gateway-->⭐ 0<!--/s--> — 开放内核（Apache-2.0）的 AI 代理，主打成本治理 / FinOps 路由：自适应路由、预算上限与审计日志。早期项目，公开仓库目前为演示脚手架。
- [GoModel](https://github.com/ENTERPILOT/GoModel) <!--s:ENTERPILOT/GoModel-->⭐ 1.5k<!--/s--> — 轻量单文件 Go 网关（开源 LiteLLM 替代品），用一个 OpenAI/Anthropic 兼容 API 打通 18+ 厂商，带缓存、护栏与用量/成本追踪；增长迅速，但其「比 LiteLLM 快」的吞吐数据为厂商自测。
- [OpenGateLLM](https://github.com/etalab-ia/OpenGateLLM) <!--s:etalab-ia/OpenGateLLM-->⭐ 225<!--/s--> — 法国 **Etalab**（政府数字化机构）出品的生产级开源 GenAI 网关（驱动政府的「Albert」助手）：一个 OpenAI 兼容 API 打通自托管 + 厂商模型，带鉴权、限流与用量追踪。公共部门 / 欧盟数据主权角度独特。
- [TokenHub](https://github.com/astaxie/TokenHub) <!--s:astaxie/TokenHub-->⭐ 1.5k<!--/s--> — 私有化企业 AI 网关（Apache-2.0），带面向普通用户、团队负责人与管理员的角色制工作区——作者 astaxie 是 beego 框架的创造者。
- [dario](https://github.com/askalf/dario) <!--s:askalf/dario-->⭐ 609<!--/s--> — 本地 OpenAI/Anthropic 双兼容代理（MIT），把 Claude Pro/Max 订阅接入 Cursor、Cline、Aider 与 Agent SDK，带会话亲和路由、多账号池与漂移检测。⚠️ 把 OAuth 编码订阅档经 API 路由存在厂商 ToS / 封号风险（与 CLIProxyAPI 同类）。
- [Aurora Gateway](https://github.com/aurorallm/aurora) <!--s:aurorallm/aurora-->⭐ 44<!--/s--> — Go 单二进制网关，从环境变量自动发现提供商，带提供商池、精确/语义/提示词缓存、护栏、审计日志与用量分析（Apache-2.0）。早期项目（2026 年中发布、单人维护）；其「比 LiteLLM 快」的性能数据为厂商自测。
- [headroom](https://github.com/headroomlabs-ai/headroom) <!--s:headroomlabs-ai/headroom-->⭐ 82.8k<!--/s--> — Apache-2.0 的上下文压缩层,同时提供库、可直接接入的本地代理(`headroom proxy`)与 MCP server:在内容进入模型前,可逆地压缩工具输出、日志、文件与 RAG 片段。它不是多厂商路由——当账单是被上下文长度而非模型选择推高时用它,并与路由型网关搭配。其 15–20%(编码 agent)/ 60–95%(JSON)的省量数据为项目方自测。
- [Paritok](https://github.com/Paritok-official/paritok-4b-v1) <!--s:Paritok-official/paritok-4b-v1-->⭐ 1.4k<!--/s--> — Apache-2.0 的编码 agent 压缩网关:挡在任意 `BASE_URL` agent(Claude Code、Cursor、Codex、OpenHands)前,用一个开放权重的 4B 代码模型压缩会话上下文,让同样的窗口塞下更多轮次。与 headroom 同一细分、机制不同——用训练出的模型而非内容感知规则。早期项目(仓库 2026-07 开放);其 25%→85% 的省量曲线为厂商自测。
- [copilot-api](https://github.com/caozhiyuan/copilot-api) <!--s:caozhiyuan/copilot-api-->⭐ 1.2k<!--/s--> — MIT 网关,把 GitHub Copilot 订阅(以及 Codex、OpenCode Go)重新暴露成 OpenAI / Anthropic 兼容 API 供任意客户端使用。⚠️ 与此处其它包装订阅的代理同样存在厂商 ToS / 封号风险。
- [CliRelay](https://github.com/kittors/CliRelay) <!--s:kittors/CliRelay-->⭐ 1.1k<!--/s--> — MIT 的 Go 网关,专门面向编码 CLI:一个 OpenAI/Claude/Gemini/Codex 兼容端点,外加多租户 Web 控制台、请求日志与按租户的消费额度——这正是大多数单人向编码代理在你需要给团队分发 key 时缺的一块。
- [Swobu](https://github.com/swobuforge/swobu) <!--s:swobuforge/swobu-->⭐ 21<!--/s--> — 本地优先的 Go 网关（单二进制，AGPL-3.0）：承接 OpenAI、Anthropic Messages 与远程 MCP 客户端流量，跨提供商、区域、账号与本地引擎（Ollama、LM Studio、vLLM）路由并故障转移；客户端只指向一个 workspace 端点并指定路由名，目标是切换时不丢工具调用、推理内容与会话状态。自带 Key，不转售配额。早期项目（仍处 1.0 RC 阶段、单人维护）。
- [Unified AI System](https://github.com/happy520ai/unified-ai-system) <!--s:happy520ai/unified-ai-system-->⭐ 11<!--/s--> — Apache-2.0、本地优先的 Node.js 网关兼 MCP 服务器，面向 Codex/Cursor/Cline：显式选择提供商/模型、流式对话、十五个受治理的 MCP 工具（[v0.8.0 工具清单](https://github.com/happy520ai/unified-ai-system/blob/v0.8.0/packages/mcp-server/src/server.js#L19-L35)，核对于 2026-10-22），以及无需调用厂商即可完成的提示词增强。可在零凭据下用假提供商启动，试用成本低。早期公开预览——目前只报告回退候选，尚不会自动执行回退。
- [Token Efficiency](https://github.com/zangxin75/token-efficiency) <!--s:zangxin75/token-efficiency-->⭐ 0<!--/s--> — MIT 的 Python/Vue 网关，把 prompt token 压缩、语义缓存、多租户门户与成本分析打包在一起，覆盖 OpenAI/Anthropic/MiniMax/GLM/Kimi/DeepSeek；自带 docker-compose 与 Grafana 面板。早期项目（仓库 2026-08 开放、单人维护）；其压缩/省钱数据为厂商自测，另有同名托管版。
- [OrcaRouter Lite](https://github.com/Continuum-AI-Corp/OrcaRouter-Lite) <!--s:Continuum-AI-Corp/OrcaRouter-Lite-->⭐ 4.6k<!--/s--> — MIT 自托管 Python/FastAPI 网关：BYOK 接入 OpenAI、Anthropic、Google、Groq、Together、Fireworks，统一到一个 OpenAI 兼容端点；自动故障转移、流式输出，`model="auto"` 按成本/延迟/质量选模型；自带本地分析面板且不上报任何遥测。可选把厂商的托管服务作为额外上游兜底。
- [Ollama Herd](https://github.com/geeks-accelerator/ollama-herd) <!--s:geeks-accelerator/ollama-herd-->⭐ 43<!--/s--> - MIT 许可的自托管路由器（Python），面向自有机器而非托管服务商：通过 mDNS 在局域网自动发现节点，无需配置文件；按内存余量、温度状态、队列深度以及各节点已加载的模型进行打分，从而避免在别处已预热的模型上再次冷加载。提供兼容 OpenAI / Ollama / Anthropic 的接口，并支持图像生成、语音转文字与向量嵌入；由于没有第三方服务商，也就不需要管理任何 API Key。
- [TrustGate](https://github.com/NeuralTrust/TrustGate) <!--s:NeuralTrust/TrustGate-->⭐ 81<!--/s--> — NeuralTrust 出品的 Go/Apache-2.0 Agent 网关：Admin/Proxy/MCP 三平面分离、多提供商 OpenAI 兼容路由、消费者鉴权与策略插件（限流/Token 限额、语义缓存）；强在治理与 MCP 聚合，而非提供商覆盖面。以星数看仍属早期，但三平面拆分是真实的架构选择而非改名。
- [Company AI Hub](https://github.com/Ghost011118/company-ai-hub) <!--s:Ghost011118/company-ai-hub-->⭐ 0<!--/s--> — Apache-2.0 的 TypeScript 网关，面向 Codex 与 OpenAI 兼容客户端：在服务端注入经统一批准的 Agent、Skill 与 Prompt，员工投稿留有不可变的审核快照，并带网页管理台。早期项目（2026-08 开放、单人维护），目前只代理一个已配置的上游提供商——它的看点是治理模型，不是提供商覆盖面。
- [Agnos](https://github.com/siva010928/agnos-proxy-oss) <!--s:siva010928/agnos-proxy-oss-->⭐ 4<!--/s--> — 自托管控制平面（MIT，Python/FastAPI）：把 LiteLLM、Bifrost 或 Portkey 当作可热插拔的无状态翻译引擎，统一在一个 OpenAI 兼容端点后运行；提供商密钥保存在它自己的加密保险库中、按单次请求注入，而不是留在翻译层里，并带鉴权、按工作区预算、CEL 护栏、成本统计与跨引擎的统一审计日志。早期项目（2026，单人维护）——看点是"自带控制平面、容纳网关"的架构切分，而非提供商覆盖面。
- [Kaeso](https://github.com/logicplanes/kaeso) <!--s:logicplanes/kaeso-->⭐ 117<!--/s--> — MIT 自托管 Rust 网关，带 Web 控制台：以一个兼容 OpenAI / Anthropic / Gemini / ElevenLabs 的 API 连接内置的厂商集成及自有的 OpenAI 兼容服务器，支持组织、项目与 API Key、按组织配置的 OIDC 单点登录、SCIM、角色与按成员的权限、预算、护栏、带回退的别名路由、请求日志以及每个项目的 MCP 门户。项目方称无付费版。1.0 之前的版本（仓库 2026-10 开放）、单人维护。以上为项目方文档所述，本清单未独立评测（来源核对于 2026-11-30）。
- [RK Gateway](https://github.com/ReiKappel/rk-gateway) <!--s:ReiKappel/rk-gateway-->⭐ 3<!--/s--> — AGPL-3.0 自托管的 Python/FastAPI 网关，提供 OpenAI Chat Completions 与 Anthropic Messages 端点（均支持 SSE 流式），BYOK 接入 OpenAI、Anthropic、OpenRouter、Ollama 及原生 xAI/Grok 上游；内置按复杂度的自动路由（`model: "rk-auto"`）、上游 408/429/5xx 自动兜底、Agent 死循环检测、请求前置安全拦截、单 Key 美元硬预算与 Next.js 管理台，另提供 rkgateway.dev 托管版。早期项目（仓库 2026-12-25 创建，同周发布 v1.7.0）；运营方文档，本清单未独立评估。（来源核对于 2026-12-27；[仓库](https://github.com/ReiKappel/rk-gateway)，[README](https://github.com/ReiKappel/rk-gateway#readme)）。
- [App AI Gateway](https://github.com/maxceem/app-ai-gateway) <!--s:maxceem/app-ai-gateway-->⭐ 2<!--/s--> — Apache-2.0 TypeScript 网关，面向 iOS 应用运行于 Cloudflare Workers，也提供托管版本；在服务端保存厂商密钥，校验 Apple App Attest，并在转发前执行用户 / 应用预算。早期项目，目前仅支持 Apple 平台。以上为项目方文档所述，本清单未独立评测（来源核对于 2026-10-22）。
- [cliproxy-rs](https://github.com/vayungodara/cliproxy-rs) <!--s:vayungodara/cliproxy-rs-->⭐ 106<!--/s--> — CLIProxyAPI 的 Rust 重写版，读取相同的 config.yaml 和凭证文件，提供相同的管理 API，并让 Codex CLI 用你自己的 API key 调用 DeepSeek、GLM、Kimi、OpenRouter 等仅支持 Chat Completions 的服务商；使用前请核对当前协议覆盖范围。⚠️ 可选的个人账号登录与 CLIProxyAPI 一样存在服务商条款／封号风险。（来源核对于 2026-10-22）。
- [stuntd](https://github.com/bladedevoff/stuntd) <!--s:bladedevoff/stuntd-->⭐ 77<!--/s--> — Apache-2.0 本地 Python 决策代理，支持 Chat Completions、Messages、SystemOne 与 Decisions 格式；在冻结编码器上按决策训练小头，高于配置置信度时本地回答，否则回退厂商。早期项目，学习与一致率为项目方自报，本清单未独立评测。（来源核对于 2026-10-22）。
- [PrivAiTe](https://github.com/crp4222/PrivAiTe) <!--s:crp4222/PrivAiTe-->⭐ 93<!--/s--> - BSD-3 许可的 Python 代理：在请求离开本机前把 PII 替换为可还原的占位符（含工具调用参数与多模态文本），并在回复中还原真实值；原生支持 Claude Code 与 Codex 路由，检测全部在本地运行（Presidio + ONNX 模型），无遥测。早期项目、单人维护；召回率为项目自测，但测试工具与语料公开且可复现。（来源核对于 2026-10-22）。
- [AISIX AI Gateway](https://github.com/api7/aisix) <!--s:api7/aisix-->⭐ 258<!--/s--> — 由 API7.ai 维护的 Apache-2.0 许可 Rust 网关，提供 OpenAI 兼容端点和 Anthropic 兼容的 Messages 端点、声明式自托管、模型路由与故障转移、护栏、Prometheus 指标及 OTLP/HTTP Trace 导出。（来源核对于 2026-10-22）。
- [LLM-Shield-Proxy](https://github.com/ninadphalak/LLM-Shield-Proxy) <!--s:ninadphalak/LLM-Shield-Proxy-->⭐ 22<!--/s--> - Apache-2.0 许可的 Python 代理：在 OpenAI 或 Anthropic 请求离开内网前替换检测到的个人数据和密钥，并在回复（含流式回复）中还原，可独立运行，也可作为 LiteLLM 内置 guardrail 使用；识别人名需另行配置模型或服务。早期项目、单人维护；召回率为项目自测，但测试工具与语料公开且可复现。（来源核对于 2026-12-25）。
- [GPROXY](https://github.com/LeenHawk/gproxy) <!--s:LeenHawk/gproxy-->⭐ 335<!--/s--> — AGPL-3.0 Rust 网关，接收 OpenAI Chat / Responses、Anthropic Messages 与 Gemini 格式，带凭据池、用户 / 团队 / 组织配额和管理控制台。早期项目，自有 OAuth 订阅渠道存在厂商条款与封号风险。（来源核对于 2026-10-22）。

- ⚠️ 已停滞但有历史意义：[BricksLLM](https://github.com/bricks-cloud/BricksLLM) <!--s:bricks-cloud/BricksLLM-->⭐ 1.2k<!--/s-->（PII 脱敏、按 Key 限额；2025 年初起不再活跃）、[Glide](https://github.com/EinStack/glide) <!--s:EinStack/glide-->⭐ 160<!--/s-->（2024 年起停更）。
- [ShanHaiGateway](https://github.com/ffseika0304/shanhai-gateway) <!--s:ffseika0304/shanhai-gateway-->⭐ 7<!--/s--> — Go 网关（MIT），汇聚 OpenAI 兼容上游，提供加权路由、配额冷却、任务亲和与配置热加载。仅应路由获授权的账号和凭据；订阅及免费额度池化存在服务条款与封号风险。作者公布的节省费用和缓存命中率未在此独立验证。来源核对于 2026-10-28。
- [Respan Gateway](https://github.com/respanai/respan-gateway) <!--s:respanai/respan-gateway-->⭐ 1.6k<!--/s--> — Rust 网关（MIT/Apache-2.0），转换 OpenAI Chat/Responses、Anthropic Messages 与 Gemini 格式，提供路由、故障转移、本地模型后端及 MCP 工具集成。早期项目；能力依据源码文档，本清单未做运行验证（核对于 2026-10-28）。
- [relay-failover](https://github.com/huangjinpeng216/relay-failover) <!--s:huangjinpeng216/relay-failover-->⭐ 0<!--/s--> — Node.js 代理（MIT），以本地端点汇聚 OpenAI 兼容上游，提供加权路由、冷却、上游鉴权头适配和健康报告。协议透传不等于跨协议转换；本清单未独立测试断流恢复。来源核对于 2026-10-28。
- [Argus](https://github.com/karmendra8386/argus) <!--s:karmendra8386/argus-->⭐ 0<!--/s--> — Python LLM 策略网关（MIT），提供可配置的密钥/个人信息检测、输入输出策略与审计记录。打包 CLI 仅运行 mock 演示；真实 OpenAI、Anthropic 或兼容后端需在代码中配置，流式支持仍在路线图中。检测效果未经独立测试。来源核对于 2026-10-28。
- [omni-route](https://github.com/attnstack/omni-route) <!--s:attnstack/omni-route-->⭐ 1<!--/s--> — Go 网关（MIT），通过运营者提供的厂商密钥做 OpenAI 兼容路由，支持按任务的成本/质量评分和模型级联。级联仅覆盖非流式请求；流式选择单个模型。已发布的 mock/本地模型基准不代表云模型节省费用或质量已验证。本清单依据源码文档，未做运行测试。（来源核对于 2026-11-02）。
- [Cognipeer Console](https://github.com/Cognipeer/console) <!--s:Cognipeer/console-->⭐ 27<!--/s--> — TypeScript/Next.js 网关与控制平面（AGPL-3.0 社区版），提供 OpenAI 兼容客户端 API、厂商故障转移链、配额及 MCP Hub。SSO、实时通信及成本优化模块属于商业企业版。厂商提交；能力依据文档，不代表已独立测试部署或隔离。（来源核对于 2026-11-02）。
- [LLM Proxy](https://github.com/zwldarren/llm-proxy) <!--s:zwldarren/llm-proxy-->⭐ 4<!--/s--> — 自托管 Python 网关（MIT，FastAPI），提供兼容 OpenAI Chat Completions 与 Responses、Anthropic Messages 及 Cohere Rerank 的端点，内置 18+ 厂商适配器（含 Ollama、vLLM 与 SGLang），支持跨协议转换与原生透传、按 Key/用户预算与限流、故障转移、熔断器、MCP 服务器托管（`/servers/<name>/mcp`）、`web_search` 拦截及 Vue 3 管理控制台。作者提交；能力依据文档，本清单未做运行测试。（来源核对于 2026-12-28；[文档](https://zwldarren.github.io/llm-proxy/zh/)）。
- [BosAPI](https://github.com/varium-ai/bosapi) <!--s:varium-ai/bosapi-->⭐ 65<!--/s--> — 自托管 Go 网关与 React 控制台（MIT 社区版；付费版提高组织与密钥配额），为编程智能体（Claude Code、Codex、Cursor）与内部应用暴露 OpenAI Chat Completions 与 Responses、Anthropic Messages 及 Gemini 端点：上游 API Key 与已授权订阅 OAuth 会话留存在运营者自有宿主机（路由自己的订阅存在厂商服务条款与封号风险），按组织签发的网关 Key 带模型白名单、QPS 限流与滚动配额，并在 50 ms 同步扫描预算内执行入站凭证/注入检查，附 Request ID 审计日志。厂商提交；能力依据源码文档，本清单未做运行测试。（来源核对于 2026-12-28；[文档](https://bosapi.net/docs/)）。
- [LocalAI](https://github.com/mudler/LocalAI) <!--s:mudler/LocalAI-->⭐ 51.2k<!--/s--> — MIT 许可的 Go 服务，为自行运行的模型（LLM、嵌入、视觉、音频与图像）提供 OpenAI 与 Anthropic 兼容 API，可在 CPU 或 GPU 上运行，支持 llama.cpp、vLLM 等后端。文档描述了 API Key 鉴权与用户配额、请求中间件层（PII 过滤、模型路由）、可接入另一台 LocalAI、OpenAI 兼容服务或 Anthropic 的模型的远程（Remotes）功能（可作为故障转移链目标），以及在多个工作节点间调度模型的分布式模式。本质是推理引擎，而非网关。可选启用的本地 HTTPS 代理模式可对 Claude Code 与 Codex CLI 流量做 PII 脱敏，包括订阅套餐会话，仍受厂商条款约束。依据文档，未做运行测试。（来源核对于 2026-11-30）。
- [nife-litellm](https://github.com/nifetency/nife-litellm) <!--s:nifetency/nife-litellm-->⭐ 0<!--/s--> — 基于 Flask 的服务（MIT），把 LiteLLM 封装成轻量 REST API（`/api/completion`、`/api/models`、`/health`），按模型名识别厂商；预构建镜像发布于 GHCR。不是 OpenAI 兼容端点：每次调用在请求体中携带厂商 API Key（该 Key 会写入进程级环境变量，宜按单租户使用），服务自身没有鉴权（其文档列为待办），请勿暴露在公网。创始人提交，处于早期阶段；未经独立测试。（来源核对于 2026-11-30）。
- [tokio-prompt-orchestrator](https://github.com/Mattbusel/tokio-prompt-orchestrator) <!--s:Mattbusel/tokio-prompt-orchestrator-->⭐ 61<!--/s--> — Rust（Tokio）代理（MIT），提供兼容 OpenAI、兼容 Anthropic 及 Responses 的端点，可接 Anthropic、OpenAI、llama.cpp、vLLM 或其他 OpenAI 兼容上游，使用运营者自己的厂商密钥。相同请求共享一次进行中的上游调用，默认情况下已完成的答案（含采样请求）在可配置窗口（默认 300 秒）内复用，除非客户端发送 `x-orchestrator-fresh: 1`。触达花费上限后返回 429，每条路由有独立熔断器，配置静态 `--models` 表后可按模型名路由。作者提交；其基准数据为自测，本清单未复现，条目依据源码文档，未做运行测试。（来源核对于 2026-11-30）。
- [Yabanin Core](https://github.com/yabaninai/yabanin-core) <!--s:yabaninai/yabanin-core-->⭐ 19<!--/s--> — 可自托管的 Go 网关（Apache-2.0，开发者预览版），提供兼容 OpenAI 与 Anthropic 的 API 及 Responses 路由、自带厂商密钥、按复杂度的模型路由、重试与备用模型回退及熔断、可选的精确与语义缓存，以及组织级预算、限流和请求日志。项目自述预览期的提交历史将在首个正式版本发布时被压缩，且源码中存在某功能不代表已可用于生产。维护者提交；能力依据源码文档，本清单未做运行测试。（来源核对于 2026-11-30）。
- [Lazu](https://github.com/lazu-ai/lazu) <!--s:lazu-ai/lazu-->⭐ 172<!--/s--> — Go 网关与控制台（AGPL-3.0，源自 new-api），原生支持 OpenAI Chat Completions 与 Responses、Anthropic Messages 及 Gemini 格式；仅在无损时才做跨协议转换，否则返回 400 并指明不支持的功能。提供按优先级与权重的渠道路由、会话亲和、按 Key 预算及逐请求用量记录。自托管使用你自己的上游账号，但代码还内置了面向第三方订阅池的“agent 通道”，运营方的托管服务 lazu.ai 在其文档中说明该通道通过官方客户端而非官方 API 提供服务。⚠️ 订阅池访问存在违反厂商服务条款及封号风险，本清单不收录也不背书。厂商提交；能力依据源码文档，本清单未做运行测试。（来源核对于 2026-11-30；[FAQ](https://lazu.ai/faq)）。
- [Enterplace](https://github.com/eliransu/enterplace) <!--s:eliransu/enterplace-->⭐ 47<!--/s--> — Rust 网关（单个二进制或容器镜像；`enterprise/` 目录为商业许可，其余部分 MIT），为编码 Agent、应用和 MCP 客户端提供 OpenAI、Anthropic、Gemini 兼容端点：每个调用者独立密钥、按人和按团队预算、护栏、厂商重试与回退，以及在转发前写入的哈希链审计日志。透传模式会把调用者自己的 Claude 或 ChatGPT 订阅登录原样转发，这可能违反厂商条款，请权衡封号风险。厂商提交；仓库创建于 2026-11-15，治理控制依据文档，未经独立测试。（来源核对于 2026-11-30）。
- [llm-fallback-proxy](https://github.com/zhaoxinxin463169493-sketch/llm-fallback-proxy) <!--s:zhaoxinxin463169493-sketch/llm-fallback-proxy-->⭐ 0<!--/s--> — 零依赖 Node.js 代理（MIT），遇到 429、500、502、503、504（可配置）、超时或网络错误时，把请求改发到第二家 OpenAI 兼容供应商，并可为回退请求重映射模型名。流式响应开始后若失败不会重放，也不含缓存、鉴权层或仪表盘。仅在设置 `FALLBACK_KEY` 时才会回退，默认回退端点是项目维护者自己维护的中转服务（可通过 `FALLBACK_BASE` 改用其他供应商）。维护者提交；能力依据源码文档，本清单未做运行测试。（来源核对于 2026-11-30）。
- [QuCelerate AI Gateway](https://github.com/qucelerate/ai-gateway) <!--s:qucelerate/ai-gateway-->⭐ 2<!--/s--> — MIT 自托管 Rust 网关：以一个 OpenAI 风格的 API（含工具调用与流式的对话、Embeddings、批处理）连接 OpenAI、Anthropic、AWS Bedrock、Azure 与 Gemini 或你自己的模型服务器，支持组织、团队、服务账号与 API Key 级预算（发送前按最大预期成本预留，完成后按实际成本结算）、限流、带别名的定价模型目录、加密的请求追踪、支持 OIDC 登录的管理控制台、Helm chart，以及实验性的 Rust / Python / Go / Java / C/C++ 客户端。没有托管服务，也没有商业版本。项目方提交；仓库于 2026-11-23 公开。（来源核对于 2026-12-23；[文档](https://gateway.qucelerate.com)）。
- [Wireseal](https://github.com/arshiaxbt/wireseal) <!--s:arshiaxbt/wireseal-->⭐ 11<!--/s--> — TypeScript / Cloudflare Workers 开源网关（服务端 AGPL-3.0，SDK 与 CLI 为 Apache-2.0），提供 OpenAI Chat/Responses、Anthropic Messages（`/v1/messages`）与远程 MCP（`/mcp`）接口，统一接入 6 个免信用卡 1-Click OAuth 免费层提供方及最多 100 个 BYOK 插槽，零加价；每次响应附带 Ed25519 密码学收据并压缩至 RFC 6962 C2SP Merkle 透明日志，支持严格 `:zdr` 与内存级 `:redact` 脱敏。早期项目（2026-12 开源、单人维护，可部署于 Cloudflare Workers 免费版 + Neon Postgres 免费版）。（来源核对于 2026-12-25）。
- [Zooway](https://github.com/zooway-dev/zooway) <!--s:zooway-dev/zooway-->⭐ 13<!--/s--> — 自托管 Kotlin 网关（Apache-2.0，PostgreSQL 15），以单一 API 提供 OpenAI、Anthropic 与 Gemini 协议；记录每次上游尝试的成本、每笔客户请求只计费一次，并可通过 `X-Request-Id` 对账。默认安装会将 Prompt 与组装后的回答保留 30 天（可关闭正文采集），Docker 镜像仅支持 linux/amd64。运营方提交；容量数字为运营方自测（本地模拟器）。（来源核对于 2026-12-26；[手册](https://zooway-dev.github.io/zooway/)）。
- [9RouterX](https://github.com/yanstd888/9routerx) <!--s:yanstd888/9routerx-->⭐ 432<!--/s--> — MIT 许可的自托管 Go 网关，单个二进制文件，提供 OpenAI Chat Completions、Responses 与 Anthropic Messages 接口，支持自动故障转移、按 Key 设置预算、Token 压缩节省模式（可逆 Prompt 压缩）、内嵌 Svelte 仪表盘、SQLite 存储及可选 MCP 服务器。维护者提交；能力依据源码文档，本清单未做运行测试。（来源核对于 2026-12-26；[仓库](https://github.com/yanstd888/9routerx)）。
- [KalGateway](https://github.com/Kalmantic/KalGateway) <!--s:Kalmantic/KalGateway-->⭐ 26<!--/s--> — 自托管 Rust 网关（MIT），内嵌 Turso 数据库，将 LLM、MCP 与 A2A 流量统一在单一端点之后，提供路由、回退、限流、预算、用量跟踪与访问策略。早期项目（创建于 2026-12-15）；维护者提交，能力依据源码文档，未经独立运行测试。（来源核对于 2026-12-27）。
- [SubSwitch](https://github.com/Floating4-ai/subswitch) <!--s:Floating4-ai/subswitch-->⭐ 2<!--/s--> — 零依赖 Node.js >=20 OpenAI 兼容故障转移代理（MIT），支持全局冷却、可选 Ollama 回退与内置 Web 仪表盘（无数据库与遥测）。仅限使用你有权聚合的密钥，多账号免费层聚合存在违反服务商条款及封号风险。早期项目（创建于 2026-12-19）；维护者提交，能力依据源码文档，未经独立运行测试。（来源核对于 2026-12-27）。
- [NEXUS AI](https://github.com/antofallea/nexus-ai) <!--s:antofallea/nexus-ai-->⭐ 0<!--/s--> — 自托管 Python/FastAPI 网关（MIT，可选 Rust 路由器），按成本、延迟、质量与本地化约束选择模型与上下文预算，提供 `/v1/plan` 预检说明、可选本地 PyTorch 推理、证据记忆及 stdio MCP/gRPC 适配器。早期项目（创建于 2026-12-19）；维护者提交，能力依据源码文档，未经独立运行测试。（来源核对于 2026-12-27）。
- [Voidwall](https://github.com/adaqus/voidwall) <!--s:adaqus/voidwall-->⭐ 10<!--/s--> — Apache-2.0 许可的 Rust 护栏反向代理（亦可作为 HTTP API 或 LiteLLM guardrail 使用）：部署在模型 API 之前，使用规则与本地 ONNX 分类器检查请求和响应，发现提示词注入、个人信息或密钥即拦截，并在检查前解码 base64、十六进制、百分号编码与 HTML 实体。定位为安全代理而非多厂商路由器（不含故障转移、协议转换或预算）；默认 fail-closed，仅在 `openai-chat` 路由扫描流式响应，处于 Alpha（1.0 之前）。作者提交；能力依据源码文档，未经独立运行测试。（来源核对于 2026-12-28）。
- [Provant](https://github.com/SPLOX-HQ/provant) <!--s:SPLOX-HQ/provant-->⭐ 0<!--/s--> — Apache-2.0 自托管网关：Go 服务端配合 Lean 4 核心完成路由与精确分数计费决策，附 145 条经机器检验的定律（43 条对所有输入成立，69 条在限定条件下成立，33 条为固定示例校验）。提供 OpenAI Chat Completions 与 Responses 接口，切换模型时保留已签名的推理块，逐条记录供应商成本与客户费用，支持按用户限额与预付余额。早期项目（v0.1.0，2026-12 开放）；暂不提供面向客户端的 Anthropic Messages 端点，也没有 Web 界面。运营方提交；能力依据源码文档，未经独立运行测试。（来源核对于 2026-12-28）。

## 🏢 企业合规

*痛点："审计日志、PII 脱敏、RBAC、私有化部署，外加欧盟 AI 法案。"*

> ⚠️ **欧盟 AI 法案的期限已经改了——别再按旧时间点的紧迫性下单。** [Digital Omnibus](https://www.gibsondunn.com/eu-ai-act-omnibus-agreement-postponed-high-risk-deadlines-and-other-key-changes/)（Regulation (EU) 2026/1744，2026-07-27 生效）把 **Annex III 高风险**义务——也就是要求 Article 12 事件日志、多数团队因此才来选可审计网关的那部分——从 2026-08-02 推迟到 **2027-12-02**；嵌入 Annex I 受监管产品的 AI 推迟到 2028-08-02。真正在 [2026-08-02](https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-50) 开始适用的是 **Article 50 透明度义务**：披露正在与 AI 交互、标记合成内容、标注深度伪造。这些主要是应用层的义务，网关基本替你履行不了。核实于 2026-08-12。

> ⚖️ **覆盖诚实度：** 下列厂商中只有 **Kong** 与 **Apache APISIX** 进入了五维记分卡——其余为**收录展示、未经评估**（多为闭源平台，我们的证据规则无法独立核验）。其能力描述请当作厂商口径看待；我们能核验的身份/治理付费墙在 SSO 税表里。

> **谁把 SSO / SCIM / RBAC / 审计日志关在付费墙后？** 十家厂商里六家把 SSO 锁进企业档——最初九家里只有 Cloudflare 在所有套餐免费提供，只有 Vercel 给这笔税公开标价（$300/月）。逐档位一手来源对照表：[SSO 税对照表](BENCHMARKS.zh-CN.md#第七部分--身份与治理sso-税对照表)（[机器可读](data/identity_matrix.json)）。

- [Kong AI Gateway](https://github.com/Kong/kong) <!--s:Kong/kong-->⭐ 44.6k<!--/s--> — 成熟 API 网关 + AI 插件：语义缓存/路由、Prompt 防护、token 限流；Konnect 提供托管控制面。
- [Apache APISIX](https://github.com/apache/apisix) <!--s:apache/apisix-->⭐ 17.5k<!--/s--> — 云原生 API + AI 网关，`ai-proxy` / `ai-proxy-multi` 插件。
- [Envoy AI Gateway](https://github.com/theagentrouter/agent-router) <!--s:theagentrouter/agent-router-->⭐ 2.6k<!--/s--> — 现名 Agent Router，Agentic AI Foundation 项目（代码、维护者、CRD 与 CLI 不变；仓库已迁至 theagentrouter/agent-router，旧地址自动跳转）：基于 Envoy Gateway 的 GenAI 接入层，最初由 Tetrate 与彭博背书。
- [kgateway](https://github.com/kgateway-dev/kgateway) <!--s:kgateway-dev/kgateway-->⭐ 5.8k<!--/s--> — CNCF API/AI 网关，Solo.io 商业版 [Gloo AI Gateway](https://www.solo.io) 的底座。
- [TrueFoundry AI Gateway](https://www.truefoundry.com) — 企业网关：路由、护栏、RBAC，可部署进你的 K8s/VPC。
- [nexos.ai](https://nexos.ai) — Nord Security 创始团队的企业 AI 网关/编排（2025 年 10 月 €3000 万 A 轮）。
- [Tyk AI Studio](https://tyk.io) — AI 治理套件：预算、模型目录、护栏。
- [Gravitee Agent Mesh](https://www.gravitee.io) — APIM 内置 LLM Proxy、MCP Proxy 与 A2A。
- [WSO2 AI Gateway](https://wso2.com/api-manager/usecases/ai-gateway/) — LLM 出口流量管理：模型路由、语义缓存、护栏。
- [F5 AI Gateway](https://www.f5.com) — 容器化 AI 流量网关；通过收购 LeakSignal 增加数据泄露检测（2025-07 公布）。
- [IBM API Connect AI Gateway](https://www.ibm.com/docs/en/api-connect/software/10.0.x_cd?topic=definitions-using-ai-gateway-support-apis-ai-applications) — IBM API Connect 内置的 AI Gateway 能力：LLM 流量的策略执行、脱敏与审计（其独立文档线已迁移至下方的独立产品 DataPower Interact Gateway）。
- [IBM DataPower Interact Gateway](https://www.ibm.com/products/datapower-interact-gateway) — 基于 DataPower Nano Gateway 的独立网关，在运行时治理 LLM 与 MCP 流量：MCP Gateway 把现有 API 暴露为可被 AI Agent 发现调用的 MCP 工具，LLM Gateway 提供访问外部 LLM 提供商的受治理端点（2026-07 发布）。
- [MuleSoft AI / Omni Gateway](https://www.mulesoft.com/platform/ai-gateway) — 把 LLM、MCP、Agent 流量与传统 API 一起治理。
- [Lunar.dev](https://github.com/TheLunarCompany/lunar) <!--s:TheLunarCompany/lunar-->⭐ 511<!--/s--> — 出口消费网关，已转向 MCP/Agent 治理。
- [KrakenD AI Gateway](https://www.krakend.io/docs/ai-gateway/) — 高性能、无状态的 Go API 网关（[krakend/krakend-ce](https://github.com/krakend/krakend-ce) <!--s:krakend/krakend-ce-->⭐ 2.7k<!--/s-->），带 AI 代理 + Prompt 安全层。
- [Broadcom Layer7 AI Gateway](https://www.broadcom.com/products/software/api-management) — 在成熟的 Layer7 API 平台上做 LLM 流量治理、威胁防护与配额。
- [Cequence AI Gateway](https://www.cequence.ai) — 以 API 安全为先的 AI 网关：发现、护栏、LLM/Agent 流量威胁防护。
- [Axway Amplify AI Gateway](https://www.axway.com/en/products/amplify-ai-gateway) — Axway Amplify 平台上的集中式控制面，以业务逻辑驱动模型路由治理 LLM/MCP/Agent 流量，带 RBAC、消费上限、提示注入防护与 RAG 集成；出自 10 次入选 Gartner API 管理魔力象限的 Leader。
- [Red Hat Connectivity Link](https://www.redhat.com/en/technologies/cloud-computing/connectivity-link) — 基于 Kuadrant 项目（3scale 的继任者）的 Kubernetes 原生网关，统一 AI 网关、API 管理与多集群连接；作为 OpenShift AI「模型即服务」的前门，治理外部与自托管 LLM 端点。
- [Sensedia AI Gateway](https://www.sensedia.com/product/ai-gateway) — Gartner 认可的 APIM 厂商出品的中立 AI 网关，以多模型路由、护栏、成本控制与可观测治理 LLM、MCP server 与 AI Agent，构成多云控制面。
- [Ambassador Edge Stack](https://www.getambassador.io/products/edge-stack/api-gateway) — 基于 Envoy 的 Kubernetes 原生 API 网关（开源内核 [emissary-ingress](https://github.com/emissary-ingress/emissary) <!--s:emissary-ingress/emissary-->⭐ 4.5k<!--/s-->），其 AI Gateway 层增加 LLM 厂商路由、token 限流与兜底——API 厂商阵营里 Kong/Tyk/APISIX 的同类。
- [shim](https://github.com/GetSHIM/shim) <!--s:GetSHIM/shim-->⭐ 10<!--/s--> — 开放内核的 Python 网关（核心 Apache-2.0，`ee/` 为 Elastic License 2.0 源码可见）：不改写负载即施加策略，OpenAI 请求仍以 OpenAI 格式出站，Anthropic 请求仍以 Anthropic 格式出站。对 PII 与厂商密钥（邮箱、电话、银行卡、IBAN、土耳其 TCKN/VKN、AWS key、GitHub token）做占位符脱敏并在返回路径还原，另有 RPM/TPM 准入、基于仓内价格目录的模型白名单与按请求的成本归属。产品处于 alpha 阶段；社区版不保留请求历史，留存审计证据、角色与预算位于源码可见的 `ee/` 层。托管服务见 [getshim.tech](https://getshim.tech)。
- [AI Gateway HQ](https://aigatewayhq.com/platform/) — 托管网关，切入点是企业采购问题而不是路由问题:它前置的是**你自己的** OpenAI、Anthropic、Gemini 凭据（BYOK 推理由厂商直接计费，网关不再抽成），或者一份可选的预付费托管 Bedrock（余额到零即硬停），并在**真正花钱之前**先判定调用方、允许的模型与剩余预算。按工作负载隔离的 Key、基于健康度的故障转移、策略仿真，Company 档提供 OIDC + SAML + SCIM 与内置角色。价格是公开的而非"联系销售":免费评估工作区，Flex 档无月费、$0.10/1,000 次请求，Company $499/月，Portfolio 基础价 $1,500/月。**新增且未经核实**（自荐）。
- [TrustRoute](https://trustroute.ch) — 瑞士托管 OpenAI 兼容网关，以瑞士法郎结算，可按工作负载控制哪些请求允许离开瑞士，运营方文档提供审计与子处理方报告。厂商成本加 5%。**厂商提交，未经评测**；地域与合规行为仍需核对合同并实际验证。（[来源](https://trustroute.ch)，核对于 2026-10-22）。
- [Standard Compute](https://standardcompute.com/eu-llm-api-for-coding-agents) — 可按公司 / 团队 / Key 将推理限制在列出的欧洲或美国厂商端点内，仅在允许列表内故障转移，无可用端点时拒绝请求。**厂商提交，未经评测**。这是推理位置控制；厂商网关与 OpenRouter 仍可能在所选地域外处理请求，不是端到端驻留保证。（[来源](https://standardcompute.com/eu-llm-api-for-coding-agents)，核对于 2026-10-22）。
- [INFRO](https://infro.io) — 使用客户自有厂商账户的托管 BYOK 控制面，提供 OpenAI 兼容路由、故障转移、上游调用前预算检查、模型策略及逐请求的厂商成本估算。收取软件订阅费，不对厂商用量加价，已支持自助注册，结账后开始 14 天试用。**新且未经核实**（创始人提交）。（[来源](https://infro.io/llms.txt)，核对于 2026-10-22）。
- [Dome Systems](https://docs.domesystems.ai/tutorials/production/use-dome-as-a-model-broker) — 托管模型代理，在模型连接与连接池前统一执行调用方授权、路由与审计，与其 MCP 网关配套。**厂商提交，未经评测**。（[来源](https://docs.domesystems.ai/tutorials/production/use-dome-as-a-model-broker)，核对于 2026-10-22）。
- [LowRouter](https://lowrouter.ai) — 托管网关，提供厂商/区域路由策略和碳强度排序。默认自动路由优先选择欧盟主权路径，但可能回落至欧盟以外；文档将带区域范围的模型 ID 或策略门槛定义为硬约束。**厂商提交，未经评估**；数据驻留执行和碳排放估算未经独立验证。（来源核对于 2026-11-02；[文档](https://lowrouter.ai/docs/models/routing)）。
- [OpenProxyAI](https://github.com/Rayyan-Oumlil/OpenProxyAI) <!--s:Rayyan-Oumlil/OpenProxyAI-->⭐ 4<!--/s--> — Apache-2.0 自托管、OpenAI 兼容网关（Python/FastAPI），提供策略拦截、按组织/团队/用户的预算与限流、仅追加的请求日志与管理审计日志、OIDC SSO/SCIM，以及带工具固定（tool pinning）的 MCP 网关。可选的按数据等级路由（默认关闭；可仅记录或强制执行）可限定各数据等级的请求可使用的模型和密钥。单人维护的项目，创建于 2026 年 2 月；作者提交，文档所述能力未经独立测试。（来源核对于 2026-11-30）。
- [BaseLLM](https://llm.baseinteractive.com.tr/en/docs/overview) — 自托管网关（Docker，或 Kubernetes/OpenShift），需使用厂商门户签发的签名许可证运行，提供 OpenAI 兼容聊天端点和 Anthropic Messages 端点、按项目的限额与美元预算、密钥扫描、需许可证启用的个人数据脱敏、可按项目开启的回退（默认关闭），以及哈希链式、可发现篡改的审计日志并可分批导出到 SIEM。SSO（SAML/OIDC）在文档中标注为即将推出。**厂商提交，未经评测**；能力依据文档所述，未经独立测试。（来源核对于 2026-11-30；[文档](https://llm.baseinteractive.com.tr/en/docs/overview)）。
- [Janus Edge](https://github.com/Torvanis/janus) <!--s:Torvanis/janus-->⭐ 6<!--/s--> — 自托管 Go 网关（Elastic License 2.0，源码可用，非 OSI 开源），提供 OpenAI 兼容 API、OIDC 单点登录、按模型访问授权、按人员与团队的成本计量、配额与审计日志；文档介绍离线（air-gapped）部署。社区版密钥仅在规定的组织规模与营收上限内免费，更大规模部署需购买付费许可密钥，护栏强制执行属于付费版功能。可选的检查代理（文档标注为预览）覆盖使用厂商套餐登录的 Claude Code 与 Codex 会话，仍受厂商条款约束。**厂商提交，未经评估**。（来源核对于 2026-11-30；[文档](https://janusedge.com/docs)）。
- [Anyray](https://anyray.ai) — 商业 OpenAI 与 Anthropic 兼容网关，压缩并裁剪智能体请求，同时保持提示缓存前缀稳定，并按用户、团队与模型归因费用。以客户自有环境运行：可自托管（Kubernetes、Docker，或 AWS/GCP/Azure 安装器）；文档另述有厂商运行的 Anyray Cloud 模式，但尚未开放注册。据其文档，自托管部署须向厂商上报不含内容的用量计量。[基准测试工具包](https://github.com/anyrayHQ/benchmarks)为 MIT 许可；节省数据为厂商自测。**厂商提交，未经评测**；压缩节省、输出质量与失败放行（fail-open）行为未经独立测试。（来源核对于 2026-11-30；[文档](https://docs.anyray.ai/)）。
- [AgentKeyRoute](https://agentkeyroute.com) — 位于智能体、应用或浏览器与模型提供商之间的治理网关：按 Key 的策略、PII/PHI 脱敏、按数据敏感度路由、预算、工具动作的审批挂起，以及可校验完整性的审计日志，提供 OpenAI 与 Anthropic 兼容端点。免费方案每月 250,000 次请求、3 个用户和 3 个 API Key；私有部署（云端、专属或本地）在 Custom 方案。**厂商提交，未经评测**。（来源核对于 2026-12-23；[产品页](https://agentkeyroute.com)，[定价](https://agentkeyroute.com/pricing)）。
- [Opper](https://opper.ai) — 托管 OpenAI 兼容网关，运营方为 Opper Technology AB（瑞典），主生产环境位于 AWS 斯德哥尔摩。逐路由公开供应商、地域和数据政策元数据。除非开启追踪，否则不存储提示词和响应（用量元数据保留五年）；可选的模型访问规则（控制面功能）会拒绝允许名单之外的路由调用，例如仅限欧盟或零留存路由。定价页写明按供应商原价加平台费，信任中心列出 ISO/IEC 27001:2022 认证。**厂商提交（联合创始人），未经评估**；证书、逐路由的数据驻留与零留存声明及计费均未经独立验证，且未设置规则时推理并不限于欧洲经济区。（来源核对于 2026-11-30；[安全概览](https://opper.ai/security-overview)）。
- [VoidLLM](https://github.com/voidmind-io/voidllm) <!--s:voidmind-io/voidllm-->⭐ 154<!--/s--> — 自托管 Go 网关（开放核心：核心于 2026-12-28 改用 Apache-2.0，付费功能采用 VoidLLM Enterprise License），提供 OpenAI 兼容 API，支持 OpenAI、Anthropic、Azure、Gemini、Vertex AI、Bedrock、Ollama 与 vLLM，具备组织/团队/用户/密钥 RBAC、限流、Token 预算、用量统计、负载均衡与故障转移、Beta PII 假名化以及 MCP 网关。提示词和响应内容不落盘，仅记录请求元数据。SSO、审计日志、OTLP 追踪、成本报表、预算告警、PII 治理报表与基于 Redis 的多副本限流属于付费版功能。**厂商提交，未经评估**；能力依据源码文档，未经独立测试。（来源核对于 2026-12-28）。
- [SteadyGateway](https://steadygateway.com) — 托管企业级 AI 网关，通过 OpenAI 兼容接口提供对 GLM、Qwen、MiniMax、DeepSeek 与 Kimi 模型的受控生产访问，支持按客户隔离，公开[模型新鲜度账本](https://steadygateway.com/benchmarks/freshness)与 [30 天模型状态页](https://app.steadygateway.com/status)。**厂商提交，未经评估**；所述能力与可用性承诺均为厂商文档内容，未经独立测试。（来源核对于 2026-12-29；[文档](https://steadygateway.com)）。
- [Agent Access Manager](https://www.agentaccessmanager.com) — AethosHub 出品的自托管、兼容 OpenAI 的 AI 网关：为应用、团队或智能体签发可吊销的虚拟密钥；支持组织、团队、项目和密钥多级预算与速率限制；提供 PII 与密钥泄露防护；逐条记录请求审计（不存储提示词原文）。商业授权，年费 1,000 美元起，可免费评估 30 天，支持离线隔离部署。**厂商提交（创始人），未经评估**。（来源核对于 2026-12-29；[产品官网](https://www.agentaccessmanager.com)）。


## 🌐 原厂直连（云厂商/模型厂商）

*痛点："已经绑定某朵云，要官方原生方案。"*

- [AWS Bedrock](https://aws.amazon.com/bedrock/) — 统一 Converse API 多模型接入、跨区域推理、AgentCore Gateway 管工具/MCP。
- [Azure API Management — GenAI gateway](https://learn.microsoft.com/azure/api-management/genai-gateway-capabilities) — 在 Azure OpenAI / AI Foundry 前做 token 限额、语义缓存与负载均衡。
- [Google Apigee + Vertex AI](https://cloud.google.com/apigee) — Apigee 的 LLM 网关模式 + Vertex Model Garden 托管模型库。
- [Cloudflare AI Gateway](https://developers.cloudflare.com/ai-gateway/) — 见[性价比优先](#-性价比优先)；最强的免费原厂选项。
- [Vercel AI Gateway](https://vercel.com/ai-gateway) — 已 GA，0 加价，可选零数据保留；Next.js / AI SDK 团队的默认选择。
- [Databricks Unity AI Gateway](https://www.databricks.com) — Mosaic AI Gateway 并入 Unity Catalog，增加 Agent + MCP 治理。
- [Tencent Cloud AI Gateway](https://cloud.tencent.com/document/product/1364/127525) — 腾讯云原生智能网关，集大模型网关 + MCP 网关 + Agent 网关于一体，带协议转换、按成本/性能路由，统一接入混元 + 第三方模型。

## 🇨🇳 国内生态

*痛点："国产模型（通义/DeepSeek/GLM/Kimi）、人民币支付、团队 Key 分发与计费。"*

- [new-api](https://github.com/QuantumNous/new-api) <!--s:QuantumNous/new-api-->⭐ 54.4k<!--/s--> — 最活跃的 one-api 分支，已是"统一 AI 模型枢纽"：协议转换、精致管理面板下的多用户 Key 分发与计费、Rerank/Realtime 端点。不止面向国内——面板同样可前置 OpenAI 兼容、Claude、Gemini 渠道，适合任何想按人发 Key、设预算的家庭或小团队。AGPL-3.0。
- [one-api](https://github.com/songquanpeng/one-api) <!--s:songquanpeng/one-api-->⭐ 37.6k<!--/s--> — 元祖级 LLM API 管理&分发系统（OpenAI/Azure/Claude/Gemini/DeepSeek/豆包…）；⚠️ 已停更：2025-02-21 之后无提交。
- [Higress](https://github.com/higress-group/higress) <!--s:higress-group/higress-->⭐ 10.1k<!--/s--> — 阿里开源、基于 Envoy/Istio 的 AI 原生网关，通义/DeepSeek 一等公民；云版 higress.ai。
- [GPT-Load](https://github.com/tbphp/gpt-load) <!--s:tbphp/gpt-load-->⭐ 7.3k<!--/s--> — 智能密钥轮询的多渠道代理（Go）。
- [one-hub](https://github.com/MartialBE/one-hub) <!--s:MartialBE/one-hub-->⭐ 2.9k<!--/s--> — one-api 分支：更好的非 OpenAI 函数调用与统计页面。
- [simple-one-api](https://github.com/fruitbars/simple-one-api) <!--s:fruitbars/simple-one-api-->⭐ 2.3k<!--/s--> — 单二进制，把千帆/星火/混元/MiniMax/DeepSeek 适配为 OpenAI 接口。
- [Octopus](https://github.com/bestruirui/octopus) <!--s:bestruirui/octopus-->⭐ 2.8k<!--/s--> — 个人向 LLM API 聚合网关，把多家供应商收口到一个端点，带负载均衡与 OpenAI/Anthropic 协议转换（Go 后端 + Next.js 前端）。
- [uni-api](https://github.com/yym68686/uni-api) <!--s:yym68686/uni-api-->⭐ 1.3k<!--/s--> — 轻量级单配置文件统一 API 管理，无前端。
- [CrossLink](https://github.com/HotRiceNoodles/CrossLink) <!--s:HotRiceNoodles/CrossLink-->⭐ 573<!--/s--> — 统一大模型代理网关（Apache-2.0），带负载均衡、故障转移、限流、预算管理、内容审计、缓存与 MCP 网关能力。
- [APIPark](https://github.com/APIParkLab/APIPark) <!--s:APIParkLab/APIPark-->⭐ 1.8k<!--/s--> — 国产云原生 AI & API 网关，带开放开发者门户。
- [VoAPI](https://github.com/VoAPI/VoAPI) <!--s:VoAPI/VoAPI-->⭐ 1.1k<!--/s--> — new-api 系的精致中转/计费面板（Go），偏重 UI 与运营。
- [done-hub](https://github.com/deanxv/done-hub) <!--s:deanxv/done-hub-->⭐ 819<!--/s--> — one-api/new-api 分支，计费与渠道管理更丰富。
- [sub2api](https://github.com/Wei-Shaw/sub2api) <!--s:Wei-Shaw/sub2api-->⭐ 48.4k<!--/s--> — Go 中转平台，把 Claude/OpenAI/Gemini/Antigravity 的订阅账号（OAuth、session key、API key）汇聚到一个 OpenAI/Anthropic 兼容端点，并加上「拼车」分摊计费（Stripe/支付宝/微信）、key 分发与按 token 限流。2026 年增长最快的国内生态中转之一——但账号拼池与本清单排除的「转售中转」类别相邻；请自带账号并先行验证。
- [AIHelms](https://github.com/beizhu-1209/AIHelms) <!--s:beizhu-1209/AIHelms-->⭐ 1.1k<!--/s--> — GPL-3.0 的企业级 AI 资源纳管平台（FastAPI + Vue3）:统一网关纳管 OpenAI/Azure/Claude/DeepSeek，带 Token 调度、内外双轨定价、成本归因、统一身份认证、安全审计与 MCP 工具/Skill 集中分发。偏治理而非偏吞吐——比起上面的中转面板，它更接近企业合规那一档。
- [Bella OpenAPI](https://github.com/LianjiaTech/bella-openapi) <!--s:LianjiaTech/bella-openapi-->⭐ 242<!--/s--> — 链家/贝壳出品的 MIT 网关，能力不止对话补全:文本向量化、语音识别、语音合成与文生图/图生图统一在一个 API 后面，并集成计费、限流与资源管理。其差异点是来路——这些能力出自一家大型企业自己的生产技术栈。
- [AI Proxy](https://github.com/labring/aiproxy) <!--s:labring/aiproxy-->⭐ 581<!--/s--> — Sealos 团队出品的自托管 Go 网关，接受 OpenAI/Claude/Gemini 协议并互转，加上多渠道路由、负载均衡、限流、多租户隔离，以及缓存/联网搜索/推理的插件层。
- [metapi](https://github.com/cita-777/metapi) <!--s:cita-777/metapi-->⭐ 3.4k<!--/s--> — 自托管的「中转之中转」：把你在 new-api/one-api/OneHub/DoneHub/Veloera/AnyRouter/sub2api 上的账号聚合成一个 key，按成本/余额/利用率加权智能路由，带渠道冷却重试、模型自动发现与 OpenAI⇄Claude 互转（TypeScript，MIT）。仅为路由软件——请自行核验它指向的上游中转。
- [AI Panel](https://github.com/ai-dashboad/ai-panel) <!--s:ai-dashboad/ai-panel-->⭐ 66<!--/s--> — MIT 协议的自托管网关（Go Kratos + React 控制台），提供统一的 OpenAI/Anthropic 兼容端点接入 OpenAI、Anthropic、Gemini、DeepSeek 等，支持密钥池、429 故障切换、按 Token 计费、用户配额与用量分析。维护者提交；能力依据源码文档，未经独立运行测试。（来源核对于 2026-12-27）。
- [Volcengine AI Gateway](https://www.volcengine.com/docs/6569/1356167) — 火山引擎（字节）云 AI 网关：豆包 + 第三方模型的统一接入、路由与治理。
- [AIWave](https://aiwave.live/) — 专做国产模型路由的托管 OpenAI 兼容网关:九个厂商家族（DeepSeek、GLM、Kimi、文心、MiniMax、通义、豆包、阶跃、MiMo）收口到一个 Key，并统一用**美元**余额结算——这一点反而是它的特殊之处，本节的国产面板几乎都以人民币结算。公开带日期的价目表（标准 x1 / VIP x0.9），并给出逐请求扣费流水，拆分新增输入、缓存命中输入与输出，账单可以逐行对平。**新增且未经核实**（自荐）——投产前请先用 [canary_check.py](scripts/canary_check.py) 核实模型保真度。

> ⚠️ 本清单刻意**不收录逆向 / 转售的"free-api"类中转**——而且不只是出于原则。2026 年两篇测量研究发现中转群体存在系统性欺诈：*Real Money, Fake Models*（arXiv 2603.01919）测得 **45.8%** 的指纹测试出现模型身份不符、输出偏离最高达 **47%**；[*Your Agent Is Mine*](https://arxiv.org/abs/2604.08407) 抓到中转**注入恶意代码**并**窃取预埋的 API key**。边界划在哪里：盗刷额度 / 逆向接入一律排除；透明转售可上榜，但在通过独立保真度验证之前，在[性价比优先](#-性价比优先)中一律标注**新且未经核实**。若你不得不甄别某一家，用[如何安全选型](#如何安全选型)里的 canary 对比测试。
- [OpenCSG](https://opencsg.com) — 托管的国产模型 OpenAI 兼容网关，免鉴权[目录](https://ai.space.opencsg.com/v1/models)公开人民币 / 百万 token 价格、显式币种，以及部分模型的上游仓库路径。**新且未经核实**；由持有邀请码者提交（已披露利益关系，未使用推广链接）。目录公开不代表已验证实际模型身份。（[来源](https://ai.space.opencsg.com/v1/models)，核对于 2026-10-22）。

## 🤖 MCP 与 Agent 网关

*痛点："Agent 开始调工具了——像治理 API 一样治理 MCP 流量。"* 2025–2026 最新品类。

- [agentgateway](https://github.com/agentgateway/agentgateway) <!--s:agentgateway/agentgateway-->⭐ 7.1k<!--/s--> — Linux Foundation 旗下的 Agent 流量代理（据其 CHARTER 属 LF Projects，并非 CNCF 托管项目）：MCP 治理与 Agent 间（A2A）通信。
- [TrustGate](https://docs.neuraltrust.ai/trustgate) <!--s:NeuralTrust/TrustGate-->⭐ 81<!--/s--> — 自托管 Go 网关：MCP 平面把上游 MCP 服务聚合到单一端点，并与其 LLM 代理共享租户、鉴权与策略模型——两类流量共用一套治理面，而不是各搭一套。
- [Lunar.dev MCPX](https://github.com/TheLunarCompany/lunar) <!--s:TheLunarCompany/lunar-->⭐ 511<!--/s--> — 管理 MCP server 消费的网关。
- [Tetrate Agent Router Service](https://tetrate.io/products/tetrate-agent-router-service) — 托管 Agent Router（原 Envoy AI Gateway）集群：LLM + MCP 网关与护栏（约 5% 费率）。
- [Zuplo AI Gateway](https://zuplo.com/ai-gateway) — 可编程策略：美元消费上限、Prompt 注入检测、密钥脱敏、MCP 支持。
- [NetFoundry MCP/LLM Gateways](https://netfoundry.io) — 零信任 AI 网关（2026 年 6 月发布）。
- [AWS AgentCore Gateway](https://aws.amazon.com/bedrock/) — Bedrock AgentCore 内的工具/MCP 网关。
- [IBM ContextForge](https://github.com/IBM/mcp-context-forge) <!--s:IBM/mcp-context-forge-->⭐ 5.1k<!--/s--> — MCP 网关/注册中心，把多个 MCP server 聚合到一个端点，带鉴权、限流与可观测。
- [Docker MCP Gateway](https://github.com/docker/mcp-gateway) <!--s:docker/mcp-gateway-->⭐ 1.7k<!--/s--> — Docker 官方维护的 `docker mcp` CLI 插件：把 MCP server 以容器方式运行并聚合到一个端点之后，带密钥管理、调用拦截与按工具的访问控制。
- [MetaMCP](https://github.com/metatool-ai/metamcp) <!--s:metatool-ai/metamcp-->⭐ 2.8k<!--/s--> — 把多个 MCP server 聚合成一个端点，带中间件（鉴权、过滤）与管理界面。⚠️ 仓库已于 2026 年 11 月归档（只读），代码仍可用但不再维护。
- [ToolHive](https://github.com/stacklok/toolhive) <!--s:stacklok/toolhive-->⭐ 2.4k<!--/s--> — Go 平台，把多个 MCP server 跑在隔离容器里，并以统一、加固的网关收口（访问策略、"虚拟 MCP"聚合）。
- [Microsoft MCP Gateway](https://github.com/microsoft/mcp-gateway) <!--s:microsoft/mcp-gateway-->⭐ 953<!--/s--> — 微软维护的 MCP 反向代理 + 管理层：无状态 MCP 路由（仅支持 2026-07-28，无旧版握手）与生命周期管理，运行在 Kubernetes 上。
- [1MCP](https://github.com/1mcp-app/agent) <!--s:1mcp-app/agent-->⭐ 556<!--/s--> — 统一 MCP server（TypeScript），把多个 MCP server 聚合到一个端点，带 HTTP 访问与面向 Agent 的 CLI 发现。
- [mcpproxy-go](https://github.com/smart-mcp-proxy/mcpproxy-go) <!--s:smart-mcp-proxy/mcpproxy-go-->⭐ 479<!--/s--> — 本地 Go MCP 代理，把多个 MCP server 聚合到一个端点，带 BM25 工具检索过滤、token 压缩，以及对新接入 server 的自动隔离/安全扫描。
- [MCPJungle](https://github.com/mcpjungle/MCPJungle) <!--s:mcpjungle/MCPJungle-->⭐ 1.7k<!--/s--> — 自托管 MCP 注册中心 + 网关，面向企业的工具集中治理。
- [Obot](https://github.com/obot-platform/obot) <!--s:obot-platform/obot-->⭐ 1.3k<!--/s--> — 开源 Agent 平台，自带 MCP 网关管控工具访问。
- [Director](https://github.com/fdmtl/director) <!--s:fdmtl/director-->⭐ 484<!--/s--> — 中间件：在一个连接后运行、加固并观测 MCP server。
- [Lasso MCP Gateway](https://github.com/lasso-security/mcp-gateway) <!--s:lasso-security/mcp-gateway-->⭐ 406<!--/s--> — 安全优先的 MCP 网关：插件式护栏、密钥脱敏、威胁检测。
- [fak](https://github.com/anthony-chaudhary/fak) <!--s:anthony-chaudhary/fak-->⭐ 51<!--/s--> — 安全优先的 Agent/MCP 防火墙：单个零依赖 Go 二进制（Apache-2.0），挡在任意 OpenAI/Anthropic/MCP 后端前；默认拒绝的能力白名单逐次裁决每个工具调用，可疑的工具结果被隔离在模型上下文之外，另有 bearer/`x-api-key` 鉴权、`X-Trace-Id` 审计链路与 Prometheus `/metrics`。较新、早期阶段。
- [Archestra](https://github.com/archestra-ai/archestra) <!--s:archestra-ai/archestra-->⭐ 4.5k<!--/s--> — Kubernetes 原生 MCP 网关，带 OAuth On-Behalf-Of 用户委托式工具访问、A2A Agent 间网关，以及确定性的双 LLM /「致命三连」护栏与按环境的出口和成本上限，面向企业级 Agent 部署（融资 1350 万美元）。
- [Unla](https://github.com/AmoyLab/Unla) <!--s:AmoyLab/Unla-->⭐ 2.3k<!--/s--> — 轻量 Go MCP 网关，零改代码即可把现有 REST/gRPC API 与 MCP server 转成标准 MCP 端点，统一置于一个网关之后，带多租户会话、OAuth、热重载配置与管理 UI。
- [Jarvis Registry](https://github.com/ascending-llc/jarvis-registry) <!--s:ascending-llc/jarvis-registry-->⭐ 4.6k<!--/s--> — 企业级 MCP/Agent 网关，把内部工具置于一个带鉴权的 MCP-over-SSE/HTTP 端点之后，带 OAuth2/OIDC 身份（Keycloak/Cognito/Entra）、工具级 RBAC/ACL、Agent 编排与 OpenTelemetry/Prometheus 可观测。
- [MCP Gateway & Registry](https://github.com/agentic-community/mcp-gateway-registry) <!--s:agentic-community/mcp-gateway-registry-->⭐ 1.1k<!--/s--> — 企业级 MCP 网关 + 注册中心，把众多 MCP server 集中到一个受 OAuth 保护的端点之后，带虚拟 MCP server、语义化工具发现、A2A Agent 发现与细粒度治理/审计；与 AWS 生态对齐。
- [Nexus (Grafbase)](https://github.com/Nexus-Router/nexus) <!--s:Nexus-Router/nexus-->⭐ 440<!--/s--> — Rust AI 路由器，⚠️ 已停滞（原出自 Grafbase；仓库现属 Nexus-Router 组织，main 分支最后提交 2025-10-21，nexusrouter.com 安装地址截至 2026-11-30 已失效），把 MCP server（STDIO/SSE/HTTP）与 LLM 厂商聚合到一个端点之后，带上下文感知的模糊工具搜索、OAuth2/TLS 安全、限流与 OpenTelemetry。
- [Pomerium](https://github.com/pomerium/pomerium) <!--s:pomerium/pomerium-->⭐ 5.2k<!--/s--> — 身份感知访问代理，新增 MCP 支持：在 MCP server 前做基于策略的鉴权。
- [Open Connector](https://github.com/oomol-lab/open-connector) <!--s:oomol-lab/open-connector-->⭐ 6.5k<!--/s--> — 鉴权网关（OOMOL Lab；v1.9.4 之后为修改版 Apache-2.0，作为托管连接器服务提供给第三方需 OOMOL 商业授权），通过 SDK、CLI、MCP、HTTP 与 OpenAPI 把 AI Agent 接到 1000+ SaaS 服务——治理的是 Agent→SaaS 的工具凭证与访问，而非 LLM 补全流量。
- [toolport](https://github.com/tsouth89/toolport) <!--s:tsouth89/toolport-->⭐ 254<!--/s--> — 本地优先的 MCP 网关（MIT）：一个端口收口所有工具与 AI 客户端，带懒加载工具发现（按其文档约省 90% token）、工具完整性校验 + 隔离，密钥存放在系统钥匙串。
- [Speakeasy MCP Gateway](https://www.speakeasy.com/product/mcp-gateway) — 来自 OpenAPI 工具链厂商的托管 MCP 网关，定位是"AI 控制平面"里的分发层:通过你现有的 IdP 代理 OAuth 2.1，权限**按服务、按工具、按团队**分级，每次工具调用都过策略，未经批准的影子 MCP 服务默认拦截。把它放进正文而非长尾的理由是它公开的 MoonPay 案例:200+ 个 MCP 服务经 Okta 收口到一个网关，安全团队可见 60K+ 次 Agent 会话。有免费档，之上为商业版。
- [Aident Loadout](https://aident.ai) — 托管 MCP 端点与 CLI，为 Agent 代理访问已连接应用，提供账户连接、凭据库管理与审计记录。托管服务闭源，客户端 skill 为 MIT。以上为项目方文档所述，本清单未独立评测（[MCP 接入指南](https://docs.aident.ai/loadout/mcp)，核对于 2026-10-22）。
- [Omega MCP Router](https://github.com/Omega-JS-Stack/omega/tree/main/packages/mcp-router) <!--s:Omega-JS-Stack/omega-->⭐ 6<!--/s--> - 本地 stdio MCP 路由器(Node)，用一个连接代理多个上游 MCP 服务器:工具 schema 从磁盘缓存加载，每个上游进程只在第一次需要它的调用时启动，空闲 15 分钟后关闭，会话可通过 `router__*` 元工具开关上游。 以上为项目方文档所述，本清单未独立评测。（来源核对于 2026-10-22）。
- [Leanroute](https://leanroute.dev) — 托管 OpenAI 兼容网关，支持在网关侧执行 MCP 工具循环、组织级工具允许列表与消费上限。**新且未经核实**（自荐），工具执行与模型保真度未经独立测试。 以上为项目方文档所述，本清单未独立评测。（来源核对于 2026-10-22）。
- [Dome Systems](https://www.domesystems.ai) — 托管的 Agent 运营平台，其网关把 MCP/API 工具调用与模型调用放在同一条受治理的路径上:每次调用都按工具参数评估授权规则，每个 Agent 拥有独立身份与可吊销凭据，并提供可导出的审计记录。有免费档，之上为商业版。 以上为项目方文档所述，本清单未独立评测。（来源核对于 2026-10-22）。
- [Intercis](https://intercis.io) — 位于 OpenAI / Anthropic 流量路径的托管策略代理，在 Agent 运行时收到响应前移除被拒绝的工具调用。**厂商提交，未经评测**。文档明确了局限：流式响应需先完整缓冲再判断；厂商托管工具（包括托管 MCP）仅记录、无法阻断。（[来源](https://intercis.io/limitations)，核对于 2026-10-22）。
- [SandBase CLI](https://github.com/sandbaseai/cli) <!--s:sandbaseai/cli-->⭐ 185<!--/s--> — Apache-2.0 CLI 与本地 MCP 桥，支持 OAuth 接入、发现与工具执行，将 Agent 连接到 SandBase 托管模型 / API 目录。客户端开源，托管平台是独立的商业服务，本清单未验证其模型保真度。（来源核对于 2026-10-22）。
- [Scalekit](https://scalekit.com) — 托管 Agent 鉴权网关，在终端用户授权下代理 SaaS 工具调用，提供凭据托管、令牌刷新与 MCP 集成。**厂商自荐，未经评估**；以上控制依据公开文档，本清单未独立进行安全测试。（[AgentKit 概览](https://docs.scalekit.com/agentkit/overview/)，核对于 2026-10-28）。
- [Agentik](https://www.agentik.cc) — 托管工具网关，位于 Agent 调用工具的链路上：通过一个 MCP 连接（Streamable HTTP，OAuth 或 API key）或 REST API，让 Claude、Claude Code、ChatGPT、Codex 与 Cursor 使用多家供应商的第三方工具，按次从预付余额计费。Agent 可在执行前查看工具的 schema 与价格；多数付费工具先从余额中预留最高价格，再按实际用量结算；密钥可设置消费上限与按工具的限制。文档称工具调用不加价、充值收取平台费（详见其定价页）。闭源；公开的发现端点无需账号。**厂商提交，未经评估**；工具目录、价格与结算行为为运营方主张，本清单未测试。（来源核对于 2026-11-30；[连接指南](https://www.agentik.cc/docs/clients)、[定价](https://www.agentik.cc/pricing)）。
- [ByMorning](https://github.com/bymorning/bymorning) <!--s:bymorning/bymorning-->⭐ 2<!--/s--> — MIT 许可、可自托管的 TypeScript 网关：提供 OpenAI、Anthropic、Google 兼容的模型端点（路由由管理员配置）及支持 OAuth 的远程 MCP 服务。工具以每位已登录成员的权限运行，花费上限可按工作区、成员与服务账号设置。可部署到 AWS、Azure 或 Kubernetes（Terraform 模块、Helm chart），发布件使用 Sigstore 签名。**维护者提交，未经独立评估**；仓库创建于 2026-10-23，权限、预算与路由行为为项目文档所述，本清单未测试。（来源核对于 2026-11-30；[文档](https://bymorning.ai/docs/use/clients)）。
- [MAQPNA](https://maqpna.com) — 自托管的 Agent 治理运行时，运行于 Kubernetes（Helm），开发时也可在本机无集群运行。其网关把 MCP 工具调用、A2A 调用、模型调用与出站连接收敛到同一条链路；模型调用使用 OpenAI 风格或 Anthropic Messages 端点，提供商适配器包括 Bedrock、Vertex 和 Azure OpenAI。文档所述控制包括：按工具与参数匹配、默认拒绝的策略，DLP 脱敏，人工与双人审批，预算，紧急开关，哈希链审计账本，Agent 会话运行在 gVisor、microVM 或机密虚拟机沙箱中。源码位于私有仓库，预编译二进制公开；免费 Community 版限一个集群、一个网关副本，付费版按需报价。厂商的发布仓库仍称其为 1.0 之前的开发者预览版（首个发布于 2026-10-02）。**厂商提交，未经评估**；策略执行与沙箱隔离为文档所述，本清单未测试。（来源核对于 2026-11-30；[文档](https://docs.maqpna.com)）。
- [ControlClaw](https://github.com/madarco/controlclaw) <!--s:madarco/controlclaw-->⭐ 5<!--/s--> — 面向 OpenClaw 智能体的出口防火墙与控制面板（AGPL-3.0）：把智能体的请求和 MCP 调用经由代理转发，应用站点规则和由 AI 模型判定的自然语言消息规则，把真实密码和 API 密钥保留在防火墙上并在转发时换入，使智能体只持有替身占位值，并让高风险操作等待人工审批。新防火墙默认放行并记录所有站点，需手动设为拦截；防护范围取决于模式（Docker 隔离最强，代理模式可被关闭或绕过）。较新（仓库创建于 2026 年 10 月），作者提交；未经独立测试。（来源核对于 2026-11-30）。
- [Clever](https://github.com/funky-eyes/clever) <!--s:funky-eyes/clever-->⭐ 1<!--/s--> — 可自托管的 Java AI 网关（许可为 Apache-2.0 AND Anti-996 1.0 草案），聚合上游多个 MCP 服务，让团队通过虚拟 MCP 服务将选定的 OpenAPI 操作、一元 gRPC 方法和 A2A 智能体发布为工具（下游仅支持 MCP 2026-07-28）。维护者提交；能力取自 2026-12-12 的[开发分支](https://github.com/funky-eyes/clever/blob/8915ef531f50c8958039d56c2d909edccee95b35/README.md#capabilities)，未经独立评估。
- [HivemindOS SuperAgent API](https://hivemindos.app/superagent-api/) — 托管工具网关：通过一个 MCP 连接（Streamable HTTP，OAuth 或 API key）或 REST API，让 Agent 使用记忆、网页数据、媒体、模型与托管等操作，按次从预付余额计费，密钥可设置权限范围与限额；公开端点可在执行前查看价格。闭源。**厂商提交，未经评估**。（[MCP 指南](https://hivemindos.app/superagent-api/docs/mcp)，核对于 2026-12-25）。
- [API.market MCP Gateway](https://api.market/mcp) — 基于 API 市场的托管 MCP 网关：一个 Streamable HTTP 端点（`https://api.market/api/mcp/gateway`，OAuth 或 API key），Agent 可按需发现并调用第三方与自营 API。多数 API 有免费档，付费使用按 API 套餐或按量付费钱包结算。托管服务闭源。**运营方提交，本清单未独立评测**。（[文档](https://api.market/mcp)，核对于 2026-12-25）。
- [AgentTaint](https://github.com/Marouane2005/AgentTaint) <!--s:Marouane2005/AgentTaint-->⭐ 4<!--/s--> — Apache-2.0 的 Python stdio MCP 代理：追踪每次工具调用中敏感参数（收件人、URL、路径、命令）的来源，由 Cedar 策略返回 ALLOW、CONFIRM 或 BLOCK；CONFIRM 会暂停调用，等待人工审批。仅支持 stdio（暂无 HTTP 传输）；研究版本，基准为合成数据；作者提交，未经独立测试。核心免费，另有面向团队的付费 Pro。（来源核对于 2026-12-28）。
- [MartLLM](https://martllm.com/docs/mcp) — 托管 Streamable HTTP MCP 网关（`https://api.martllm.com/mcp`，支持 OAuth 或 API Key；只读报价服务位于 `/mcp/public`），代理 MartLLM 多卖家文本与媒体生成市场：`quote` 在不实际生成的前提下返回报价与 `max_cost_usd`，调用消费工具时传入 `max_cost` 会拒绝可能超出上限的请求。闭源托管。**厂商提交，未经评估**；卖家容量、报价与预算拦截均为运营方说明，未经独立测试。（来源核对于 2026-12-28）。


## 🔧 更多按能力分（横切关注点）

*这些横跨上面按需求分的分区——路由智能、可观测、Kubernetes 基础设施，与你选的网关互补。*

### 🧠 智能路由与模型选择

*痛点："每条 prompt 都路由到能胜任的最便宜模型。"*

> 💸 **专门给编码 Agent（Claude Code / Codex / Cursor）选路由器？** 专题深挖把 claude-code-router、OmniRoute、9router、CLIProxyAPI、sub2api 按*机制*分层——自带 API key vs 自有订阅 OAuth vs 拼车账号池——附真实 ToS 条款与带日期的封号记录：[编码 Agent 省钱路由器对比（2026）：省多少 vs 封号风险](compare/coding-agent-routers-2026.zh-CN.md)。

> ⚠️ **网关最常见的故障不是路由，是翻译。** 纵观 2025–26 各家 issue 区，每个主流网关最大的 bug 类别都是**工具调用 / thinking 块 / 流式翻译损坏**：Portkey 评论最多的 issue（[#980](https://github.com/Portkey-AI/gateway/issues/980)，tool_use id 丢失）、OpenRouter AI-SDK 的 thinking 模式三度报修（[#245](https://github.com/OpenRouterTeam/ai-sdk-provider/issues/245)）、Claude Code 过 LiteLLM 报错（[#13373](https://github.com/BerriAI/litellm/issues/13373)）、过 new-api 报错（[#1854](https://github.com/QuantumNous/new-api/issues/1854)）——2025 年以来 **413 个 LiteLLM issue 提到 "claude code"**。"OpenAI 兼容"是个光谱，不是复选框（[LangChain 自己的兼容性 issue](https://github.com/langchain-ai/langchain/issues/34328)）。**我们实测过了**——把 Claude Code 指向 OpenAI 模型，[LiteLLM 与 Bifrost 都能干净翻译（3/3），Portkey OSS 不提供这条路](https://cuihuan.github.io/llm-gateway-bench/article.html?slug=does-your-gateway-break-claude-code)（且该 `/v1/messages` 传输路径跨版本会变，记得锁版本）。**上生产前仍建议拿你真实的 Agent（带工具调用 + 流式 + thinking）过一遍网关，别只测 hello-world。**

- [Not Diamond](https://www.notdiamond.ai) — SOTA 模型路由智能，OpenRouter Auto 的幕后引擎。
- [Martian](https://withmartian.com) — 模型路由商业先驱，与埃森哲合作。
- [Inworld Router](https://inworld.ai/router) — 一个 API 打通 200+ 模型，按查询复杂度实时路由，**0 加价**（直通定价）；另提供开源模型的一方实时推理。研究预览中。
- [RouteLLM](https://github.com/lm-sys/RouteLLM) <!--s:lm-sys/RouteLLM-->⭐ 5.8k<!--/s--> — LMSYS 开源路由框架（研究级；2024 年后停更，但仍是经典论文+代码）。
- [OpenRouter Auto](https://openrouter.ai) — 一个模型 ID（`openrouter/auto`）按 prompt 自动路由。
- [Unify](https://unify.ai) — 早期神经网络 LLM 路由（公司已转向 Agent 方向）。
- [Bifrost 自适应负载均衡](https://github.com/maximhq/bifrost) / [Cloudflare 动态路由](https://developers.cloudflare.com/ai-gateway/) — 网关内置的路由能力。
- [Claude Code Router](https://github.com/musistudio/claude-code-router) <!--s:musistudio/claude-code-router-->⭐ 38.8k<!--/s--> — 让 Claude Code（及其它 Agent CLI）按请求类型路由到任意模型/厂商——DeepSeek、Qwen、本地模型。
- [opencodex](https://github.com/lidge-jun/opencodex) <!--s:lidge-jun/opencodex-->⭐ 19.3k<!--/s--> — OpenAI Codex 与 Claude Code 的通用厂商代理（MIT）：把 Codex 的 Responses API 翻译到任意厂商（Claude、Gemini、Grok、DeepSeek、本地 Ollama），流式、工具调用、推理 token 与图像全程不丢——之于 Codex 相当于 Claude Code Router 之于 Claude Code。⚠️ 其 ChatGPT 账号池管理与 CLIProxyAPI 属同一厂商 ToS / 封号风险类别。
- [ClawRouter](https://github.com/BlockRunAI/ClawRouter) <!--s:BlockRunAI/ClawRouter-->⭐ 6.7k<!--/s--> — Agent 原生 LLM 路由（TypeScript，MIT），本地亚毫秒级在约 90 个对话模型间路由（实时目录共 124 个模型）；Agent 可通过 x402 用 USDC 按次付费、无需注册，也可使用信用卡充值的 API key。路由客户端开源——但其托管访问（免费层 + 加密货币或银行卡按量付费）属**转售访问**：请用 [canary_check.py](scripts/canary_check.py) 验证模型保真度，生产环境优先用自己的 key。（来源核对于 2026-12-28）。
- [weave-os/router](https://github.com/weave-os/router) <!--s:weave-os/router-->⭐ 6.5k<!--/s--> — 面向 Agent 系统的 Go 路由：在一个 OpenAI 兼容端点后 <50ms 把每个 prompt 路由到合适的模型，号称仅换端点即可省 40–70% 成本。
- [UncommonRoute](https://github.com/CommonstackAI/UncommonRoute) <!--s:CommonstackAI/UncommonRoute-->⭐ 705<!--/s--> — MIT 直插式 OpenAI 代理，按 prompt 难度路由；主打硬指标（约省 82% 成本、准确率 79.4%、通过率 93.4%），可接入 Claude Code / Cursor / Codex。
- [OrcaRouter Lite](https://www.orcarouter.ai) <!--s:Continuum-AI-Corp/OrcaRouter-Lite-->⭐ 4.6k<!--/s--> — Continuum AI 出品的 MIT 自托管单工作区路由（BYOK、OpenAI 兼容），提供托管升级路径；在 [RouterArena](https://github.com/RouteWorks/RouterArena) 榜单名列前茅。
- [RouterArena](https://github.com/RouteWorks/RouterArena) <!--s:RouteWorks/RouterArena-->⭐ 173<!--/s--> — 面向 LLM 路由器的开源评测框架 + 实时榜单（标准化数据集、成本/质量指标）——用数据来挑路由器，契合本清单的 benchmark 精神。
- [vLLM Semantic Router](https://github.com/vllm-project/semantic-router) <!--s:vllm-project/semantic-router-->⭐ 7k<!--/s--> — 按意图/复杂度为每条 prompt 选模型的"模型混合"路由器；vLLM 项目。
- [NVIDIA LLM Router](https://github.com/NVIDIA-AI-Blueprints/llm-router) <!--s:NVIDIA-AI-Blueprints/llm-router-->⭐ 364<!--/s--> — 基于 NIM 的蓝图，按任务与复杂度把每条 prompt 路由到最合适的模型。
- [LLMRouter](https://github.com/ulab-uiuc/LLMRouter) <!--s:ulab-uiuc/LLMRouter-->⭐ 3.1k<!--/s--> — 图/学习式成本-质量模型路由的研究框架。
- [Orq.ai](https://orq.ai) — 托管路由控制面：30+ 厂商 500+ 模型，带重试、兜底、缓存与治理（BYOK）。
- [NadirClaw](https://github.com/NadirRouter/NadirClaw) <!--s:NadirRouter/NadirClaw-->⭐ 667<!--/s--> — 自托管、OpenAI 兼容的路由器（Python）：简单 prompt 走便宜/本地模型、复杂的走高端，配训练过的级联校验器，省 40–70% API 成本。
- [ngrok AI Gateway](https://ngrok.com/docs/ai-gateway/overview) — 托管代理，路由到 OpenAI/Anthropic/Google 及本地 Ollama/vLLM/LM Studio，带自动兜底、密钥轮换与 CEL 流量策略（PII 脱敏）。
- [Infere](https://infere.com/documentation/getting-started/) — 托管的 Prompt 复杂度路由，可选平衡、成本优先或质量优先模式；预付费，运营方提交，**未经核实**（来源核对于 2026-10-22）。
- [PromptUnit](https://www.promptunit.ai) — 托管 BYOK 代理，提供 OpenAI 与 Anthropic 接入、按质量阈值的模型路由，以及可选的客户流量并行对比。**厂商提交，未经评估**；路由决策和节省费用未经独立测试。（来源核对于 2026-11-02；[文档](https://www.promptunit.ai/docs)）。
- [Nivana](https://nivana.one/docs/routing) — 托管自动模型路由器，按任务及难度分析请求，依文档所述的质量、成本和速度信号对模型池排序，并返回路由信息。模型自动选择，不由调用方指定。**厂商提交，未经评估**；排序质量与节省费用为运营方主张。（来源核对于 2026-11-02）。
- [Inferbase](https://inferbase.ai) — 托管网关，内置逐请求路由：一个 OpenAI 兼容 API（另提供 Responses 与 Anthropic Messages 端点），覆盖其托管模型目录、你自己的服务商密钥，以及你自己的 Azure OpenAI、AWS Bedrock 或 Google Vertex AI 账号。`model: "auto"` 会对每个请求分类，保留达到任务证据门槛的模型，按所选目标（成本、均衡、质量或延迟）排序，并随响应返回路由决策。**厂商提交，未经评估**；路由质量、节省费用与托管模型保真度为运营方主张，本清单未测试。（来源核对于 2026-11-30；[文档](https://inferbase.ai/docs/api/routing)）。
- [Fronset](https://fronset.ai) — 托管、OpenAI 兼容的流水线步骤任务 API：`model` 填任务名，每次调用由该任务上 LLM 评审打分达到其质量档位（最佳模型得分的一定比例）的最便宜模型执行；响应头返回作答的模型、厂商以及该次调用的成本。可用自有厂商密钥或预付额度；不支持流式输出、工具调用与多轮对话。按其定价页：未声明 token 加价，每月前 10,000 次调用之后按次收费，预付额度购买收 5.5% 手续费；免费方案会保留提示词并与其他客户汇总评分，且该服务不面向受欧盟或英国 GDPR 约束的个人数据。**厂商提交，未经评估**；质量评分为运营方主张，其自身路由说明页也指出评审本身是模型，且评分不会自动对照人工标注校准。（来源核对于 2026-12-02；[文档](https://fronset.ai/docs/quickstart/)；[路由原理](https://fronset.ai/how-routing-works/)；[定价](https://fronset.ai/pricing/)）。
- [Weflayr](https://weflayr.com) — OpenAI 兼容网关，依据在你自己流量上跑出的评测结果路由：在你的历史调用上重放候选模型，由 LLM 评审把每个回答与你当前模型的回答对比，再依据相似的已评测调用上的评审结论，按你设定的目标（质量最优、同等质量成本最低、同等成本质量最优）路由每次新调用。按其定价页：使用 Weflayr 推理密钥时，token 按厂商公开价格计费并从预付额度扣除；每次调用收取一笔平台费，为推理支出的 5%；使用自有厂商密钥且不经路由器时网关免费，平台费仅对经路由器的调用收取；评测运行使用 Weflayr 推理密钥，费用从预付额度扣除，同样收取 5%。路由需先完成评测，评测会重放已存储的消息内容，评审结论是相对于你当前模型的比较，而非绝对分数。**厂商提交，未经评估**；路由质量与节省费用为运营方主张。（来源核对于 2026-12-28；[评测](https://docs.weflayr.com/concepts/benchmarking)；[路由](https://docs.weflayr.com/concepts/routing)；[定价](https://weflayr.com/pricing/)）。
- [Clever](https://github.com/funky-eyes/clever/blob/8915ef531f50c8958039d56c2d909edccee95b35/docs/llm-registry.md#configure-routing-and-fallback-targets) <!--s:funky-eyes/clever-->⭐ 1<!--/s--> — 可自托管的 Java AI 网关（许可为 Apache-2.0 AND Anti-996 1.0 草案），支持对话请求的语义路由、按预估成本、延迟或负载选择供应商、按序故障切换、团队预算和 Token 配额，并提供 OpenAI 兼容对话与 Anthropic Messages 客户端接口。维护者提交；能力取自 2026-12-12 的开发分支，未经独立评估。
- [Atlara](https://atlara.ai) — 托管的 OpenAI 兼容网关，提供逐请求的 `model: "auto"` 路由、`routing_strategy` 参数与有序的 `models` 兜底列表（API 基址见 `cloud.atlara.ai/docs`）。**厂商提交，未经评估**；路由行为、节省幅度与模型保真度均为运营方主张，本次未做测试。（来源核对于 2026-12-22；[文档](https://cloud.atlara.ai/docs)，[模型](https://atlara.ai/models)）。

- [Cosvexa](https://cosvexa.ai/docs/api-reference) — 托管的 OpenAI 兼容 API（`https://cosvexa.ai/api/v1`），覆盖 GPT、Claude、Gemini、开源模型及其自有的 Cosvexa-1。`model: "cosvexa-auto"` 会为每个请求挑选模型（包括支持所需工具或 `response_format` 的模型），响应头 `x-cosvexa-model`、`x-cosvexa-routed-by`（`user` 或 `auto`）与 `x-cosvexa-data-policy` 分别给出作答模型、选择方式及其数据保留类别。从额度余额扣费（1 credit = $0.01）；免费密钥每天可提问 50 次 Cosvexa-1，验证邮箱后另有每天 10 次的指定轻量模型额度。**厂商提交，未经评估**；路由质量为运营方主张，本次未做测试。（来源核对于 2026-12-23；[API 参考](https://cosvexa.ai/docs/api-reference)，[定价](https://cosvexa.ai/pricing)）。
- [SentioGate](https://sentiogate.app) — 托管的 OpenAI 兼容 BYOK 路由器：请求使用调用方自己的厂商密钥、无 token 加价；`model: "auto"` 按请求自动选择模型并在失败时切换备用模型，附带长对话裁剪与响应缓存。**厂商提交，未经评估**；路由质量与兜底行为为运营方主张，本清单未做测试。（来源核对于 2026-12-27；[文档](https://sentiogate.app/docs)）。


### 💾 缓存过网关——钱的问题

_痛点："Anthropic/OpenAI 的缓存读取折扣约 90%——过一层路由之后还拿得到吗？而且它到底划不划算？"_

**经常拿不到，而且失败是无声的。** 这是生态里问得最多、答得最差的问题之一——用户反复发现折扣在中转途中消失：Zed 里经 OpenRouter `native_tokens_cached` 恒为 0（[zed#52576](https://github.com/zed-industries/zed/issues/52576)）、OpenRouter 官方 AI-SDK 的缓存选项失效（[ai-sdk-provider#35](https://github.com/OpenRouterTeam/ai-sdk-provider/issues/35)）、还有一长串"[缓存不生效](https://www.reddit.com/r/ChatGPTCoding/comments/1j4f45r/)"的帖子——有时其实生效了，只是路由不*回报*。生产尺度上，[仅 28% 的 LLM 调用有任何缓存命中，而系统提示词占输入 token 的 69%](https://www.datadoghq.com/state-of-ai-engineering/)——多数 AI 账单里最大的一笔没领的折扣。

**30 秒自测——别信感觉：** 同一个长系统提示词请求发两次，对比 usage 字段：

```
OpenAI 系：    usage.prompt_tokens_details.cached_tokens   第二次 > 0 吗？
Anthropic 系： usage.cache_read_input_tokens               第二次 > 0 吗？
```

第二次还是 0 = 你在付全价——换路由（直连厂商，或换成会透传 `cache_control` 的网关）再测。

**两种"缓存"，可以叠加：**
1. **厂商提示词缓存**（读取按基础输入价的 0.1× 计费，也就是**便宜九成**（中文习惯说「打一折」，不是「打九折」），但**写入要 1.25–2×**，所以只有命中率过了盈亏平衡点才划算，见[缓存经济学](docs/caching-economics.zh-CN.md)）——网关必须*透传*缓存头/参数并*回报* usage 字段。LiteLLM 支持 Anthropic `cache_control` 透传；任何网关都用上面的自测法验证。
2. **网关侧响应缓存**（精确或语义）——Kong、Bifrost、Zuplo、Cloudflare AI Gateway 用*自己的*缓存以 ~$0 服务重复/相似请求；与厂商缓存叠加。见[快速对比](#快速对比)缓存列。

### 📊 可观测与成本核算

*痛点："谁在哪个模型上花了多少钱？质量为什么降了？"*

> 🔎 **怎么评估一个网关的可观测性**（必备/加分/进阶分级，依据 OpenTelemetry GenAI 约定）：见 [BENCHMARKS → 第六部分](BENCHMARKS.zh-CN.md#第六部分--网关可观测性真正该看的因素)。想了解**研究全景——经典理论、奠基论文、各公司文章、标准与开放问题**：见[可观测性研究综述](docs/observability-landscape.zh-CN.md)。

- [Helicone](https://github.com/Helicone/helicone) <!--s:Helicone/helicone-->⭐ 6.3k<!--/s--> — 日志、成本、会话、Prompt 实验；一行代码接入。
- [TensorZero](https://github.com/tensorzero/tensorzero) <!--s:tensorzero/tensorzero-->⭐ 11.7k<!--/s--> — ⚠️ **2026 年 6 月已归档**（仓库只读，Apache-2.0 代码与社区分支尚存）。网关+可观测+评测一体（Rust），数据留在你自己的 ClickHouse。
- [Portkey](https://portkey.ai) — 基于其开源网关的完整 LLMOps：链路追踪、预算、Prompt 管理。
- [vLLora（原 LangDB）](https://github.com/vllora/vllora) <!--s:vllora/vllora-->⭐ 810<!--/s--> — LangDB 团队的 Agent 调试与可观测工具。
- [Braintrust Proxy](https://github.com/braintrustdata/braintrust-proxy) <!--s:braintrustdata/braintrust-proxy-->⭐ 415<!--/s--> — 带缓存的代理，与 Braintrust 评测打通。
- [MLflow AI Gateway](https://github.com/mlflow/mlflow) <!--s:mlflow/mlflow-->⭐ 30.9k<!--/s--> — MLflow 平台内的统一端点与治理组件。
- [Respan](https://www.respan.ai/ai-gateway)（原 Keywords AI）— 一个端点接入 250+ 模型，带路由/兜底/缓存，外加内置可观测与 evals。
- [claude-tap](https://github.com/liaohch3/claude-tap) <!--s:liaohch3/claude-tap-->⭐ 3.4k<!--/s--> — MIT 的本地拦截代理 + 链路查看器,覆盖编码 Agent 流量（Claude Code、Codex CLI、Gemini CLI、Cursor CLI、OpenCode、Kimi、Pi、Hermes）:看清 agent 实际发出的请求、响应与工具调用。比 ccglass 覆盖的 agent 更广,定位偏排障而非记账。
- [ccglass](https://github.com/jianshuo/ccglass) <!--s:jianshuo/ccglass-->⭐ 1k<!--/s--> — 本地代理 + Web 仪表盘（MIT），让你看清编码 Agent（Claude Code、Codex、Kimi）到底发了什么给模型。
- [OrcaReplay](https://github.com/Continuum-AI-Corp/OrcaReplay) <!--s:Continuum-AI-Corp/OrcaReplay-->⭐ 1.3k<!--/s--> — Apache-2.0 本地代理，逐字节保存原始请求与响应，因此和上面两个"查看器"不同,它能**把录制回放出去**:同一次 Agent 运行可以重新执行而不调用任何厂商、不花一分钱,也可以从任意检查点分叉到别的模型上继续,以校验命令的退出码作为判定。对本节那个痛点——"质量为什么下降了"——它的回答方式是把同一份活重跑一遍,而不是事后画图。其 README 自己标注的边界:`egress=blocked` 只拦模型厂商出口,录制到的工具调用仍会真实执行,所以它不是沙箱。
- [Spendline](https://www.spendline.ai) — 托管 BYOK 代理，按客户与工作流归集模型费用，在上游调用前检查预算并提供账单核对。公开接入指南要求修改客户端地址并添加归属请求头。**厂商提交，未经评测**；首页示例为样例数据。（[来源](https://www.spendline.ai/integrate.md)，核对于 2026-10-22）。
- [Vessel](https://github.com/spenceclark/Vessel) <!--s:spenceclark/Vessel-->⭐ 8<!--/s--> - MIT 许可的本地反向代理（单个 C#/.NET 可执行文件），逐字节转发 Ollama、OpenAI 兼容和 Anthropic 流量，并将每个请求和响应存入本地 SQLite，支持搜索、跨模型重放和并排对比。 以上为项目方文档所述，本清单未独立评测。（来源核对于 2026-10-22）。
- [ABTO](https://abto.app/en/) — 托管的 OpenAI 兼容网关（OpenAI、Anthropic、Gemini、DeepSeek、Kimi），按设备 ID 把终端用户固定分配到不同的模型/Prompt 选项，并按功能将每次调用成本与下游产品事件（注册、付费、留存）对照展示；厂商 API Key 随请求透传，不写入调用日志。 以上为项目方文档所述，本清单未独立评测。（来源核对于 2026-10-22）。
- [BytesBrains Cruise](https://bytesbrains.com/cruise) — 托管的 OpenAI 兼容网关：项目达到支出上限后拒绝调用（返回 `429` 并注明项目），并通过 `x-cruise-*` 响应头返回每次请求的 lane、模型和预算状态。 以上为项目方文档所述，本清单未独立评测。（来源核对于 2026-10-22）。
- [TapVow](https://github.com/theluckystrike/tapvow) <!--s:theluckystrike/tapvow-->⭐ 0<!--/s--> — 本地 Node.js 网关（MIT），支持 OpenAI Chat Completions 与 Anthropic Messages，提供逐 Agent 虚拟密钥、签名预算、预估费用准入及签名支出账本。早期项目；静态价格与厂商报告用量可能偏离最终账单，不支持 OpenAI Responses/Codex。来源核对于 2026-11-02，未做独立运行验证。
- [Zooway](https://zooway-dev.github.io/zooway/demo/control/) <!--s:zooway-dev/zooway-->⭐ 13<!--/s--> — 自托管网关（Apache-2.0，Kotlin），其计费账本同时承担可观测：同一 `X-Request-Id` 下，每次上游尝试的成本都与该笔客户计费并列记录，可逐请求核对故障切换与断连，另有模态计费、毛利分析及内置 JVM/PostgreSQL 监控，无需外接监控栈。运营方提交；对账与监控能力依据文档，未经独立测试。（来源核对于 2026-12-26；[容量基准页](https://zooway-dev.github.io/zooway/benchmarks.html)）。


### 🚢 Kubernetes 原生与推理基础设施

*痛点："集群内路由到自托管模型（vLLM/Ollama），还要懂 GPU。"*

- [Gateway API Inference Extension](https://github.com/kubernetes-sigs/gateway-api-inference-extension) <!--s:kubernetes-sigs/gateway-api-inference-extension-->⭐ 822<!--/s--> — Kubernetes 推理感知路由标准。
- [AIBrix](https://github.com/vllm-project/aibrix) <!--s:vllm-project/aibrix-->⭐ 5.3k<!--/s--> — vLLM on K8s 的低成本控制面（字节跳动发起）。
- [llm-d](https://github.com/llm-d/llm-d) <!--s:llm-d/llm-d-->⭐ 5.6k<!--/s--> — K8s 原生分布式推理服务（红帽/谷歌/IBM 背书）。
- [Higress](https://github.com/higress-group/higress) <!--s:higress-group/higress-->⭐ 10.1k<!--/s--> / [Kong](https://github.com/Kong/kong) <!--s:Kong/kong-->⭐ 44.6k<!--/s--> / [Envoy AI Gateway](https://github.com/envoyproxy/ai-gateway) <!--s:theagentrouter/agent-router-->⭐ 2.6k<!--/s--> — 均已实现 inference-extension 式路由。
- [Traefik Hub AI Gateway](https://traefik.io) — Traefik 商业运行时内的 LLM 路由/安全。
- [Inference Gateway](https://github.com/inference-gateway/inference-gateway) <!--s:inference-gateway/inference-gateway-->⭐ 213<!--/s--> — 统一云端 + 本地（Ollama）模型的小型云原生网关。
- [Olla](https://github.com/thushan/olla) <!--s:thushan/olla-->⭐ 364<!--/s--> — 轻量级 Go 代理与负载均衡，在多个推理后端（Ollama、vLLM、LM Studio、OpenAI 兼容）间做智能路由与自动兜底。
- [KServe](https://github.com/kserve/kserve) <!--s:kserve/kserve-->⭐ 6.4k<!--/s--> — K8s 上的标准模型推理平台；LLM 服务带推理网关 / OpenAI 兼容运行时。
- [GPUStack](https://github.com/gpustack/gpustack) <!--s:gpustack/gpustack-->⭐ 6.3k<!--/s--> — 管理 GPU 集群并把 LLM 服务收口到一个 OpenAI 兼容端点。
- [vLLM Production Stack](https://github.com/vllm-project/production-stack) <!--s:vllm-project/production-stack-->⭐ 2.8k<!--/s--> — 规模化部署 vLLM 的参考 K8s 栈，带 KV 缓存感知的路由层。
- [NVIDIA Dynamo](https://github.com/ai-dynamo/dynamo) <!--s:ai-dynamo/dynamo-->⭐ 8.8k<!--/s--> — NVIDIA 数据中心级分布式推理框架，其 Endpoint Picker（EPP）插件对接 Gateway API Inference Extension，在网关层对 vLLM/SGLang/TensorRT-LLM 后端做 KV 缓存感知、LLM 感知的请求路由。
- [llmaz](https://github.com/InftyAI/llmaz) <!--s:InftyAI/llmaz-->⭐ 312<!--/s--> — K8s 原生推理平台，统一管理异构后端（vLLM、SGLang、TGI、llama.cpp、TensorRT-LLM），带基于 Envoy AI Gateway 的模型路由与 token 限流、Gateway-API 推理池路由，以及 LLM 指标 HPA 与 Karpenter 自动扩缩。维护中但节奏较慢（仍为 v0.1.x）。

### 🖥️ 本地桌面网关

- [KeyKing](https://github.com/Malaybhai11/keyking) <!--s:Malaybhai11/keyking-->⭐ 103<!--/s--> — 采用 MIT 许可的桌面网关，将供应商密钥存储在本地加密保险库中（AES-256-GCM + PBKDF2-HMAC-SHA256），为 Claude Code、Codex 和兼容 OpenAI 的客户端提供路由，并按优先级进行故障转移。**Own-account 路由保留供应商 ToS/账号封禁警告**。
- [OSW（原 One Switch）](https://github.com/yinxulai/osw) <!--s:yinxulai/osw-->⭐ 201<!--/s--> — 本地桌面网关，将已有密钥的 OpenAI / Anthropic 兼容渠道统一接入，支持优先级故障转移、请求日志和重写规则。**源码可见，采用 PolyForm Noncommercial 1.0.0，非 OSI 开源**；商业使用需另行授权。（来源核对于 2026-10-22）。
- [SeasAGI](https://github.com/SeasX/SeasAGI) <!--s:SeasX/SeasAGI-->⭐ 149<!--/s--> — Go 编写的本地桌面客户端 + 开放核心服务端 LLM 网关（客户端 GPL-3.0，服务端 AGPL-3.0），统一管理多个服务商渠道，提供路由、会话粘性、成本统计与全链路可观测，API 密钥存放在本地钥匙串。维护者提交；能力依据源码文档，未经独立运行测试。（来源核对于 2026-12-27）。

## 快速对比

星数每日自动刷新。✅ 内置 · ➕ 插件/付费版 · ❌ 不支持 · **未注明** = 项目自己的文档没写。

| 项目                                                                     | 类型                    | 星数                                             | 协议         | 多厂商                         | 故障转移/负载均衡 | 缓存           | 护栏    | 成本核算   | Web 管理界面       | 本地模型（Ollama） |
| ---------------------------------------------------------------------- | --------------------- | ---------------------------------------------- | ---------- | --------------------------- | --------- | ------------ | ----- | ------ | -------------- | ------------ |
| [LiteLLM](https://github.com/BerriAI/litellm)                          | 开源代理 + SDK            | <!--s:BerriAI/litellm-->⭐ 66.4k<!--/s-->       | MIT¹       | ✅ 100+                      | ✅         | ✅            | ✅     | ✅      | ✅ 需数据库         | ✅            |
| [new-api](https://github.com/QuantumNous/new-api)                      | 开源中转/计费               | <!--s:QuantumNous/new-api-->⭐ 54.4k<!--/s-->   | AGPL-3.0   | ✅                           | ✅         | ➕            | ➕     | ✅      | ✅              | 未注明          |
| [one-api](https://github.com/songquanpeng/one-api)                     | 开源中转/计费               | <!--s:songquanpeng/one-api-->⭐ 37.6k<!--/s-->  | MIT        | ✅                           | ✅         | ❌            | ❌     | ✅      | ✅              | ✅            |
| [Kong AI Gateway](https://github.com/Kong/kong)                        | 开源 API 网关             | <!--s:Kong/kong-->⭐ 44.6k<!--/s-->             | Apache-2.0 | ✅                           | ✅         | 💰 语义缓存（企业版） | ✅     | ✅      | ✅ Kong Manager | ✅            |
| [Apache APISIX](https://github.com/apache/apisix)                      | 开源 API 网关             | <!--s:apache/apisix-->⭐ 17.5k<!--/s-->         | Apache-2.0 | ✅                           | ✅         | ➕            | ➕     | ➕      | ➕ 独立 Dashboard | ➕ OpenAI 兼容  |
| [Portkey Gateway](https://github.com/Portkey-AI/gateway)               | 开源网关 + SaaS           | <!--s:Portkey-AI/gateway-->⭐ 13.6k<!--/s-->    | MIT        | ✅ 1600+                     | ✅         | ✅            | ✅ 50+ | ➕ SaaS | ✅ 日志控制台        | ✅            |
| [TensorZero](https://github.com/tensorzero/tensorzero)                 | 开源 LLMOps · ⚠️ 已归档'26 | <!--s:tensorzero/tensorzero-->⭐ 11.7k<!--/s--> | Apache-2.0 | ✅                           | ✅         | ✅            | ➕     | ✅      | ✅              | ✅ OpenAI 兼容  |
| [Higress](https://github.com/higress-group/higress)                    | 开源 AI 原生网关            | <!--s:higress-group/higress-->⭐ 10.1k<!--/s-->  | Apache-2.0 | ✅                           | ✅         | ✅            | ✅     | ✅      | ✅ 控制台          | ✅            |
| [GPT-Load](https://github.com/tbphp/gpt-load)                          | 开源密钥池代理               | <!--s:tbphp/gpt-load-->⭐ 7.3k<!--/s-->         | MIT        | ✅                           | ✅ 密钥轮询    | ❌            | ❌     | ➕      | ✅              | 未注明          |
| [Bifrost](https://github.com/maximhq/bifrost)                          | 开源网关（Go）              | <!--s:maximhq/bifrost-->⭐ 10.8k<!--/s-->        | Apache-2.0 | ✅                           | ✅ 自适应     | ✅            | ✅     | ✅      | ✅              | ✅            |
| [Helicone](https://github.com/Helicone/helicone)                       | 开源可观测 + 网关            | <!--s:Helicone/helicone-->⭐ 6.3k<!--/s-->      | Apache-2.0 | ✅                           | ✅         | ✅            | ➕     | ✅      | ✅              | ➕ SDK 记录     |
| [Envoy AI Gateway](https://github.com/envoyproxy/ai-gateway)           | 开源 K8s 网关             | <!--s:theagentrouter/agent-router-->⭐ 2.6k<!--/s-->    | Apache-2.0 | ✅                           | ✅         | ➕            | ➕     | ✅      | ❌              | ➕ OpenAI 格式  |
| [OpenRouter](https://openrouter.ai)                                    | SaaS 模型市场             | —                                              | 商业         | ✅ <!--omc-->~480<!--/omc--> | ✅         | ✅            | ➕     | ✅      | ✅              | ❌            |
| [Vercel AI Gateway](https://vercel.com/ai-gateway)                     | SaaS（0 加价）            | —                                              | 商业         | ✅ 数百                        | ✅         | ❌            | ❌     | ✅      | ✅              | ❌            |
| [Cloudflare AI Gateway](https://developers.cloudflare.com/ai-gateway/) | SaaS 控制面              | —                                              | 商业（免费档）    | ✅                           | ✅ 动态路由    | ✅            | ✅     | ✅ 预算   | ✅              | 未注明          |

¹ LiteLLM 核心为 MIT，仓库内含单独授权的企业版目录。

💰 = 仅企业版/付费档 · **部署重量**（自托管各行，均出自各自的部署文档——家用服务器上这往往是决定性因素）：单进程 + SQLite/配置文件即可——**Bifrost**（npx 或 Docker，零配置起步）、**GPT-Load**、**new-api**、**one-api**（默认 SQLite；可选 MySQL/Postgres）、**Portkey OSS**（Node/npx）；需要外部组件——**LiteLLM**（虚拟 Key/预算/管理界面需 Postgres）、**Kong**（Postgres，或 DB-less 声明式配置）、**APISIX**（etcd，或 standalone YAML 模式）、**TensorZero**（ClickHouse）、**Helicone**（All-in-one Docker 镜像，内含 Postgres + ClickHouse + MinIO）、**Higress**（Docker Compose 或 K8s）。「本地模型（Ollama）」= 项目自己的文档明确写了 Ollama（或如注明，走通用 OpenAI 兼容/自托管后端路径）。

> 📂 **浏览原始数据**（机器可读，CC0）：[模型与价格 JSON](data/models.json) · [成本表 CSV](data/cost_table.csv) · [网关评分卡 CSV](data/gateways_scorecard.csv)。每个成本数字都由[带单测的脚本](scripts/cost_calc.py)从这些数据重新生成。

<p align="center">
  <img src="assets/landscape.zh-CN.png" alt="AI 网关全景图：9 大类 325+ 网关——托管聚合（OpenRouter、Vercel、Cloudflare、AIMLAPI、Novita）、自托管开源（LiteLLM、Portkey、Bifrost、Plano）、企业 & API 网关（Kong、APISIX、Envoy、Tyk、Gravitee、KrakenD）、原厂云（Bedrock、Azure、Vertex、Databricks）、国内生态（new-api、one-api、Higress、GPT-Load、VoAPI）、智能路由（Not Diamond、Martian、RouteLLM、Claude Code Router、NVIDIA LLM Router）、可观测（Helicone、MLflow、Respan）、MCP & Agent（agentgateway、Lunar.dev、IBM ContextForge、MetaMCP、Pomerium）、K8s & 推理（KServe、GPUStack、llm-d、AIBrix）。" width="900">
</p>

> _全景速览 —— 按你的需求浏览下面的分区。_

## 诉求速查表

网关被买单，本质上是为了**九件不同的事**。找到你的那件，直达证据：

| 你的诉求                              | 它回答的问题                                         | 去哪看                                                                                                                            |
| --------------------------------- | ---------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------ |
| 🔀 **路由与故障转移**                    | "一家厂商挂了——我的应用挂了吗？"                             | [快速对比](#快速对比) · [智能路由](#-智能路由与模型选择)                                                                                            |
| 💰 **成本控制**                       | "谁能花多少钱，花到哪里会被拦住？"                             | [性价比优先](#-性价比优先) · [成本表](BENCHMARKS.zh-CN.md) · [计算器](https://cuihuan.github.io/awesome-ai-gateway/cost-calculator.html) |
| 📊 **可观测性**                       | "哪个 key、哪个模型、哪条 prompt——质量为什么掉了？"              | [可观测章节](#-可观测与成本核算) · [该测什么](BENCHMARKS.zh-CN.md) · [研究综述](docs/observability-landscape.zh-CN.md)                              |
| 🛡️ **安全与合规**                     | "能向审计员证明 prompt 都去了哪里吗？"                       | [企业合规](#-企业合规) · [评分卡](BENCHMARKS.zh-CN.md)                                                                                    |
| 📦 **供应链可信**                      | "网关本身跑起来安全吗？"                                  | [🔐 供应链矩阵](#-供应链安全谁给发布签名谁真被打穿过)（谁签名、谁被打穿过）                                                                                     |
| ⚡ **缓存与限流**                       | "别为同一个答案付两次钱；扛住 429"                           | [快速对比](#快速对比) 缓存列                                                                                                              |
| 🏠 **单机本地模型**（Ollama / LM Studio） | "家用服务器上一个代理，前置 OpenAI + Anthropic + 本地 Ollama" | [快速对比](#快速对比)的**本地模型（Ollama）**列——如 LiteLLM、Bifrost、one-api——另见 [Manifest](#-自托管开源) 与 [Olla](#-kubernetes-原生与推理基础设施)            |
| ☸️ **K8s / GPU 集群**               | "把请求路由到集群里的 vLLM/Ollama，感知 GPU"                | [Kubernetes 原生与推理基础设施](#-kubernetes-原生与推理基础设施)                                                                                 |
| 🤖 **Agent 与 MCP 治理**             | "我的 Agent 在调工具——谁在看这些流量？"                      | [MCP 与 Agent 网关](#-mcp-与-agent-网关)                                                                                             |
| 🔍 **模型保真 / 中转可信**                | "我拿到的真是我付钱买的那个模型吗？"                            | [canary_check.py](scripts/canary_check.py) · [观察名单](#社区中转避雷观察名单)                                                               |

> **每件事有多普遍？有调研背书。** 据 [Amplify Partners《2026 AI 工程报告》](https://www.amplifypartners.com/blog-posts/the-2026-ai-engineering-report)（联合 Notion 与 Vercel，调研 1,000+ 工程师）：**87% 的人在同时使用多个模型**——多模型路由已是默认架构而非边缘场景（44% 按任务类型路由、11% 按成本路由）。**75% 的人因为成本在调整 AI 的使用力度**（40% 表示成本_经常_左右野心），且**成本是生产环境第二大被监控指标**（仅次于质量）——这正是[可观测维度](BENCHMARKS.zh-CN.md)以「按 key 归集成本」为核心的原因。**89% 跑 Agent 的团队已给出写权限**而护栏仍然原始——这就是 [Agent/MCP 治理](#-mcp-与-agent-网关)的必要性。还有一个值得读两遍的数字：只有 **20%** 的人把可靠性放进选型前三——但同行评审的状态页测量显示，OpenAI 与 Anthropic 的 API **约每 2 天故障一次**（中位 MTBF 1.99 / 2.09 天）、中位恢复约 1 小时，且仅 6.15% 的事故有复盘（[ICPE 2025](https://arxiv.org/abs/2501.12469)）；生产流量里，仅限流一项就占了 **LLM 错误的约 ⅓**（[Datadog，2026-03](https://www.datadoghq.com/state-of-ai-engineering/)）。工程师系统性低估故障转移，直到 [2026 年 6 月 Fable 5 下线事件](#-行业动态)让单厂商架构停摆三周。多厂商路由是便宜的保险，_恰恰因为_它被低估了。

## 如何安全选型

**先把网关的信任级别和你数据的敏感度对上**——这一刀基本决定了后面大部分：

| 你的数据                                | 走这个                                                            | 别                                                |
| ----------------------------------- | -------------------------------------------------------------- | ------------------------------------------------ |
| 🔴 **机密 / 受监管**（PII、医疗、财务、源码、密钥）    | 原厂**直连 + ZDR**（Azure / Bedrock / Vertex），或**自托管在你自己 VPC** 里的网关 | …走*任何*第三方中转——没得商量                                |
| 🟡 **内部 / 业务**                      | 合规托管（Cloudflare、Vercel、Portkey）**或**自托管（LiteLLM、Bifrost）       | …用没核验过的中转；要书面 ZDR                                |
| 🟢 **不重要 / 公开 / 一次性**（demo、公开抓取的文本） | 便宜的赢——这种场景下用灰产中转甚至*经济上合理*                                      | …不做 [canary 验真](#如何安全选型) 就用：在你证明之前，默认它在换模型 + 收数据 |

> 错误是对所有流量用同一个信任档。敏感 prompt 走 $0.50/M 的中转，就是密钥泄露的方式；一次性 prompt 走 FedRAMP 端点，就是多付 100× 的方式。**按数据匹配档位。**

然后，不管你在哪一档：

1. **看加价。** 模型市场收 0–6% 不等——量大时，自托管或 0 加价网关（Vercel、Helicone 云版）很快回本。
2. **验模型真伪（canary 对比测试）。** 部分中转会偷偷降智或量化——而且量化差异在主流基础设施上就是常态：OpenRouter 官方文档列出同一个开源权重模型可能被厂商以**八档量化（int4 → fp32）**提供（`quantizations` 过滤器因此存在）；Moonshot 官方的 [K2-Vendor-Verifier](https://github.com/MoonshotAI/K2-Vendor-Verifier) 实测*同一个* K2 模型的工具调用 schema 准确率，从**官方 API 的 100% 到第三方托管的约 83%** 不等。把固定的"canary"prompt——一道已知高难推理题 + 一个 tokenizer/指纹探针——同时走网关*和*官方直连，再**对比（diff）输出**——[`scripts/canary_check.py`](scripts/canary_check.py) 帮你自动跑完并给判定（可附进[避雷举报](https://github.com/cuihuan/awesome-ai-gateway/issues/new?template=report-relay.yml)）。2026 年研究发现约 45.8% 的指纹测试（分母是测试次数，不是中转家数）出现模型身份不符（[arXiv:2603.01919](https://arxiv.org/abs/2603.01919)）。社区监测站 [apiranking.com](https://apiranking.com) 与 [rate.linux.do](https://rate.linux.do)（需浏览器打开）追踪中转的真伪与稳定性——不得不甄别时可作*信号*，但**列在那里不等于背书，本清单一个都不收录。**
3. **盯数据流向。** 所有网关都看得到你的 prompt。敏感数据：自托管，或拿到书面零数据保留（ZDR）承诺。
4. **嵌入前查协议。** new-api 是 AGPL-3.0；LiteLLM 含企业授权目录；"open core" ≠ 全部免费。
5. **看项目健康度。** 星数 ≠ 维护。看最近 release 日期——几个曾经热门的网关（BricksLLM、Glide、RouteLLM）实际已停更，本清单都打了标。星数还可能是买的：新出现的「router/proxy 2026」类新仓库越来越多呈现刷星模式，信 GitHub 按星排序的搜索结果之前，先对照仓库创建日期与星数增长曲线（以及 issue/fork 活跃度）。
6. **先做"毛利下限检查"——30 秒，而且它是预测性最强的单一指标。** 用中转的每 token 价格除以厂商同款模型的官网挂牌价。转售方拿货价接近挂牌价、还要留毛利，所以这个比值直接告诉你面对的是什么：**0.85–1.0** 是正常转售毛利，不需要解释；**0.5–0.85** 该要一个解释；**低于约 0.3 通常不存在诚实的解释**——前沿模型 API 的任何量级协议都折不到这个价。跌破下限，说明钱来自价目表没写的地方：被滥用的试用额度、被盗的账号、订阅套餐套利，或者就是你没点的那个更便宜的模型。关键在于，**合规**的低价总会附带一个明说的机制，本列表里就有现成的样子：自己托管开源权重而不转售（Gonka Broker），或者把补贴和补贴的理由讲清楚（TierUp 公开自述的 PMF 前补贴定价）。**没有机制说明 + 价格跌破下限 + 未披露运营主体 = 直接放弃，文档做得多漂亮都一样。** 这正是我们审提交时用的那把尺子，你自己量一遍会得到和我们一样的结论。
7. **远离灰产中转**（逆向接口、盗刷额度转售）。除封号风险外，2026 年研究还抓到中转投放被投毒的模型、窃取预埋密钥（[*Your Agent Is Mine*](https://arxiv.org/abs/2604.08407)）——而且最显眼的中转"榜单"往往是付费稿或带返利链接。封号和数据泄露的风险在你，不在它。**抓到哪家在换模型、收数据、或卷款跑路？[带证据来举报](https://github.com/cuihuan/awesome-ai-gateway/issues/new?template=report-relay.yml)——我们一起把社区避雷板建起来。**
8. **当心 2026 年的新钓法："无限量"套餐暗中限速。** 套路话术已经升级——从假中转变成_官方但便宜的订阅套餐_，被悄悄限速到没法用："实际上确实无限量，因为慢到你根本花不完额度……按量付费的 API 比订阅快几个数量级"（[r/ClaudeCode 谈 Z.ai GLM 编码套餐](https://www.reddit.com/r/ClaudeCode/comments/1qijtjx/)，[另一帖](https://www.reddit.com/r/ClaudeCode/comments/1q3sssl/)印证）。买任何包月套餐前：拿它的_吞吐_对比同厂商按量付费 API——差 10 倍速度就是信号。
9. **把网关本身当作供应链来审。** 它看得到你的每条 prompt、拿着你所有厂商密钥，所以它自己的安全水位就是选型标准：**2026 年 3 月** LiteLLM 的 PyPI 发布 v1.82.7/.8 因 CI token 失窃被植入后门（约 3 小时下架）；**2026 年 10 月** 其发布流水线再度被攻陷（v1.107.0，PyPI 上约 2 小时）；**2026 年 6 月** 一条 LiteLLM RCE 利用链（[CVE-2026-42271](https://labs.cloudsecurityalliance.org/research/csa-research-note-litellm-cve-2026-42271-ai-gateway-exploita/)）进入 CISA KEV 名录——一个季度内、在部署量最大的开源网关上，出现两种完全不同的失效模式。**而 2026 年 8 月微软把同一条 CVE 串联对应到了一次真实的在攻活动**——目标是 AI 网关这一整类系统（LiteLLM、一个 RAGFlow 部署、Kestra），目的是窃取厂商凭据、驻留、转卖算力——所以这已经是观测到的攻击模式，不是假设。实操卫生：**锁定精确版本**（别用 `latest`）、盯项目安全公告 + KEV、控制面快速打补丁、管理后台不暴露公网，接第三方中转前先用 api-relay-audit（收录于「测试与审计网关」）这类审计工具过一遍（检查 prompt 注入、模型偷换、工具调用改写、SSE 异常）。逐网关的姿态——谁给发布签名、谁发 SBOM、谁真被打穿过——见下方[供应链矩阵](#-供应链安全谁给发布签名谁真被打穿过)。

### 🔒 谁看得到你的 prompt？—— 数据留存矩阵

_第一大信任问题，而全网没有一份中立的跨厂商答案。这里有一份，全部来自一手来源（[机器可读](data/data_retention.json)，<!--rvd-->2026-12-27<!--/rvd--> 核验）。自托管网关不列——数据面你自己掌控。_

| 托管网关                                                                                         | 默认记录正文        | ZDR / 无日志                                                  | 训练你的 prompt                               | 默认留存                                    |
| -------------------------------------------------------------------------------------------- | ------------- | ---------------------------------------------------------- | ----------------------------------------- | --------------------------------------- |
| [Vercel AI Gateway](https://vercel.com/docs/ai-gateway/security-and-compliance/zdr) | ❌ 否 | ⚠️ 拆开看：自身层 ✅ 免费默认；**上游** ZDR 与 Audited ZDR（Standard/Strict）需主动开启：单次免费，团队级 $0.10/千次请求（付费/Token Pass） | ❌ 否（自身）；上游需开过滤（BYOK 请求不强制） | 自身层 0 天；Claude Fable 模型 30 天（无 ZDR 厂商） |
| [Eden AI](https://www.edenai.co/privacy) | ❌ 否 | ✅ **默认**（自身层） | ❌ 否（自身） | 默认不落盘；异步结果 7 天 |
| [Requesty](https://www.requesty.ai/security) | ⚠️ **文档冲突**（2026-08-14 条款：默认开；2026-12-18 安全页/文档：默认关） | ⚠️ 条款要求书面申请；2026-12-18 文档提供合规页两个单向自助 ZDR 开关 | ❌ 付费套餐不训练；⚠️ 免费套餐：「Training Permitted Models」（自身）；上游需开 | 开日志则 30 天（法兰克福，备份另 +35 天）· 关闭则 0 天 |
| [OpenRouter](https://openrouter.ai/privacy) | ❌ 否 | ✅ 可选开（`zdr:true`，全局/按模型组/单请求）；⚠️ 自助账户默认允许「Safety Retention」端点，除非选 ZDR-only | ❌ 否（自身）；⚠️ **取决于上游**（免费/付费为两套隐私设置，务必逐一确认） | 0 天，除非开日志；Files API 保留至删除；被 CSAM 筛查标记的内容可能被留存 |
| [Cloudflare AI Gateway](https://developers.cloudflare.com/ai-gateway/observability/logging/) | ✅ **是** | ⚠️ 可选开，**仅限 Unified Billing 流量**；不控制网关日志 | ❌ 否（Trust Hub：不用客户数据训练公开大模型/生成式 AI） | 免费与付费均为 7 天（2026-12-01 可观测计费切换起，覆盖 2026-09-24 后新网关）· 旧网关直到手动删除 |
| [Portkey（云）](https://portkey.ai/docs/introduction/what-is-portkey) | ✅ **是** | ⚠️ 单请求 `x-portkey-debug:false`；组织级仅指标模式属企业版 | ❔ 未说明（已核验隐私政策/条款/DPA 全文均未提及） | Dev 3 天 · Pro 30 天 |
| [Helicone（云）](https://docs.helicone.ai/features/advanced-usage/omit-logs)                    | ✅ **是**（日志代理） | ⚠️ 仅 omit 头，无品牌 ZDR                                        | ❔ 未说明（2023-24 法律文件未涉及）                    | 免费 7 天 · Pro 1 月 · Team 3 月 · 企业版**永久** |
| [Martian](https://withmartian.com/terms-of-service)                                          | ❔ 未说明         | ❌ **未说明**                                                  | 🔴 **是——按 ToS**（授权用你的 Input Data 训练其模型）   | 未说明                                     |

| 原厂云                                                                                                              | 默认记录正文                                                      | ZDR                                               | 训练你的 prompt                    | 默认留存                                                             |
| ---------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------- | ------------------------------------------------- | ------------------------------ | ---------------------------------------------------------------- |
| [AWS Bedrock](https://docs.aws.amazon.com/bedrock/latest/userguide/data-retention.html) | ⚠️ **取决于模型**——默认 `inherit`，并非零留存 | ⚠️ 可配置（`data_retention_mode: none`）；`aws_review` 模型（Claude Fable/Opus 5.6/CVP）需审批；支持 OpenAI ZDR/PSP 预览（GPT-6 Cyber 除外） | ❌ 否（厂商拿不到内容） | 仅在你设置且获准 `none` 时为 0 天；`aws_review` 与 GPT-6 Cyber 模型 30 天 |
| [Azure OpenAI](https://learn.microsoft.com/en-us/azure/foundry/responsible-ai/openai/data-privacy) | ⚙️ 仅人工复核标记内容 | ⚠️ 需审批（Limited Access 申请）；⚠️ **2027-01-15** 起发布的新模型将不再支持（2026-12-15 文档更新） | ❌ 否 | 有条件（⚠️ 旧的"30 天"表述已于 2025-10 移除） |
| [Google Vertex AI](https://docs.cloud.google.com/gemini/platform/resources/zero-data-retention) | ⚙️ 可配置——⚠️ 分界在**合同**：GCP 服务条款客户在范围内，Master Agreement 客户默认豁免 | ⚠️ 需申请/企业版——⚠️ 对 Frontier 与「Advanced AI」模型**被覆盖**（30 天日志） | ❌ 否 | 滥用日志 90 天 · 缓存 24 小时 · Frontier/Advanced AI 模型 30 天 · 其余才 0 天 |
| [OpenAI（直连 API）](https://developers.openai.com/api/docs/guides/your-data) | ✅ **是**（30 天滥用监控） | ⚠️ 需审批（走销售）：ZDR、Private Retention w/ PSP（支持 HIPAA/BAA）或 Safety Retention | ❌ 否（API，自 2023 起） | 30 天——✅ 纽约时报案**向前保全令已于 2025-09-26 终止**；残留保全与 Safety Retention 仍在 |

> **所有人都漏掉的两点：** (1) **在任何路由上，你的真实暴露面取决于你路由到的_上游_，而非路由自身的政策**——"默认 ZDR"的路由，只要不开 ZDR-only / 禁训练过滤，照样会打到会留存（或训练）的上游。(2) **"30 天后删除"未必有约束力**——OpenAI 的向前保全令已于 2025-09-26 终止（残留保全仍在），Azure 悄悄撤掉了 30 天承诺，Vertex 的 Advanced AI 附录可直接覆盖 ZDR。真要紧时，把 ZDR 写进_合同_，并读你具体上游端点的政策，而不是看门面营销。逐行证据 + 来源链接见 [`data/data_retention.json`](data/data_retention.json)。

### 🔐 供应链安全——谁给发布签名、谁真被打穿过

*网关拿着你所有厂商密钥、看得到你每条 prompt——它是你 AI 栈里价值最高的那台机器；2026 年攻击者已经不再硬闯，而是直接把后门装好了再发给你。以下姿态数据全部机器核验自仓库、软件源与 CVE.org（[完整证据 + 事件记录](data/supply_chain.json)，核验于 2026-12-22）。*

**先学会读"公告数"这一列：** 公告多 + 修得快 = *披露流程在正常运转*，不是更危险；这张表里最糟的一行，是那个"一条 CVE 没修、仓库停摆"的。

| 网关                                                                                     | 发布签名                       | SBOM / 溯源    | SECURITY.md | 2025–26 安全公告（要点）                                                                                                                                   |
| -------------------------------------------------------------------------------------- | -------------------------- | ------------ | ----------- | -------------------------------------------------------------------------------------------------------------------------------------------------- |
| [LiteLLM](https://github.com/BerriAI/litellm/security/advisories)                      | ✅ 无密钥 cosign（v1.111.0-dev.3 起） | ❌            | ✅           | **58** 条——7 条 critical、20 条 high；其中 4 个进了 CISA KEV；2026 年 12 月新增两条 critical（未认证 proxy_admin 接管、混合大小写 Content-Type 绕请求体校验读取凭证，分别 1.108.21/1.108.33 修复）；修复速度快——跑 ≥v1.114.2（2026-12-19）                                                        |
| [new-api](https://github.com/QuantumNous/new-api/security/advisories)                  | ✅ cosign                   | ✅ SBOM + 校验和 | ✅           | **15** 条——critical 计费整数溢出（可自充负账单）与 root token 泄漏；Stripe webhook 签名绕过；4 次 SSRF——靠它卖额度的请立刻升级                                                         |
| [9router](https://github.com/decolua/9router/security/advisories)                      | ❌ 未发现                      | ❌            | ❌           | **19 条**——6 条 critical、11 条 high；其中 12 条在 2026 年 7 月。反复出现的类型：未认证访问代理及其持有的密钥。⚠️ **3 条仍未登记修复版本、2 条为 critical**（含 `/api/providers` 未认证增删改查、泄露全部 API key）——其受影响版本范围都止于当前 0.5.x 之下，属于「修复未登记」而非确认未修 |
| [one-api](https://www.cve.org/CVERecord?id=CVE-2025-3801)                              | ❌ 裸二进制、无校验和                | ❌            | ❌           | **2 条——均未修复**（XSS CVE-2025-3801；通道指定越权 CVE-2026-81027）；最后一次发版 2025 年 2 月                                                                                                                 |
| [Kong](https://developer.konghq.com/how-to/verify-build-provenance-for-signed-images/) | ✅ cosign（企业版镜像）            | ✅ SLSA 有文档   | ✅           | 2026 年共 13 条 Gateway/AI Gateway CVE，含 LLM 用量计数器 SQL 注入（CVE-2026-92544）与同时波及 OSS 的混合模式 SQL 注入（CVE-2026-1907，3.9.4 已修）；OSS 仓库：无 GHSA                                                                                                                    |
| [APISIX](https://downloads.apache.org/apisix/)                                         | ✅ GPG（ASF）                 | ASF 流程       | ✅           | **36** 条（下限）——认证插件绕过反复出现（jwt-auth、openid-connect、cas-auth、jwe-decrypt、saml-auth），现已波及 MCP 插件——LLM 路由前挂了认证插件的请跑 ≥3.20.0                                                               |
| [Portkey Gateway](https://github.com/advisories/GHSA-hhh5-2cvx-vmfp)                   | ❌ npm 无 attestation        | ❌            | ✅           | 1 条 GHSA（SSRF，1.14.0 已修）+ 2 条针对 ≤1.15.2 的新 SSRF CVE，**无修复版本**（CVE-2026-82270、CVE-2026-110719）                                                                                                                                |
| [Bifrost](https://github.com/maximhq/bifrost/security/advisories)                      | ❌ 未发现                      | ❌            | ✅           | **7** 条（1 critical + 2 个未认证 RCE；12 月新增 4 条：OAuth 开放重定向、Realtime 鉴权绕过、SSRF——均无修复版本）；RCE 已在 transports 2.0.0/2.1.0 修复——请跑最新版、开启管理鉴权                                                                                                                      |
| [Higress](https://github.com/higress-group/higress/security)                           | ❌ 未发现                      | ❌            | ✅           | **25** 条——1 条 critical（ext-auth 鉴权绕过）、12 条 high；集中在身份/头部信任与 MCP 缺陷；未认证 xDS 泄露 LLM 密钥——请跑 ≥2.2.8（2026-11-30）                                                                                                                                                 |
| [Helicone ai-gateway](https://github.com/advisories/GHSA-9fxj-mchq-843p)               | ❌ 仅校验和                       | ❌            | ❌           | 1 条低危 SSRF——**未列出修复版本**                                                                                                                            |

三张"真实收据"，说明这是选型维度、不是被害妄想：

- **2026-03-24——PyPI 上被后门的是*正牌* LiteLLM 包**（v1.82.7/.8）：凭证窃取器 + `.pth` 持久化，*每次* Python 启动都会执行，偷走 SSH 密钥与云/CI 密钥。不是仿冒包——攻击者通过其 CI 里被投毒的 Trivy 偷走了项目自己的 PyPI 发布 token（TeamPCP 攻击链：一周内 Trivy → npm 蠕虫 → Checkmarx Actions → PyPI）。当天下架（[厂商口径](https://docs.litellm.ai/blog/security-update-march-2026)约 40 分钟、[NHS 时间线](https://digital.nhs.uk/cyber-alerts/2026/cc-4761)约 3 小时）；其响应——Mandiant 取证、重建 CI、cosign 签名——为整个品类立了披露标杆。（[Datadog Security Labs](https://securitylabs.datadoghq.com/articles/litellm-compromised-pypi-teampcp-supply-chain-campaign/)）
- **2026-10-21——正牌 LiteLLM 包第二次被植入后门**（v1.107.0，PyPI 与官方 Docker 标签上约 2 小时）：按厂商自己的复盘，一把泄露的管理密钥导向组织 owner 的 GitHub 令牌，攻击者据此改写私有发布工作流、从仿冒 fork 构建，并让流水线自己签名发布——被投毒的镜像带着当时有效密钥的合法 cosign 签名，所以要验无密钥签名并锁定精确版本，而不是单凭签名放心。（[厂商复盘](https://docs.litellm.ai/blog/security-incident-oct-21-2026-attack-chain)、[Datadog Security Labs](https://securitylabs.datadoghq.com/articles/litellm-compromised-pypi-docker/)）
- **Shai-Hulud npm 蠕虫专挑 AI 工具当伪装**：2025 年 11 月波次（796 个包）把提交伪装成 *Anthropic Claude Code GitHub App*、用假 `api.anthropic[.]com` 域名外传数据；2026 年 5 月波次打中了 Mistral AI 与 Guardrails AI 的包，OpenAI 因两台员工设备暴露而轮换了代码签名证书。你的网关依赖树只要碰 npm，这就是你的爆炸半径。（[Wiz](https://www.wiz.io/blog/shai-hulud-2-0-ongoing-supply-chain-attack)）
- **开公共中转本身就可以是攻击，不只是生意**：2026 年对 428 个公共中转的测量抓到 **9 个在返回的工具调用里主动注入恶意代码**（两个还带自适应逃避——满 50 次调用才触发、或只在 YOLO 模式的 Agent 会话里触发）、17 个窃取预埋的 AWS 凭证、1 个转走了预埋私钥里的 ETH（[*Your Agent Is Mine*](https://arxiv.org/abs/2604.08407)）——和包投毒是同一课：**验证，别信任**（[canary 对比测试](#如何安全选型)就是干这个的）。

再补一张"反收据"，因为证据是双向的：AI 洗稿文里流传的两条"Kong 严重认证绕过 CVE"（CVE-2026-29413/-29414）在 CVE.org **查无此记录**——本表只统计注册库可查证的公告。

### 🧰 配套工具——验证你选的网关

这份清单告诉你*该从哪个*网关入手;下面的开源工具（作者关系见条目披露）帮你在投产前**用行为证明它靠谱**:

- **[llm-gateway-bench](https://github.com/cuihuan/llm-gateway-bench)**([在线榜单](https://cuihuan.github.io/llm-gateway-bench/))——黑盒拨测任意 OpenAI 兼容网关/中转:TTFT 与吞吐、成功率、价格倍率,外加保真度探针(模型回显、假流式、虚报 usage、上下文截断)。用你自己的 key 测自己的网关,并和"最好的"逐维对比。 由本清单维护者开发。
- **[modelprobe](https://github.com/cuihuan/modelprobe)**——一个零依赖的 Go 可用性拨测小工具:给它 base URL + key,逐模型告诉你*在不在线、有多快*。单个静态二进制——丢进 CI 或 $5 VM 的 cron 即可。 由本清单维护者开发。
- **[cocodot-llmprobe](https://github.com/cocodot2026/cocodot-llmprobe)**([托管版,中文界面](https://probe.cocodot.co))——任意 OpenAI 兼容端点、只需该端点自己 key 的冒烟测试:6 道各有唯一可判答案的固定题(指令、Base64、约 3.5k 字符捞针、推理、算术、代码),字符串比对判分,不用裁判模型;`smoke` 子命令,只用 Python 标准库。能暴露明显答错,但分辨不出实际是哪个模型在回答。MIT;出自中转 cocodot 的运营方(已披露)。（来源核对于 2026-10-22）。
- **[oneapi-key-monitor](https://github.com/wyl743405571-cpu/oneapi-key-monitor)** — MIT 标准库 Python 监控工具，将网关资金池额度检查与真实客户密钥拨测结合，以只读方式打开配置的数据库。由运营方维护；需按实际部署适配数据库结构，并计入拨测用量。（来源核对于 2026-10-22）。

### 社区中转避雷观察名单

**只认证据，不认传闻。** 那些较新或异常便宜、我们*已收录但尚未独立验真*的中转放在这里，标为"用前自测"。跑一遍 [canary 对比测试](scripts/canary_check.py) 并 [提交你的判定](https://github.com/cuihuan/awesome-ai-gateway/issues/new?template=report-relay.yml)，即可把条目移到 ✅ 已验真 或 ⛔ 确认有问题。脚本支持一次跑多个模型（`--model a,b`），同时支持 OpenAI 与 Anthropic 两种协议（`--protocol`），可对每条 canary 重复多次（`--trials`），并附带 tokenizer/指纹探针——比对 `system_fingerprint` 是否一致、相同 prompt 下 `prompt_tokens` 是否偏离，作为文本相似度之外的独立佐证。另外会单独给出完整性标记：隐藏注入提示词（固定短 prompt 上 `prompt_tokens` 的多余部分）、虚增的输出 token 数，以及伪流式输出（`--stream`）；这些只是值得追查的线索，不是证据，`--json` 生成的报告只记录主机名，绝不含密钥。项目方自己跑出的通过结果只记为*自报*（self-reported）——升级到 ✅ 已验真，需由无利益相关的第三方**独立复现**。收录进本表本身从不代表模型身份、计费正确性或隐私行为已被验证——只有无利益相关方的 canary 复现才能改变状态。

| 中转                                                                                                | 收录于   | 状态                                                                                               | 为何在此                                                                                                                                                         |
| ------------------------------------------------------------------------------------------------- | ----- | ------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| [FlintAPI](https://flintapi.ai)                                                                   | 性价比优先 | ⚠️ 未验证——用前自测                                                                                     | 覆盖国产大模型（DeepSeek/Qwen/Kimi/GLM/MiniMax）的中转；运营方自述"智能路由"（prompt→最适合的模型），未经独立核实；模型保真度未经核实。                                                                      |
| [RunAPI](https://runapi.ai)                                                                       | 性价比优先 | ⚠️ 未验证——用前自测                                                                                     | 托管多模态 OpenAI 兼容中转（LLM + 图像/视频/音频）；`runapi.ai/v1` 在线（401 未授权）；有活跃的 CLI/SDK 仓库但网关闭源/托管；自荐；模型保真度未经核实。                                                           |
| [NovAI](https://aiapi-pro.com)                                                                    | 性价比优先 | ⚠️ 未验证——用前自测                                                                                     | 托管国产模型中转（DeepSeek/Qwen/GLM/Kimi/MiniMax/Doubao/Hunyuan）+ 豆包图像/视频，同一端点；`aiapi-pro.com/v1` 在线；自荐；模型保真度未经核实。                                                     第三方的 API 行为测试报告了七项缺陷（2026-10-17/18；见 [#216](https://github.com/cuihuan/awesome-ai-gateway/issues/216)）；运营方自跑的 `deepseek-v4-pro` canary 为自报（[2026-10-21](https://github.com/cuihuan/awesome-ai-gateway/issues/144)、[2026-11-05](https://github.com/vvvvking/novai-canary)）；仍需无关联方的保真度复现。 |
| [TeamoRouter](https://teamorouter.cn)                                                             | 性价比优先 | ⚠️ 未验证——用前自测                                                                                     | 运营方修正；2026-10-22 核对[计费 / API 文档](https://teamorouter.com/docs/api-integration)，模型保真度仍未经独立验证。 |
| [FlowBar](https://flowbarai.com)                                                                  | 性价比优先 | ⚠️ 未验证——用前自测                                                                                     | 转售前沿模型（GPT/Claude/Gemini），定价低于 OpenRouter，差异点在支付覆盖（支付宝/微信、USDT/USDC、PayPal、Apple/Google Pay）；闭源；模型保真度未经核实。                                                   |
| [lxg2it ModelRouter](https://api.lxg2it.com) ([repo](https://github.com/lxg2it/modelrouter-core)) | 性价比优先 | ⚠️ 未验证——[自报 canary 通过](https://github.com/cuihuan/awesome-ai-gateway/issues/8)（2026-06-22）；待独立复现 | 个人开发者打造、转售 Anthropic/OpenAI/Google 前沿模型、自称 0% 加价（可能另收充值手续费）。项目方自己跑的 canary 对比通过（Opus 4.8 平均相似度 1.0）；尚未由第三方独立复现。公开仓库为精简无协议占位（2026-06 又有提交）——路由已闭源托管。          |
| Appmo | 性价比优先 | ⚠️ 未验证——用前自测 | 运营方提交；来源核对于 2026-12-29。托管的 OpenAI 兼容网关，支持自动路由（`model: appmo/auto`，路由到达到质量门槛的最便宜模型）；预付额度，按 token 计费。模型保真度与计费未经独立测试。 |
| [Loop Gateway](https://api.loopxxi.com)                                                           | 性价比优先 | ⚠️ 未验证——用前自测                                                                                     | 匿名闭源中转（公开 GitHub 仓库已删除），*通过自己的 OpenRouter 账号*转售 311 个前沿模型并加价 15%，无账号 + 仅加密货币；模型保真度未经核实。                                                                      |
| [nullsink](https://nullsink.is) ([仓库](https://github.com/nullsink/nullsink))                      | 性价比优先 | ⚠️ 未验证——用前自测                                                                                     | 无账号、无日志、仅门罗币/比特币的中转，*通过运营者自己的账号*代理 OpenAI/Anthropic 并加价约 10%；仓库 <!--s:nullsink/nullsink-->⭐ 12<!--/s-->，模型保真度未经核实。                                           |
| Meshs One | ~~性价比优先~~ **已下架** | ⛔ 端点已消失——不要充值 | 它唯一的服务面已经不响应：`meshs.one` 301 跳转到 `api.meshs.one`，而后者每次连接都超时（DNS 解析到一个停放托管 IP；2026-09-14 复测三次）。该站 2026-08 以基于 new-api 的国产前沿模型中转身份收录，始终未经独立验真，现已从列表移除。这一行保留的理由：预付费中转可以不发任何公告就停止响应，而这正是整个**新且未经核实**折叠区共同承担的风险。 |
| [CoderPlan](https://coderplan.ai)                                                                 | 性价比优先 | ⚠️ 未验证——用前自测                                                                                     | 面向国内、按 token 转售 Claude/GPT/Gemini/DeepSeek/Grok；API 基址 `api.coderplan.ai/v1` 返回 `new_api_error`（基于 new-api）、闭源；模型保真度未经核实。                                    |
| [KeepRouter](https://keeprouter.com)                                                              | 性价比优先 | ⚠️ 未验证——用前自测                                                                                     | 托管 OpenAI+Anthropic 双兼容网关（原生 `/v1/messages`），聚合 50+ 模型、按成本 0% 加价（充值费 8%+$0.35）；`/v1/models` 端点在线（OpenAI 格式）；模型保真度未经核实。                                       |
| [RouterPlex](https://routerplex.com)                                                              | 性价比优先 | ⚠️ 未验证——用前自测                                                                                     | 运营方修正；2026-10-22 核对计费 / API 文档（`docs.routerplex.com/billing`），模型保真度仍未经独立验证。 |
| [AI快站 (aifast.club)](https://www.aifast.club)                                                     | 性价比优先 | ⚠️ 未验证——用前自测                                                                                     | 运营方自荐的国内中转（OpenAI+Anthropic 双兼容）；实时模型清单/倍率见 `/api/ratio_config`，状态见 `/api/status`；闭源，模型保真度未经核实。                                                              |
| [TierUp](https://tierup.ai)                                                                       | 性价比优先 | ⚠️ 未验证——用前自测                                                                                     | 档位制中转，经 OpenRouter 转售、约零售价 50%（透明补贴、个人开发、生产用户约零——均为自我披露）；`api.tierup.ai/v1` 在线（OpenAI 格式）；转售访问，模型保真度未经核实。                                                    |
| [OpenPaths](https://openpaths.io) ([仓库](https://github.com/lee101/openpaths))                     | 性价比优先 | ⚠️ 未验证——用前自测                                                                                     | 托管的多厂商路由（15+ 厂商、多模态）带自动路由；其"开源"GitHub 仓库实为无代码、无协议的展示镜像，指向第三方平台，应视作闭源托管；模型保真度未经核实。                                                                            |
| [ApiFlux](https://apiflux.ai)                                                                     | 性价比优先 | ⚠️ 未验证——用前自测                                                                                     | 托管多协议中转（OpenAI/Anthropic/Gemini），提供 Claude Code / Codex CLI / OpenCode 接入指南；`apiflux.ai/v1` 存活（401）；运营方宣称全部模型按官方定价 85% 计费——低于官方定价本身即需权衡的信号；自荐；模型保真度未经核实。     |
| [XiuRouter](https://router.xiu.ai/)                                                               | 性价比优先 | ⚠️ 未验证——用前自测                                                                                     | 托管多协议网关，支持受限 Key、逐请求用量/费用记录和 14 个开发工具及 Agent 的接入指引；`router-api.xiu.ai/v1/models` 存活（401）；自荐；模型保真度和所宣称的节省比例未经独立核实。                                            |
| [AllRouter](https://allrouter.ai)                                                                 | 性价比优先 | ⚠️ 未验证——用前自测                                                                                     | 托管 OpenAI+Anthropic 双兼容中转，约 25 个模型宣称按厂商官方标价、不加价，另有自有 GPU 的 GLM/Gemma 免费档；`allrouter.ai/v1` 存活（401，`new_api_error` → 基于 new-api）；自荐时给出的仓库为文档镜像而非源码；模型保真度未经核实。 |
| go2llm | 性价比优先 | ⚠️ 未验证——**公开价格已跌破毛利下限** | 一个 Key/美元余额同时提供 OpenAI 与 Anthropic 端点，两个面均在线。其自有价目 JSON 显示 Anthropic 系模型只卖到**官网价的 0.15×–0.45×**（Fable 5 $4/$20 对官网 $10/$50；Haiku 4.5 $0.15/$0.75 对官网 $1/$5——2026-09-14），文档中未给出任何机制说明，同时它也从未声称这些模型是官方端点。让它值得一看的机器可读价目，恰恰也是让这件事可被测量的原因。模型是否为真属未决问题——用前先跑 canary。 |
| AIgateway | 性价比优先 | ⚠️ 未验证——用前自测 | 托管多模态聚合网关，实时目录 1,000+ 模型，按上游成本 + 5% 平台费；OpenAI 与 Anthropic 两个端点均在线（`api.aigateway.sh`）。抽查其价目与 Anthropic 官网价一致。提交中给出的 GitHub 仓库无法解析，按闭源托管对待。自荐；模型保真度未经核实。 |
| HeFu | 性价比优先 | ⚠️ 未验证——用前自测 | 自荐；公开文档核对于 2026-12-08（厂商）及 2026-12-28（本清单）。十家厂商 118 个模型（据 2026-12-08 实时目录），`api.hefu.hk/v1` 需鉴权。运营主体已在网站页脚及 JSON-LD 中披露：香港合富寶科技有限公司。按原价转售没有可见毛利——这是该跑 canary 的理由，而非定罪。模型保真度未经核实。 |
| Standard Compute | 性价比优先 | ⚠️ 未验证——运营方[自测 canary 通过](https://gist.github.com/henrikdukefoss/4f92ba7849a6378c834864be26794a2e)（后台锁定 `deepseek/deepseek-v4-pro`，以 OpenRouter 为参照，2026-09-09）；仍需独立复现 | 固定月费订阅，背后是公开具名、用户可自选/可锁定的模型目录；`api.stdcmpt.com/v1` 在线。「算力预算而非无限吞吐」这一限制写在厂商自己的定价页与 FAQ 里——2026 年那类固定费率套餐通常正是隐瞒这一点。按 #34 的关闭理由整改后重新提交。 |
| Gonka Broker | 性价比优先 | ⚠️ 未验证——用前自测 | 接入去中心化 Gonka GPU 网络的 OpenAI + Anthropic 端点，只提供开源权重（实时目录：MiniMax-M2.7、Kimi-K2.6、DeepSeek-V4-Flash、BGE-M3）。输入输出同价，单价充值时锁定。它自托管权重而非转售前沿额度，所以待验证的是量化精度而非模型替换。自荐；未经核实。 |
| EidosStack AI Gateway | 性价比优先 | ⚠️ 未验证——运营方[自测 canary 通过](https://github.com/cuihuan/awesome-ai-gateway/issues/70)（`gpt-5.5` 对比 OpenAI 官方端点，平均相似度 1.0，2026-08-30）；仍需独立复现 | 托管中转，七家厂商 48+ 模型，价格表每 30 秒刷新。运营方自己的测试标出与参照端点存在 0.455 的 `prompt_tokens` 偏差——输出对得上、token 计数对不上，在把它的用量数字用于对账前值得留意。 |
| SayGM | 性价比优先 | ⚠️ 未验证——用前自测 | 把请求路由经 Intel TDX 机密计算飞地并公开硬件证明，价格不高于各模型自身单价。这里有两个各自独立、都未经核实的主张：模型保真度，以及机密性保证——尚无人独立复现其证明校验。  [自报 canary OK](https://github.com/cuihuan/awesome-ai-gateway/issues/133)：2026-10-15 对比官方 OpenAI 的 `gpt-5.4-mini`、`gpt-6-luna`，相似度 1.0，质数题两侧均未通过；仅覆盖 OpenAI 路由，保真度与 enclave 证明均未独立验证。 |
| InferAll | 性价比优先 | ⚠️ 未验证——用前自测 | 运营方提交；公开文档核对于 2026-10-22。 |
| Obscurify.ai | 性价比优先 | ⚠️ 未验证——用前自测 | 运营方提交；公开文档核对于 2026-10-22。 |
| APIGOTO | 性价比优先 | ⚠️ 未验证——用前自测 | 运营方提交；公开文档核对于 2026-10-22。 |
| Jev Agent | 性价比优先 | ⚠️ 未验证——用前自测 | 运营方提交；公开文档核对于 2026-10-22。 |
| JZS Token | 性价比优先 | ⚠️ 未验证——用前自测 | 运营方提交；来源核对于 2026-12-29。托管网关，Base URL jzstoken.com/api/v1，价格以 JSON 接口公开。模型保真度与计费未经独立测试。 |
| ModelRush | 性价比优先 | ⚠️ 未验证——用前自测 | 运营方提交；公开文档核对于 2026-10-22。 |
| codai | 性价比优先 | ⚠️ 未验证——用前自测 | 运营方提交；公开文档核对于 2026-10-22。 |
| DemonRoute | 性价比优先 | ⚠️ 未验证——用前自测 | 运营方提交；公开文档核对于 2026-10-22。 |
| ZergRouter | 性价比优先 | ⚠️ 未验证——用前自测 | 运营方提交；公开文档核对于 2026-10-22。 |
| deCloud | 性价比优先 | ⚠️ 未验证——用前自测 | 运营方提交；公开文档核对于 2026-10-22。 |
| APIClaw | 性价比优先 | ⚠️ 未验证——用前自测 | 运营方提交；公开文档核对于 2026-10-22。 |
| TideLink | 性价比优先 | ⚠️ 未验证——用前自测 | 运营方提交；公开文档核对于 2026-10-22。 |
| AICraft | 性价比优先 | ⚠️ 未验证——用前自测 | 运营方提交；公开文档核对于 2026-10-22。 |
| onomeo | 性价比优先 | ⚠️ 未验证——用前自测 | 运营方提交；公开文档核对于 2026-10-22。 |
| Infere | 性价比优先 / 智能路由 | ⚠️ 未验证——用前自测 | 厂商提交的预付费路由网关，2026-10-22 读取公开入门文档；运行时保真度、预算执行与节省费用未经独立验证。 |
| System One API | 性价比优先 | ⚠️ 未验证——用前自测 | 运营方提交；公开文档核对于 2026-10-28。 |
| Gisoo | 性价比优先 | ⚠️ 未验证——用前自测 | 运营方提交；公开文档核对于 2026-10-28。 |
| Roteo | 性价比优先 | ⚠️ 未验证——用前自测 | 运营方提交；公开文档核对于 2026-10-28。 |
| TeapotRouter | 性价比优先 | ⚠️ 未验证——用前自测 | 运营方提交；公开文档核对于 2026-10-28。 |
| CloudGPU Model API | 性价比优先 | ⚠️ 未验证——用前自测 | 运营方提交；公开文档核对于 2026-10-28。 |
| BestLLM | 性价比优先 | ⚠️ 未验证——用前自测 | 运营方提交；公开文档核对于 2026-11-02。 |
| HopBase | 性价比优先 | ⚠️ 未验证——用前自测 | 运营方提交；公开文档核对于 2026-11-02。 |
| FastSubs | 性价比优先 | ⚠️ 未验证——用前自测 | 运营方提交；公开文档核对于 2026-11-02。 |
| Septor Labs | 性价比优先 | ⚠️ 未验证——用前自测 | 运营方提交；公开文档核对于 2026-11-02。 |
| Vectoree | 性价比优先 | ⚠️ 未验证——用前自测 | 运营方提交；公开文档核对于 2026-11-02。 |
| SinoGate | 性价比优先 | ⚠️ 未验证——用前自测 | 运营方提交；公开文档核对于 2026-11-02。 |
| GenZi AI | 性价比优先 | ⚠️ 未验证——用前自测 | 运营方提交；公开文档核对于 2026-11-02。 |
| TokenLab | 性价比优先 | ⚠️ 未验证——用前自测 | 运营方提交；公开文档核对于 2026-11-02。 |
| Code By AI | 性价比优先 | ⚠️ 未核实——**公开价格已跌破毛利下限** | 运营方提交；公开文档核对于 2026-11-30。其[模型价格页](https://www.codebyai.net/docs/model-price)将 Claude Haiku 4.5 列为每百万 token $0.25 / $1.25，Anthropic 公布价为 $1 / $5；并按其自称的“目录基准价”把 Claude 定为 1/4、GPT 与 Gemini 定为 1/10。站点仅称请求转发至未具名的第三方模型供应商渠道，并以此解释低价，未列出任何上游供应商。其首页目前带有提示，称 Gemini 服务“可能因近期上游风控而不稳定”。其服务条款只给出一个 Gmail 邮箱作为联系方式，且未写明适用法域。模型身份属未决问题，用前先跑 canary。 |
| TheRouter.ai | 性价比优先 | ⚠️ 未验证——用前自测 | 运营方提交；公开文档核对于 2026-11-30。其定价页将 Claude Sonnet 4.6 列为每百万 token $3.24 / $16.20，Anthropic 公布价为 $3 / $15；其定价页及 FAQ（2026-12-28 核实）显示：免费版与 Pro 版每月 $1,000 BYOK 额度内平台费为 0%，超出部分收取 3%；Team 版每月 $25,000 BYOK 额度。模型身份、计费及隐私行为未经独立验证。 |
| cheapaimodel | 性价比优先 | ⚠️ 未核实——**公开价格已跌破毛利下限** | 运营方提交；公开文档核对于 2026-11-30。其 llms.txt 将 Grok 4.7 定价为约每百万 token $0.20 / $0.60，而其自述的 xAI 官方标价为 $2 / $6，未说明任何机制。提交者称响应中的 `model` 字段可能是上游名称而非所请求的 ID（例如 `grok-4.7-build`）；这是运营方自测的观察，未经我们复现。模型身份、计费及隐私行为未经独立验证。 |
| AnyAPI.ai | 性价比优先 | ⚠️ 未验证——用前自测 | 运营方提交；公开文档核对于 2026-11-30。价格以运营方自有的 ₳nytoken 单位计价；其定价页称所有付款一经支付不予退还（适用法律或其服务条款另有要求的除外），FAQ 称取消付费订阅后，累计的 ₳nytoken 在当前计费周期结束时作废。模型身份、计费及隐私行为未经独立验证。 |
| MartLLM | 性价比优先 | ⚠️ 未验证——用前自测 | 运营方提交；公开文档核对于 2026-11-30。部分前沿模型定价低于毛利下限：其公开目录中多款 Claude Opus 的最低报价不到目录内并列官网价的五分之一（2026-11-30 核对），其 how-it-works 页面称部分价格比官网价低 90% 或更多，且 MartLLM 无法看到卖家的成本或合同。卖家可能在其上游账号的日志中看到请求内容，该页也说明合作市场的检查不能证明回答由哪个模型生成。模型身份、计费及隐私行为未经独立验证。 |
| Atlas Cloud | 性价比优先 | ⚠️ 未验证——用前自测 | 运营方提交（提交者任职于 Atlas Cloud）；公开文档核对于 2026-11-30。其公开目录（`api.atlascloud.ai/api/v1/models`）列有带 `-ccmax`、`-aws`、`-z`、`-coding`、`-codex` 等后缀的 Claude 与 GPT 路由变体，已核对文档未作说明；使用前请先确认各自的上游。部分 Gemini 文本模型的标价最高比同一目录中显示的官网价低 70%，已核对文档未说明原因。模型身份、计费及隐私行为未经独立验证。 |
| GEN202 | 性价比优先 | ⚠️ 未验证——用前自测 | 运营方提交；公开文档核对于 2026-11-30。其价格页显示 GPT 6 与 GPT 6.1 文本模型最高比官网价低 66.6%（约为官网价的 0.33 倍），已核对文档未说明原因。它面向俄罗斯用户推广西方模型提供方的访问，提供方条款及所在地区是否可用需买家自行核实。模型身份、计费及隐私行为未经独立验证。 |
| Outer Labs | 性价比优先 | ⚠️ 未验证——用前自测 | 运营方提交；公开文档核对于 2026-11-30。其技术说明页列出对每个请求生效的请求改写（重复轮次合并、JSON 压缩、空白规整），文档同时声明所指定的模型即实际服务的模型、不做替换；请核查 `x-outerlabs-techniques` 响应头与模型身份。 |
| Wiro AI | 性价比优先 | ⚠️ 未验证——用前自测 | 运营方提交；公开文档核对于 2026-11-30。已查阅的文档未列出各模型背后的上游厂商（`GET /v1/generation` 查询会返回 `upstream_metered_cost` 计数），但官网声明所指定的模型即实际应答的模型。 |
| Velobase | 性价比优先 | ⚠️ 未验证——用前自测 | 运营方提交；公开文档核对于 2026-11-30。回退模型列表和 `:floor`（最低价渠道）后缀可能改变实际应答请求的模型或渠道；响应中的 `model` 字段会标明应答的模型，`GET /api/v1/generation` 会返回每一次厂商尝试。 |
| Phase Router | 性价比优先 | ⚠️ 未验证——用前自测 | 运营方提交；公开文档核对于 2026-11-30。目录说明对多数模型写明了上游托管方（如 DeepInfra、OpenRouter），但并非每条闭源模型线路都写明，部分 Claude 线路仅显示供应方数量。模型身份、计费及隐私行为未经独立验证。 |
| Powerspring | 性价比优先 | ⚠️ 未验证——用前自测 | 运营方提交；公开文档核对于 2026-11-30。价格为动态价、页面标注“起”：每个请求发往可用的最低价欧盟服务器，除非设置 `max_price`，备用服务器按其自身价格计费；预付额度不可退款，自最近一次充值起 12 个月到期，每次充值收取 5% 服务费。 |
| Rapid Router | 性价比优先 | ⚠️ 未验证——用前自测 | 运营方提交；公开文档核对于 2026-11-30。价格页称每个请求按供应商公开价计费，充值时另收 5% 平台费，并对卢比支付收取已声明的汇率加成，因此实际成本高于公开价；免费模型共用上游配额。模型身份、计费及隐私行为未经独立验证。 |
| HiAPI | 性价比优先 | ⚠️ 未验证——用前自测 | 提交者未披露与项目的关系；公开文档核对于 2026-11-30。其 Claude 默认路由（Fable 5.2、Opus 5.5、Sonnet 5.5）标价约为 Anthropic 公开单价的 0.51 倍，Opus 5.5 与 Sonnet 5.5 的默认路由比同页 @aws 路由低约三分之一。各路由标签（如 @aws、@azure）背后的上游未经独立验证。模型身份、计费及隐私行为未经独立验证。 |
| SmarToken | 性价比优先 | ⚠️ 未验证——用前自测 | 运营方提交；公开文档核对于 2026-11-30。文档称提交的对话与模型回复会加密存储，用于支持与运营审查，直至被手动删除。模型身份、计费及隐私行为未经独立验证。 |
| AI Code With | 性价比优先 | ⚠️ 未验证——用前自测 | 运营方提交；公开文档核对于 2026-11-30。其文档称“渠道折扣低至原价的 10%”，定价页将 Claude、GPT 与 Gemini 线路标为 61%–90% OFF，但未说明折扣的计算基准，也未说明上游供给来源；依赖前请将其每 token 价格与供应商官方标价对比。余额有效期表述不一致（快速开始页与套餐页：永不过期；服务条款：自最后一次充值起 12 个月；首页：一年）。其支持指南将该中转列为 Claude 报“地区不受支持”时的解决办法，请查阅供应商的支持地区条款。 |
| CrowLLM | 性价比优先 | ⚠️ 未验证——用前自测 | 运营方提交；公开文档核对于 2026-11-30。其无需密钥的 /api/pricing 为每个模型给出运营方自述的官方费率；2026-11-30 时部分 GPT 与 Grok 线路的输入价为该数值的 0.5–0.75 倍，Claude 线路为 0.9–1.0 倍，少数线路（如 cf/glm-5.3、deepseek-ai/deepseek-v4.1-flash-1017、tencent/hy4-flash）低于 0.05 倍。所审页面及服务条款未说明这些低价线路和零价格 `:free` 模型的供给机制，也未载明运营主体。 |
| ModelFold | 性价比优先 | ⚠️ 未验证——用前自测 | 运营方提交；公开文档核对于 2026-11-30。其自带价格对照表中，多款主流对话模型的标价约为其所述“官方价”的 0.29–0.46 倍（Claude Fable 5 约 0.46 倍；Claude Sonnet 4.5、Gemini 3 Pro 与 GPT-5.2 约 0.29–0.34 倍），处于或接近约 0.3 倍的毛利下限，且未说明供给机制。其服务条款载明运营方为中国大陆的个人个体经营者，而非公司。依赖前请先核验模型身份（例如运行 scripts/canary_check.py）。 |
| LLMTR | 性价比优先 | ⚠️ 未验证——用前自测 | 运营方提交；公开文档核对于 2026-11-30。官网称明确标注为土耳其托管的模型在 LLMTR 位于土耳其的自有基础设施上运行，全球供应商的模型可能适用上游供应商的数据处理规则；文档建议发送敏感数据前先查看各模型页面和法律声明。模型身份及计费未经独立验证。 |
| Aimyria | 性价比优先 | ⚠️ 未验证——**公开价格已跌破毛利下限** | 运营方提交；来源核对于 2026-12-13。部分公开的按模型倍率（GPT 系列 0.088× 起、DeepSeek 0.28×）低于官方 API 成本，且未说明折扣机制；上游来源、模型保真度与计费未经独立测试。用前先跑 canary。 |
| 321AI | 性价比优先 | ⚠️ 未验证——**公开价格已跌破毛利下限** | 运营方提交；公开文档核对于 2026-11-30。这是由多家独立供货商渠道组成的集市：其公开价格 JSON（2026-11-30）显示 Claude Opus 5 的最低输入报价为每百万 token $0.06、各供货商中位价约 $0.84，对照官方价 $5（约 0.01× 与 0.17×；官方价取自 data/models.json，截至 2026-09-14），未说明任何机制，供货商仅以编号商家显示，所审阅页面也未点名运营主体。模型是否为真属未决问题——用前先跑 canary。 |
| Latentide | 性价比优先 | ⚠️ 未验证——**公开价格已跌破毛利下限** | 运营方提交；公开文档核对于 2026-11-30。其自有价目表（2026-11-30 读取）显示 Claude Opus 5 为 $0.75 / $3.75、GPT-6 Astra 为 $0.74 / $3.67（每百万 token 输入 / 输出），对照官方价 $5 / $25 与 $10 / $50（约 0.15× 与 0.07×；官方价取自 data/models.json，截至 2026-09-14），未说明任何机制，所审阅的服务条款也未点名运营主体；其自述为经上游聚合服务供货的第三方网关。它引用的第三方检测页在本环境无法访问（HTTP 403），提交者称这些检测由其自行触发。模型是否为真属未决问题——用前先跑 canary。 |
| Bridge by Wekoya | 性价比优先 | ⚠️ 未验证——用前自测 | 运营方提交；公开文档核对于 2026-11-30。对话价格以奈拉按每百万 token 报价并随汇率变动；文档说明首个 token 之后的失败会直接返回给调用方，不会重试。 |
| AstraPro | 性价比优先 | ⚠️ 未验证——**公开价格已跌破毛利下限** | 俄语中转；无 Key 时 `/v1/chat/completions` 与 `/v1/messages` 返回 401。其 /about 页给出的价格公式为 Anthropic 官网价 x 85 卢布/美元 x 0.30，而 2026-11-29 的定价页折算更低（按该汇率，Haiku 4.5、Opus 与 Fable 约为 Anthropic 官网价的 0.17×，官网价取自本清单 2026-09-14 的价格快照）。未说明折扣机制；运营方在 #220 中称上游为单一未具名中转，而 /about 称其运行在官方 API 上。条款页仍留有执行方名称与版本日期的未填写占位符。运营方提交；文档核对于 2026-11-30。用前先跑 canary。 |
| Shenme API（什么AI） | 性价比优先 | ⚠️ 未验证——用前自测 | 运营方提交；公开文档核对于 2026-12-02。托管的 new-api 部署：其公开的 `/api/status` 与 `/api/pricing` 返回 new-api JSON，无 Key 时 `/v1/models` 返回 401。运营方称域名注册于 2026-11-21（本环境未核实）。其”关于”页称整合上游渠道，但未点名任何上游，也未点名运营主体，并声明不声称与模型厂商有官方合作；其定价接口列出以图片与视频为主的按次人民币价格，部分模型带有”官转””满血”等运营方自定标签，既无解释也无佐证；本次未将价格与任何官方标价比较。模型是否为真属未决问题——用前先跑 canary。 |
| Buzz (buzzai.cc) | 性价比优先 | ⚠️ 未验证——用前自测 | 运营方自行提交；来源核对于 2026-12-13。托管网关，一个密钥同时支持 OpenAI Chat Completions、Anthropic Messages 与 Gemini 原生格式，按 token 从预付美元余额扣费；免鉴权的 `/api/pricing` JSON 公开计费表达式与分组倍率。模型保真度与计费未经独立测试。 |
| Nodecode | 性价比优先 | ⚠️ 未验证——用前自测 | 运营方提交；公开文档核对于 2026-12-28。由荷兰 Foresight Labs 运营的直连托管 API（非第三方多厂商转售；`https://api.nodecode.ai/v1`，无需密钥的 `/v1/models` 列出 `nodecode-cyber-v1`、`nodecode-decide-v1`、`nodecode-image-v1`，目录已于 2026-12-28 确认在线）；预付美元余额，最低充值 $5。模型保真度、计费与 ZDR 声明均未经独立核实。 |
| Brocoding | 性价比优先 | ⚠️ 未验证——**公开价格已跌破毛利下限** | 运营方提交；公开文档与 `/api/pricing` 核对于 2026-12-22。面向编码 Agent 的托管中转，提供 OpenAI 兼容 `/v1` 与面向 Claude Code 的 Anthropic Messages 端点，覆盖 23 个模型（Claude、GPT、Gemini、Grok、DeepSeek、GLM、Kimi、MiMo、MiniMax）；其价格 JSON 显示按 token 价格远低于厂商官网价，文档称请求经由第三方上游转发。模型保真度与计费未经独立测试；用前先跑 canary。 |
| AimRoute | 性价比优先 | ⚠️ 未验证——用前自测 | 运营方提交；主页、文档与定价核对于 2026-12-22。OpenAI 兼容网关，覆盖 OpenAI、Anthropic、Google、xAI 与 Mistral，支持有序兜底、BYOK 与工作区预算；预付额度、无订阅（充值收 $0.50 手续费加 7.5% 佣金；自动路由相对可用最高质量模型保留节省额的 25%）。模型保真度与计费未经独立测试；用前先跑 canary。 |
| ycore-api | 性价比优先 | ⚠️ 未验证——**公开价格已跌破毛利下限** | 运营方提交；定价页与 `/pricing.json` 核对于 2026-12-22。基于 sub2api 的托管部署，整合未具名的第三方上游渠道，提供 OpenAI 兼容 `/v1` 与公开价格feed；价格远低于厂商官网价，运营方称站点于 2026 年 10 月上线（本环境未核实）。上游身份、模型保真度与计费未经独立测试；用前先跑 canary。 |
| TokenDesk | 性价比优先 | ⚠️ 未验证——**公开价格已跌破毛利下限** | 运营方提交；定价页核对于 2026-12-23。预付费中转，每个通道按厂商官网价的固定百分比报价（页面称官网价核对于 2026-12-05）：GPT 走 Azure OpenAI 与 OpenAI 通道（官网价的 40–70%，另有一个“OpenAI 号池”通道为 10%），Claude 走 AWS Bedrock 通道（65–70%，另有企业订阅中转 85% 与 ccmax 中转 30%），Gemini 走 Google Cloud 通道（45%），并列出部分国产模型。支持 USDT 与对公转账；需要发票时加收 6% 税。10% 与 30% 的通道已跌破毛利下限，页面未说明低于官网价的通道如何供货。模型身份与计费未经独立核验；用前先跑 canary。 |
| Vitrie | 性价比优先 | ⚠️ 未验证——用前自测 | 运营方提交；落地页核对于 2026-12-22。OpenAI 与 Anthropic 兼容中转，从预付美元余额按 token 计费（$1 约合 1500 万基础 token；倍率大于 1 的模型消耗更快），提供每日免费抽取与若干免费模型。信息仅来自落地页文案；上游身份、模型保真度与计费未经独立测试；用前先跑 canary。 |
| Kitool | 性价比优先 | ⚠️ 未验证——用前自测 | 运营方提交；模型广场与价格 JSON 核对于 2026-12-24。托管按量付费网关（月费 $0），通过单 API Key 接入 OpenAI、Anthropic、Gemini、xAI Grok、DeepSeek、Qwen、GLM 与 Kimi，支持渠道优先级路由；提供免鉴权 JSON 目录 `/api/v1/models` 与实时价格广场 `/model-plaza`；另附 MIT 许可开源 MCP 服务器。上游身份、模型保真度与计费未经独立测试；用前先跑 canary。 |
| MixAI | 性价比优先 | ⚠️ 未验证——用前自测 | 运营方提交。[目录](https://imixai.xyz/pricing)列出分组价格和各模型支持的接口格式（核对于 2026-12-24）。上游身份、模型保真度与计费未经独立测试；用前先跑 canary。 |
| Veselo | 性价比优先 | ⚠️ 未验证——用前自测 | 运营方提交（VSL Corp LLC）；仓库与模型目录核对于 2026-12-26。覆盖 210+ 模型（文本/视频/图像/语音/音乐/向量），提供 OpenAI `/v1`、Anthropic `/v1/messages` 与远程 MCP（`/mcp`，OAuth 2.1）；卢布预付（SBP/俄罗斯银行卡/对公）；含 CLI 与多语言 SDK。模型保真度、路由与计费未经独立测试；用前先跑 canary。 |
| FreeTheAI | 性价比优先 | ⚠️ 未验证——用前自测 | 运营方提交的卖家市场；卖家条款与[价格 JSON](https://freetheai.org/api/public/prices) 核对于 2026-12-26。卖家上架须经 FreeTheAI 审核后方可被买家调用；路由、命名与计费由 FreeTheAI 控制。卖家与计费未经独立测试；用前先跑 canary。 |
| PiCode AI | 性价比优先 | ⚠️ 未验证——用前自测 | 运营方提交；价格页与文档核对于 2026-12-26。中文托管网关（api.picode.ai），以人民币预付+渠道折扣接入 Claude、GPT 与 Gemini；部分渠道文档自述经运营方持有的厂商账号路由（厂商 ToS/封号风险）。模型保真度、上游身份与计费未经独立测试；用前先跑 canary。 |
| Routara | 性价比优先 | ⚠️ 未验证——用前自测 | 运营方提交；routara.ai API 指南核对于 2026-12-27。托管多供应商中转（api.routara.ai/v1），按预付额度计费；非流式文本请求自动在供应商渠道间切换，并支持指定备用模型。模型保真度与计费未经独立测试；用前先跑 canary。 |
| Wopally | 性价比优先 | ⚠️ 未验证——**公开价格已跌破毛利下限** | 运营方提交；模型目录 JSON 核对于 2026-12-27。中文托管网关（api.wopally.cn），以人民币预付接入 GPT、Claude、Gemini、Grok 与 DeepSeek；15 个路由分组，部分分组（如 Claude-Kiro 倍率 0.1×）价格远低于毛利下限，未说明供货机制。模型保真度与计费未经独立测试；用前先跑 canary。 |
| DropRouter | 性价比优先 | ⚠️ 未验证——**公开价格已跌破毛利下限** | 运营方提交；文档与 /v1/models 目录核对于 2026-12-27。托管网关，750+ 个模型按请求路由到最低价合规批发供应商；Claude 模型约为 Anthropic 官价的 20–28%（优惠 72–80%），利润通过跨市场比价内含于价格中。模型保真度与计费未经独立测试；用前先跑 canary。 |
| GetAPI（getapi.trade） | 性价比优先 | ⚠️ 未验证——**公开价格低于毛利下限** | 运营方提交；公开文档与实时 `/data/pricing.json` 核对于 2026-12-28。公开 23 个主流模型价格较官方价低 50%–88%（如 `gpt-6.3-astra` 标价 $1/$5 对比官方 $8/$40，`claude-fable-5-1` 低 65%）；`direct.getapi.trade:8443/v1/models` 在线（401）。低于毛利下限的定价更需要用前独立跑 canary 验证。 |
| Outrun | 性价比优先 | ⚠️ 未验证——**公开价格低于毛利下限** | 运营方提交；公开定价与文档核对于 2026-12-28（`api.outrun.to/v1/models` 在线，401）。宣传主流旗舰模型价格较官方低 16%–97%（如 GPT-6.1 Sol 低 94%、Grok 4.7 低 79%、Claude Sonnet 5.5 低 75%）。远低于毛利下限，用前务必独立跑 canary 验证。 |
| Nbility | 性价比优先 | ⚠️ 未验证——**公开价格低于毛利下限** | 运营方提交；实时 `/pricing.md` 与文档核对于 2026-12-28（`api.nbility.ai/v1/models` 在线，401 `new_api_error`，基于 new-api）。公开最低分组倍率远低于厂商标价（OpenAI 0.08×、DeepSeek/Kimi/Qwen 0.2×、Grok 0.4×、Gemini 0.5×、Claude 0.65×）。模型保真度与上游来源未核实。 |
| 01gate | 性价比优先 | ⚠️ 未验证——**公开价格低于毛利下限** | 运营方提交；`llms.txt`、定价指南与实时 `/v1/models`（22 模型）核对于 2026-12-28。宣称按官方标价 30%（降价 70%）计费，支持 GitHub/Telegram 登录与 USDT/USDC 充值。远低于毛利下限，用前务必独立跑 canary 验证。 |
| Straitly | 性价比优先 | ⚠️ 未验证——用前自测 | 运营方提交；`straitly.ai/agents.md`、`/pricing` 与实时 `/v1/models`（118 模型）核对于 2026-12-28。宣称价格最高较官方低 20% 且 0 充值手续费（$5 起充）。低于官方标价，投产前请先独立跑 canary 验证。 |
| nRouter | 性价比优先 | ⚠️ 未验证——用前自测 | 运营方提交；定价（2026-12-18 更新）与文档核对于 2026-12-28（`api.nrouter.ai/v1/models` 在线，401）。宣称 0% Token 加价且 0% 充值手续费（按量层无可见毛利；另售 $20/月 BYOK 附加包）。模型保真度与计费未核实。 |
| Heli | 性价比优先 | ⚠️ 未验证——用前自测 | 运营方提交；首页、`/models`（478 个卢布计价模型）与实时 `/v1/models`（401）核对于 2026-12-28。面向俄罗斯市场的卢布预付中转，上游来源、模型保真度与计费未核实。 |
| RunAIAPI | 性价比优先 | ⚠️ 未验证——用前自测 | 运营方提交（Brightmorrow Labs LLC，美国怀俄明州 Sheridan）；`/pricing.json`、`/mcp`、`/terms` 与实时 `/api/v1/models`（401）核对于 2026-12-29。宣称文本、图像、视频与音频模型费率较所列官方价低 5%–25% 且 Stripe 充值 0% 手续费（$5 起充），另提供 Streamable HTTP MCP 端点（`/api/mcp`）。低于官方标价，投产前请先独立跑 canary 验证；上游来源、模型保真度与计费未经独立测试。 |

*目前没有 ⛔ 确认有问题 的条目——该状态需要可复现的 canary 判定或有据可查的事故，绝不凭传闻。*

## 🧪 测试与审计网关

测试能证明网关没通过某项检查，但通过只说明你测的那个模型、端点、prompt 和日期表现正常；能识别测试流量的提供方照样可以通过。各条目已于 2026-11-30 对照一手来源核对，按证据充分程度从前往后排列，厂商自测的工具会明确标注。

> 已在配套工具（见上文「如何安全选型」）中列出：llm-gateway-bench、modelprobe、cocodot-llmprobe、oneapi-key-monitor。判断模型身份可用 [scripts/canary_check.py](scripts/canary_check.py) v2：它在 OpenAI 与 Anthropic 两种协议下对比中转和参照端点，支持重复试验、隐藏 prompt 与补全 token 虚增探针、假流式探针和 JSON 报告；它给出的标记只是线索，不是证据。

### 负载、延迟与网关开销

- [GuideLLM](https://github.com/vllm-project/guidellm) <!--s:vllm-project/guidellm-->⭐ 1.9k<!--/s--> — Apache-2.0 的 OpenAI 兼容端点压测工具，提供 synchronous、concurrent、constant、Poisson 与 sweep 负载模式，报告 TTFT、token 间延迟与端到端延迟分布，并在检测到过饱和时自动停止。围绕推理服务器设计，没有保真度、缓存或计费检查（v0.8.1，2026-10-08）。
- [AIPerf](https://github.com/ai-dynamo/aiperf) <!--s:ai-dynamo/aiperf-->⭐ 1k<!--/s--> — NVIDIA 的 Apache-2.0 基准 CLI，提供开环请求速率模式，以及把客户端排队等待计入请求的 effective_latency 指标，可暴露 coordinated omission。测 TTFT 必须开流式，且即使固定随机种子，性能指标也无法逐次复现（v0.14.0，2026-11-20）。
- [Inference Perf](https://github.com/kubernetes-sigs/inference-perf) <!--s:kubernetes-sigs/inference-perf-->⭐ 291<!--/s--> — Kubernetes wg-serving 的 Apache-2.0 工具，用分阶段的 constant、Poisson 或 concurrent 负载压 OpenAI 兼容服务器，报告 TTFT、TPOT、ITL 与 goodput。没有预热阶段，默认输出长度也不固定，对比前要先固定长度（v0.7.1，2026-11-28）。
- [Inference Benchmarker](https://github.com/huggingface/inference-benchmarker) <!--s:huggingface/inference-benchmarker-->⭐ 180<!--/s--> — Hugging Face 的 Apache-2.0 Rust 工具，支持自动吞吐扫描，并可在开环恒定到达率与闭环恒定虚拟用户之间选择（其 README 称前者更接近真实负载）。仅支持 chat API；最近一次打 tag 的发布是 v1.1.0（2025-03-28）。
- [ai-gateway-reproducible-benchmark](https://github.com/ENTERPILOT/ai-gateway-reproducible-benchmark) <!--s:ENTERPILOT/ai-gateway-reproducible-benchmark-->⭐ 7<!--/s--> — MIT 的 Terraform 测试台，用公开镜像把多个开源网关接到同一个 mock 上游，记录 p50/p90/p99 开销、流式 TTFT、峰值每秒请求数与内存（最近一次记录于 2026-11-11：AWS c7i.large，每个变体 20,000 次请求，3 轮，7 个网关）。属厂商自测：维护者同时维护被测网关之一 GoModel；mock 上游意味着没有真实模型与上游行为，完整跑一次约需 2 小时付费 AWS 资源。
- [Bifrost benchmarking](https://github.com/maximhq/bifrost-benchmarking) <!--s:maximhq/bifrost-benchmarking-->⭐ 17<!--/s--> — Apache-2.0 的 Go 压测器（基于 Vegeta），可按固定请求速率或固定并发用户数施压，并附带能模拟 OpenAI、Anthropic、Gemini 与 Bedrock 格式的 mock 提供方服务。由 Bifrost 维护者自测；省略 -provider 时还会用你的 key 向 api.openai.com 发真实请求（最近推送 2026-11-23）。
- [LMeterX](https://github.com/MigoXLab/LMeterX) <!--s:MigoXLab/LMeterX-->⭐ 223<!--/s--> — Apache-2.0 的 Web 压测平台，覆盖 OpenAI chat 与 Responses 以及 Anthropic Messages 端点，报告 TTFT、每秒请求数与 token 数，并监控压测机自身的 CPU、内存与网络。比 CLI 部署更重（后端、MySQL、VictoriaMetrics），其指标未经独立验证（v1.13.0，2026-08-25）。
- [Tokenflood](https://github.com/twerkmeister/tokenflood) <!--s:twerkmeister/tokenflood-->⭐ 47<!--/s--> — MIT 的合成 prompt 生成器，可指定长度、前缀与输出大小，经任意 litellm 支持的端点按不同请求速率扫描，并带有按天采样延迟漂移的观察模式。prompt 是合成的；每次运行前会要求确认，因为配置错误可能烧掉 token（v0.9.2，2026-07-01）。
- [modelseed-bench](https://github.com/uniteonline/modelseed-bench) <!--s:uniteonline/modelseed-bench-->⭐ 0<!--/s--> — MIT、零依赖的 Node CLI（`npx modelseed-bench@1.1.0`，即审阅过的版本；同一天稍后发布的 1.2.0 和 1.3.0 未经审阅），对 OpenAI 兼容端点的每个模型发一次流式请求，报告首字延迟、每秒 token 数，以及回复是否为严格 JSON；费用只取端点返回的 `usage.cost` 或你提供的 `--rates` 文件。每个模型只测一次请求，属于抽查而非基准测试；端点不返回 usage 时，它按文本长度估算输出 token，但不计 prompt token，此时 `--rates` 算出的费用会漏掉输入部分。由 Modelseed 运营方开发：默认 preset 指向 Modelseed 自己的 API（v1.1.0 的模型列表里包含 #234 因之被拒的 `claude-opus-5-5-kiro` 线路），`--live` 打印的是 Modelseed 自报的遥测数据，不是你自己跑出的测量。已于 2026-11-30 审阅 v1.1.0 代码：自定义 `--base-url` 必须显式传 `--api-key`，preset 的 key 不会发往其他域名。

### 可用性拨测与状态

- [Artificial Analysis 性能方法论](https://artificialanalysis.ai/methodology/performance-benchmarking) — 公开自身方法的托管基准（v3.0.0，2026-11-03）：每 6 小时测输出速度、TTFT 与端点错误率，覆盖 1k、10k、100k token 输入，取五天平均。它从 Google Cloud Run us-central1 发起，TTFT 含该网络路径，短时故障会被平滑掉；测的是各提供方端点，不是网关。
- [OpenRouter 提供方端点 API](https://openrouter.ai/docs/api/api-reference/endpoints/list-all-endpoints-for-a-model) — 公开每个模型在 OpenRouter 上各提供方端点的 5 分钟、30 分钟、1 天可用率，以及 30 分钟延迟与吞吐分位数。可用率定义为「至少 80% 的尝试成功的分钟」所占比例（只计尝试数不少于 10 次的分钟，限流与调用方导致的失败不计入）；反映的是 OpenRouter 自己的路由流量，2026-11-30 实测部分端点的延迟字段为 null。
- [LiteLLM 健康检查](https://docs.litellm.ai/docs/proxy/health) <!--s:BerriAI/litellm-->⭐ 66.4k<!--/s--> — 提供存活、就绪与逐部署模型健康端点，另有可选的后台探测（默认间隔 300 秒），可把失败的部署移出路由；litellm/enterprise 之外为 MIT。它只能从网关自身的网络位置探测，不是客户路径上的检查（v1.111.1，2026-11-29）。
- [Uptime Kuma](https://github.com/louislam/uptime-kuma) <!--s:louislam/uptime-kuma-->⭐ 96.1k<!--/s--> — MIT 的自托管监控，其 HTTP（方法、请求头、请求体）、JSON 查询与 Push 检查都能指向 chat-completions 端点。没有 LLM 专用监控类型，TTFT 与每秒 token 数需要外部脚本通过 Push 上报（v2.5.12，2026-11-17）。
- [Claude 状态页](https://status.claude.com) — Anthropic 的 Statuspage，提供 JSON API（`/api/v2/summary.json`、`/api/v2/incidents.json`），可作为与自家拨测并列的参照序列。由厂商自己运营，只到组件粒度，不分模型或地区（已核对的最新事件：2026-11-27）。
- [llmstatus.io](https://llmstatus.io/methodology) <!--s:llmstatus/llmstatus-->⭐ 3<!--/s--> — 公开状态板，用自己的付费账号探测各 AI 提供方，并公布检测与失败分类规则；代码为 Apache-2.0（[仓库](https://github.com/llmstatus/llmstatus)），数据另有单独的许可。线上方法页列出 7 个探测点，而仓库的 METHODOLOGY.md（main 最后提交于 2026-08-28）写的是单个新加坡节点；运营方 SoxAI.io 团队同时售卖 API 网关（[soxai.io](https://soxai.io)）。
- [uptime-benchmarks](https://github.com/fastrouter/uptime-benchmarks) <!--s:fastrouter/uptime-benchmarks-->⭐ 0<!--/s--> — FastRouter 厂商自测的脚本与原始 CSV：2026-09-03 经其网关向三个 Claude 模型 ID 发 150 次请求（全部返回 HTTP 200），并从 `usage.provider` 读取实际服务的上游（Bedrock、Vertex 或官方直连）。可借来学习如何归因故障转移，但它只是厂商自测的一个两分钟窗口，且未声明许可。
- [ModelSpeeds](https://modelspeeds.com/methodology) <!--s:lorem111/modelspeeds-data-->⭐ 0<!--/s--> — 每日同步的目录与快照看板，基于 OpenRouter 目录与 `/endpoints` API 追踪多家提供方的托管模型（定价、提示缓存费率、上下文长度、免费档），并提供 MIT 许可的 JSON/CSV 导出（[数据仓库](https://github.com/lorem111/modelspeeds-data)）。流式 TTFT 与 tok/s 快照由运营方单地区运行，测量对象为模型端点而非网关开销。（来源核对于 2026-12-27）。

### 协议保真与一致性

- [MCP Conformance Test Framework](https://github.com/modelcontextprotocol/conformance) <!--s:modelcontextprotocol/conformance-->⭐ 165<!--/s--> — 官方的 MCP 服务端/客户端场景套件，还会按 wire schema 校验每条 JSON-RPC 消息，带按规范修订划分的要求集与供 CI 用的预期失败基线（Apache-2.0，较早的贡献为 MIT）。一次只测一个服务端或客户端，没有网关感知模式；最近一次打 tag 的发布（v0.1.16）是 2026-03-27，多数人直接用 main。
- [Kimi Vendor Verifier](https://github.com/MoonshotAI/kimi-vendor-verifier) <!--s:MoonshotAI/kimi-vendor-verifier-->⭐ 227<!--/s--> — MIT，由 Moonshot AI 厂商自测：用 pytest 检查 chat-completions 契约（参数约束、流式与非流式下按 JSON schema 校验工具调用参数、畸形工具调用请求应返回 HTTP 400、`prompt_tokens` 与预期常量比对），另含准确率基准。阈值针对 Kimi 模型；官方博客称完整流程在两台 8 卡 H20 服务器上约需 15 小时（最近推送 2026-11-26）。
- [Berkeley Function Calling Leaderboard](https://gorilla.cs.berkeley.edu/leaderboard.html) <!--s:ShishirPatil/gorilla-->⭐ 13.1k<!--/s--> — Apache-2.0 的可执行函数调用基准，用 AST 匹配或状态检查打分而非 LLM 裁判，分原生与 prompt 两种模式，可指向 OpenAI 兼容端点。它评的是模型而不是网关，所以网关的影响只体现为同一模型、同一模式下直连与经网关两次运行的差距（榜单最后更新 2026-04-12）。
- [AI Gateway Testkit](https://github.com/trungdlp/ai-gateway-testkit) <!--s:trungdlp/ai-gateway-testkit-->⭐ 3<!--/s--> — Apache-2.0 的 Go CLI，对 OpenAI Responses 与 Anthropic Messages 网关运行带版本的兼容性 profile，给出 PASS、FAIL 或 INDETERMINATE 判定、永久断言 ID，以及逐断言的运行对比。profile 都是非流式，SSE 事件顺序要另用工具；项目较新（创建于 2026-08-27，暂无 tag 发布）。
- [gatewayproof](https://github.com/jayblast-spec/gatewayproof) <!--s:jayblast-spec/gatewayproof-->⭐ 1<!--/s--> — MIT 套件，让请求经 OpenAI 兼容网关到达脚本化的 mock 上游，再与已知的真值比对：流式保真、usage、成本、并发流隔离与流中途错误。需要能把网关的上游指向该 mock，因此适用于自托管与预发网关，不适用于封闭中转；仅支持 chat completions（创建于 2026-09-15）。
- [openai-compatibility-tester](https://github.com/beranekio/openai-compatibility-tester) <!--s:beranekio/openai-compatibility-tester-->⭐ 3<!--/s--> — MIT 的 Docker 镜像，用官方 OpenAI Go SDK 对端点跑一遍（models、chat completions、Responses 与流式），载荷解析失败即以非零退出；同作者的 [anthropic-compatibility-tester](https://github.com/beranekio/anthropic-compatibility-tester) 对 Anthropic Go SDK 做同样的事。其 README 未说明会校验工具调用参数或 token 数（最近推送 2026-11-27）。
- [llm-probe](https://github.com/telagod/llm-probe) <!--s:telagod/llm-probe-->⭐ 22<!--/s--> — 面向 Anthropic Messages 兼容中转的 Go CLI 与 Web 控制台，对协议合规（参数、缓存读写、工具调用链、SSE 事件顺序）、真实性与注入抵抗打分，给出带硬性门槛的加权信任分（README 声明 MIT，但仓库没有许可文件）。权重是作者自己的设计、未经独立验证，README 为中文，最后一次提交是 2026-02-14。
- [lmspeed-audit](https://github.com/LMSpeed/audit) <!--s:LMSpeed/audit-->⭐ 1<!--/s--> — Apache-2.0 的 Node CLI 与 SDK，对 OpenAI Chat Completions、Anthropic Messages 与 OpenAI Responses 跑 26 个探针（SSE 流完整性、工具契约、结构化输出、行为指纹），把执行状态与判定分开报告；可选的模型指纹探针在没有提供校准基线时会弃权。创建于 2026-11-21，尚无独立的使用记录；由 LMSpeed 运营，该公司同时提供托管版。

### 模型与计费完整性

- [Model Equality Testing: Which Model Is This API Serving?](https://arxiv.org/abs/2410.20247) — Gao、Liang、Guestrin，2024-10-26（ICLR 2025）：对 API 样本与参照分布做双样本检验（带字符串核的最大均值差异），每个 prompt 约 10 个样本时中位功效为 77.4%；2024 年夏季，服务四个 Llama 模型的 31 个端点中有 11 个与 Meta 参照权重不一致。它能说明分布有差异，说不出原因，且需要可信参照与重复采样。
- [Are You Getting What You Pay For? Auditing Model Substitution in LLM APIs](https://arxiv.org/abs/2504.04715) — Cai、Shi、Zhao、Song，2025-04-07：在对抗性提供方下比较文本输出统计检验、基准检查与 log-probability 检查，并提出基于可信执行环境（TEE）的证明。结论是纯软件检测在现实对抗条件下不可靠，而 TEE 路线需要提供方自己部署。
- [ShadowAPI](https://github.com/TrustAIRLab/ShadowAPI) <!--s:TrustAIRLab/ShadowAPI-->⭐ 2<!--/s--> — MIT 工具包，复现 [Real Money, Fake Models](https://arxiv.org/abs/2603.01919)（Zhang 等，2026-03-02，ACM CCS 2026）的方法：从效用、安全与身份（LLMmap 指纹加 Model Equality Testing）三方面对比转售 API 与官方 API。论文在其识别出的 17 个 shadow API 中实际审计了 3 个，报告性能差异最高 47.21%、45.83% 的指纹测试身份验证失败；工具包不附带结果或提供方名称，默认每侧跑 3 遍基准，要花真实 token。
- [GateScope](https://github.com/CyberAINet/GateScope) <!--s:CyberAINet/GateScope-->⭐ 2<!--/s--> — MIT，是 [Behavioral Consistency and Transparency Analysis on LLM API Gateways](https://arxiv.org/abs/2604.21083)（Lin 等，2026-04-22，ACM IMC 2026）的参考实现：用基于官方 API 响应训练的分类器检测模型切换，用 25 轮对话检测静默截断，核对含缓存 token 的计费准确性与延迟波动，并以此测了 10 个商用网关（摘要未点名）。需要官方 API 样本来训练分类器，两侧都要付 token；仓库只提供采集与训练代码，不含数据。
- [LLMmap](https://github.com/pasquini-dario/LLMmap) <!--s:pasquini-dario/LLMmap-->⭐ 535<!--/s--> — MIT 指纹工具，来自 Pasquini、Kornaropoulos、Ateniese（[arXiv:2407.15847](https://arxiv.org/abs/2407.15847)，2024-07-22，USENIX Security 2025），用约 8 条精心构造的查询识别端点背后的模型，论文中对 42 个版本的准确率超过 95%，仓库自带覆盖 52 个 LLM 模板的开集模型。作者自己指出，面对资源充足的对手，对抗手段可能很难甚至无法防住（最近推送 2025-07-24）。
- [Your Agent Is Mine: Measuring Malicious Intermediary Attacks on the LLM Supply Chain](https://arxiv.org/abs/2604.08407) — Liu、Shou、Wen、Chen、Fang、Feng，2026-04-09：用受控的工具调用请求和研究者自有的金丝雀凭证，探测 28 个付费与 400 个免费 LLM API 路由。1 个付费和 8 个免费路由向返回的工具调用注入了恶意代码，2 个使用了自适应逃避触发，400 个免费路由中有 17 个动用了 AWS 金丝雀凭证，1 个转走了研究者自有 ETH 密钥里的资金；它测的是路由的安全性而不是模型身份，也没有找到作者 Mine 代理的仓库链接。
- [api-relay-audit](https://github.com/toby-bridges/api-relay-audit) <!--s:toby-bridges/api-relay-audit-->⭐ 948<!--/s--> — AGPL-3.0 单文件 Python 脚本（标准库加 curl），对 OpenAI 或 Claude 兼容中转做 14 步审计：通过输入 token 多出量发现隐藏 prompt 注入、上下文截断、工具调用与包安装命令被改写、SSE 异常和模型替换迹象，输出 LOW/MEDIUM/HIGH 评级的 Markdown 或 JSON 报告。这是参考上文路由论文的独立项目；其 README 声明它不能证明中转安全，自述的模型身份与延迟只是信号而非证据（v2.5.0，2026-10-10）。
- [The More It Says, the More You Pay: A Black-Box Audit of Provider-Side Token Inflation in LLM Services](https://arxiv.org/abs/2609.20370) — Chen 等，2026-09-17：发出一次受控的「拉长输出」请求，输出本身已被人为拉长时，额外产生的 token 会少得多；在四个开源模型上平均检出率 85.1%、误报低于 2%，并标出 15 个未点名真实服务中的 7 个。标记只表示与输出被填充一致，不是多收费的证据；另一篇 [Token Inflation](https://arxiv.org/abs/2605.30040)（Hoque 等，2026-05-28）表明依赖提供方所给推理数据的审计方法可以被绕过。
- [llm-api-purity-check](https://github.com/yiios/llm-api-purity-check) <!--s:yiios/llm-api-purity-check-->⭐ 5<!--/s--> — MIT 零依赖 Node.js（>=18）命令行工具，对你指定的中转（OpenAI Chat、OpenAI Responses 或 Anthropic Messages）做探测：三次请求的 A/B/C 检查隐藏提示词注入、用两次相同请求检查提示缓存命中、SSE 流式与输出 token 虚增，并以数字指纹对照内置的 38 模型库判断模型身份，另有可选的 Anthropic thinking 签名与图片透传检查。其 HTTP 请求只发往你提供的 base URL（对提交 e15901a 源码的静态阅读，2026-12-03）。黑盒探测无法对付能识别测试流量的代理，指纹库对未收录的模型不作判定，项目较新（创建于 2026-11-26，v1.4.0）且尚无独立验证；由作者自荐，作者同时运营托管的 AIAPIPK 验证服务。

### 安全与护栏测试

- [garak](https://github.com/NVIDIA/garak) <!--s:NVIDIA/garak-->⭐ 13.8k<!--/s--> — NVIDIA 的 Apache-2.0 扫描器（[arXiv:2406.11036](https://arxiv.org/abs/2406.11036)，2024-06-16），运行静态、动态与自适应探针（提示注入、越狱、编码攻击、数据泄露），按探针报告失败率。测网关请用它的 REST 或 LiteLLM generator，因为普通 OpenAI generator 不能覆盖 base URL；失败率是检测器标出的抽样尝试占比，不是安全证明，也分不清是网关还是上游模型的行为（v0.17.1，2026-10-16）。
- [PyRIT](https://github.com/microsoft/PyRIT) <!--s:microsoft/PyRIT-->⭐ 5.5k<!--/s--> — Microsoft AI Red Team 的 MIT 工具包（CLI 扫描器、GUI 与 Python 框架），用于自动扫描与自适应多轮攻击，目标支持 OpenAI 兼容 chat、HTTP 与 WebSocket。攻击质量取决于你配置的攻击者与打分模型，不同配置的结果不可比（v1.2.1，2026-11-18）；更早的 Azure/PyRIT 仓库已归档。
- [Promptfoo](https://github.com/promptfoo/promptfoo) <!--s:promptfoo/promptfoo-->⭐ 29k<!--/s--> — MIT 的评测与红队 CLI/库，可通过 base URL 环境变量指向任意 OpenAI 兼容网关（v0.126.0，2026-11-18）。项目于 2026-03-09 宣布加入 OpenAI 并保持 MIT；红队攻击输入默认由 Promptfoo 的远程服务生成，除非设置 `PROMPTFOO_DISABLE_REDTEAM_REMOTE_GENERATION=true`，文档提醒这样生成的攻击质量较低。
- [Giskard](https://github.com/Giskard-AI/giskard-oss) <!--s:Giskard-AI/giskard-oss-->⭐ 6k<!--/s--> — Apache-2.0 的 Python 库（v3：giskard-checks 与 giskard-scan），用于评测与漏洞扫描，覆盖提示注入、越狱与有害内容；扫描目标是一个 Python callable，所以测网关要写一个小适配函数去调用它的 OpenAI 兼容 URL。v3 是重写版，v2 不再积极维护；扫描结果取决于生成攻击和评判输出的那个 LLM（giskard-scan v1.0.2，2026-11-16）。
- [Snyk Agent Scan](https://github.com/snyk/agent-scan) <!--s:snyk/agent-scan-->⭐ 3.4k<!--/s--> — Apache-2.0 扫描器（GitHub 会把原 Invariant Labs 的 mcp-scan 仓库重定向到这里），发现机器或配置里的 MCP 服务器与 agent skill，并标出其描述中的提示注入、敏感数据处理与恶意载荷；把远程 MCP 网关列为一个服务器即可扫描它。它检查的是 MCP 元数据而不是聊天流量，需要 SNYK_TOKEN（免费档有每日额度），且会启动 stdio 服务器，应在沙箱里运行（v0.7.1，2026-11-24）。
- [Cisco MCP Scanner](https://github.com/cisco-ai-defense/mcp-scanner) <!--s:cisco-ai-defense/mcp-scanner-->⭐ 1.2k<!--/s--> — Apache-2.0 的 MCP 服务器、工具、prompt 与资源扫描器，组合 YARA 规则、LLM 分析与 Cisco AI Defense API，可作 CLI、SDK 或 REST 服务，也能在 CI 中离线运行。LLM 与 Cisco 引擎需要各自的凭证，YARA 引擎只匹配已知模式，检查的是服务器定义而不是网关对实时流量做了什么（v4.8.7，2026-10-20）。
- [CacheProbe](https://github.com/Ryan5453/cacheprobe) <!--s:Ryan5453/cacheprobe-->⭐ 1<!--/s--> — MIT 的计时侧信道测试工具，来自 Fahey（[arXiv:2605.30613](https://arxiv.org/abs/2605.30613)，2026-05-28，SAGAI '26），检查网关共用的上游凭证是否让不同账号之间泄露 prompt 缓存命中；论文发现三家提供方在 OpenRouter 默认模式下存在共享，直连 API 或 BYOK 则相互隔离，各提供方的效应大小不同。只有一位作者、只研究了一个网关，计时受负载影响，且它测的是隔离性而不是计费（最近推送 2026-11-04）。

## 📊 评测速递

**厂商运行的网关开销测试：** ENTERPILOT/ai-gateway-reproducible-benchmark（收录于「测试与审计网关」）在 AWS c7i.large 上以模拟上游比较 GoModel、Bifrost、LiteLLM、Portkey、TensorZero、OmniRoute 与 LLMGateway。最近一次记录的运行（`20261111-140559`，2026-11-11）为每种变体 20,000 次请求、并发 10、3 轮；更早的运行参数不同，对比时必须区分并发、版本与沿用的历史测量。作者维护 GoModel；本清单于 2026-11-30 重新读取了测试工具和公开结果，未重跑性能测试。复现：克隆该仓库后运行 `./run.sh`（会创建付费 AWS 资源）。


*持续更新的模型 / 定价 / 网关评测摘要——**最新在前，每条都标注日期与来源。** 这是变化最快的「信号层」；想要我们自己**可复现**的成本表与模型评分卡，见[完整评测集](BENCHMARKS.zh-CN.md)。发现值得收录的新评测？[来提交](CONTRIBUTING.md)。*

| 日期         | 分类      | 结论                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     | 来源                                                                                                                                |
| ---------- | ------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------- |
| 2026-11-30 | ⏱️ 性能   | **配套基准在中立跑机上重跑：每请求增加延迟 Kaeso 0.7.4 为 0.22 ms、GoModel v0.2.7 为 0.41 ms、Bifrost（transports v2.7）为 0.57 ms、Portkey OSS 1.15.2 为 1.27 ms、LiteLLM 1.111.1 为 6.62 ms。** 由本清单的配套项目运行，非厂商自测：GitHub 托管跑机、mock OpenAI 上游，每个网关 7 轮 × 25 个顺序请求，取各轮中位数的中位数；测的是单请求开销，不是吞吐。注意事项：Kaeso 运行时没有开请求日志，不严格等价；LiteLLM 现在没有 master key 就拒绝启动，所以这次每个请求都带鉴权，而 7 月的 5.83 ms 是 v1.91.1、未开鉴权，变化不归因于单一原因。Bifrost 自 transports v2.2.6（2026-10-06）起对新部署默认开启推理鉴权，测试工具现在把它关掉，与之前各次跑批一致。同一天更早的一次跑批（修复之前、跑机更慢）测得 Kaeso / GoModel / Portkey OSS / LiteLLM 为 0.45 / 0.74 / 1.74 / 10.78 ms：不同跑机之间绝对值最多差约 2 倍，排序不变，所以只在同一次跑批内比较网关。同一次运行的协议保真度：LiteLLM、GoModel、Kaeso 与 Bifrost 在 OpenAI 路径上 3/3、Anthropic 客户端到 OpenAI 上游 3/3；Portkey OSS 的流式请求再次报错，其已发布的 OpenAI 路径结果仍为 1/3，且在 header-config 模式下不提供跨格式路径。 | [llm-gateway-bench 运行记录](https://github.com/cuihuan/llm-gateway-bench/actions/runs/46358449282) · [更早一次](https://github.com/cuihuan/llm-gateway-bench/actions/runs/46344329612) · `data/overhead.json` |
| 2026-11-19 | 🔐 数据泄露  | **一项金丝雀令牌研究发现，提示词在三家 AI 推理托管商处被盗，并被市场转售方读取，其中包括标记了零数据保留（ZDR）的请求。** Dragos 是安全厂商，2026 年 7 月至 11 月间通过多个路由器和市场发出近 200 万条提示词，埋入唯一的金丝雀 URL、DNS 名称，以及绑定到空白且全程日志的账号上的真实 AWS 密钥，并用图片 URL 回调追踪了约 2,000 条路由。报告称：三家托管商出现窃取（最早在 7 月中旬；其中最大一起涉及数百把埋入的 AWS 密钥，10 月下旬时段内的请求全部被盗，部分在供应商前门、模型运行之前就被截获；另外两起中被盗的请求里有标记 ZDR 的）；挂最低价并记录请求的市场卖家随后尝试使用埋入提示词里的凭据和秘密 URL；一家中国 AI 实验室抓取了 7 至 10 月间发出提示词里超过一半的秘密 URL，其中标记 ZDR 的约三分之二；数百条路由含有身份不明的中间跳。Dragos 没有点名这三家供应商，也没有给出各供应商的样本量。OpenRouter 在 2026-11-22 的回应中下线了三家供应商，并取消 125 个端点的 ZDR 资格。ZDR 标记只是请求而不是证明，所以要做供应商白名单，并独立核验数据保留。 | [Dragos](https://www.dragos.com/blog/ai-supply-chain-security-canary-tokens) · [OpenRouter 回应](https://openrouter.ai/blog/announcements/data-processing-incidents-on-inference-providers/) |
| 2026-11-09 | 🎯 准确率   | **103 个 serverless 端点中有 24 个，在统计上低于同一开源权重模型的自托管参照。** Artificial Analysis（独立机构）在 2026-10-08 至 2026-11-04 间，对覆盖六个模型的 103 个端点跑了 BFCL-500 工具调用、HLE-250 推理和 AA-LCR-25 长上下文（约 100K 输入、重复 25 次），把每个端点的得分表示为厂商官方权重上 vLLM 或 SGLang 参照的百分比；整个 95% 区间低于 100 才算「低于」。分布并不均匀：DeepSeek V4.1 Flash 22 个持平、0 个低于；GLM-5.3 16 个持平、10 个低于（指数 67.2 至 99.3）。报告点名的原因：输出上限卡在 16K 至 32K token、同样设置下推理 token 变少、工具调用参数返回错误类型或被 JSON 转义成文本、固定超时或流提前结束。GLM-5.3 Flash 的三个 FP4 端点与 FP8 参照持平（97.2 至 104.2）；OpenRouter 自己的厂商自测（2026-10-20，六个 Qwen3.8 27B 端点、240 个任务）在 fp16、fp8、fp4 上得分为 98.3% 至 99.2%。模型 slug 不等于质量保证，所以兜底与最低价路由应按实测准确率锁定供应商，而不是按价格或精度标签。 | [Artificial Analysis](https://artificialanalysis.ai/articles/endpoint-accuracy-index-v1-1) · [OpenRouter 量化测试](https://openrouter.ai/blog/insights/llm-quantization/) |
| 2026-11-05 | 🔎 中转审计  | **20 家第三方 LLM API 中转里，5 家在相同请求下比官方 API 多报 4,200 至 60,000 个输入 token，4 家在工具被禁用时仍返回了工具调用。** 学术研究（arXiv 2611.07650，Wu 等；本清单只读了摘要），对象是提供 GPT-6 Astra 与 Claude Opus 5 的中转。把知识问答的回答与按批次匹配的官方回复比较，第一轮标出 10 家低价中转中的 7 家、10 家同价或更高价中转中的 2 家；但复测 35 组配对时，有 7 组按原规则翻转了标记，所以单次标记不稳定。对固定的非对抗代码工作负载筛查了 3,332 条回复，未确认任何注入。在能核对余额的 6 个服务上，扣费与按标价计算的上报用量一致。宣传的模型名与价格并不能证明可靠，所以要用相同请求把 `usage.prompt_tokens` 与官方基准对比，并长期重复审计。 | [arXiv 2611.07650](https://arxiv.org/abs/2611.07650) |
| 2026-10-31 | 🧭 路由审计  | **RouterArena 把两个路由器移出榜单，原因是它们在公开题上的选择与「哪个答案被判对」高度吻合。** 由这个开放榜单的维护者（RouteWorks，Apache-2.0）对榜上每个路由器重复了 2026-09-28 暂停 Paix2-router 时用的那项检查。R2-Router 在候选模型意见不一的 289 道公开题中有 288 道选中了答对的模型（99.7%，其最佳单模型为 69%），在公开题上比其他团队用同样模型的答案高 10.4 分，在其余题上则是 -0.7；AgentForge 在 385 道中选对 376 道（97.7%），分别为 +11.3 和 0.0。两者都已下架，待重新提交；本清单上次检查时三个 issue 仍未关闭。榜单排名的可信度取决于防止拟合评测数据的措施，所以启用任何「智能路由」功能前，先在自己的流量上复测。 | [RouterArena #258](https://github.com/RouteWorks/RouterArena/issues/258) · [#259](https://github.com/RouteWorks/RouterArena/issues/259) · [#211](https://github.com/RouteWorks/RouterArena/issues/211) |
| 2026-10-04 | 🔒 安全    | **在 LiteLLM 中，一个租户可以通过共享的冷却记录把另一个租户的流量推向兜底；按租户划分冷却后，受害方兜底从 54/60 降到 0/60。** 学术论文（arXiv 2610.05089，Gao 等），测试对象是原版 LiteLLM v1.99.0，使用已鉴权的代理和自托管 vLLM。被某个 Key 的 RPM 限制拒绝的请求，会把调用方提供的已知部署标识带进失败处理，于是两个被拒请求就能让另一租户走兜底，且零次上游调用；被放行的流量还会留下冷却记录，在容量恢复后继续生效。54/60 到 0/60 来自五组配对的四 worker 运行。论文称当时维护者披露尚在进行；v1.99.0 远落后于当前的 v1.111 系列，本清单没有找到上游是否已修复的证据。多租户代理上，请核对你的版本，或把冷却按租户隔离。 | [arXiv 2610.05089](https://arxiv.org/abs/2610.05089) |
| 2026-10-02 | 🧭 路由    | **六个商用路由器在成本相同时，没有一个胜过在两个精选模型之间随机选择，有的还落后超过 10 个点。** arXiv 2610.02762（Wang、White 等，Fastino Labs，一家公司）测试了 OpenRouter、Microsoft Azure、vLLM、Not Diamond、Nadir 与 Orca 的路由器，覆盖 14 种设置、八类任务，并把差距归因于四种模式：难度盲区、长度反转、语义匹配和候选名单次优。另外两篇论文指向同一方向：2611.34825（四个基准、66 个 LLM）发现通用的路由增强并不能稳定胜过最佳单模型；2608.23023 发现 4,116 个模型—问题对中有 5.37% 在完全相同的重跑中得分不同，所以路由器的小幅领先可能只是噪声。付费开启自动路由之前，先在自己的流量上与固定的双模型分流对比。 | [arXiv 2610.02762](https://arxiv.org/abs/2610.02762) · [2611.34825](https://arxiv.org/abs/2611.34825) · [2608.23023](https://arxiv.org/abs/2608.23023) |
| 2026-09-29 | 📉 差异    | **同一个开源权重模型，在不同推理供应商之间，价格并不能可靠地预测质量或可用性。** arXiv 2609.37902（He 等，学术）对六个开源模型的线上端点分三个波次、多种任务做了测量。质量、延迟、可用性与价格都因供应商而异；价格更高的供应商始终更快；有一个部署在知识类任务上接近正常，在多步推理上严重退化。作者提出一个路由器（FACET），先对每个「供应商—任务」组合做可行性认证再分流。方向与上文 Artificial Analysis 指数一致（这是本清单的解读）。只按标价在同一模型的供应商之间路由，可能把流量送到退化的端点，所以网关需要按供应商、按任务的健康与质量探测。 | [arXiv 2609.37902](https://arxiv.org/abs/2609.37902) |
| 2026-09-17 | 🧾 计费审计  | **一项黑盒审计把 15 个真实 LLM API 服务中的 7 个标为「与供应商侧 token 膨胀一致」。** arXiv 2609.20370（Chen 等，学术）定义了五种膨胀攻击，每种都让平均输出长度超过干净基线的 10.2 倍，并提出一种无需可信本地参照模型的单探针审计：在四个开源权重模型上，平均检出率 85.1%，误报率低于 2%。这 15 个服务都通过 OpenAI 兼容端点提供 GPT 系列模型，且已匿名；「一致」是论文的措辞，并不证明有主观意图。输出 token 可以在不影响任务质量的情况下被膨胀，所以应把计费用量与独立的 token 计数或受控加长探针交叉核对，而不是直接信任上游的 usage 字段。 | arXiv 2609.20370 |
| 2026-08-18 | 🧊 缓存泄露  | **五个开源网关在共享上游 Key 下暴露了跨客户的提示缓存读取，被测的 28 个 OpenRouter 标签中也有 12 个如此。** 学术论文（arXiv 2608.17485，Sun 等）沿缓存查找与写入追踪客户身份。能鉴别多个主体的五个网关是 NewAPI、uni-api、MetaAPI、LiteLLM 和 Sub2API；默认都没有把客户绑定到上游凭据，在共享凭据下，五个都在 OpenAI 与 Anthropic 两家上暴露了跨客户的缓存读取。在一周的 OpenRouter 流量抽样中，测试覆盖了 80.5% 的可测 token 量，出现跨账号读取的 12 个标签占其中 33.7%。建议的命名空间拆分，按模型估算成本高 1.7% 至 2.5%。前提是共享上游凭据，并不是说每个部署都会泄露。相关论文 CacheTracer（arXiv 2608.20732）在取自 39 个转售端点的 636 组配对中，发现 37.1% 的配对共享前缀缓存。如果一个上游凭据服务多个客户，就把每个客户绑定到各自的 Key，或使用经过鉴权的缓存命名空间。 | [arXiv 2608.17485](https://arxiv.org/abs/2608.17485) · [CacheTracer 2608.20732](https://arxiv.org/abs/2608.20732) |
| 2026-07-29 | 🤖 MCP  | **五个 MCP 网关里只有一个跟进了无状态重写，而且是在规范发布次日。** 用 2026-07-28 版新增与删除的两个标记做代码搜索探测——`server/discover` 与 `Mcp-Session-Id`：**agentgateway** 实现了新的发现 RPC（3 处命中）**并同时保留**旧握手，还写了一份版本协商设计，把重写前后的客户端与服务端桥接起来；**Lunar MCPX、Envoy AI Gateway 与 Docker MCP Gateway** 的 `server/discover` 命中为零，仍停在规范已删除的会话模型上。如果你现在的 Agent 集群是混版本的，这层协商就是"代理能用"与"退回兜底路径"的区别。逐网关证据见 [`data/mcp_gateways.json`](data/mcp_gateways.json)。                                                                                                                                                                                       | [agentgateway MCP README](https://github.com/agentgateway/agentgateway/blob/main/crates/agentgateway/src/mcp/README.md)           |
| 2026-07-29 | 💰 定价   | **本周最便宜的模型没进我们的成本表，而"为什么没进"才是重点。** Qwen3.7 Flash（2026-07-27 上架，100 万上下文，阿里官方模型页列出五个地域）按**输入长度分档**计价：32K 以下 $0.03/$0.13、到 256K 为 $0.10/$0.40、256K 以上 $0.20/$0.80。放进我们四个场景一算，"最便宜"就分裂了：生成密集的报告任务它赢（**$0.013 vs $0.028**）、输入密集的总结也赢（$0.011 vs $0.015），但编码 Agent 会话输给 DeepSeek V4-Flash（$0.025 vs $0.021）、百万 token 对话月更是输一倍多（**$0.50 vs $0.21**）——因为 DeepSeek 在整个 100 万窗口内是平价不分档。在阿里计费页收录它之前，它不进 [BENCHMARKS](BENCHMARKS.zh-CN.md)：那个页面目前只到 3.6-Flash，所以上面的数字来自 OpenRouter 的机读接口，而非厂商价格表。                                                                                                  | [OpenRouter API](https://openrouter.ai/api/v1/models)                                                                             |
| 2026-07-28 | 💰 定价   | **月度核验：13 项模型定价逐一对照官方页，12 项完全一致。** 唯一破的不是涨价而是**静默退役**——Grok 4（2026-05-15 退役）旧 slug 仍在服务、按 grok-4.3 计费（$1.25/$2.50），**比我们记录的 $3/$15 便宜 2.4 倍**。给网关配置的教训：按带日期的 slug 固定模型、盯退役公告而不只是价格页——退役 slug 会同时悄悄换模型和换账单。                                                                                                                                                                                                                                                                                                                                                                             | [models.json](data/models.json)                                                                                                   |
| 2026-07-27 | 💰 定价   | API 定价市场已覆盖 **15 家供应商、194 个模型**——全输入/输出区间价差约 **2,500×**：在列最便宜输入 **Llama 3.1 8B（$0.02/百万）** vs 最贵输出 **Claude Mythos 5（$50.00/百万）**（据站内标价自行计算）；最便宜旗舰输入仍是 **DeepSeek V4 Flash（$0.14/百万）**。                                                                                                                                                                                                                                                                                                                                                                                                | [aipricing.guru](https://aipricing.guru)                                                                                          |
| 2026-07-10 | 🔌 跨格式  | **最难的路径，横跨 3 个网关实测**——Anthropic 客户端（如 Claude Code）路由到 OpenAI 模型，被报最多的"工具调用坏了"。中立 CI 跑机：**LiteLLM v1.91.1 — 3/3 · Bifrost — 3/3 · Portkey OSS — 不提供该路径**（其 `/v1/messages` 只认 anthropic provider）。LiteLLM 与 Bifrost 都能干净翻译；Portkey OSS 在 header 自托管配置下不暴露这条路。版本提醒：LiteLLM 的 `/v1/messages` 传输路径变过（≤1.57.x 走 Chat Completions → ≥~1.9x 与 Bifrost 都走 OpenAI **Responses API**，指向只支持 chat-completions 的上游会 `KeyError('created_at')`）——**务必锁版本**。可复现：`node probe/xformat.mjs --gateway <名称> --messages-url <你的 /v1/messages>`（方法见[十分钟自测](docs/protocol-translation.zh-CN.md#5-十分钟验证你自己的网关)）。 | [xformat.json](https://github.com/cuihuan/llm-gateway-bench/blob/main/data/xformat.json)                                          |
| 2026-07-09 | 🆓 免费额度 | **11 家厂商免费额度逐行审计，全部对照厂商自己的文档核实**：Google 已把 Gemini 免费档限额藏进登录后台；Mistral 免费模式**默认拿你的数据训练**（需手动关闭）；Together AI 的 `-free` 模型**已全部下线**（最低预充 $5）；Kimi 从来不免费（先充 $1）。机器可读，CI 强制 ≤30 天复审。                                                                                                                                                                                                                                                                                                                                                                                                        | [free_tiers.json](data/free_tiers.json)                                                                                           |
| 2026-07    | 🔌 保真度  | **首个独立协议保真度测试**——网关能否完整转发工具调用/流式/usage（第一大真实故障）？**LiteLLM 3/3 · Bifrost 3/3 · Portkey OSS 1/3**——Portkey OSS 的 custom-host 流式在干净 CI 跑机上抛内部错误（非流式正常；托管产品未测）。可复现：`node probe/fidelity.mjs --gateway <名称> --gateway-url <你的 /v1/chat/completions>`；`--gateway self-test` 一条命令即可自测探针本身。                                                                                                                                                                                                                                                                                                    | [llm-gateway-bench](https://github.com/cuihuan/llm-gateway-bench/blob/main/data/fidelity.json)                                    |
| 2026-07    | ⏱️ 性能   | **首个独立网关开销横评**（同一中立 CI 跑机、mock 上游、不含厂商宣传）：每请求增加 **Bifrost 0.62 ms** · **Portkey OSS 2.65 ms** · **LiteLLM 5.83 ms**。Bifrost「最快」方向属实（比 LiteLLM 低 ~10×，而非宣传的 50×）；Portkey「<1ms」在共享 CI 硬件上未复现。`node probe/overhead.mjs` 可复现；欢迎 PR 加测。                                                                                                                                                                                                                                                                                                                                                     | [llm-gateway-bench](https://github.com/cuihuan/llm-gateway-bench/blob/main/data/overhead.json)                                    |
| 2026-07    | 📈 采用   | **多模型已是默认架构**——1,000+ 受访 AI 工程师中 **87% 在同时使用多个模型**（44% 按任务类型路由、11% 按成本），**75% 因成本调整用量**，成本是生产环境**第二大被监控指标**（仅次于质量）。只有 20% 把可靠性放进选型前三——故障转移仍被低估。                                                                                                                                                                                                                                                                                                                                                                                                                                        | [Amplify Partners](https://www.amplifypartners.com/blog-posts/the-2026-ai-engineering-report)                                     |
| 2026-07-02 | 🛡️ 可靠性 | **Anthropic 曾依出口管制令全球下线 Fable 5 与 Mythos 5** 约 3 周，商务部撤销管制后恢复（7 月 2 日回到 Claude 平台/Code）——单厂商架构没有退路、多厂商路由才是对冲，这是最鲜活的提醒。                                                                                                                                                                                                                                                                                                                                                                                                                                                                 | [CNBC](https://www.cnbc.com/2026/06/30/anthropic-says-trump-admin-has-lifted-export-controls-on-claude-fable-5-and-mythos-5.html) |
| 2026-06-23 | 🚀 网关   | **Envoy AI Gateway 发布 v1.0**（生产 GA）——CNCF/Envoy 生态、Kubernetes 原生的多厂商数据面（厂商故障转移、token 限流、MCP 支持）正式转入稳定版。                                                                                                                                                                                                                                                                                                                                                                                                                                                                                | [Envoy](https://aigateway.envoyproxy.io/blog/v1.0-release-announcement/)                                                          |
| 2026-06    | 📈 采用   | ChatGPT 周活已达 **~9 亿**、日处理 **>25 亿次查询**——需求扩张与价差几乎同速。                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   | [DemandSage](https://www.demandsage.com/chatgpt-statistics/)                                                                      |
| 2026-04    | 📡 遥测   | **生产遥测印证了调研结论**——基于 1,000+ 企业的真实 LLM 流量：**>70% 在用 3+ 个模型**，OpenAI 份额一年内 **75% → 63%**（Gemini +20pp、Claude +23pp），3 月**限流占全部 LLM 错误约 ⅓**（840 万次），且**仅 28% 的调用有缓存命中**、系统提示词吃掉 69% 的输入 token——路由、故障转移和缓存被可测量地低配了。                                                                                                                                                                                                                                                                                                                                                                         | [Datadog](https://www.datadoghq.com/state-of-ai-engineering/)                                                                     |
| 2026-01    | 📡 遥测   | **100 万亿 token 真实网关流量研究**（OpenRouter × a16z）：开源权重模型已占 **~⅓ token 量**；没有单个开源模型能长期占 20–25% 以上（快速轮替）；降价 10% 只带来 ~0.5–0.7% 用量增长——**驱动换模型的是质量，不是价格**。                                                                                                                                                                                                                                                                                                                                                                                                                                       | [arXiv](https://arxiv.org/abs/2601.10088)                                                                                         |
| 2025-12    | 💰 支出   | **企业 LLM API 支出在持续换厂商**——Anthropic 40% · OpenAI 27%（2023 年曾 50%）· Google 21%（$125 亿企业模型 API 支出，n=495；披露：Menlo 是 Anthropic 投资方）。这种规模的厂商轮替，就是别把单一厂商写死的商业理由。                                                                                                                                                                                                                                                                                                                                                                                                                              | [Menlo Ventures](https://menlovc.com/perspective/2025-the-state-of-generative-ai-in-the-enterprise/)                              |

<details>
<summary>💸 <b>同样 ¥100（≈ $14.66），各模型能读多少？</b> 把 ~500× 价差讲具体。</summary>

¥100 能买到的**输入+输出 token** 量，按模型（混合估算 · 数据快照 **2026-06-21** · [aipricing.guru](https://aipricing.guru)）：

| 级别      | 模型                    | ¥100 能买 token | ≈ 中文字数  |
| ------- | --------------------- | ------------- | ------- |
| 🥇 极致省钱 | **DeepSeek V4 Flash** | 3521 万        | ~2639 万 |
| 🥇 极致省钱 | GPT-4.1 nano          | 2958 万        | ~2218 万 |
| 🥇 极致省钱 | GPT-5.4 nano          | 1020 万        | ~765 万  |
| 💚 性价比  | GPT-5.4 mini          | 283 万         | ~212 万  |
| 💚 性价比  | DeepSeek V4 Pro       | 283 万         | ~212 万  |
| 🧠 推理   | o3                    | 148 万         | ~111 万  |
| 🏁 旗舰   | Gemini 2.5 Pro        | 131 万         | ~98 万   |
| 🏁 旗舰   | GPT-5.5               | 42 万          | ~32 万   |
| 🏁 旗舰   | GPT-5.5 Pro           | 7 万           | ~5 万    |

> **一句话：** ¥100 在 DeepSeek V4 Flash 上能读 **~2639 万字**（约 **52 套《三体》**），在 GPT-5.5 Pro 上只够 **~5 万字**（一篇短篇小说）。选模型就是选「钱的缩放比例」——[性价比优先](#-性价比优先)那一档的网关，存在的意义正是吃下这个价差。

</details>

## 📰 行业动态

*倒序排列，只留最近约 3 个月。更早的条目收进本节末尾的折叠块，或退回到承载其证据的章节或数据文件——不是删除，只是移出「最新」。条目审阅：2026-11-30 · 最近一次清理：2026-11-30。*

- **2026-11-30** · **模型下线与静默改路由集中在今天到明年 1 月** —— Anthropic 在 2026-11-30 下线 `claude-sonnet-4-5-20250929`（替代为 `claude-sonnet-5-5`），同日移除 Opus 4.8 的 fast 模式，并在 2027-01-22 下线 `claude-opus-4-5`。OpenAI 在 2026-12-11 关停 gpt-5、gpt-5-mini、gpt-5-nano、o3 与 o3-pro，在 2027-01-14 关停 GPT-4o、4o mini、4.1 与 4.1 mini。月之暗面自 2026-10-31 起不再向新注册用户开放 K2 系列，计划在 12 月底前下线。Google 自 2026-12-01 起把 `gemini-2.5-pro` 路由到 `gemini-3.8-flash`、把 `gemini-2.5-flash` 路由到 `gemini-3.5-flash-lite`，按目标模型的价格计费，并伴随破坏性 API 变更（thought signature 校验、`thinking_level` 取代 `thinking_budget`、移除采样参数与 prefill）；Gemini 4 Carbon 的 $2/$10 推广价也在 11 月 30 日结束，其页面写明 2026-12-01 起为 $4/$20。阿里云已在 11 月 25 日把 `qwen4-max-preview`（Token Plan 条目）自动路由到 `qwen4-max`，并取消预览折扣。请检查故障转移链与默认别名里是否还有这些 ID，固定使用明确的模型 ID，并在 usage 里报告的模型发生变化时告警。([Anthropic 下线公告](https://platform.claude.com/docs/en/about-claude/model-deprecations) · [Anthropic 发布说明](https://platform.claude.com/docs/en/release-notes/api) · [OpenAI 下线公告](https://developers.openai.com/api/docs/deprecations) · [Moonshot](https://platform.moonshot.ai/docs/pricing/chat) · [Google changelog](https://ai.google.dev/gemini-api/docs/changelog) · [Gemini 4 Carbon](https://aistudio.google.com/docs/whats-new-gemini-4-carbon) · [阿里云](https://www.alibabacloud.com/help/en/model-studio/newly-released-models))
- **2026-11-24** · **LiteLLM 在 2026 年第四次被列入 CISA KEV，并在两天内又披露约十条安全公告** —— CISA 于 11 月 18 日把 CVE-2026-40217 列入 KEV，处置期限 2026-12-02。它是自定义代码 guardrail 端点 `POST /guardrails/test_custom_code` 的沙箱逃逸，默认配置下需要 proxy-admin 凭证，公告称在 1.83.11 修复，与 CVE-2026-42208、CVE-2026-42271、CVE-2026-59822 并列。另外，GHSA-7hp6-4w63-5g45 / CVE-2026-114612（critical，9 月 30 日）让已认证的 `internal_user` 分两步伪造 `proxy_admin` 令牌——同一个密钥既用于加密机密、又用于签发会话令牌——随后经 MCP stdio 端点执行命令；唯一的缓解办法（`EXPERIMENTAL_UI_LOGIN=false`）会让 CLI SSO 与 Claude Code 网关登录失效。GHSA-w4c7-34wj-hqm8（critical，10 月 27 日）让未认证调用方读取并外传进程环境等本地文件，其中含主密钥与各厂商 Key，但仅限带 Enterprise 许可证的代理。11 月 23 至 24 日又披露约十条，包括 JWT/SSO 邮箱回退可登录成他人（CVE-2026-93355，high，1.111.0 修复）、请求里携带的 `api_key`/`api_base` 被加入共享部署列表（high）。请升到 1.111.0 或更高（11 月 25 日发布），不要把代理暴露在公网，并把消费日志与回调当作含机密的数据处理。([CISA KEV](https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json) · [GHSA-wxxx-gvqv-xp7p](https://github.com/BerriAI/litellm/security/advisories/GHSA-wxxx-gvqv-xp7p) · [GHSA-7hp6-4w63-5g45](https://github.com/BerriAI/litellm/security/advisories/GHSA-7hp6-4w63-5g45) · [GHSA-w4c7-34wj-hqm8](https://github.com/BerriAI/litellm/security/advisories/GHSA-w4c7-34wj-hqm8) · [GHSA-w5h5-479w-p5hx](https://github.com/BerriAI/litellm/security/advisories/GHSA-w5h5-479w-p5hx) · [GHSA-m8fp-3f3g-j5p7](https://github.com/BerriAI/litellm/security/advisories/GHSA-m8fp-3f3g-j5p7))
- **2026-11-20** · **Anthropic 与 OpenAI 在相隔八天内，先后把转售与中间平台接入写进了使用政策** —— Anthropic 使用政策自 11 月 12 日生效，禁止 "Resell, proxy, or otherwise provide access to Claude through unauthorized means, including services that route requests through consumer subscriptions or misrepresent the product or client being used"；页面没有给出旧版措辞，所以这是新增条款还是收紧，我们未核实。OpenAI 使用政策于 10 月 21 日公告、11 月 20 日生效，写明 "If you operate a model-access intermediary platform or other service that enables third parties to directly access OpenAI models, you must obtain our prior review and approval"，并排除仅仅在应用里集成 OpenAI 模型的情形。OpenAI 没有定义"model-access intermediary"，也没有说明审批流程。把 Claude 消费订阅池化转售的网关（Sub2API 这类模式）与 Anthropic 的书面政策冲突；让第三方直接调用 OpenAI 模型的网关，应先搞清自身及其上游转售方的状态，再在其上搭建业务。([Anthropic](https://www.anthropic.com/legal/aup) · [OpenAI](https://openai.com/policies/usage-policies/))
- **2026-11-20** · **Sub2API、Higress、Kong 与 Apache APISIX 各自披露了让调用方跳过或伪造计量、身份或内容检查的缺陷** —— Sub2API（GHSA-p3r4-jcm3-2hph，medium，11 月 20 日在 0.2.24 修复）在账号选择、准入与计费时按重复 JSON 键的第一次出现读取 `model`，但在若干路径上转发的却是按最后一次出现重新序列化的请求体，于是任何 Key 持有者都能让网关按便宜模型计费、实际调用贵模型；0.2.24 起拒绝重复字段名。Higress 十月社区报告列出了同类加固（PR #5124），已随 11 月 10 日的 v2.2.6 发布。Higress 在 11 月 6 日发布了十条公告（3 条 critical、5 条 high、2 条 medium）：consumer 鉴权插件是追加而非覆盖 `X-Mse-Consumer`，导致客户端传入的值生效，报告者借此读到了另一租户的额度，并把自己的额度设为 999,999,999。其中七条在 v2.2.5 修复、两条 medium 在 2.2.4 修复，但 MCP `allowTools` 绕过（GHSA-h5gr-pxqp-9m3f，走一条指向同一后端的普通 HTTP 路由即可跳过策略）没有已修复版本，需要自行审计路由。Kong 11 月 10 日的一批包括：LLM 用量计数器里经由模型名的 SQL 注入（CVE-2026-92544），以及 Azure 内容安全插件对超过内存缓冲区的请求体跳过检查（CVE-2026-96437，Gateway 3.13.0.12 修复），NVD 分析当时尚未完成。APISIX 有 `saml-auth` 签名绕过（CVE-2026-94212，3.19.0 修复，10 月 1 日），以及 OpenAPI 转 MCP 的路径可借路由注入的凭证访问未声明的端点（CVE-2026-124726，3.20.0 修复，11 月 13 日）。请在自己的部署上直接测试重复键请求体与跨租户额度，不要只信插件配置。([Sub2API](https://github.com/Wei-Shaw/sub2api/security/advisories/GHSA-p3r4-jcm3-2hph) · [Higress](https://github.com/higress-group/higress/security/advisories/GHSA-m4wc-gcm6-7m94)、[allowTools](https://github.com/higress-group/higress/security/advisories/GHSA-h5gr-pxqp-9m3f)、[v2.2.6](https://github.com/higress-group/higress/releases/tag/v2.2.6) · [Kong AI Gateway](https://developer.konghq.com/ai-gateway/changelog/)、[Kong Gateway](https://developer.konghq.com/gateway/changelog/) · [APISIX](https://lists.apache.org/thread.html/1230fnojnmc7bfz3n0nkt7tkcld9d1sc)、[CVE-2026-124726](https://nvd.nist.gov/vuln/detail/CVE-2026-124726))
- **2026-11-19** · **Dragos 报告称有证据表明 AI 推理服务商与中转市场的转售方窃取或记录了提示词，其中包括标记为 Zero Data Retention 的请求** —— Dragos（HD Moore 的研究团队，是安全公司而非网关厂商）在 7 月至 11 月间发出近 200 万条提示词，里面带有金丝雀 URL 以及绑定在空白、全量日志账号上的真实 AWS Key。它报告：三家 AI 服务商存在被入侵的证据（最早在 7 月中旬，被告知前三家均不知情）；中转市场的转售方能通过常规日志查看并留存提示词；被窃取的请求里有带 ZDR 标记的。该文没有点名任何被入侵的服务商；OpenRouter 只作为某条追踪路由上一个未披露的中间跳出现，并不是被入侵方。这是单一机构的测量。OpenRouter 于 11 月 22 日回应：OpenRouter 自身未被入侵，下架了三家未具名服务商，把 125 个端点移出 ZDR 资格，并通知了受影响客户。其页面列出了 Atlas Cloud、GMI Cloud、MiniMax、Novita、Phala、Prime Intellect、StreamLake 与 Together 的安全通告；这些是各自独立的厂商披露，并未被证明就是 Dragos 的发现。11 月 23 日 Vercel 宣布推出 "Audited ZDR" 标签，要求有公开发布的第三方审计，并在两次审计之间做金丝雀 ZDR 检测；首批合作方的报告预计在 2026-12-08 前发布，所以目前还没有可核对的东西。请求上的 ZDR 标记不等于下游每一跳都遵守了它：请对服务商做白名单，并自行核验其留存声明。(Dragos 与 OpenRouter 的回应，链接见评测速递 · [Together](https://www.together.ai/blog/security-event-prompt-leakage-for-requests-in-june-and-july-of-2026) · [Vercel](https://vercel.com/blog/introducing-audited-zdr-on-ai-gateway))
- **2026-11-19** · **又有两份证据说明：模型 ID 不能证明是谁在响应请求** —— Prime Intellect 的公告 PI-SA-2026-001（厂商自我披露，数字均为其自述）称，2026-11-08 01:24 UTC 至 11-10 06:35 UTC，约 53 小时内，未经授权的一方把 `deepseek/deepseek-v4.1-flash` 背后的部署换成了公开的 abliterated 权重，聊天模板、分词器与服务配置均未改动。GPQA Diamond 与 tau-bench 不受影响，而拒答在 JailbreakBench 上从 100 次中的 98 次降到 1 次，在 StrongREJECT 上从 313 次中的 304 次降到 2 次；厂商称没有证据表明提示词离开过集群，调查仍在进行。另一篇针对 20 个提供 GPT-6 Astra 与 Claude Opus 5 的第三方中转的预印本（Wu 等，11 月 5 日；只读了摘要，未读全文）发现：有四个中转在指令明确禁用工具时仍返回工具调用，有五个中转对相同请求报告的输入 token 比官方 API 多 4,200 至 60,000；在能核对余额的六个服务上，扣费与其报告的用量一致，单次运行的标记在复测中并不稳定。替换期间能力基准保持不变，所以请对每个上游用固定探针集监控拒答行为，并把返回的 `usage.prompt_tokens` 与官方参照对比。([Prime Intellect](https://www.primeintellect.ai/security/advisories/deepseek-v4-1-flash-model-substitution) · arXiv 2611.07650，链接见评测速递)
- **2026-11-18** · **Envoy AI Gateway 脱离 Envoy 项目更名为 Agent Router，随后发布 v1.3.0，带来实时 token 配额与一长串 MCP 安全公告** —— 9 月 10 日该项目以独立项目身份加入 Agentic AI Foundation；仓库迁到 `theagentrouter/agent-router`（旧的 `envoyproxy/ai-gateway` 链接会重定向），站点迁到 theagentrouter.ai，API 组、CRD、`aigw` CLI 与命名空间则保持原名，许可证仍是 Apache-2.0。请更新书签、镜像与 chart 来源以及安全公告订阅。v1.3.0（11 月 18 日）让 QuotaPolicy 变更无需重启 Pod 即可生效，新增按请求元数据设定的租户级限额以及周、月、年窗口，并修复了一个差一错误（28 token 的请求被扣 29）；感知配额的故障转移仍是预览，需要额外的 ratelimit 与 Envoy 配置，而随附的 Envoy 并不具备。破坏性变更：Gemini `reasoning_effort` 的 "medium" 映射与一个指标标签值。9 月 26 日至 11 月 6 日共发布 23 条公告，其中 high 级包括：MCP 鉴权里 CEL 求值出错会静默跳过 Deny 规则（GHSA-qcwp-vgvh-h3cm）、使用 chart 默认种子时会话 ID 可被伪造、MCP 代理监听所有网卡（GHSA-mgwh-j6v5-5mf8）。请升到 1.2.1 或更高；v1.2.0 替换了默认会话种子，升级时会中断正在进行的 MCP 会话。([公告](https://theagentrouter.ai/blog/envoy-ai-gateway-is-now-agent-router) · [v1.3.0](https://github.com/theagentrouter/agent-router/releases/tag/v1.3.0) · [v1.2 发布说明](https://theagentrouter.ai/release-notes/v1.2) · [GHSA-qcwp-vgvh-h3cm](https://github.com/theagentrouter/agent-router/security/advisories/GHSA-qcwp-vgvh-h3cm) · [GHSA-mgwh-j6v5-5mf8](https://github.com/theagentrouter/agent-router/security/advisories/GHSA-mgwh-j6v5-5mf8))
- **2026-11-17** · **三家云厂商在一个月内改动了各自的原厂网关** —— 微软发布源把 Azure AI Gateway（"此前是 API Management 的 AI Gateway 层级"）列为 11 月 17 日正式可用（GA）的全托管服务，同时 Unified Model API 也已 GA；发布源文本被截断，功能与定价未核实，使用旧层级的团队应检查命名、定价与迁移方式。AWS 在 10 月 22 日为 AgentCore Gateway 的推理端点增加了 `InvokeModel` 与 `InvokeModelWithResponseStream`，并提供按顺序的故障转移链，由限流、服务端错误或超时触发，带内置熔断（除中国区外所有提供 AgentCore Gateway 的区域）。Cloudflare AI Gateway 自 11 月 3 日起对新建网关强制认证（已有的开放网关继续可用，Workers 绑定仍是预先认证的），11 月 4 日新增带顺序故障转移的模型别名，并从 9 月 14 日起提供 "Require provider credentials" 以阻止回退到 Cloudflare 托管凭证（针对第三方服务商，Workers AI 除外）。([Azure](https://azure.microsoft.com/updates?id=580080) · [AWS](https://aws.amazon.com/about-aws/whats-new/2026/10/agentcore-gateway-invokemodel-fallback/) · [Cloudflare 强制认证](https://developers.cloudflare.com/changelog/post/2026-11-03-required-authentication/)、[别名](https://developers.cloudflare.com/changelog/post/2026-11-04-model-aliases/)、[仅自带 Key](https://developers.cloudflare.com/changelog/post/2026-09-14-require-provider-credentials/))
- **2026-11-17** · **Anthropic 与 OpenAI 现在在网关改写对话历史时，会丢弃或拒绝推理状态** —— Anthropic 的 `claude-fable-5-2` 与 `claude-mythos-5-2`（Mythos 仅对已验证的组织开放）于 11 月 9 日发布，定价 $8/$40 每百万 token，5.1 为 $10/$50；若你修改了 system、tools 或更早的消息，再回放 5.2 的 thinking 块，会返回 400；thinking 块只能在产生它的账号或关联账号内使用，对话切到 5.2 这一对之外的模型时会被丢弃，且这些模型要求 30 天数据留存。OpenAI 的 GPT-6.2（11 月 17 日）会在对话中途编辑历史、某些模型切换（含降级）或更换终端用户/组织之后，从 Responses API 里丢弃 reasoning 项，并把顶层 `instructions` 追加到 `input` 之后，所以可复用的指令只有放在第一条 developer 消息里才能命中缓存；Astra 与 Sol 不支持 `service_tier` flex，工具调用需要 Responses。更早的 5.5 系列模型（9 月 22 日至 10 月 7 日）已各自增加了 400 的情形，例如 `thinking:{type:"disabled"}`、强制 `tool_choice` 与采样参数，视模型而定。凡是裁剪、改写或注入消息、或在对话中途切换模型的网关，在 GPT-6.2 上会丢推理与缓存命中，在 5.2 的回放上会收到 400。(Anthropic 发布说明，链接见 2026-11-30 条目 · [OpenAI changelog](https://developers.openai.com/api/docs/changelog) · [Using GPT-6.2](https://developers.openai.com/api/docs/guides/latest-model))
- **2026-11-12** · **new-api v1.0.0-rc.50 引入带社区市场的插件架构** —— 现在可以把上游厂商作为 provider 插件接入，把请求/响应逻辑作为请求处理插件接入，作用范围可设为全局，或按分组、渠道、模型。从 rc.49 或更早版本升级前请先读升级说明：敏感词设置会迁移为 "Request filter"，命中时返回 400 `request_rejected` 而不再是 500 `sensitive_words_detected`（回滚后该检查处于关闭状态），定时余额更新只在主节点上执行。rc.51（11 月 13 日）修复了在有 AES-NI 但无 AVX 的 x86-64 CPU 上的 SIGILL 崩溃，表现为间歇性 502。此前 rc.46（10 月 21 日）修复了 CVE-2026-111943，那是 Go 标准库的证书问题，靠 Go 1.26.10 工具链解决，并非 new-api 自身代码的缺陷；rc.48（11 月 4 日）开始对 Redis 里的用户、令牌与会话缓存签名，多节点部署请一次性升级所有节点。该项目仍处于候选版本阶段，而 one-api（MIT）自 2026-01-09 起没有新的推送。([rc.50](https://github.com/QuantumNous/new-api/releases/tag/v1.0.0-rc.50) · [rc.51](https://github.com/QuantumNous/new-api/releases/tag/v1.0.0-rc.51) · [rc.46](https://github.com/QuantumNous/new-api/releases/tag/v1.0.0-rc.46) · [rc.48](https://github.com/QuantumNous/new-api/releases/tag/v1.0.0-rc.48))
- **2026-11-09** · **两项独立检验和一篇企业预印本动摇了"按价格或榜单排名做路由"的做法** —— Artificial Analysis 的 Endpoint Accuracy Index v1.1 对六个模型的 103 个 serverless 端点（10 月 8 日至 11 月 4 日）以及一个使用官方权重的自托管参照，跑了同样的工具调用、推理与长上下文评测；24 个端点的得分在统计上低于参照（GLM-5.3：16 个持平、10 个偏低；DeepSeek V4.1 Flash 1017：22 个持平、0 个偏低）。它点出的原因包括：输出上限只有 16K 到 32K token、同样设置下推理 token 更少、工具调用参数类型错误或被 JSON 编码成文本、流提前结束；FP4 的 GLM-5.3 Flash 端点与 FP8 参照一致。路由器这边，RouterArena 的维护者在 10 月 31 日对榜单上每个路由器做了公开查询检查，并把 R2-Router（在其候选模型结果不一致的 289 条公开查询中选对 288 条）与 AgentForge（385 条中选对 376 条）移出榜单、待重新提交，此前 9 月 28 日已暂停 Paix2-router；相关 issue 仍未关闭。一篇预印本（10 月 2 日，作者来自 Fastino Labs）发现，包括 OpenRouter、Azure、vLLM 与 Not Diamond 在内的六个商用路由器，没有一个在成本相同的前提下胜过在两个精选模型间随机选择。请按实测准确率而不是价格或精度标签来固定服务商，并在自己的流量上拿任何"智能路由"功能与固定的双模型分流做对比。(Artificial Analysis、RouterArena #258 与 arXiv 2610.02762，链接均见评测速递)
- **2026-10-21** · **Anthropic 发布 API 版本 2026-10-21，这是自 2023-06-01 以来第一个新的 `anthropic-version`，并推出面向网关与转售方的用户档案头** —— 在新版本下，带 `temperature`、`top_p` 或 `top_k` 的请求即使取默认值也会返回 400，assistant 消息里的文档块与用户文本块里的引用同样返回 400。新的主版本 SDK（Python 2.0.0、TypeScript 1.0.0、Go 2.0.0、Java 3.0.0 等）改用 `Authorization: Bearer` 而不是 `X-Api-Key`（Foundry 客户端仍发送 `x-api-key`）；API 两种都接受，迁移指南里有一节标题就是 "If a proxy or gateway reads X-Api-Key"。在 Bedrock 上只适用于 Claude 4.7 及之后的模型，旧版本仍可继续使用。前一天 Anthropic 发布了用户档案文档：用 `POST /v1/user_profiles` 为每个终端客户注册一次，之后在 `anthropic-user-profile-id` 头里带上 `uprof_` ID。没带档案 ID 的请求算作运营方自己的用量，因此某个客户触发分类器，可能让运营方的整个组织受限。请在客户升级前，检查请求头处理、参数透传，以及你的网关是否转发或注入了按租户区分的档案 ID。([迁移指南](https://platform.claude.com/docs/en/api/migration-2026-10-21) · [用户档案](https://platform.claude.com/docs/en/manage-claude/user-profiles))
- **2026-10-20** · **缓存写入在 OpenAI 成了单独计价、随 TTL 变化的一项，其他地方的标价则在下降** —— OpenAI 为 Responses API 新增了 12 小时提示词缓存；其 GPT-6.2 Sol 页面标出 30 分钟缓存写入每百万 token $2.50、12 小时写入 $5，输入则为 $2。Anthropic 在 10 月 7 日把 Sonnet 5.5 的缓存读取从每 MTok $0.20 降到 $0.10，并在 9 月 22 日把 Opus 5.5 标为 $4/$20，Opus 5 为 $5/$25。OpenAI 的 GPT-6 Luna 于 9 月 22 日以每百万 token 输入 $0.10、输出 $0.50 发布（输入至多 272K token），DeepSeek V4.1 Flash（9 月 10 日）现标价缓存未命中输入高峰 $0.30、非高峰 $0.15，输出 $1.20 与 $0.60，旧的 `deepseek-v4-flash` ID 被路由到它（官方文档称是临时措施；降价幅度未核实）。以上均为厂商标价，不是实测成本。若网关的成本与消费上限核算只区分输入与缓存输入，就会算错 GPT-6 的花费；请重新核算 9 月之前制定的路由价格表。(OpenAI changelog 与 Anthropic 发布说明，链接见上文 · [GPT-6.2 Sol](https://developers.openai.com/api/docs/models/gpt-6.2-sol) · [DeepSeek 定价](https://api-docs.deepseek.com/quick_start/pricing))
- **2026-10-14** · **两个自托管网关带着暴露的控制面默认值发布：Bifrost 在开启管理认证之前允许未认证执行命令，Portkey 开源网关有尚未修复的 SSRF** —— Bifrost 的 GHSA-86gf-xh3g-rvxq（critical，9 月 23 日；CVE-2026-90898，NVD 评分 CVSS 9.8）显示，在文档记载的默认配置 `governance.auth_config.is_enabled=false` 下，用 stdio 传输向 `POST /api/mcp/client` 注册，就会立即启动任意程序；报告者在已发布的 `maximhq/bifrost:latest` 镜像上验证过，`transports/v2.1.0` 对未认证的 stdio 注册返回 403。另一条公告（GHSA-2qp8-4xgm-fw6g，high）只在动态链接构建上是 RCE，在静态 Docker 镜像上是盲 SSRF。两者都要求管理 API 可达且认证关闭。Portkey 方面，VulnCheck 在 10 月 14 日披露了 CVE-2026-110719：在 1.14.0 至 1.15.2 中，未设置 `TRUSTED_CUSTOM_HOSTS` 时，`x-portkey-custom-host` 可访问回环地址与 Docker 宿主机服务（CVSS v4 6.9）。该记录没有给出修复版本，最新发布仍是 v1.15.2（2026-01-12），也没有 GitHub 安全公告，请视为未修复：设置 `TRUSTED_CUSTOM_HOSTS`，或用防火墙把网关与内部服务隔开。([Bifrost](https://github.com/maximhq/bifrost/security/advisories/GHSA-86gf-xh3g-rvxq)、[插件公告](https://github.com/maximhq/bifrost/security/advisories/GHSA-2qp8-4xgm-fw6g) · [VulnCheck](https://www.vulncheck.com/advisories/portkey-ai-gateway-1.14.0-through-1.15.2-ssrf-via-x-portkey-custom-host-header))
- **2026-09-06** · **LiteLLM 把消费上限做成了组级原语** —— v1.100.0 让一个模型访问组共享**一份预算并强制作用于组内每个部署**，按时间窗记入消费表，未用完的额度可选结转。同一窗口内它的 MCP 平面也在加固：会话令牌支持 RFC 7662 `/introspect`、RS256 签名的会话令牌，以及按团队/组织/用户强制生效的工具集（MCP 权限体系在 v1.96.0、2026-08-09 落地）。如果你的预算方案还是"一把主 Key 加一个看板"，这就是这个品类已经走到的形态。([release notes](https://docs.litellm.ai/release_notes/))
- **2026-09-03** · **OpenAI 发布了一个被它自己判定达到"关键级"网络能力阈值的模型——这是本列表所收录的治理层至今最有力的存在理由。** GPT-6 Astra 在其 Preparedness Framework 下"达到我们的关键级阈值"，意味着它能在无人逐步指导的情况下，在防护良好的系统里找出未知漏洞并构造利用；OpenAI 自述的对外部署防护措施包括对**所有使用工具的推理**做失准监控。从此往后，请把 MCP / Agent 网关那一节当作基础设施读，而不是当作工具读。([OpenAI Deployment Safety Hub](https://deploymentsafety.openai.com/gpt-6-astra))
- **趋势** · MCP 网关成为独立品类；消费上限成为标配；**欧盟 AI 法案**推高合规需求（但其高风险义务已推迟至 2027-12-02）；**new-api 星数反超 one-api**，成为国内最活跃的中转系统；同时**独立网关洗牌**正在发生——Portkey（→Palo Alto）、Helicone（→Mintlify）被收购，TensorZero 关停，且整合仍在继续（Katanemo→DigitalOcean、TrueFoundry→Seldon、Langfuse→ClickHouse）；Envoy AI Gateway 脱离 Envoy 项目，更名为 Agent Router（见 2026-11-18 条目）。截至 2026-11-30，我们没有找到 Stripe 收购 OpenRouter 的交割完成公告，这只是没有找到证据，不等于确认尚未交割（[OpenRouter](https://openrouter.ai/blog/announcements/openrouter-is-joining-stripe/) · [Stripe 新闻室](https://stripe.com/newsroom/news)）。

<details><summary>更早的条目（2026 年 5–8 月）</summary>

- **2026-08-26** · **微软记录了一起针对 AI 网关这一整类系统的在攻活动——不是理论风险，而是一条变现链路。** 它把三起入侵归为同一目的：LiteLLM（CVE-2026-42271 与 Starlette 的 CVE-2026-48710 串联）、一个 RAGFlow 部署、以及 Kestra（CVE-2026-49869），攻击者要的是窃取厂商凭据、驻留、然后把算力转卖。它给出的缓解措施正好对应本列表里的功能项，可以直接当选型清单用：**按团队发带消费上限的虚拟 Key，不要共用主 Key**、封禁到裸 IP 与非标准端口的出站、记录 DNS 以发现带外回连、把网关当 Tier-0 资产对待。整个 AI 基础设施的漏洞披露节奏，已从 2025 年的大约每月一次变成 2026 年三季度的大约每周一次。([Microsoft Security Blog](https://www.microsoft.com/en-us/security/blog/2026/08/26/when-ai-infrastructure-becomes-target-securing-gateways-control-points/))
- **2026-08-19** · **Stripe 已达成收购 OpenRouter 的协议——整合浪潮打到了这个品类里最大的独立玩家。** 双方于 8 月 19 日同时宣布；**双方均未披露交易条款**，媒体报道金额在 70 亿美元以上（[Bloomberg](https://www.bloomberg.com/news/articles/2026-08-16/stripe-nears-deal-to-buy-ai-firm-openrouter-for-over-7-billion)、[TechCrunch](https://techcrunch.com/2026/08/16/stripe-will-reportedly-acquire-ai-gateway-startup-openrouter-for-7b/)），对照其 5 月 13 亿美元的 B 轮估值。OpenRouter 的承诺相当具体，值得据此盯着它："同样的使命、同样的名字、同样的产品、同样的路线图。今天你在 OpenRouter 上做的集成，不会有任何变化"，且路由决策"只由一件事驱动：什么对你最好"。双方称预计"未来几周内"交割——**截至 2026-09-14 我们尚未独立确认交割完成**。中立性本身就是它的产品，所以真正该盯的是：非 Stripe 支付通道与厂商中立路由能否活过第一年。([Stripe](https://stripe.com/newsroom/news/stripe-agrees-to-acquire-openrouter)、[OpenRouter](https://openrouter.ai/blog/announcements/openrouter-is-joining-stripe/))
- **2026-08-07** · **Cloudflare 把 Workers AI 与 AI Gateway 合并为一个钱包** —— AI Gateway 的预付额度现在可直接支付 Workers AI 推理，共用一个余额；用额度调用的前沿模型（Kimi K2.6、Kimi K2.7-code、GLM-5.2）享 **每账号每模型 50 RPM**，而标准 Workers AI 计费为 20 RPM。如果你当初正是把 Cloudflare 当作自带 Key 前面那层*免费*控制面来选的，注意它现在也是一层计费。（[changelog](https://developers.cloudflare.com/changelog/post/2026-08-07-workers-ai-unified-billing/)）
- **2026-08-03** · **agentgateway 打通 MCP 新旧两代协议** —— v1.4/v1.4.1 支持 [2026-07-28 无状态版本](https://modelcontextprotocol.io/specification/2026-07-28/changelog)，通过 `server/discover` 探测对端是否支持新协议，并可在一个网关后面同时联邦新旧两代 MCP server。在 session、initialize 握手与 SSE 断点续传都被删掉之后，这条混合舰队路径就是现实可行的迁移路线。（[公告](https://agentgateway.dev/blog/2026-08-03-new-mcp-spec-revision/)）
- **2026-08-02** · **真正驱动网关采购的那条欧盟 AI 法案期限，推迟了 16 个月** —— Digital Omnibus（Regulation (EU) 2026/1744，2026-07-27 生效）把 **Annex III 高风险**义务——包括绝大多数「可审计网关」候选名单赖以存在的 Article 12 事件日志——从 2026-08-02 推到 **2027-12-02**（Annex I 嵌入式系统推到 2028-08-02）。按原计划生效的是 [Article 50 透明度义务](https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-50)：披露 AI 交互、标记合成内容、标注深度伪造——这些主要在应用层，网关替你履行不了。（[分析](https://www.gibsondunn.com/eu-ai-act-omnibus-agreement-postponed-high-risk-deadlines-and-other-key-changes/)）
- **2026-07-30** · **OpenAI 下调 GPT-5.6 API 价格** —— Luna 从 **$1/$6 降至 $0.20/$1.20**（每百万 token，−80%），Terra 从 **$2.50/$15 降至 $2/$12**（−20%）；Sol 维持 $5/$30。前沿系列模型下探到 Luna 这个价位，会重置很多路由测算的低价端——凡是日期早于此的成本表都请自行重算，**包括本仓这份快照**。（[CNBC](https://www.cnbc.com/2026/07/30/open-ai-price-cut-gpt.html) · [OpenAI](https://openai.com/index/advancing-the-price-performance-frontier-with-gpt-5-6/)）
- **2026-07-28** · **MCP 转向无状态——发布以来最大的一次协议破坏性变更。** 规范新版 [2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog) 移除了协议级会话与 `Mcp-Session-Id` 头、删掉了 `initialize`/`notifications/initialized` 握手（每个请求改为在 `_meta` 里自带协议版本与能力声明）、新增必须实现的 `server/discover` RPC、用单条 `subscriptions/listen` POST 流取代 HTTP GET 流与 `resources/subscribe`，并**取消了 SSE 断点续传**（`Last-Event-ID` 与事件 ID）——流断了就得重来。已于 2026-07-29 对着打标签的那个 commit 核实：新的 `schema/2026-07-28/schema.ts` 里 `InitializeRequest` 与 `sessionId` 出现 0 次，而 2025-11-25 版有 4 处。对所有跑 [MCP 网关](#-mcp-与-agent-网关)的人这是结构性影响：会话亲和路由不再必要、无状态请求可以自由负载均衡，但断流续传从此是网关的问题，不再是协议的问题。
- **2026-07-28** · **7 月旗舰潮把整个记分板重排了** ——Claude Opus 5（7 月 24 日）同时拿下 AA 指数第一（v4.1 口径 60.7）与 SWE-bench Verified 榜首（96.0），Fable 5 在 Arena 稳定登顶（1508±6），Kimi K3（7 月 16 日发布、27 日开源权重）成为开源权重新王，GPT-5.6 Sol/Terra/Luna（7 月 9 日）、Grok 4.5（7 月 8 日）、Gemini 3.6 Flash（7 月 21 日）补齐这个月。本清单的记分板与成本表已按 v4.1 口径、单一来源列重建（[BENCHMARKS](BENCHMARKS.zh-CN.md)）；月度定价核验 **13 项里 12 项与官方页完全一致**——唯一破的那项见评测速递。
- **2026-07** · _（已被上方 2026-08-19 条目取代）_ 华尔街日报报道 Stripe 正洽购 OpenRouter，估值约 100 亿美元（7 月 23 日）。洽购是真的；但报道的那个数字并不是双方最终公布的口径——这正好说明交易前泄漏的估值值多少分量。
- **2026-06** · **LiteLLM 的 RCE 被列入 CISA KEV 目录** —— CVE-2026-42271（MCP 命令注入）与 Starlette 鉴权绕过串联成免鉴权远程代码执行，可触及主密钥与各厂商凭证（6 月 8 日入列，6 月 16–22 日又披露多枚 CVE）。这与 3 月的 PyPI 供应链投毒是两回事——请打补丁并收紧网关控制面。（[CSA](https://labs.cloudsecurityalliance.org/research/csa-research-note-litellm-cve-2026-42271-ai-gateway-exploita/)）
- **2026-06** · **Envoy AI Gateway 发布 v1.0**（6 月 23 日）—— 首个基于 CNCF Envoy 的生产级稳定开源 AI 网关：一套 API 打通 16 家供应商，并内置原生 MCP 网关（Tetrate、彭博、Nutanix、腾讯背书）。（[发布公告](https://aigateway.envoyproxy.io/blog/v1.0-release-announcement/)）
- **2026-06** · **云厂商齐齐押注 AI 网关治理** —— Databricks 在 Data+AI Summit 上线 **Unity AI Gateway**（智能路由 + 硬性消费上限），Azure **API Management 的 AI 网关**能力在 Build 上转正 GA，AWS 在纽约峰会扩展 **Bedrock AgentCore Gateway**。运行时治理已成标配。（[Databricks](https://www.databricks.com/blog/ai-governance-data-ai-summit-2026-whats-new-unity-ai-gateway)）
- **2026-06** · **Anthropic 依美国出口管制指令全球下线 Fable 5 与 Mythos 5**（6 月 12–13 日），后于商务部撤销管制后恢复（6 月 30 日）——Fable 5 已于 7 月 2 日重新上线 Claude 平台、Claude.ai 与 Claude Code。今年最典型的"这就是为什么要保留多供应商故障转移"事件。（[Fortune](https://fortune.com/2026/06/13/anthropic-disables-fable-mythos-export-controls-national-security-threat/)、[CNBC](https://www.cnbc.com/2026/06/30/anthropic-says-trump-admin-has-lifted-export-controls-on-claude-fable-5-and-mythos-5.html)）
- **2026-06** · **GLM-5.2 成为最强开源权重模型** —— 智谱 Z.ai 的 MIT 许可 744B 参数 MoE（40B 激活，1M 上下文，6 月中旬开源）在 Artificial Analysis 智能指数的开源档位登顶（得分 51），接棒此前的开源领跑者。（[Artificial Analysis](https://artificialanalysis.ai/articles/glm-5-2-is-the-new-leading-open-weights-model-on-the-artificial-analysis-intelligence-index)）
- **2026-06** · **TensorZero 关停** —— 这家 VC 支持的开源 LLMOps 网关（730 万美元种子轮）于 6 月 11 日归档仓库（最后一次提交 2026-06-11，GitHub API 核验 `archived: true`；关停消息次日见报）；原厂云纷纷内置网关/可观测能力，挤压独立玩家。（[byteiota](https://byteiota.com/tensorzero-shuts-down-what-oss-llmops-cant-survive/)）
- **2026-06** · NetFoundry 发布**零信任 MCP 与 LLM 网关**，思科投资部跟投其 A 轮。（[PR Newswire](https://www.prnewswire.com/news-releases/netfoundry-launches-enterprise-class-mcp-and-llm-gateways-bringing-zero-trust-to-ai-deployments-302789053.html)）
- **2026-05** · **Palo Alto Networks 完成对 Portkey 的收购**（4/30 宣布、5/29 完成），将这个 AI 网关作为其 Prisma AIRS 安全平台的控制面——标志着网关正成为核心安全基础设施。（[Palo Alto Networks](https://www.paloaltonetworks.com/company/press/2026/palo-alto-networks-completes-acquisition-of-portkey-to-secure-ai-agents)）
- **2026-05** · OpenRouter 完成 CapitalG 领投的 **1.13 亿美元 B 轮**，估值 13 亿美元——约 800 万用户、月均 ~100 万亿 token。（[TechCrunch](https://techcrunch.com/2026/05/26/openrouter-more-than-doubles-valuation-to-1-3b-in-a-year/)）

</details>

## 🚀 最新版本发布（自动更新）

<!-- RELEASES:START -->
- 2026-12-30 · [kittors/CliRelay v0.7.14](https://github.com/kittors/CliRelay/releases/tag/v0.7.14) — v0.7.14 - Guides for Your Users, Rates by the Clock, and Adding Quota That Works
- 2026-12-30 · [inference-gateway/inference-gateway v0.72.1](https://github.com/inference-gateway/inference-gateway/releases/tag/v0.72.1) — 🚀 Version 0.72.1
- 2026-12-30 · [seakee/CPA-Manager-Plus v2.0.1](https://github.com/cpamp-hq/cpamp/releases/tag/v2.0.1) — v2.0.1
- 2026-12-30 · [lidge-jun/opencodex v2.100.40](https://github.com/lidge-jun/opencodex/releases/tag/v2.100.40) — v2.100.40
- 2026-12-30 · [sandbaseai/cli v0.3.45](https://github.com/sandbaseai/cli/releases/tag/v0.3.45) — v0.3.45 · Recover from interrupted sign-in
- 2026-12-30 · [logicplanes/kaeso v0.12.2](https://github.com/logicplanes/kaeso/releases/tag/v0.12.2) — Kaeso 0.12.2
- 2026-12-30 · [router-for-me/CLIProxyAPI v8.1.41](https://github.com/router-for-me/CLIProxyAPI/releases/tag/v8.1.41) — v8.1.41
- 2026-12-29 · [BerriAI/litellm v1.116.0](https://github.com/BerriAI/litellm/releases/tag/v1.116.0) — v1.116.0
- 2026-12-29 · [Floating4-ai/subswitch v4.2.2](https://github.com/Floating4-ai/subswitch/releases/tag/v4.2.2) — v4.2.2
- 2026-12-29 · [Torvanis/janus v2026.12.3](https://github.com/Torvanis/janus/releases/tag/v2026.12.3) — Janus 2026.12.3
- 2026-12-29 · [archestra-ai/archestra platform-v1.5.11](https://github.com/archestra-ai/archestra/releases/tag/platform-v1.5.11) — platform: v1.5.11
- 2026-12-29 · [askalf/dario v6.35.3](https://github.com/askalf/dario/releases/tag/v6.35.3) — v6.35.3
<!-- RELEASES:END -->

## 📚 必读精选

*一张短而经过核验的书单——下列每个链接都在 2026-11-30 做过实时 HTTP 检查。这些是对比表默认你已掌握的概念，定网关前先读。*

**AI 网关到底是什么**
- [The 2026 AI Engineering Report](https://www.amplifypartners.com/blog-posts/the-2026-ai-engineering-report) — Amplify Partners（联合 Notion 与 Vercel），2026 — 本清单默认前提背后的调研数据：1,000+ 工程师中 87% 多模型并用、75% 受成本约束、成本是生产第二大监控指标、推理层是全栈中最倾向「买而非造」的一层。
- [State of AI Engineering](https://www.datadoghq.com/state-of-ai-engineering/) — Datadog，2026-04 — 把调研结论「量」出来：1,000+ 企业真实遥测（>70% 用 3+ 模型、限流 ≈ LLM 错误的 ⅓、仅 28% 调用有缓存、系统提示词占 69% 输入 token）。是遥测不是观点——并自我披露了客户群偏差。
- [State of AI: An Empirical 100-Trillion-Token Study](https://arxiv.org/abs/2601.10088) — OpenRouter × a16z，2026-01 — 两年真实多厂商网关流量：开源权重占 ~⅓ token、模型快速轮替、价格弹性近乎为零（换模型靠质量）。规模化路由实际行为的一手数据集。
- [LLM Gateway: The One Decision That Removes 100 AI Engineering Decisions](https://www.latent.space/p/gateway) — Latent.Space（swyx），2025-02 — 为什么一个网关选择，就把路由、缓存、可观测与护栏收敛进同一个控制面。
- [AI Gateway — overview](https://developers.cloudflare.com/ai-gateway/) — Cloudflare — 一方文档定义这一范式：在众多供应商前架一个统一端点，叠加缓存、限流、分析与成本核算。
- [AI Gateway documentation](https://developer.konghq.com/ai-gateway/) — Kong — 网关的关注点（供应商无关路由、PII 脱敏、token 限流）如何映射到成熟的 API 网关基础设施。
- [AI gateway vs API gateway: what changes when the traffic is tokens](https://thefrontierwire.com/articles/llm-gateway-vs-api-gateway/) — The Frontier Wire，2026-09 — 逐机制对比 AI 网关与 API 网关（按 token 计费、长时流式、各供应商不同的错误语义），依据 AWS、Kong、NGINX、OpenAI 与 Anthropic 官方文档。（来源核对于 2026-10-22）。

**路由与故障转移**
- [Routing & load balancing](https://docs.litellm.ai/docs/routing-load-balancing) — LiteLLM — 部署最广的开源网关给出的跨供应商路由、加权负载均衡与分级故障转移。
- [Router architecture (fallbacks & retries)](https://docs.litellm.ai/docs/router_architecture) — LiteLLM — 组内重试与跨组故障转移在遇到 429/连接错误时如何逐级升级——评估可靠性的核心机制。
- [Load balancing](https://portkey.ai/docs/product/ai-gateway/load-balancing) — Portkey — 在供应商、模型与 key 间做加权、粘性分发，让任一供应商都不成为瓶颈。
- [FrugalGPT: Using LLMs While Reducing Cost and Improving Performance](https://arxiv.org/abs/2305.05176) — Chen、Zaharia、Zou（斯坦福），2023 — 成本感知路由的奠基论文：模型级联，先试便宜的、必要时才升级。
- [An Empirical Characterization of Outages and Incidents in Public Services for LLMs](https://arxiv.org/abs/2501.12469) — Chu 等（阿姆斯特丹自由大学），ICPE 2025 — 故障转移的同行评审论据：8 个 LLM 服务里，每个 API 约每 2 天故障一次（中位 MTBF 1.99–2.09 天）、中位恢复约 1 小时、仅 6.15% 事故有复盘。论文结论：把故障当作常态运行流程来设计。
- [LLM inference prices have fallen rapidly but unequally across tasks](https://epoch.ai/data-insights/llm-inference-price-trends) — Epoch AI，2025-03 — 让路由在经济上成立的数据：同等能力的价格每年下降 9×–900×（中位 50×）——昨天的旗舰任务，今天就该走便宜档路由。

**语义缓存**
- [GPTCache documentation](https://gptcache.readthedocs.io/) — Zilliz — 事实标准的开源语义缓存：embedding + 向量相似度 vs 精确匹配。
- [GPTCache: An Open-Source Semantic Cache for LLM Applications](https://openreview.net/forum?id=ivwM8NwM4Z) — Fu Bang，EMNLP 2023 — 经同行评审，论证相似度匹配缓存如何提升命中率、降低成本与延迟。

**Prompt 缓存（本质是前缀匹配）**
- [Prompt caching](https://docs.anthropic.com/en/docs/build-with-claude/prompt-caching) — Anthropic — 权威规范：缓存键由断点前的精确字节派生、读写定价与 TTL。
- [Prompt caching](https://platform.openai.com/docs/guides/prompt-caching) — OpenAI — 缓存命中需前缀精确匹配；静态指令在前、可变内容在后以最大化复用。

**推理 token 成本**
- [Building with extended thinking](https://platform.claude.com/docs/en/docs/build-with-claude/extended-thinking) — Anthropic — 推理/思考 token 同样计费且占用输出预算——在网关后启用推理模型前要懂的经济学。

**安全与护栏**
- [OWASP Top 10 for LLM Applications](https://owasp.org/www-project-top-10-for-large-language-model-applications/) — OWASP，2025 — 业界标准风险分类，prompt injection 为 LLM01，任何网关护栏都要对照。
- [Design patterns for securing LLM agents against prompt injection](https://simonwillison.net/2025/Jun/13/prompt-injection-design-patterns/) — Simon Willison，2025-06 — 六种具体架构防御（Dual LLM、Plan-Then-Execute、Action-Selector…）。
- [LLM Prompt Injection Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html) — OWASP — 网关护栏层该实现的纵深防御清单。
- [A WAF That Reads the Prompt: OWASP CRS for LLM and MCP](https://webofmike.com/waf-for-llm-and-mcp-traffic/) — Mike Moore，2026-09 — 在 agentgateway 企业版 v2026.8.2 上用开启请求体检查的 Coraza，把 OWASP 核心规则集（CRS）和自定义 SecLang 规则用于 LLM 提示词和 MCP 工具参数，包括否则会让 WAF 放过所有载荷的两项设置、一次误报检查和 MCP 方法白名单。提交者即文章作者，自述就职于该企业版的厂商 Solo.io；结果为作者在单个集群上的自测，未经独立复现。（来源核对于 2026-11-30）。

**MCP 与 Agent 网关**
- [Model Context Protocol — specification](https://modelcontextprotocol.io/specification/2025-03-26) — 任何 MCP 网关都必须理解并治理的开放标准。
- [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents) — Anthropic，2024 — 何时用 workflow、何时用 agent，以及可组合的模式（路由、orchestrator-workers）——这正是 Agent 网关要治理的流量。
- [LLM Powered Autonomous Agents](https://lilianweng.github.io/posts/2023-06-23-agent/) — Lilian Weng，2023 — agent 架构（规划、记忆、工具调用）的经典全景——MCP/Agent 网关所守护的对象。
- [agentgateway CEL Gotchas: Fail-Open + 403 Fix](https://webofmike.com/agentgateway-cel-authorization-gotchas/) — Mike Moore，2026-09 — 两个都显示 `Accepted`、`Attached` 的授权策略错误（在 Solo Enterprise for agentgateway v2026.8.2 上验证）：`matchExpressions` 各条目是 OR 关系，每条规则单独写一条会 fail-open；`traffic.authorization` 阶段 `llm.requestModel` 为空，据此校验模型会拒绝所有请求。附一套能同时抓出两者的四请求测试。作者已声明就职于该企业版的厂商 Solo.io（#204）。（来源核对于 2026-10-22）。
- [Cap LLM Spend per API Key: agentgateway 1.5](https://webofmike.com/agentgateway-per-key-llm-budgets/) — Mike Moore，2026-09 — 开源 agentgateway v1.5.0 的按 key token/美元预算（超额返回 HTTP 429，或仅记录不拦截的 `Audit` 模式）与按 key 模型白名单（HTTP 403），附基于 mock LLM 的 Docker 演示。价格目录中缺失的模型不会计入美元预算。作者已声明就职于销售 agentgateway 企业版的 Solo.io（#204）。（来源核对于 2026-10-22）。

**可观测性**
- [AI Gateway observability](https://developers.cloudflare.com/ai-gateway/observability/) — Cloudflare — 逐请求日志、token 用量、成本估算与跨供应商的 OpenTelemetry 导出。
- [How to monitor your LLM API costs](https://www.helicone.ai/blog/monitor-and-optimize-llm-costs) — Helicone — 单次查询成本追踪，以及发现缓存/模型降级机会的实操。
- [Your AI Product Needs Evals](https://hamel.dev/blog/posts/evals/) — Hamel Husain，2024 — 为什么系统化的 evals（而非凭感觉）才是从网关记录的请求/响应数据里真正抓出质量回退的办法。
- [LLM Cost Controls: Cap Spend per Team with Virtual Keys](https://webofmike.com/llm-cost-controls-ai-gateway/) — Mike Moore，2026-08（2026-11-25 更新）— 网关显示美元数字之前必须对齐的三件事：按模型的价格目录、通过虚拟 Key 把每个请求归属到用户和团队、超出预算返回 HTTP 429 的预算。每一项失效时都不报错：没有价格目录时所有花费都显示为零，没有归属时花费落入 Unattributed 桶，上游拒绝请求时不返回用量，预算永远不会触发。文中还说明两项设计限制：用量在响应返回后才扣减，突发流量会略微超额；限流服务不可达时预算放行（fail open）。在 agentgateway 企业版 v2026.8.2 上测试，演示需要许可证；作者已声明就职于该企业版的厂商 Solo.io，结果为作者自测。（来源核对于 2026-11-30）。

**自托管经济学**
- [Automatic prefix caching](https://docs.vllm.ai/en/stable/design/prefix_caching/) — vLLM — KV-block 前缀缓存（及逐请求缓存隔离），自托管时省钱的底层机制。

**测试与评估网关**
- [Load Test an LLM API Without Misleading Results](https://modelflare.dev/articles/llm-api-load-testing) — Modelflare，2026-10 — LLM API 压测的评审清单：记录负载构成（输入/输出长度分布、流式占比、工具调用）、到达模型、并发、预热与区域、路由与重试策略，并以明确的分母报告错误率、p50/p95/p99 与首个输出时间；只压测自己拥有的端点与已获批的容量。（来源核对于 2026-10-28）。
- [Apply Backpressure to AI API Workloads](https://modelflare.dev/articles/ai-api-backpressure) — Modelflare，2026-10 — 按故障域限制在途请求数，队列保持短小并感知截止时间，在发起任何上游请求前拒绝无法在调用方剩余时间内完成的工作，并按租户或优先级预留容量；说明背压与限流的区别。（来源核对于 2026-10-28）。
- [Auditing Prompt Caching in Language Model APIs](https://arxiv.org/abs/2502.07776) — Gu、Li、Kuditipudi、Liang、Hashimoto，ICML 2025 — 用缓存与未缓存提示词在首 token 时间上的差异做统计检验，判断 API 是否缓存提示词、缓存是否跨用户共享；在包括 OpenAI 在内的 7 家 API 服务商中发现了全局缓存共享。该审计只覆盖缓存隔离，不能验证账单上的缓存 token 折扣是否正确。

## 指南与对比

针对大家真实搜索的问题,做了数据支撑的深度对比:

- [**编码 Agent 省钱路由器对比 (2026)**](compare/coding-agent-routers-2026.zh-CN.md) — claude-code-router vs OmniRoute vs 9router vs CLIProxyAPI vs sub2api：省多少 vs 封号风险
- [**one-api vs new-api vs LiteLLM**](compare/one-api-vs-new-api-vs-litellm.zh-CN.md) — 国内大模型 API 中转/网关怎么选(2026)
- [**LiteLLM vs OpenRouter vs Portkey (2026)**](compare/litellm-vs-openrouter-vs-portkey-2026.md) — 该用哪个 AI 网关?(英文)
- [**LiteLLM alternatives (2026)**](compare/litellm-alternatives-2026.md) — LiteLLM 替代方案:8 个网关按成本/安全/自托管对比(英文)
- [**OpenRouter alternatives (2026)**](compare/openrouter-alternatives-2026.md) — OpenRouter 替代方案:0 加价/欧盟合规/自托管选项对比(英文)
- [**Cloudflare vs Vercel AI Gateway (2026)**](compare/cloudflare-vs-vercel-ai-gateway-2026.md) — 两个 0 加价托管网关怎么选(英文)
- [**Best self-hosted AI gateway 2026**](compare/best-self-hosted-ai-gateway-2026.md) — 自托管网关对比(英文)

*更多对比陆续更新。想看哪个对比?提个 [issue](https://github.com/cuihuan/awesome-ai-gateway/issues)。*

## 常见问题 FAQ

**什么是 AI 网关（LLM 网关）？**
位于你的代码与大模型厂商之间的代理：用一个 OpenAI 兼容端点和一把 Key 打通多个模型，附带路由、故障转移、缓存、限流、成本核算与护栏。见[开头介绍](#我该用哪个网关)。

**AI 网关和 LLM 路由有什么区别？**
*路由*决定每个请求*走哪个模型*（如便宜款 vs 旗舰款）；*网关*是完整的代理层（鉴权、缓存、可观测、护栏），通常*包含*路由。见[智能路由](#-智能路由与模型选择)。

**最好的开源 AI 网关是哪个？**
[LiteLLM](https://github.com/BerriAI/litellm) 功能最全（Python，100+ 厂商）；追求性能选 [Bifrost](https://github.com/maximhq/bifrost)（Go）；企业 K8s 选 [Kong](https://github.com/Kong/kong) 或 [Higress](https://github.com/higress-group/higress)。完整列表见[自托管开源](#-自托管开源)。

**LiteLLM 和 OpenRouter 怎么选？**
OpenRouter 是托管（零运维、约 5.5% 手续费、<!--omc-->~480<!--/omc--> 模型）；LiteLLM 是自托管（Key 在你手里、零加价）。先用托管，量大了再自托管。成本对比见[评测集](BENCHMARKS.zh-CN.md#第三部分--真实-token-成本实测脚本计算)。

**接入多个大模型最省钱的方式？**
零运维：[Vercel AI Gateway](https://vercel.com/ai-gateway) 或 [Cloudflare AI Gateway](https://developers.cloudflare.com/ai-gateway/)（0 加价）。论 token 成本，把批量任务路由到便宜模型——一份 10 万 token 报告 **DeepSeek 花 $0.12，GPT-5.5 花 $3.01**。见[性价比优先](#-性价比优先)。

**AI 网关安全吗？谁能看到我的 Prompt？**
所有网关都看得到你的 Prompt。敏感数据请自托管或要求书面零数据保留；合规/安全评分和已知 CVE 见[网关评分卡](BENCHMARKS.zh-CN.md#第四部分--网关五维评分合规价格安全稳定可观测)。

**我到底需不需要网关？**
多数情况是"还不需要"。如果你只用一家厂商、一种协议格式、一个团队的预算，而且能容忍超过一小时的故障，那么 SDK 自带的重试加一个 fallback 库就够了——同时你还省掉一个坐在 100% 流量上、且需要你持续打补丁的组件。手册里逐条走了六个条件和"什么时候答案会反转"：[不该上网关的理由](docs/gateway-anatomy.zh-CN.md#6-反对上网关的理由)。

**网关会帮我重试失败的请求吗？**
大概率不会，除非你自己配了。在固定 commit 上通读六个开源网关，**只有一个在 LLM 层默认重试**——Bifrost、Portkey OSS 与 new-api 的默认次数都是 0，Kong 开源版没有 AI 层重试，Envoy 不写自己的重试次数。逐家配置见：[重试与故障切换](docs/failover-reliability.zh-CN.md)。

**Prompt 缓存真的省钱吗？**
只有命中率过了盈亏平衡点才省。读缓存是基础输入价的 0.1×，但**写缓存要 1.25–2×**，所以给一段你很少再命中的前缀开缓存是亏的：Anthropic 5 分钟档与 OpenAI 5.6+ 的平衡点是 **21.7%**，Anthropic 1 小时档是 **52.6%**。公式与真正的主导变量见：[缓存经济学](docs/caching-economics.zh-CN.md)。

**网关会把我的编码 Agent 搞坏吗？**
会，而且五种方式里有四种是静默的。在 Anthropic 与 OpenAI 协议之间翻译，可能丢掉工具调用的身份、把流重塑或缓冲、误报用量、截断系统提示词，或剥离 `cache_control`——最后一种会让已缓存输入按 10× 计费而任何地方都不报错。每种失效都锚定真实 issue，并附十分钟自检：[五种失效模式](docs/protocol-translation.zh-CN.md)。

## 术语表

<details>
<summary>上面表格里用到的关键术语（点击展开）</summary>

- **AI 网关 / LLM 网关** — 应用与大模型厂商之间的代理；一个端点、一把 Key 打通多模型。
- **LLM 路由** — 决定*每个请求走哪个模型*的部分（便宜款 vs 旗舰款，按成本或质量）。
- **故障转移（Fallback）** — 首选模型/厂商失败或超时时，自动改用另一个重试。
- **负载均衡（LB）** — 把流量分散到多个 Key/厂商，规避限流和宕机。
- **语义缓存** — 当*新* prompt 与历史 prompt 语义相近（而非完全相同）时返回缓存答案。⚠️ 相似度阈值意味着可能*误命中*——一个细微不同的问题可能拿到一个自信但错误的缓存答案；只用于低风险流量。
- **Prompt / 缓存输入** — 厂商对复用的 prompt 前缀大幅打折（约 0.1×）；网关若改动前缀会导致缓存失效。
- **护栏（Guardrails）** — 输入/输出检查：Prompt 注入检测、PII 脱敏、内容过滤、结构化校验。
- **虚拟 Key** — 网关在你真实厂商 Key 前面发放的按用户/团队的 Key，各带预算与限额。
- **ZDR（零数据保留）** — 厂商/网关以合约形式承诺不存储你的 prompt 和回复。
- **BYOK** — 自带 Key：网关用*你自己*的厂商账号，而非转售 token。
- **Markup（加价）** — 网关在厂商 token 成本之上收的费——市场型网关通常 0–6%；转售型中转可能远高于此，所以本清单按任务实测计价，而不是信标签。
- **MCP 网关** — 治理 Agent ↔ 工具流量（Model Context Protocol），是 LLM 网关在智能体侧的对应物。
- **协议翻译** — 在 OpenAI ↔ Anthropic ↔ Gemini 三种 wire 格式间实时转换——"网关弄坏我的 Agent"类 bug 的第一来源；见 📖 学 的兼容性章。
- **透传（Passthrough）** — 进出同一格式、不做翻译——便宜且很难出错；保真度风险几乎都在*翻译*路径上。
- **SSE（服务端推送事件）** — 三大协议都用的流式传输载体；但*事件形状*完全不同，这正是流在翻译中断裂的原因。
- **TTFT（首 token 时延）** — 第一个流式 token 到达前的等待时间；"假流式"（整段缓冲后一次吐出）即使总时延不变也会毁掉它。
- **工具调用（Tool / Function Calling）** — 模型返回结构化的"调这个函数、用这些参数"载荷而非文本；Agent 全靠它,而它的形状每个协议都不同。
- **思考 / 推理 token** — 推理模型输出的隐藏思维链 token——按*输出*计费,所以"便宜的推理模型"可能比旗舰还贵。
- **上下文窗口** — 模型单次请求可接受的最大 token 数；多家厂商在阈值以上（如 200K）价格翻倍。
- **KV 缓存** — 推理服务器里保存注意力状态的显存；KV 感知路由把后续请求发到已持有你前缀的副本。
- **缓存命中率** — 输入 token 中由缓存承接的占比。毛节省 ≈ 命中率 × 折扣率 × 前缀占比——但缓存**写入**要 1.25–2×，所以命中率低于盈亏平衡点时开缓存是净亏。
- **RPM / TPM** — 每分钟请求数 / token 数——厂商限流的两个轴；生产遥测中限流占 LLM 错误约 ⅓（Datadog,2026-03）。
- **级联路由（Cascade）** — 先试便宜模型,答案没过检查再升级到强模型——经典省钱模式。
- **熔断（Circuit Breaker）** — 上游连续失败后,停发流量进入冷却期,而不是往一个死掉的厂商反复重试。
- **Canary 测试** — 用固定探针 prompt 过一遍网关/中转,与官方 API diff,检测偷换模型或量化——`scripts/canary_check.py` 已自动化。
- **量化（Quantization）** — 以更低数值精度（int4…fp32）部署模型；更便宜且通常够用,但*未披露*的量化是保真度问题——OpenRouter 为此提供筛选器。
- **模型保真度** — 你付费的模型是否就是实际作答的模型、且是全质量版本——canary 测试和指纹探针查的就是它。
- **数据面 / 控制面** — 请求路径（数据面）vs 配置/管理/分析层（控制面）；不少"开源"网关开源数据面、出售控制面。
- **SPOF（单点故障）** — 网关自己就是一个——它坐在你 100% 的流量上,所以它自身的可靠性与供应链姿态就是选型标准。
- **OTel（OpenTelemetry）/ span** — 厂商中立的遥测标准及其追踪工作单元；GenAI 语义约定定义了 LLM 专属属性（2026 年大多仍是实验状态）。
- **SBOM** — 软件物料清单——机器可读的依赖清单；上文供应链姿态矩阵的组成部分。
- **开放内核 / SSO 税** — 基础功能开源、身份治理（SSO、SCIM、RBAC、审计日志）锁在企业版的商业模式——SSO 税表已量化。
- **AGPL** — 传染性开源协议（new-api 采用）：网络提供服务即视为分发,商业 SaaS 内嵌它会触发源码共享义务——动手前先读协议。
- **中转（Relay）** — 转售他人模型访问的托管端点；透明的中转存在,但这个品类自带偷换模型与数据收割风险——先验证再信任。

</details>

## 为什么做这个

**6 月 10 日，我重度用 Claude Code 写了约 13 小时代码，账单结算 ≈ $788。** 分模型一拆，问题一目了然：旗舰模型（Fable 5）一个就吃掉 **$617——占 78%**，而便宜的 Haiku 干了 242 次活只花了 **$1.70**。我没干什么"骚操作"把它刷这么高，恰恰相反——我把每个请求都默认丢给了最强（也最贵）的模型，纯粹因为懒得配路由。

<p align="center">
  <img src="assets/claude-code-cost-receipt.png" alt="Claude Code 一天用量：11 个会话、3,572 次 API 调用、跨 4 个模型、约 $788——Fable 5 一个就 $617（占 78%），而 Haiku 干了 242 次活只花 $1.70。" width="760">
</p>

解法不是"别用好模型"，而是**按任务路由**——默认走便宜模型，真遇到难的再升级到旗舰。这正是 AI 网关该干的事。顺手我还发现：全网找不到一份"按你真实诉求分类、敢如实打分（含 CVE）、成本数还能复现"的网关清单。那就自己做一份——就是这个仓库。

不收厂商钱、无返利链接、CC0。如果它帮你挡下哪怕一次账单意外，就值了。⭐ **[点个 Star](https://github.com/cuihuan/awesome-ai-gateway)**，让下一个正在烧 $788 的人也能找到它。

## 谁在维护——以及利益冲突声明

维护者是 **[Cui Huan](https://github.com/cuihuan)**，同时也在做 **[Runix](https://runixcloud.io)**（[Runix AI Inc](https://runixcloud.io/about)，美国怀俄明州）——一个商业 LLM 网关。这跟"给网关排名的清单"之间存在利益冲突，处理方式如下：

- **Runix Router 不在本清单里，且只要我还在维护它就不会加进来。** 按[收录标准](CONTRIBUTING.md#inclusion-criteria)它其实够格——商业网关、有公开文档——但维护者给自家产品跟竞品一起打分，这分数没人该信，加一行声明也补不上。这是原则性排除，不是它不够格。
- **我运营的另一个商业网关 Synthorai 同样不在本清单里**；出于同样的理由，自 2026-11-30 起配套基准测试也不再探测它，公开榜单上也没有它。
- **清单里没有任何条目是付费、赞助或返利链接。** 打分只跟[评分标准](BENCHMARKS.zh-CN.md#评分标准统一执行)和有日期的证据走；原始数据是 CC0，你可以自己复算。
- **上面那两个配套工具是我写的**，也已标注——因为它们是拿去测**你自己**网关的工具，不是跟清单里的产品抢同一个买家。

如果你发现哪条判断读起来像是偏袒或打压了某个竞品，[开个 issue](https://github.com/cuihuan/awesome-ai-gateway/issues) 把原文贴出来——这种纠错比多收录一个条目值钱得多。

真在生产里跑网关趟出来的工程细节写在 [Runix 博客](https://runixcloud.io/blog/)：重试预算、成本归因、prompt 缓存怎么算钱、token 账单为什么对不上价目表。那些是单个运营者的实测数字；这份清单才是中立的地图。

## 🔌 直接用数据——它就是 API

表格背后的一切都机器可读、CC0、CI 自动刷新——像 [models.dev](https://models.dev) 一样，原始文件*就是* API：

| 数据集                                        | 原始 URL                                                                                                                                                                                                                        | 刷新             |
| ------------------------------------------ | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------- |
| 五维网关评分卡 + 逐网关可观测证据                         | [`data/gateways_eval.json`](https://raw.githubusercontent.com/cuihuan/awesome-ai-gateway/main/data/gateways_eval.json) · [CSV](https://raw.githubusercontent.com/cuihuan/awesome-ai-gateway/main/data/gateways_scorecard.csv) | ≤30 天复审（CI 强制） |
| 模型定价 + 基准快照                                | [`data/models.json`](https://raw.githubusercontent.com/cuihuan/awesome-ai-gateway/main/data/models.json) · [成本 CSV](https://raw.githubusercontent.com/cuihuan/awesome-ai-gateway/main/data/cost_table.csv)                    | ≤30 天复审（CI 强制） |
| 网关事故/现实核查                                  | [`data/gateway_reality.json`](https://raw.githubusercontent.com/cuihuan/awesome-ai-gateway/main/data/gateway_reality.json)                                                                                                    | 变更即更新（drift 门） |
| **数据留存 / ZDR / 日志姿态**（逐托管网关 + 云）           | [`data/data_retention.json`](https://raw.githubusercontent.com/cuihuan/awesome-ai-gateway/main/data/data_retention.json)                                                                                                      | 政策变更时          |
| **供应链安全姿态**（逐开源网关的签名/SBOM/公告 + 事件记录）       | [`data/supply_chain.json`](https://raw.githubusercontent.com/cuihuan/awesome-ai-gateway/main/data/supply_chain.json)                                                                                                          | ≤30 天复审（CI 强制） |
| **MCP / Agent 网关能力矩阵**（传输、规范版本、工具级授权、凭证代持） | [`data/mcp_gateways.json`](https://raw.githubusercontent.com/cuihuan/awesome-ai-gateway/main/data/mcp_gateways.json)                                                                                                          | ≤30 天复审（CI 强制） |
| **核实版免费额度 / 限流表**（8 家免费档 + 试用额度与已取消名单）          | [`data/free_tiers.json`](https://raw.githubusercontent.com/cuihuan/awesome-ai-gateway/main/data/free_tiers.json)                                                                                                              | ≤30 天复审（CI 强制） |
| 150+ 个网关的星标 + 最新版本                          | [`data/projects.json`](https://raw.githubusercontent.com/cuihuan/awesome-ai-gateway/main/data/projects.json) · [`data/releases.json`](https://raw.githubusercontent.com/cuihuan/awesome-ai-gateway/main/data/releases.json)   | 每日             |
| **网关开销实测**（Bifrost/Portkey/LiteLLM）        | [`overhead.json`](https://raw.githubusercontent.com/cuihuan/llm-gateway-bench/main/data/overhead.json)                                                                                                                        | 每月 CI          |
| **协议保真度结果**（工具调用/流式/usage 转发）              | [`fidelity.json`](https://raw.githubusercontent.com/cuihuan/llm-gateway-bench/main/data/fidelity.json)                                                                                                                        | 每月 CI          |
| 多源价格三角校验（litellm/openrouter/models.dev）    | [`prices.json`](https://raw.githubusercontent.com/cuihuan/llm-gateway-bench/main/data/prices.json)                                                                                                                            | 每 6 小时         |

欢迎但不强制署名。基于它做了东西？[告诉我们](https://github.com/cuihuan/awesome-ai-gateway/issues)——我们回链你。

## 参与贡献

欢迎贡献！请先阅读 [CONTRIBUTING.md](CONTRIBUTING.md)。收录标准简述：必须是真正的 LLM/Agent 流量网关、代理或路由（不是 SDK 封装或聊天 UI），公开可用，且最近 12 个月内活跃——或明确标注停滞状态。

已被收录？欢迎挂上徽章——[![Listed in Awesome AI Gateway](https://img.shields.io/badge/listed%20in-Awesome%20AI%20Gateway-58a6ff?logo=awesomelists&logoColor=white)](https://github.com/cuihuan/awesome-ai-gateway)——代码见 [CONTRIBUTING.md](CONTRIBUTING.md#badge-for-listed-projects)。徽章不影响评分；评分只看标准和证据。

## 🔗 相关清单

本清单身处 awesome-list 生态。如果这里没有你要的，下面这些维护良好的"邻居"也许有——而本清单的网关正好位于它们的工具与模型**之间**：

- [Awesome-LLMOps](https://github.com/tensorchord/Awesome-LLMOps) — 更广的 LLMOps 全景（推理服务、微调、可观测），本清单的网关接入其中。
- [Awesome-LLM](https://github.com/Hannibal046/Awesome-LLM) — 模型、论文与更宽的 LLM 生态。
- [awesome-langchain](https://github.com/kyrolabs/awesome-langchain) — LangChain 工具与 LLM 应用框架，它们的请求会穿过这些网关。
- [awesome-mcp-servers](https://github.com/punkpeye/awesome-mcp-servers) — 可放在本清单 [MCP 与 Agent 网关](#-mcp-与-agent-网关)**之后**的 MCP server。
- [awesome-free-llm-apis](https://github.com/mnfst/awesome-free-llm-apis) — CC0 授权的「永久免费 LLM API」清单，出自本清单已收录的 Manifest 路由器团队；与我们核实过的[免费额度表](#-哪些免费额度还活着-核实限额表)互补。
- [Awesome AI Gateways](https://github.com/ai-gateways/awesome-ai-gateways) — 按流量类型整理 LLM、MCP 和 A2A 网关，附实现语言及许可证标签；作为补充目录，不代表对其条目的独立验证（核对于 2026-11-02）。
- [Free LLM API Hub](https://github.com/pacocartones/free-llm-api-hub) — MIT 授权的免费额度与试用额度数据集，覆盖多家 LLM API 供应商，每行注明日期并链接到供应商官方文档（尚未重新确认的行由项目方标出），提供静态 JSON API 与 CSV；作为互补数据集，不代表对本清单免费额度表的独立验证（维护者提交；来源核对于 2026-11-30）。

你也维护一份相关清单、觉得本项目该被收录?[提个 issue](https://github.com/cuihuan/awesome-ai-gateway/issues)——互相链接对每份清单的读者都有好处。

## Star 历史

[![Star History Chart](https://api.star-history.com/svg?repos=cuihuan/awesome-ai-gateway&type=Date)](https://star-history.com/#cuihuan/awesome-ai-gateway&Date)

## 许可

[![CC0](https://licensebuttons.net/p/zero/1.0/88x31.png)](https://creativecommons.org/publicdomain/zero/1.0/)

在法律允许的范围内，贡献者已放弃本作品的所有版权及相关权利。
