# Sources

The daily source stack, in reliability order. Discovery is not evidence:
anything found through tiers 2–3 is verified against tier 1 (or labeled
`reported`/`claimed` when tier 1 does not exist publicly) before it enters
`data/events.jsonl`. See [docs/method.md](docs/method.md).

## Tier 1 — primary (the evidence)

- Lab blogs, changelogs and docs: OpenAI, Anthropic, Google DeepMind /
  Google Blog, Meta AI, xAI/SpaceXSI, Mistral, DeepSeek, Alibaba Qwen,
  Moonshot (Kimi), Z.ai (GLM), MiniMax, Ai2, Amazon Science/Bedrock.
- Papers and preprints: arXiv (cs.AI/CL/LG), lab technical reports,
  system/model cards.
- Code and weights: GitHub releases of tracked projects, Hugging Face
  organization pages for the labs above (checkpoint + license = open;
  announcement alone is not).
- Institutions: METR, Clay Mathematics Institute, standards/policy bodies,
  court and legislature records where relevant.
- Cross-checks for release dates (CC BY 4.0, cited when used):
  [Epoch AI](https://epoch.ai/data/ai-models-documentation),
  [Durability Curve](https://huggingface.co/datasets/durabilitycurve/ai-model-releases),
  [NHLOCAL/AiTimeline](https://github.com/NHLOCAL/AiTimeline).

## Tier 2 — curated discovery (where to look)

- [Hacker News](https://news.ycombinator.com) via the Algolia API
  (keyword + date + points threshold) — a compliant, machine-friendly
  amplifier of what the builder community is actually discussing.
- [Simon Willison](https://simonwillison.net/atom/everything/) — near-daily,
  every item linked to a primary source.
- AINews / [Latent Space](https://www.latent.space/feed) — curated
  synthesis of X/Discord/Reddit discussion; used for discovery and
  “why it matters” context, never republished.
- Quality reporting for events whose primary artifact is not public
  (e.g. Quanta Magazine for mathematics claims, Reuters for policy).

## Tier 3 — X and agenda-setting posts (discovery + citation only)

Logged-out X search does not exist (verified 2026-12-29: `x.com/search`
redirects to login; public profile and post pages are readable). So:

- Discovery: web search over indexed posts and secondary coverage;
  tier-2 curators who already scan X.
- Verification: open the known public post/profile and cite it by link;
  summarize in original words. No login automation, no cookie-based
  scraping, no mirror circumvention, no bulk collection.
- An essay enters the timeline only if it demonstrably set the agenda
  (sourced amplification, institutional response, or durable framing),
  not merely because it was popular.

### Watchlist — labs first, people second

Labs are tracked through their primary channels (blog, changelog, docs,
GitHub/Hugging Face orgs), checked daily. People are tracked for statements
that change what builders should believe or decide — not for commentary.

**Frontier labs (daily):** OpenAI · Anthropic · Google DeepMind ·
Meta Superintelligence Labs · xAI / SpaceXSI · Mistral AI.

**Open-weight and applied labs (daily):** DeepSeek · Alibaba Qwen ·
Moonshot AI (Kimi) · Z.ai (GLM) · MiniMax · Allen Institute for AI (Ai2) ·
Amazon Frontier Model Research · NVIDIA Research · Microsoft AI.

**World models, JEPA and robotics (daily):** Meta FAIR / Yann LeCun's
circle · World Labs · Physical Intelligence · Runway · Alibaba AMAP CV Lab.
A JEPA/world-model claim without paper, code or weights is recorded as a
claim and then watched for artifacts.

**Research frontier — university and corporate research labs (daily):**
architecture, inference and systems results often come from outside the
frontier labs (e.g. LastKV, UW–Madison / Adobe Research, 2026-12-25).
Discovery runs over arXiv (cs.CL/cs.LG/cs.AI), OpenReview, Hugging Face
Daily Papers and Papers With Code, plus Adobe Research, Microsoft Research,
NVIDIA Research and university groups with a record of checkable artifacts.
A result enters only with paper, code or weights attached; a viral claim
without artifacts is recorded as a claim and watched.

**Institutions and evals (daily):** METR · Clay Mathematics Institute ·
Epoch AI · *Science* / *Nature* (AI breakthroughs) · frontier-lab policy
posts and the regulators they address.

**People — signal-dense, read closely:** Alexandr Wang (@alexandr_wang) ·
Dario Amodei · Jack Clark · Jakub Pachocki · Demis Hassabis
(@demishassabis) · Yann LeCun (@ylecun) · Andrej Karpathy (@karpathy) ·
Elad Gil (@eladgil) · Simon Willison · Jiayi Weng (@Trinkle23897,
trinkle23897.github.io — Heuristic Learning / Heuristic AGI; collect daily,
Rick's explicit priority 2026-12-29; check his X profile posts/replies/reposts daily — he replies to HL-related discussion, that is the tracking surface, no keyword search needed) · @noahatwhere · @Phoenixyin13 ·
@GenAI_is_real (young, insightful; Rick's picks 2026-12-29, first two
especially; one reposted by Yann LeCun on intelligence).

**People — high-volume, filtered hard:** Elon Musk (@elonmusk) ·
Sam Altman (@sama) · Mark Zuckerberg. Most of what they post is not
timeline material. Only three things pass: a model/product/policy
announcement, a capability or timeline claim attributable to their lab, or
amplification of an agenda-setting essay (recorded as amplification, not as
evidence). Memes, politics and engagement posts are ignored by design.

This list is deliberately bounded. It grows only when a lab or person
repeatedly passes the inclusion test from outside it, and shrinks when a
source stops producing checkable signal.

## What is not used

- Unlicensed timeline/news datasets as data sources (structure may be
  studied; content is re-verified from primary sources or not used).
- Paywalled or login-gated scraping, credential sharing, or any route that
  requires the maintainer's personal accounts.
- Anonymous rumor accounts, leak aggregators, and engagement-farming
  summaries as sole sources.
