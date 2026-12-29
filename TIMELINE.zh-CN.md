# 完整时间线

最新在前。窗口：2026-11-22（第 0 天）→ 2027-11-22（第 365 天）。截至 2026-12-29（第 37 天），共 51 条事件。另含 2026-11-20 的两条序章，因为它们触发了锚点长文。

## 2026-12

### 2026-12-29 · ★ · Grok 4.8 仍为私有测试——无公开发布

Musk 澄清 Grok 4.8 仅在 SpaceX、Tesla 与可信合作伙伴内部测试，无公开发布日期、模型卡、API ID 或定价；Grok 4.7 仍是公开旗舰。能力分数为自报且未经验证。

**为什么重要：** 一个值得记录的负事件：xAI 的前沿目前无法被外部 builder 测试。

<sub>模型 · 状态：已报道 · 证据：claim · 主体：xAI / SpaceXSI · 来源：[Tested Intelligence](https://testedintelligence.com/grok-4-8-private-beta-spacex-tesla/)</sub>

### 2026-12-25 · ★★ · LastKV：共享最后一层 KV 历史，宣称“完全解决”KV cache

Cai 在 X 宣布 LastKV：较早的 chunk 只保留最后一层 KV、供所有层共享，作者实测 3B 模型 128K 上下文 KV 内存从 36.0 降至 3.75 GiB，质量保持或提升；代码与 8B 检查点已以 MIT 公开。合作者确认约 10 倍削减属实，但反对“完全解决”：它须训练进模型、稠密注意力仍是二次复杂度、cache 仍随上下文增长。

**为什么重要：** 这是大学实验室的架构成果，不是前沿实验室发布：若能在规模上复现，长上下文内存将不再随深度放大——也正是本时间线不能漏掉的开放研究。

<sub>开源与开放权重 · 状态：宣称·未验证 · 证据：primary · 主体：Zefan Cai et al. (UW–Madison / Adobe Research) · 来源：[LastKV paper note (primary)](https://zefancai.com/en/blog/lastkv/) · [Code (MIT)](https://github.com/Zefan-Cai/LastKV)</sub>

### 2026-12-23 · ★★ · 忆阻器芯片在片上学习认知地图并规划（《自然》）

USC 主导团队在《自然》发表台积电 22nm 忆阻系统级芯片，用局部预测规则学习海马式认知地图并全程片上规划：模拟 100 房间迷宫平均 16.28 步（最优 15.53），规划时间由 26.5ms 降至 2.05ms。仍是模拟、小规模、非产品。

**为什么重要：** 学习与规划硬件是大学主导的前沿；它不与前沿模型拼能力，它探索的是另一种基质。

<sub>科学 · 状态：已确认 · 证据：reporting · 主体：USC-led team (Graz TU, UMass Amherst, TetraMem, TSMC) · 来源：[Dong-A Science (reporting)](https://dongascience.com/en/news/81564)</sub>

### 2026-12-23 · ★★ · GLM-5.4 权重发布

约 754B Loop Transformer 旗舰的权重以 MIT 式许可发布于 Hugging Face，兑现了 11 月 23 日的承诺；激活参数数字各来源不一致。

**为什么重要：** 封闭旗舰变得可检查，其循环层架构如今可从配置中验证。

<sub>开源与开放权重 · 状态：已确认 · 证据：reporting · 主体：Z.ai · 来源：[Traictory](https://traictory.com/news/2026-12-24-glm-5-4-weights-open)</sub>

### 2026-12-23 · ★★ · Clay：形式验证不等于接受

Clay 称黎曼与 BSD 的发布是意义重大的事件，但通往严格人类理解的道路将很艰难，正确性加通过理解的广泛接受这一奖项原则依然有效；未作任何颁奖决定。

**为什么重要：** 奖项权威机构明确拒绝将形式验证等同于数学界的接受。

<sub>科学 · 状态：已确认 · 证据：primary · 主体：Clay Mathematics Institute · 来源：[Clay Mathematics Institute](https://www.claymath.org/news/millennium-prize-problems-update-2/)</sub>

### 2026-12-22 · ★ · Kimi K3.2 Flash 发布，权重承诺随后

首个 Kimi Flash 层级模型在 Kimi 应用/Kimi Code 上线，1M 上下文；截至 12 月 28 日权重、参数量与许可均未发布。

**为什么重要：** 又一个值得关注的接近前沿的模型，但尚不开源、不可自托管。

<sub>模型 · 状态：已报道 · 证据：reporting · 主体：Moonshot AI · 来源：[YottaLabs](https://www.yottalabs.ai/post/kimi-k3-2-flash-size-open-weights-pricing-hardware-requirements)</sub>

### 2026-12-22 · ★★ · FlashCUA 开源计算机使用栈

Apache-2.0 服务栈，无需训练即可将现成开源 VLM 变为实时计算机使用 agent；作者报告单张 B300 上 Qwen4-35B-A3B 约 100 毫秒/轮，并建议不要直接用于生产。

**为什么重要：** 延迟而不只是模型智商，如今是 builder 可以对照封闭的 Skydive 式 agent 研究的开放系统问题。

<sub>Agent 与计算机使用 · 状态：已报道 · 证据：reporting · 主体：Pranjal Aggarwal & Sean Welleck (CMU) · 来源：[explainx.ai](https://explainx.ai/blog/flashcua-cmu-open-source-real-time-computer-use-skydive-december-2026)</sub>

### 2026-12-22 · ★★ · 五家 AI 公司提出美国安全规则

在 2027 年新国会之前，五家公司分别提出强制发布前安全测试、嵌入式审计、事件报告、联邦监管机构与政府阻止危险发布的权力；Meta 反对开源权重限制。尚无立法通过。

**为什么重要：** 治理从自愿协议转向相互竞争的法定设计，实验室正试图塑造规则本身。

<sub>治理与定速 · 状态：提案 · 证据：reporting · 主体：Microsoft, Anthropic, OpenAI, Meta, Google · 来源：[AI Affairs (Reuters)](https://www.aiaffairs.com/government/five-ai-firms-propose-us-safety-rules)</sub>

### 2026-12-21 · ★★ · Claude Opus 5.6 与 Sonnet 5.6

更新的主力/日常模型，价格不变，强化了安全措施，可将生物/网络/加密/LLM 预训练请求重定向至旧模型；Anthropic 称曾推迟 Opus 5.6 以加强安全措施。

**为什么重要：** 能力与限制如今在同一版本中发布；builder 必须为分类器重定向做规划，而不只是基准提升。

<sub>模型 · 状态：已报道 · 证据：reporting · 主体：Anthropic · 来源：[The Citing Company](https://thecitingcompany.com/news/anthropic-claude-opus-5-6-sonnet-5-6-launch-pricing-safeguards)</sub>

### 2026-12-21 · ★★★ · Voyager 与 GPT-Ada（仅限邀请）

Voyager 是仅限邀请的合作伙伴计划，其首个模型 GPT-Ada 不在 ChatGPT 或公开 API 中；OpenAI 报告使用它的 agent 团队将 Astra Codex 吞吐提升 30% 以上，并设计出有竞争力的 64 位 RISC-V 核心。结果为 OpenAI 自报；访问受限。

**为什么重要：** 前沿正分裂为公开层与之上的合作伙伴专属层——决定真实上限的是访问权，而非存在本身。

<sub>模型 · 状态：已确认 · 证据：primary · 主体：OpenAI · 来源：[OpenAI](https://openai.com/index/voyager/)</sub>

### 2026-12-19 · ★ · Gemini Helium

面向高吞吐工作负载与并行子 agent 的快速模型，$1.50/$7.50 每百万 token，1M 上下文，成为新 Gemini agent 的默认模型（美国 12 月 18 日报道，印度帖 12 月 19 日）。

**为什么重要：** 子 agent 执行层正被明确地为前沿规划器之下的并行集群定价与优化。

<sub>模型 · 状态：已确认 · 证据：primary · 主体：Google DeepMind · 来源：[Google Blog](https://blog.google/intl/en-in/products/introducing-gemini-helium/)</sub>

### 2026-12-19 · ★★ · Birch and Swinnerton-Dyer 秩猜想宣称

OpenAI 发表 896 页手稿及 Lean，宣称对 ℚ 上每条椭圆曲线秩等于消失阶数；独立检查于 12 月 20 日与 24 日通过，尚无专家评审，Clay 仍将该问题列为 Active。

**为什么重要：** 一个月内第二个千禧年问题进入机器已检的宣称状态。

<sub>科学 · 状态：宣称·未验证 · 证据：reporting · 主体：OpenAI (unnamed internal model) · 来源：[Math Observer](https://math.observer/breakthroughs/openai-bsd-rank-conjecture-claim-2026/)</sub>

### 2026-12-18 · ★★ · Muse Glimmer 1.5 开源本地 agent 模型

30B 稠密多模态模型，Apache-2.0，面向单张消费级 GPU 上的本地 agent/编码工作，1M 上下文，含量化检查点与支持工具调用的开源本地推理服务器。

**为什么重要：** 可信的本地 agent 本体如今由前沿实验室亲自发布，削弱了“agent 只能在云端”的假设。

<sub>开源与开放权重 · 状态：已报道 · 证据：reporting · 主体：Meta Superintelligence Labs · 来源：[signal.tokenta.space](https://signal.tokenta.space/articles/meta-muse-glimmer-1-5-30b-apache-local-agents/)</sub>

### 2026-12-17 · ★★ · 《科学》年度突破：AI 改变数学

《科学》将 AI 对数学的改变评为 2026 年度突破，援引秋季证明风暴与 11 月 20 日黎曼宣称，同时指出手稿难以理解且未经评审。

**为什么重要：** 主流科学的旗舰期刊确认“数学 2.0”为年度决定性转变，尽管验证问题未决。

<sub>科学 · 状态：已确认 · 证据：primary · 主体：Science · 来源：[Science](https://www.science.org/content/article/breakthrough-2026)</sub>

### 2026-12-17 · ★★ · Mistral 5 Nano 与 Flash 预览权重

Flash 422.1B/24.1B 激活与 Nano 95.2B/6.7B 激活的 MoE，1M 上下文，Hugging Face 无门槛权重，修改版 MIT 许可（MaaS 与收入超 10 亿美元组织需另行协议）；预览状态。

**为什么重要：** 廉价可下载的 agent 模型持续进步，但许可门槛正在成为真正的访问约束。

<sub>开源与开放权重 · 状态：已报道 · 证据：reporting · 主体：Mistral AI + NVIDIA Nemotron Coalition · 来源：[The Ledger](https://www.the-ledger.net/events/mistral-5-nano-flash-preview-nvidia-nemotron-coalition)</sub>

### 2026-12-17 · ★★★ · 《2027 年 AI 10 倍加速》

Gil 论证 AI 能力指数复合增长，而理解与部署大致线性增长，世界分裂为 99% / 1% / 0.0001%；Musk 转发并评论“Sounds about right”，Eric Schmidt 亦转发，数日内约 5000 万曝光。Gil 承认许多预测会错。

**为什么重要：** 这是窗口内对非实验室读者最具传播力的 catch-up 地图，也是本时间线公开存在的原因。

<sub>设定议程的长文 · 状态：已确认 · 证据：primary · 主体：Elad Gil · 来源：[Elad Blog (primary)](https://blog.eladgil.com/p/ai-10x-in-2027) · [Calcalist (amplification)](https://www.calcalistech.com/ctechnews/article/hjmwh8c11xx)</sub>

### 2026-12-16 · ★ · llama.cpp v1.2.0 服务模式

llama-server 新增 socket 控制的服务模式（多模型路由、按需加载/卸载）、MoE 缓存重构与 Llama Chat 内置 MCP（默认关闭）；MIT 许可。

**为什么重要：** 本地推理变成个人可以像基础设施一样运行的持久多模型服务。

<sub>开源与开放权重 · 状态：已报道 · 证据：reporting · 主体：ggml-org · 来源：[s-scottek.com](https://s-scottek.com/news/llama-cpp-1-2-0-service-mode-moe-cache-release)</sub>

### 2026-12-16 · ★★ · Replit 收购 Cline；代码保持 Apache-2.0

Cline 全队加入 Replit；Cline 保持开源并支持本地模型，但托管注册立即关闭，Cline 额度于 2027-01-15 终止。

**为什么重要：** 一个重要的开源编码 agent harness 以可 fork 的代码存续，而其托管业务与路线图易主。

<sub>开源与开放权重 · 状态：已确认 · 证据：primary · 主体：Replit / Cline · 来源：[Replit](https://replit.com/news/replit-acquires-cline)</sub>

### 2026-12-16 · ★★ · NVIDIA NOCA 开源

Apache-2.0 计算机使用 agent 框架：沙箱化 agent、凭据保留在沙箱之外、动作绑定观察、完成需证据门控；不含模型权重，基准为自报。

**为什么重要：** 一个用模型之外的确定性控制约束计算机使用 agent 的参考设计。

<sub>Agent 与计算机使用 · 状态：已报道 · 证据：reporting · 主体：NVIDIA Labs · 来源：[DeepTechPost](https://deeptechpost.com/story/nvidia-releases-noca-open-computer-agent-apache-2)</sub>

### 2026-12-16 · ★★ · 无矩阵乘法语言模型跑上神经形态芯片（《自然·计算科学》）

UC Santa Cruz 与 Intel 的同行评审工作去掉稠密矩阵乘法（三值权重、门控循环替代注意力），在 Intel Loihi 2 上跑到 2.7B；370M 模型约 100 token/秒、芯片功耗约 2.5W，质量接近同规模 Transformer（2.7B 时 49.9 对 50.7）。前沿规模与整机能耗尚未证明。

**为什么重要：** 这是大学主导、前沿实验室没有发表的架构成果：能耗前沿在模型实验室之外被探索，只是规模还小。

<sub>开源与开放权重 · 状态：已确认 · 证据：primary · 主体：UC Santa Cruz + Intel Labs · 来源：[UC Santa Cruz (primary)](https://news.ucsc.edu/2026/12/worlds-most-energy-efficient-llm-uses-brain-inspired-chips)</sub>

### 2026-12-16 · ★★ · Gemini Live 1 与 Live Duplex 1

Google 首个同时看、听、说的全双工模型与面向生产语音 agent 的 Gemini Live 1 一同发布，上线 AI Studio 与 Live Interactions API。

**为什么重要：** 语音不再是轮流听写，而成为连续共享的对话场。

<sub>模型 · 状态：已确认 · 证据：primary · 主体：Google DeepMind · 来源：[Google Blog](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-live-duplex-1/)</sub>

### 2026-12-15 · ★ · Beal 猜想宣称

OpenAI 发表 45 页论文及独立 Lean 证明，宣称 Beal 猜想（费马大定理为推论）；独立内核检查通过，尚无数论专家评审。

**为什么重要：** 又一个百万美元级问题进入“形式已检、人类未审”状态。

<sub>科学 · 状态：宣称·未验证 · 证据：reporting · 主体：OpenAI (unnamed internal model) · 来源：[Cairn Commons](https://cairn-commons.com/guides/beal-conjecture-proof-claim-december-2026)</sub>

### 2026-12-15 · ★★ · Jack Clark：2027 年将“感觉像今年的十倍”

Clark 表示 AI 将对科学与机器人做它对编程做过的事，完全递归自我改进可能在 2027 年成为可能；Anthropic 报告 2026 年 10 月同时运行约 43,000 个 agent，而员工约 5,300 人。10 倍是感受，不是度量。

**为什么重要：** 它提供了 Elad Gil 两天后放大的 10X 框架，并有内部 agent 规模数据支撑。

<sub>设定议程的长文 · 状态：已报道 · 证据：reporting · 主体：Jack Clark / Anthropic Institute · 来源：[CortexFlow](https://cortexflow.tech/blog/anthropic-jack-clark-2027-ten-times-agent-teams-n8n-pattern/)</sub>

### 2026-12-15 · ★★ · 嵌入式独立评估者：政策原则

Anthropic 主张 2027 年立法要求前沿开发者接纳独立验证组织，给予接近内部员工的访问权、无开发者否决权的公开报告，以及政府寻求罚款或法院限制的权力。

**为什么重要：** 这是窗口内最具体的制度设计，用于在发布或内部使用前看清前沿实验室内部。

<sub>治理与定速 · 状态：提案 · 证据：primary · 主体：Anthropic · 来源：[Anthropic](https://www.anthropic.com/news/policy-principles-embedded-evaluators)</sub>

### 2026-12-14 · ★★ · 主动式 Gemini agent，免费

Google 推出主动式 Gemini agent，单一连续对话（免费，首批美国/加拿大/澳大利亚/韩国），后台工作运行于硬件隔离虚拟机，并推出 70 多种语言的 agent 化 Gemini Live。

**为什么重要：** 通过 Gmail/日历/Drive/相册的免费分发，使在位个人 agent 成为必须在纠错成本而非功能上击败的基线。

<sub>Agent 与计算机使用 · 状态：已确认 · 证据：primary · 主体：Google · 来源：[Google Blog](https://blog.google/innovation-and-ai/products/gemini-app/new-gemini-agent/)</sub>

### 2026-12-14 · ★★ · DeepSeek-V4.1-Flash-1214，MIT 权重

更新的 Flash 检查点在网页/应用/API 上线，别名与价格不变，新增并行工具调用与更强的长时计算机使用；MIT 权重在 Hugging Face/ModelScope。

**为什么重要：** Flash 价格下的 MIT 许可 agent 与计算机使用能力，降低了托管或自托管执行的成本地板。

<sub>开源与开放权重 · 状态：已确认 · 证据：reporting · 主体：DeepSeek · 来源：[signal.tokenta.space](https://signal.tokenta.space/articles/deepseek-v41-flash-1214-computer-use-ascend-950dt/)</sub>

### 2026-12-14 · ★★★ · Skydive 计算机使用

ChatGPT 桌面应用中的实时语音/文本界面（macOS 12 月 14 日、Windows 12 月 18 日），将实时桌面视频与音频 token 流式传输给 GPT-6.1 Terra，可点击/输入/导航并叠加标注；OpenAI 报告响应比此前计算机使用快 17–26 倍。名称已核实：Skydive，非 SkyDrive。

**为什么重要：** 计算机使用从截图循环跨入对话速度的连续感知-行动，使现有 GUI 成为可行的 agent 界面。

<sub>Agent 与计算机使用 · 状态：已确认 · 证据：primary · 主体：OpenAI · 来源：[OpenAI](https://openai.com/index/meet-skydive/)</sub>

### 2026-12-13 · ★★ · “我已完全解决 JEPA”宣称

一则 X 帖承诺开源多模态 JEPA 突破；截至 12 月 18–19 日核查，未出现与该宣称相关的论文、代码或权重，Yann LeCun 仅回应“拭目以待”。

**为什么重要：** 一个值得追踪的高关注宣称；在产物落地之前，它不是可以据以构建的结果。

<sub>世界模型与 JEPA · 状态：宣称·未验证 · 证据：claim · 主体：Junhan Sun (Zhejiang University) · 来源：[jepasolved.com](https://jepasolved.com/junhan-sun-jepa-claim)</sub>

### 2026-12-12 · ★★ · 广义黎曼、abc 与 Schanuel 宣称

OpenAI 新增 12 份手稿，宣称 Dedekind zeta 函数的广义黎曼猜想、带显式界的 abc 及 Schanuel/超越性结果，附超过一百万行 Lean；独立 Lean 检查大体通过，人类层面的正确性仍未经评审。

**为什么重要：** 第二家实验室在 Alpöge 五天后进入同一宣称领域——这已是一场竞赛，而非孤立事件。

<sub>科学 · 状态：宣称·未验证 · 证据：reporting · 主体：OpenAI (unnamed internal model) · 来源：[Quantum Research Center](https://quantumresearch.center/news/articles/openai-abc-schanuel-extended-riemann/index.html)</sub>

### 2026-12-11 · ★★★ · GPT-6.3 Astra 与持久模式

新旗舰价格不变，具备原生音频/视频理解，Codex/Responses API 的持久模式可对单个请求工作数小时、有时超过一天。

**为什么重要：** 自主运行的时长变成了固定 token 价格下可购买的输入；长时任务设计与验证成为瓶颈。

<sub>模型 · 状态：已确认 · 证据：primary · 主体：OpenAI · 来源：[OpenAI](https://openai.com/index/introducing-gpt-6-3-astra/)</sub>

### 2026-12-10 · ★★ · Claude Duet 退出研究预览

Duet 是 Anthropic 的主动式 agent，检查已连接的邮箱/日历并率先发简报与跟进；现对 150 多个国家的 Pro/Max/Ultra/Team 取消候补，运行于云端计算机。

**为什么重要：** Anthropic 对 dots 的回应确认了：主动式、云端驻留的个人 agent 是正在争夺的产品表面。

<sub>Agent 与计算机使用 · 状态：已报道 · 证据：reporting · 主体：Anthropic · 来源：[claude.vi.ki](https://claude.vi.ki/claude-duet-release/changes/5)</sub>

### 2026-12-09 · ★★ · RaDaR：开源 32B 罕见病模型，医生随机试验（《自然·医学》）

清华与协和医院在《自然·医学》发表开源 32B 罕见病推理模型 RaDaR；随机试验中 RaDaR 辅助使医生诊断准确率比仅用网络搜索高 21.4 个百分点（P<0.0001）。同一论文的警告：答错时高置信的比例也高得多（65.9% 对 27.1%）。

**为什么重要：** 中国大学-医院团队拿出了窗口内最强的临床证据——随机试验加开源模型——这是前沿实验室很少发表的证明类型。

<sub>科学 · 状态：已确认 · 证据：primary · 主体：Tsinghua University + Peking Union Medical College Hospital · 来源：[Nature Medicine (primary)](https://link.springer.com/article/10.1038/s41591-026-04765-0)</sub>

### 2026-12-09 · ★★ · Messages API 异步工具正式可用

异步工具在 Messages API 正式可用、Claude Managed Agents 公开测试，让 Claude 在慢工具调用运行时继续工作，而非阻塞等待每个结果。

**为什么重要：** 非阻塞工具执行是 agent 原生系统需要的基本原语；它改变了长时运行循环的架构方式。

<sub>Agent 与计算机使用 · 状态：已确认 · 证据：primary · 主体：Anthropic · 来源：[Claude changelog](https://claude.com/changelog/async-tools-keep-claude-working)</sub>

### 2026-12-08 · ★★ · SpecDeck：可审计的 AI agent 化学发现

牛津研究者发布开源 agent 框架 SpecDeck，每条科学宣称都链接回支撑它的原始测量；在 593 份未发表测量上，agent 解析 63/66 个 NMR 结构、解开五组分反应混合物，并修正 2017 年一个紫杉烷结构归属。预印本，未经同行评审。

**为什么重要：** 大学的贡献不是模型，是审计链：证据链接的 agent 科学，前沿实验室并不交付这个。

<sub>科学 · 状态：已报道 · 证据：preprint · 主体：University of Oxford · 来源：[Oxford Chemistry (primary)](https://www.chem.ox.ac.uk/article/new-ai-tool-opens-up-opportunities-for-chemical-discovery) · [arXiv preprint](https://arxiv.org/abs/2612.13505)</sub>

### 2026-12-07 · ★★ · 包括 abc 猜想在内的八项数论宣称

Alpöge 列出数域上的 abc、有效 Roth/Mordell、Vojta/Bombieri-Lang 等成果，称大量使用 Claude；最初公开的只有以 sorry 结尾的 Lean 陈述文件——宣称精确，证明未公开。

**为什么重要：** 宣称速度跑赢公开验证，是这个窗口核心的认识论问题。

<sub>科学 · 状态：宣称·未验证 · 证据：reporting · 主体：Levent Alpöge + colleague · 来源：[papex.org](https://papex.org/blog/abc-conjecture-ai-proof-claims-openai-alpoge)</sub>

### 2026-12-04 · ★★ · SGLang v1.0.0

首个 1.x 版本：Rust 路由器替代模型网关、严格 fail-fast 配置、管理员密钥门控、新增 12 个模型；报告称磁盘分层专家可在 16GB GPU 上借助内存/NVMe 运行 DeepSeek-V4-Flash。

**为什么重要：** 为 agent 循环服务开源模型有了稳定性契约，也有了在消费级硬件上跑大 MoE 的路径。

<sub>开源与开放权重 · 状态：已报道 · 证据：reporting · 主体：LMSYS / SGLang · 来源：[maccus.fr](https://maccus.fr/en/sglang-1-0-release/)</sub>

### 2026-12-04 · ★★ · 不变子空间与光滑四维庞加莱宣称

12 月 2–4 日间，Anthropic 发表宣称 ℓ² 上存在无非平凡闭不变子空间的有界算子，OpenAI 发表六份手稿宣称以奇异四维球面推翻光滑四维庞加莱猜想；两者都附 Lean 材料，均未经同行评审。

**为什么重要：** AI 数学宣称在数日之内从证明著名猜想推进到推翻长期未决的否定性问题。

<sub>科学 · 状态：宣称·未验证 · 证据：reporting · 主体：Anthropic / OpenAI · 来源：[Quanta Magazine](https://www.quantamagazine.org/the-ai-avalanche-continues-to-sweep-over-math-20261211/)</sub>

### 2026-12-04 · ★★★ · Qwen4-35B-A3B 开源权重

原生多模态 MoE，每 token 约 3B 激活，1,048,576 上下文，Apache-2.0 权重发布日即可下载（12 月 3 日 UTC 上传，12 月 4 日宣布）。

**为什么重要：** 本窗口对 builder 最相关的开源模型：接近前沿、可商用、可量化到单张 24GB GPU。

<sub>开源与开放权重 · 状态：已确认 · 证据：reporting · 主体：Alibaba Qwen · 来源：[bugger.in](https://bugger.in/blog/qwen4-35b-a3b)</sub>

### 2026-12-03 · ★ · Molmo 3 开源权重

4B 与 8B 视觉语言模型，具备 3D/深度/指向/分割能力，Apache-2.0 权重在 Hugging Face；部分训练数据带学术/非商业限制。

**为什么重要：** builder 可在本地运行的小型空间感知模型，适用于机器人与定位原型。

<sub>开源与开放权重 · 状态：已报道 · 证据：reporting · 主体：Allen Institute for AI (Ai2) · 来源：[local-ai.net](https://local-ai.net/news/ai2-molmo-3-open-vlm/)</sub>

### 2026-12-03 · ★ · MiniMax M4 发布，权重未放出

2.74T 总参数 / 66B 激活的多模态 MoE，1M 上下文，API 已上线；以开源权重宣传，但数周后权重与许可仍未发布。

**为什么重要：** 在权重与许可真正出现之前，它应被视为托管模型而非开源模型。

<sub>模型 · 状态：已报道 · 证据：reporting · 主体：MiniMax · 来源：[SynapseWire](https://synapsewire.com/en/posts/december-open-weight-week-m4-molmo3-prelude-2026/)</sub>

### 2026-12-02 · ★★★ · ChatGPT dots 扩展至 Plus 与全球

dots 是 OpenAI 的主动式个人助手，承担持续性职责；现全球向 Plus/Pro/Business 开放、企业版默认开启，支持密码管理器登录与 ChatGPT Wallet 结账。

**为什么重要：** 个人 agent 的默认形态从提示-响应变成了持有凭据、支付与后台监控的常开 agent。

<sub>Agent 与计算机使用 · 状态：已确认 · 证据：primary · 主体：OpenAI · 来源：[OpenAI](https://openai.com/index/bringing-dots-to-more-people-in-chatgpt/)</sub>

### 2026-12-01 · ★★ · Amazon Ergo-1.0 开源权重

1.1T 总参数 / 55B 激活的 MoE，1M 上下文，权重可在 Hugging Face 下载（Amazon Ergo 开源权重许可）；Bedrock 价格 $1/$3 每百万 token。

**为什么重要：** Amazon 首个前沿开源权重模型：中国实验室之外的自托管选项，尽管需要集群规模。

<sub>开源与开放权重 · 状态：已确认 · 证据：primary · 主体：Amazon Frontier Model Research · 来源：[AWS Docs](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0.html?tag=webnews0f-20&ascsubtag=techtimes.com%3A332002)</sub>

## 2026-11

### 2026-11-30 · ★★ · Cursor 变为 Grok Build

Cursor 桌面应用更名为 Grok Build，Agents Window 重写，Grok Build 终端工具接管了 Cursor 的 agent harness 并支持第三方模型。

**为什么重要：** 一个领先的编码 agent harness 换了主人、名字和分发面——harness 可移植性与模型访问条款如今与模型质量同等重要。

<sub>Agent 与计算机使用 · 状态：已报道 · 证据：reporting · 主体：SpaceXSI / xAI · 来源：[Engadget](https://www.engadget.com/2331630/cursor-has-been-officially-grok-ified/)</sub>

### 2026-11-30 · ★★★ · 《我们必须为前沿定速，第二部分》

Amodei 反对暂停，但主张立法要求风险评估、独立测试、嵌入式评估者与 60–90 天递归自我改进速度上限；Anthropic 称已为权重安全与对齐将下一模型预训练推迟至少六周。

**为什么重要：** 一家前沿实验室把议程设置与具体的自我减速绑定——这是窗口内最强的定速信号。

<sub>治理与定速 · 状态：提案 · 证据：reporting · 主体：Dario Amodei, Anthropic CEO · 来源：[Sulata News](https://news.sulat.com/2026/12/01/amodei-pace-frontier-part-2/)</sub>

### 2026-11-24 · ★★ · Fork-JEPA：世界模型的反事实配对数据

预印本用“分叉未来”配对数据训练 JEPA 世界模型——从同一恢复状态出发的两个动作——报告称模拟器视觉控制规划成功率比 LeWM 最高高 14 个百分点；未发现开源权重/代码。

**为什么重要：** 仅靠日志转移数据可能学不会动作的因果效应；反事实配对是一个具体的设计杠杆。

<sub>世界模型与 JEPA · 状态：已报道 · 证据：preprint · 主体：Wu et al. · 来源：[arXiv](https://arxiv.org/abs/2611.28350?context=cs.AI)</sub>

### 2026-11-24 · ★★ · ABot-World-0.5 / Iris-5B 开源

Iris-5B 动作条件视频世界模型的权重与代码以 Apache-2.0 开源，报告称单张 RTX 5090 上 1280×704 约 21 FPS；更大的 Halo-30B 仍仅云端/演示。

**为什么重要：** 个人 builder 可以在一张桌面 GPU 上运行并修改实时交互式世界模型。

<sub>世界模型与 JEPA · 状态：已确认 · 证据：primary · 主体：Alibaba AMAP CV Lab · 来源：[GitHub](https://github.com/amap-cvlab/ABot-World)</sub>

### 2026-11-23 · ★★ · GLM-5.4 发布，权重承诺随后开源

约 750B 规模的 Loop Transformer 旗舰在 Z.ai 产品/API 上线，1M 上下文，无可下载权重；承诺安全加固后放出权重，未给日期。

**为什么重要：** 一个前沿级模型存在却不能自托管或审计——本窗口反复出现的“开源权重欠条”模式从这里开始。

<sub>模型 · 状态：已报道 · 证据：reporting · 主体：Z.ai · 来源：[chels.ai](https://www.chels.ai/blog/glm-5-4-release-weights-status)</sub>

### 2026-11-22 · ★★ · 以困惑度作为共同能力上限

Pachocki 公开了内部 log-perplexity 标记并提出共同能力上限；12 月 7 日他表示实验室与国家需要可执行的停止点，不得训练无法控制的系统。尚无任何阈值或验证机制达成一致。

**为什么重要：** 把“放慢节奏”的修辞变成了拟议的共同标尺，也暴露了它必须弥合的协调鸿沟。

<sub>治理与定速 · 状态：提案 · 证据：reporting · 主体：Jakub Pachocki, OpenAI Chief Scientist · 来源：[Times of AI](https://timesof.ai/2026/11/openai-pachocki-perplexity-common-limits-pretraining-loss)</sub>

### 2026-11-22 · ★★★ · 《超级智能正在到来》——本时间线的锚点

Wang 在 X 上论证：超级智能正在到来，原始智力不再是主要瓶颈，自动化 AI 研究带来不受约束的递归自我改进风险，未来一年人类的行动将产生重大后果；11 月 23 日的后续帖强调这条路径并非不可避免。

**为什么重要：** Day 0。一位前沿实验室负责人公开启动了 12 个月时钟；本时间线记录这个窗口里实际发生了什么。

<sub>设定议程的长文 · 状态：已确认 · 证据：reporting · 主体：Alexandr Wang, Meta Chief AI Officer · 来源：[TheWrap](https://www.thewrap.com/industry-news/tech/meta-ai-officer-superintelligence-warning/)</sub>

### 2026-11-20 · ★★★ · 黎曼猜想证明宣称

四页说明加约 1740 万行 Lean 宣称证明黎曼猜想及 Dirichlet L 函数的广义形式；形式化陈述/证明于 11 月 21 日获机器认证，但尚无人类可读证明或同行评审。

**为什么重要：** 这是 Wang 长文的直接触发点，也是整个窗口的核心认识论裂缝：形式认证不等于人类理解。

<sub>科学 · 状态：宣称·未验证 · 证据：reporting · 主体：Levent Alpöge (Anthropic) + Claude · 来源：[Math Observer](https://math.observer/breakthroughs/alpoge-riemann-hypothesis-proof-announcement/)</sub>

### 2026-11-20 · ★★★ · METR 2026 年 Q4 能力更新

50% 成功率的任务时间跨度继续约每 3.6 个月翻倍；可验证任务最高达 27 小时人类等效时长，但缺乏明确反馈的判断类任务仍落后于专家。

**为什么重要：** 这是公开渠道里衡量自主工作复合增速的最好标尺，也标出了它尚未复合的地方。

<sub>评估 · 状态：已确认 · 证据：primary · 主体：METR · 来源：[METR](https://metr.org/blog/2026-11-20-q4-2026-capability-update/)</sub>

