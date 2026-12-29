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

### Watchlist (people whose posts can move the agenda)

Alexandr Wang (@alexandr_wang) · Elad Gil · Jack Clark · Dario Amodei ·
Sam Altman (@sama) · Demis Hassabis (@demishassabis) · Yann LeCun (@ylecun) ·
Andrej Karpathy (@karpathy) · Jakub Pachocki · Elon Musk (@elonmusk, for
xAI/Grok announcements and amplification signal).

This list is deliberately short. It grows only when someone repeatedly
passes the inclusion test from outside it.

## What is not used

- Unlicensed timeline/news datasets as data sources (structure may be
  studied; content is re-verified from primary sources or not used).
- Paywalled or login-gated scraping, credential sharing, or any route that
  requires the maintainer's personal accounts.
- Anonymous rumor accounts, leak aggregators, and engagement-farming
  summaries as sole sources.
