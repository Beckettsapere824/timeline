# Full timeline

Newest first. Window: 2026-11-22 (Day 0) → 2027-11-22 (Day 365). As of 2026-12-29 (Day 37), 51 events. Two prologue entries from 2026-11-20 are included because they triggered the anchor essay.

## 2026-12

### 2026-12-29 · ★ · Grok 4.8 stays private beta — no public launch

Musk clarified Grok 4.8 is only beta testing inside SpaceX, Tesla and trusted partners, with no public release date, model card, API ID or pricing; Grok 4.7 remains the public flagship. Capability scores are self-reported and unverified.

**Why it matters:** A negative event worth recording: xAI's frontier is currently untestable by outside builders.

<sub>Models · Status: reported · Evidence: claim · Actor: xAI / SpaceXSI · Source: [Tested Intelligence](https://testedintelligence.com/grok-4-8-private-beta-spacex-tesla/)</sub>

### 2026-12-25 · ★★ · LastKV: one shared last-layer KV history, announced as “completely solved”

Cai announced LastKV on X: older chunks keep only last-layer KV, shared by every layer, cutting measured KV memory at 128K on a 3B model from 36.0 to 3.75 GiB with quality held or improved in author-run tests; code and an 8B checkpoint are public under MIT. A collaborator confirmed the ~10x reduction but disputed “completely solved”: it must be trained in, dense attention stays quadratic, and cache still grows with context.

**Why it matters:** A university-lab architecture result, not a frontier-lab release: if it replicates at scale, long-context memory stops scaling with depth — and it is exactly the kind of open research this timeline must not miss.

<sub>Open source & open weights · Status: claimed · unverified · Evidence: primary · Actor: Zefan Cai et al. (UW–Madison / Adobe Research) · Source: [LastKV paper note (primary)](https://zefancai.com/en/blog/lastkv/) · [Code (MIT)](https://github.com/Zefan-Cai/LastKV)</sub>

### 2026-12-23 · ★★ · Memristor chip learns a cognitive map and plans on-chip (Nature)

A USC-led team published in Nature a TSMC 22nm memristive system-on-chip that learns a hippocampus-inspired cognitive map with a local predictive rule and plans routes entirely on-chip: 16.28 average steps vs 15.53 optimal in a simulated 100-room maze, planning 26.5ms to 2.05ms with the neural core. Simulated, small-scale, not a product.

**Why it matters:** Learning-and-planning hardware is a university-led frontier; it does not compete with frontier models on capability, it explores a different substrate.

<sub>Science · Status: confirmed · Evidence: reporting · Actor: USC-led team (Graz TU, UMass Amherst, TetraMem, TSMC) · Source: [Dong-A Science (reporting)](https://dongascience.com/en/news/81564)</sub>

### 2026-12-23 · ★★ · GLM-5.4 weights released

Weights for the ~754B Loop Transformer flagship were posted on Hugging Face under an MIT-style license, fulfilling the Nov 23 promise; active-parameter figures conflict across sources.

**Why it matters:** The closed flagship becomes inspectable, and its looped-layer architecture is now verifiable from config.

<sub>Open source & open weights · Status: confirmed · Evidence: reporting · Actor: Z.ai · Source: [Traictory](https://traictory.com/news/2026-12-24-glm-5-4-weights-open)</sub>

### 2026-12-23 · ★★ · Clay: formal verification is not acceptance

Clay called the Riemann and BSD releases events of enormous significance, but said the journey to rigorous human understanding will be arduous and prize principles of correctness plus broad acceptance through understanding remain valid; no prize decision was made.

**Why it matters:** The prize authority explicitly refused to equate formal verification with mathematical acceptance.

<sub>Science · Status: confirmed · Evidence: primary · Actor: Clay Mathematics Institute · Source: [Clay Mathematics Institute](https://www.claymath.org/news/millennium-prize-problems-update-2/)</sub>

### 2026-12-22 · ★ · Kimi K3.2 Flash launched, weights promised

First Kimi Flash-tier model live in Kimi apps/Kimi Code, 1M context; as of Dec 28 no weights, parameter count or license had been published.

**Why it matters:** Another frontier-adjacent model to watch, but not yet open or self-hostable.

<sub>Models · Status: reported · Evidence: reporting · Actor: Moonshot AI · Source: [YottaLabs](https://www.yottalabs.ai/post/kimi-k3-2-flash-size-open-weights-pricing-hardware-requirements)</sub>

### 2026-12-22 · ★★ · FlashCUA open computer-use stack

Apache-2.0 serving stack turning off-the-shelf open VLMs into real-time computer-use agents without training; authors report ~100 ms/turn for Qwen4-35B-A3B on one B300 and advise against production use as-is.

**Why it matters:** Latency, not just model IQ, is now an open systems problem builders can study against closed Skydive-style agents.

<sub>Agents & computer use · Status: reported · Evidence: reporting · Actor: Pranjal Aggarwal & Sean Welleck (CMU) · Source: [explainx.ai](https://explainx.ai/blog/flashcua-cmu-open-source-real-time-computer-use-skydive-december-2026)</sub>

### 2026-12-22 · ★★ · Five AI firms propose US safety rules

Ahead of a new Congress in 2027, the firms variously proposed mandatory pre-release safety tests, embedded auditors, incident reporting, federal oversight bodies and government power to block dangerous releases; Meta opposed open-weight restrictions. No legislation was enacted.

**Why it matters:** Governance shifted from voluntary accords toward competing statutory designs, with labs trying to shape the rules.

<sub>Governance & pacing · Status: proposal · Evidence: reporting · Actor: Microsoft, Anthropic, OpenAI, Meta, Google · Source: [AI Affairs (Reuters)](https://www.aiaffairs.com/government/five-ai-firms-propose-us-safety-rules)</sub>

### 2026-12-21 · ★★ · Claude Opus 5.6 and Sonnet 5.6

Updated workhorse/everyday models at unchanged prices, with stronger safeguards that can redirect biology/cyber/crypto/LLM-pretraining requests to older models; Anthropic said it held back Opus 5.6 to strengthen safeguards.

**Why it matters:** Capability and restriction now ship in the same release; builders must plan for classifier redirects, not just benchmark gains.

<sub>Models · Status: reported · Evidence: reporting · Actor: Anthropic · Source: [The Citing Company](https://thecitingcompany.com/news/anthropic-claude-opus-5-6-sonnet-5-6-launch-pricing-safeguards)</sub>

### 2026-12-21 · ★★★ · Voyager and GPT-Ada (invitation-only)

Voyager is an invitation-only partner program whose first model, GPT-Ada, is not in ChatGPT or the public API; OpenAI reports agent teams using it raised Astra Codex throughput over 30% and designed a competitive 64-bit RISC-V core. Results are OpenAI-reported; access is gated.

**Why it matters:** The frontier is splitting into a public tier and a partner-only tier above it — access, not existence, defines the real ceiling.

<sub>Models · Status: confirmed · Evidence: primary · Actor: OpenAI · Source: [OpenAI](https://openai.com/index/voyager/)</sub>

### 2026-12-19 · ★ · Gemini Helium

Fast model for high-volume workloads and parallel subagents, $1.50/$7.50 per 1M tokens, 1M context, made default for the new Gemini agent (reported Dec 18 US, Dec 19 India post).

**Why it matters:** The subagent execution tier is being priced and optimized explicitly for parallel swarms under a frontier planner.

<sub>Models · Status: confirmed · Evidence: primary · Actor: Google DeepMind · Source: [Google Blog](https://blog.google/intl/en-in/products/introducing-gemini-helium/)</sub>

### 2026-12-19 · ★★ · Birch and Swinnerton-Dyer rank-conjecture claim

OpenAI posted an 896-page manuscript plus Lean claiming rank equals order of vanishing for every elliptic curve over ℚ; independent checks passed Dec 20 and Dec 24, with no expert review and Clay still listing the problem Active.

**Why it matters:** A second Millennium problem in a month reached machine-checked-claim status.

<sub>Science · Status: claimed · unverified · Evidence: reporting · Actor: OpenAI (unnamed internal model) · Source: [Math Observer](https://math.observer/breakthroughs/openai-bsd-rank-conjecture-claim-2026/)</sub>

### 2026-12-18 · ★★ · Muse Glimmer 1.5 open local agent model

30B dense multimodal model under Apache-2.0 for local agentic/coding work on a single consumer GPU, 1M context, quantized checkpoints and an open-source local inference server with tool calling.

**Why it matters:** A credible local agent body now ships from a frontier lab itself, weakening cloud-only agent assumptions.

<sub>Open source & open weights · Status: reported · Evidence: reporting · Actor: Meta Superintelligence Labs · Source: [signal.tokenta.space](https://signal.tokenta.space/articles/meta-muse-glimmer-1-5-30b-apache-local-agents/)</sub>

### 2026-12-17 · ★★ · Science Breakthrough of the Year: AI transforms math

Science named AI's transformation of mathematics its 2026 Breakthrough of the Year, citing the fall proof blizzard and the Nov 20 Riemann claim, while noting incomprehensible unreviewed manuscripts.

**Why it matters:** Mainstream science's flagship journal ratified math 2.0 as the year's defining shift despite unresolved verification.

<sub>Science · Status: confirmed · Evidence: primary · Actor: Science · Source: [Science](https://www.science.org/content/article/breakthrough-2026)</sub>

### 2026-12-17 · ★★ · Mistral 5 Nano and Flash preview weights

Flash 422.1B/24.1B-active and Nano 95.2B/6.7B-active MoEs, 1M context, ungated Hugging Face weights under a modified-MIT license with separate agreements for MaaS and >$1B-revenue organizations; preview status.

**Why it matters:** Cheap downloadable agent models keep improving, but license gates are becoming the real access constraint.

<sub>Open source & open weights · Status: reported · Evidence: reporting · Actor: Mistral AI + NVIDIA Nemotron Coalition · Source: [The Ledger](https://www.the-ledger.net/events/mistral-5-nano-flash-preview-nvidia-nemotron-coalition)</sub>

### 2026-12-17 · ★★★ · “AI 10X acceleration in 2027”

Gil argued AI capability compounds exponentially while understanding and deployment grow roughly linearly, splitting the world into 99% / 1% / 0.0001%; Musk shared it commenting “Sounds about right”, Eric Schmidt also shared it, and it reached roughly 50M impressions within days. Gil conceded many predictions will be wrong.

**Why it matters:** The window's most viral catch-up map for non-lab readers — and the reason this timeline exists in public.

<sub>Essays that set the agenda · Status: confirmed · Evidence: primary · Actor: Elad Gil · Source: [Elad Blog (primary)](https://blog.eladgil.com/p/ai-10x-in-2027) · [Calcalist (amplification)](https://www.calcalistech.com/ctechnews/article/hjmwh8c11xx)</sub>

### 2026-12-16 · ★ · llama.cpp v1.2.0 service mode

llama-server gains socket-controlled service mode (multi-model router, on-demand load/unload), MoE-cache rework and built-in MCP in Llama Chat, off by default; MIT.

**Why it matters:** Local inference becomes a persistent multi-model service an individual can run like infrastructure.

<sub>Open source & open weights · Status: reported · Evidence: reporting · Actor: ggml-org · Source: [s-scottek.com](https://s-scottek.com/news/llama-cpp-1-2-0-service-mode-moe-cache-release)</sub>

### 2026-12-16 · ★★ · Replit acquires Cline; code stays Apache-2.0

The entire Cline team joins Replit; Cline remains open source with local-model support, but hosted sign-ups closed immediately and Cline credits end 2027-01-15.

**Why it matters:** A major open coding-agent harness survives as forkable code, while its hosted business and roadmap change owners.

<sub>Open source & open weights · Status: confirmed · Evidence: primary · Actor: Replit / Cline · Source: [Replit](https://replit.com/news/replit-acquires-cline)</sub>

### 2026-12-16 · ★★ · NVIDIA NOCA open-sourced

Apache-2.0 computer-use agent framework: sandboxed agent, credentials kept outside the sandbox, observation-bound actions, evidence-gated completion; no model weights included, benchmarks self-reported.

**Why it matters:** A reference design for constraining computer-use agents with deterministic controls outside the model.

<sub>Agents & computer use · Status: reported · Evidence: reporting · Actor: NVIDIA Labs · Source: [DeepTechPost](https://deeptechpost.com/story/nvidia-releases-noca-open-computer-agent-apache-2)</sub>

### 2026-12-16 · ★★ · MatMul-free language models on neuromorphic hardware (Nature Computational Science)

Peer-reviewed UC Santa Cruz/Intel work removed dense matrix multiplication (ternary weights, gated recurrence instead of attention) and ran models up to 2.7B on Intel Loihi 2; the 370M model generated ~100 tokens/s at ~2.5W chip power, with quality close to matched Transformers (49.9 vs 50.7 at 2.7B). Frontier scale and whole-system energy remain unshown.

**Why it matters:** A university-led architecture result the frontier labs did not publish: the energy frontier is being explored outside the model labs, at small scale.

<sub>Open source & open weights · Status: confirmed · Evidence: primary · Actor: UC Santa Cruz + Intel Labs · Source: [UC Santa Cruz (primary)](https://news.ucsc.edu/2026/12/worlds-most-energy-efficient-llm-uses-brain-inspired-chips)</sub>

### 2026-12-16 · ★★ · Gemini Live 1 and Live Duplex 1

Google's first full-duplex model that sees, listens and talks simultaneously launched with Gemini Live 1 for production voice agents, in AI Studio and the Live Interactions API.

**Why it matters:** Voice stops being turn-based dictation and becomes a continuous shared floor.

<sub>Models · Status: confirmed · Evidence: primary · Actor: Google DeepMind · Source: [Google Blog](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-live-duplex-1/)</sub>

### 2026-12-15 · ★ · Beal's conjecture claim

OpenAI posted a 45-page paper plus separate Lean proof claiming Beal's conjecture (Fermat as corollary); independent kernel checks passed, with no number-theorist review yet.

**Why it matters:** Another million-dollar-class problem entered formally-checked, humanly-unreviewed status.

<sub>Science · Status: claimed · unverified · Evidence: reporting · Actor: OpenAI (unnamed internal model) · Source: [Cairn Commons](https://cairn-commons.com/guides/beal-conjecture-proof-claim-december-2026)</sub>

### 2026-12-15 · ★★ · Jack Clark: 2027 will “feel like 10 times this year”

Clark said AI will do to science and robotics what it did to coding, with full recursive self-improvement possibly becoming possible in 2027; Anthropic reported ~43,000 agents running at once in Oct 2026 vs ~5,300 employees. The 10x is a feeling, not a metric.

**Why it matters:** It supplied the 10X framing Elad Gil amplified two days later, backed by internal agent-scale data.

<sub>Essays that set the agenda · Status: reported · Evidence: reporting · Actor: Jack Clark / Anthropic Institute · Source: [CortexFlow](https://cortexflow.tech/blog/anthropic-jack-clark-2027-ten-times-agent-teams-n8n-pattern/)</sub>

### 2026-12-15 · ★★ · Embedded independent evaluators: policy principles

Anthropic urged 2027 laws requiring frontier developers to host independent verification organizations with near-internal access, public reporting without developer veto, and government power to seek fines or court restrictions.

**Why it matters:** The most concrete institutional design in the window for seeing inside frontier labs before release or internal use.

<sub>Governance & pacing · Status: proposal · Evidence: primary · Actor: Anthropic · Source: [Anthropic](https://www.anthropic.com/news/policy-principles-embedded-evaluators)</sub>

### 2026-12-14 · ★★ · Proactive Gemini agent, free

Google launched a proactive Gemini agent in one continuous conversation (free, starting US/Canada/Australia/South Korea) with background work in hardware-isolated VMs, plus agentic Gemini Live in 70+ languages.

**Why it matters:** Distribution through Gmail/Calendar/Drive/Photos at free pricing makes the incumbent personal agent the baseline to beat on correction cost, not features.

<sub>Agents & computer use · Status: confirmed · Evidence: primary · Actor: Google · Source: [Google Blog](https://blog.google/innovation-and-ai/products/gemini-app/new-gemini-agent/)</sub>

### 2026-12-14 · ★★ · DeepSeek-V4.1-Flash-1214, MIT weights

Updated Flash checkpoint across web/app/API under the unchanged alias and pricing, with parallel tool calls and stronger long-horizon computer use; MIT weights on Hugging Face/ModelScope.

**Why it matters:** MIT-licensed agent and computer-use capability at Flash prices lowers the cost floor for hosted or self-hosted execution.

<sub>Open source & open weights · Status: confirmed · Evidence: reporting · Actor: DeepSeek · Source: [signal.tokenta.space](https://signal.tokenta.space/articles/deepseek-v41-flash-1214-computer-use-ascend-950dt/)</sub>

### 2026-12-14 · ★★★ · Skydive computer use

A real-time voice/text interface in the ChatGPT desktop app (macOS Dec 14, Windows Dec 18) streams live desktop video and audio tokens to GPT-6.1 Terra, clicks/types/navigates, and overlays annotations; OpenAI reports 17×–26× faster response than prior ChatGPT computer use. Name verified: Skydive, not SkyDrive.

**Why it matters:** Computer use crossed from screenshot-loop to continuous perception-action at conversational speed, making the existing GUI a viable agent interface.

<sub>Agents & computer use · Status: confirmed · Evidence: primary · Actor: OpenAI · Source: [OpenAI](https://openai.com/index/meet-skydive/)</sub>

### 2026-12-13 · ★★ · “I've completely solved JEPA” claim

An X post promised open-sourcing a multimodal JEPA breakthrough; as of Dec 18–19 checks no paper, code or weights tied to the claim had appeared, and Yann LeCun responded only with “We'll see the results.”

**Why it matters:** A high-attention claim to track, not a result to build on until artifacts land.

<sub>World models & JEPA · Status: claimed · unverified · Evidence: claim · Actor: Junhan Sun (Zhejiang University) · Source: [jepasolved.com](https://jepasolved.com/junhan-sun-jepa-claim)</sub>

### 2026-12-12 · ★★ · Extended RH, abc and Schanuel claims

OpenAI added 12 manuscripts claiming ERH for Dedekind zeta functions, abc with explicit bounds and Schanuel/transcendence results, with over a million lines of Lean; independent Lean checks mostly passed, human correctness remained unrefereed.

**Why it matters:** A second lab entered the same claimed territory five days after Alpöge — it is a race now, not an isolated event.

<sub>Science · Status: claimed · unverified · Evidence: reporting · Actor: OpenAI (unnamed internal model) · Source: [Quantum Research Center](https://quantumresearch.center/news/articles/openai-abc-schanuel-extended-riemann/index.html)</sub>

### 2026-12-11 · ★★★ · GPT-6.3 Astra with persistent mode

New flagship at unchanged prices with native audio/video understanding and a persistent mode in Codex/Responses API that works on one request for hours, sometimes more than a day.

**Why it matters:** Elapsed autonomous time became a purchasable input at flat token prices; long-horizon task design and verification become the bottleneck.

<sub>Models · Status: confirmed · Evidence: primary · Actor: OpenAI · Source: [OpenAI](https://openai.com/index/introducing-gpt-6-3-astra/)</sub>

### 2026-12-10 · ★★ · Claude Duet exits research preview

Duet, Anthropic's proactive agent that checks connected email/calendar and messages first with briefs and follow-ups, dropped its waitlist for Pro/Max/Ultra/Team in 150+ countries, running on a cloud computer.

**Why it matters:** Anthropic's answer to dots confirms proactive, cloud-resident personal agents as the contested product surface.

<sub>Agents & computer use · Status: reported · Evidence: reporting · Actor: Anthropic · Source: [claude.vi.ki](https://claude.vi.ki/claude-duet-release/changes/5)</sub>

### 2026-12-09 · ★★ · RaDaR: open 32B rare-disease model, randomized physician trial (Nature Medicine)

Tsinghua/PUMCH published RaDaR, an open-source 32B reasoning model for rare-disease diagnosis; in a randomized trial RaDaR assistance improved physicians' diagnostic accuracy by 21.4 percentage points over internet search alone (P<0.0001). Warning in the same paper: wrong answers came with high confidence far more often (65.9% vs 27.1%).

**Why it matters:** A Chinese university-hospital team produced the window's strongest clinical evidence — a randomized trial with an open model — a kind of proof frontier labs rarely publish.

<sub>Science · Status: confirmed · Evidence: primary · Actor: Tsinghua University + Peking Union Medical College Hospital · Source: [Nature Medicine (primary)](https://link.springer.com/article/10.1038/s41591-026-04765-0)</sub>

### 2026-12-09 · ★★ · Async tools GA on the Messages API

Async tools became generally available on the Messages API and public beta in Claude Managed Agents, letting Claude keep working while slow tool calls run instead of blocking on each result.

**Why it matters:** Non-blocking tool execution is a primitive agent-native systems need; it changes how long-running loops should be architected.

<sub>Agents & computer use · Status: confirmed · Evidence: primary · Actor: Anthropic · Source: [Claude changelog](https://claude.com/changelog/async-tools-keep-claude-working)</sub>

### 2026-12-08 · ★★ · SpecDeck: auditable chemical discovery with AI agents

Oxford researchers released SpecDeck, an open agentic framework where every scientific claim links back to the raw measurement supporting it; on 593 unpublished measurements agents elucidated 63/66 NMR structures, resolved a reacting five-compound mixture, and revised a 2017 taxane structure assignment. Preprint, not yet peer-reviewed.

**Why it matters:** The university contribution is not the model — it is the audit trail: evidence-linked agent science that frontier labs do not ship.

<sub>Science · Status: reported · Evidence: preprint · Actor: University of Oxford · Source: [Oxford Chemistry (primary)](https://www.chem.ox.ac.uk/article/new-ai-tool-opens-up-opportunities-for-chemical-discovery) · [arXiv preprint](https://arxiv.org/abs/2612.13505)</sub>

### 2026-12-07 · ★★ · Eight number-theory claims including abc

Alpöge listed abc over number fields, effective Roth/Mordell, Vojta/Bombieri-Lang and more, heavily using Claude; initially only Lean statement files ending in sorry were public — precise claims, no public proofs.

**Why it matters:** Claim velocity outrunning public verification is the central epistemic problem of this window.

<sub>Science · Status: claimed · unverified · Evidence: reporting · Actor: Levent Alpöge + colleague · Source: [papex.org](https://papex.org/blog/abc-conjecture-ai-proof-claims-openai-alpoge)</sub>

### 2026-12-04 · ★★ · SGLang v1.0.0

First 1.x release: Rust router replaces the model gateway, strict fail-fast config, admin-key gating, 12 new models; reported disk-tiered experts run DeepSeek-V4-Flash on a 16 GB GPU with RAM/NVMe help.

**Why it matters:** Serving open models for agent loops gets a stability contract and a path to big MoEs on consumer hardware.

<sub>Open source & open weights · Status: reported · Evidence: reporting · Actor: LMSYS / SGLang · Source: [maccus.fr](https://maccus.fr/en/sglang-1-0-release/)</sub>

### 2026-12-04 · ★★ · Invariant-subspace and smooth 4D Poincaré claims

Between Dec 2–4 Anthropic posted a claimed bounded operator on ℓ² with no nontrivial closed invariant subspace, and OpenAI posted six manuscripts claiming exotic four-spheres disproving smooth Poincaré in 4D; both shipped Lean material, neither was peer-reviewed.

**Why it matters:** Claimed AI math moved from proving famous conjectures to overturning long-open negative cases, within days.

<sub>Science · Status: claimed · unverified · Evidence: reporting · Actor: Anthropic / OpenAI · Source: [Quanta Magazine](https://www.quantamagazine.org/the-ai-avalanche-continues-to-sweep-over-math-20261211/)</sub>

### 2026-12-04 · ★★★ · Qwen4-35B-A3B open weights

Natively multimodal MoE, ~3B active per token, 1,048,576-token context, Apache-2.0 weights downloadable on launch day (uploaded Dec 3 UTC, announced Dec 4).

**Why it matters:** The window's most builder-relevant open model: frontier-adjacent, commercially usable, quantizable onto one 24 GB GPU.

<sub>Open source & open weights · Status: confirmed · Evidence: reporting · Actor: Alibaba Qwen · Source: [bugger.in](https://bugger.in/blog/qwen4-35b-a3b)</sub>

### 2026-12-03 · ★ · Molmo 3 open weights

4B and 8B vision-language models with 3D/depth/pointing/segmentation abilities, Apache-2.0 weights on Hugging Face; some training data carries academic/non-commercial restrictions.

**Why it matters:** Small spatial-perception models a builder can run locally for robotics and grounding prototypes.

<sub>Open source & open weights · Status: reported · Evidence: reporting · Actor: Allen Institute for AI (Ai2) · Source: [local-ai.net](https://local-ai.net/news/ai2-molmo-3-open-vlm/)</sub>

### 2026-12-03 · ★ · MiniMax M4 launched, weights not released

2.74T-total / 66B-active multimodal MoE, 1M context, API-live; marketed as open-weight while weights and license remained unpublished weeks later.

**Why it matters:** Treat as a hosted model, not an open one, until a checkpoint and license actually appear.

<sub>Models · Status: reported · Evidence: reporting · Actor: MiniMax · Source: [SynapseWire](https://synapsewire.com/en/posts/december-open-weight-week-m4-molmo3-prelude-2026/)</sub>

### 2026-12-02 · ★★★ · ChatGPT dots expand to Plus and globally

Dots, OpenAI's proactive personal assistants that take on ongoing responsibilities, became available worldwide on Plus/Pro/Business and default-on for Enterprise, with login/checkout via password managers and ChatGPT Wallet.

**Why it matters:** The default personal-agent form shifted from prompt-response to an always-on agent holding credentials, payments and background monitoring.

<sub>Agents & computer use · Status: confirmed · Evidence: primary · Actor: OpenAI · Source: [OpenAI](https://openai.com/index/bringing-dots-to-more-people-in-chatgpt/)</sub>

### 2026-12-01 · ★★ · Amazon Ergo-1.0 open weights

1.1T-total / 55B-active MoE, 1M context, weights downloadable from Hugging Face under the Amazon Ergo Open-Weights License; also on Bedrock at $1/$3 per 1M tokens.

**Why it matters:** Amazon's first frontier open-weight model: self-hostable outside the Chinese labs, albeit cluster-scale.

<sub>Open source & open weights · Status: confirmed · Evidence: primary · Actor: Amazon Frontier Model Research · Source: [AWS Docs](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0.html?tag=webnews0f-20&ascsubtag=techtimes.com%3A332002)</sub>

## 2026-11

### 2026-11-30 · ★★ · Cursor becomes Grok Build

The Cursor desktop app was renamed Grok Build, its Agents Window rewritten, and the Grok Build terminal tool took over Cursor's agent harness with third-party models.

**Why it matters:** A leading coding-agent harness changed owner, name and distribution surface — harness portability and model-access terms now matter as much as model quality.

<sub>Agents & computer use · Status: reported · Evidence: reporting · Actor: SpaceXSI / xAI · Source: [Engadget](https://www.engadget.com/2331630/cursor-has-been-officially-grok-ified/)</sub>

### 2026-11-30 · ★★★ · “We Must Pace the Frontier, Part 2”

Amodei argued against a pause but for legislated risk assessments, independent testing, embedded evaluators and a 60–90-day RSI speed limit; Anthropic said it delayed next-model pretraining at least six weeks for weight security and alignment.

**Why it matters:** A frontier lab paired agenda-setting with a concrete self-imposed slowdown — the strongest pacing signal in the window.

<sub>Governance & pacing · Status: proposal · Evidence: reporting · Actor: Dario Amodei, Anthropic CEO · Source: [Sulata News](https://news.sulat.com/2026/12/01/amodei-pace-frontier-part-2/)</sub>

### 2026-11-24 · ★★ · Fork-JEPA: counterfactual pairs for world models

A preprint trains JEPA world models on paired fork futures — two actions from one restored state — reporting up to +14 points planning success over LeWM on simulator visual-control tasks; no open weights/code drop was identified.

**Why it matters:** Logged transitions alone may not teach action effects; counterfactual paired data is a concrete design lever.

<sub>World models & JEPA · Status: reported · Evidence: preprint · Actor: Wu et al. · Source: [arXiv](https://arxiv.org/abs/2611.28350?context=cs.AI)</sub>

### 2026-11-24 · ★★ · ABot-World-0.5 / Iris-5B open

Iris-5B action-conditioned video world-model weights and code opened under Apache-2.0, reported ~21 FPS at 1280×704 on one RTX 5090; the larger Halo-30B stayed cloud/demo only.

**Why it matters:** An individual builder can run and modify a real-time interactive world model on one desktop GPU.

<sub>World models & JEPA · Status: confirmed · Evidence: primary · Actor: Alibaba AMAP CV Lab · Source: [GitHub](https://github.com/amap-cvlab/ABot-World)</sub>

### 2026-11-23 · ★★ · GLM-5.4 announced, weights promised

The ~750B-scale Loop Transformer flagship launched in Z.ai products/API with 1M context and no downloadable weights; weights were promised after safety hardening, with no date.

**Why it matters:** A frontier-class model existed but could not be self-hosted or audited — the window's recurring open-weight IOU pattern starts here.

<sub>Models · Status: reported · Evidence: reporting · Actor: Z.ai · Source: [chels.ai](https://www.chels.ai/blog/glm-5-4-release-weights-status)</sub>

### 2026-11-22 · ★★ · Perplexity as a common capability limit

Pachocki disclosed internal log-perplexity markers and proposed common capability limits; on Dec 7 he said labs and countries need an enforceable stopping point and must not train systems they cannot control. No threshold or verifier was agreed.

**Why it matters:** Pacing rhetoric turned into a proposed shared yardstick — exposing exactly the coordination gap it would need to close.

<sub>Governance & pacing · Status: proposal · Evidence: reporting · Actor: Jakub Pachocki, OpenAI Chief Scientist · Source: [Times of AI](https://timesof.ai/2026/11/openai-pachocki-perplexity-common-limits-pretraining-loss)</sub>

### 2026-11-22 · ★★★ · “Superintelligence is Arriving” — the anchor

Wang argued on X that superintelligence is arriving, raw intelligence is no longer the main bottleneck, automating AI research risks unconstrained recursive self-improvement, and humanity's actions over the next year will have great consequence; a Nov 23 follow-up said the path is not inevitable.

**Why it matters:** Day 0. A frontier-lab chief publicly started a 12-month clock; this timeline measures what actually happens inside it.

<sub>Essays that set the agenda · Status: confirmed · Evidence: reporting · Actor: Alexandr Wang, Meta Chief AI Officer · Source: [TheWrap](https://www.thewrap.com/industry-news/tech/meta-ai-officer-superintelligence-warning/)</sub>

### 2026-11-20 · ★★★ · Claimed Riemann Hypothesis proof

A four-page note and ~17.4M lines of Lean claimed RH and GRH for Dirichlet L-functions; the formal statement/proof was machine-certified on Nov 21, with no human-readable proof or peer review yet.

**Why it matters:** The trigger for Wang's essay, and the window's central epistemic split: formal certification is not human understanding.

<sub>Science · Status: claimed · unverified · Evidence: reporting · Actor: Levent Alpöge (Anthropic) + Claude · Source: [Math Observer](https://math.observer/breakthroughs/alpoge-riemann-hypothesis-proof-announcement/)</sub>

### 2026-11-20 · ★★★ · METR Q4 2026 capability update

50% task time horizons keep doubling roughly every 3.6 months; verifiable tasks reach up to 27 human-equivalent hours, while judgment without clear feedback still trails experts.

**Why it matters:** The best public yardstick for how fast autonomous work is compounding — and where it is not.

<sub>Evals · Status: confirmed · Evidence: primary · Actor: METR · Source: [METR](https://metr.org/blog/2026-11-20-q4-2026-capability-update/)</sub>

