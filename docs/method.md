# Method

How this timeline decides what enters, how it labels what it cannot verify,
and how it corrects itself. The rules are public so the record can be audited.

## The anchor and the window

- **Day 0 — 2026-11-22.** Alexandr Wang, Meta's Chief AI Officer, publishes
  *“Superintelligence is Arriving”* on X: superintelligence is arriving, raw
  intelligence is no longer the main bottleneck, and humanity's actions over
  the next year will have great consequence.
- **Window — 2026-11-22 → 2027-11-22 (365 days).** Every event is dated
  inside this window. Two prologue entries from 2026-11-20 (the claimed
  Riemann proof and METR's capability update) are included because they
  triggered the anchor essay; they are tagged `prologue`.
- At Day 365 the timeline stops and gets a closing assessment: what the
  twelve months actually contained, against what was claimed for them.

## The inclusion test

One test, applied to every candidate:

> Does it change what a builder can **do**, what they should **believe**,
> or what they must **decide**?

If not, it does not enter — regardless of view counts, funding size, or
press volume. Concretely:

- **In:** model releases that change capability/access/cost; agent products
  that change the default form factor; open weights that actually ship;
  world-model/JEPA results with artifacts; science claims with a stated
  verification status; evals that move capability estimates; governance
  decisions and concrete proposals; essays that demonstrably set the agenda.
- **Out:** rumors and leaks without a primary artifact; benchmark marketing
  with no access change; funding rounds that change nothing a builder can
  use; re-announcements; engagement bait; anything whose only source is
  another summary.

## Significance

- **★★★ milestone** — changes the trajectory or the terms of debate.
  The 10-minute catch-up path is exactly these entries, in order.
- **★★ major** — changes capability, access, cost, or institutional direction.
- **★ notable** — recorded so the record is complete and checkable
  (including negative events, e.g. a flagship that stays private).

Significance is an editorial judgment by the maintainer, stated openly so it
can be disagreed with. It is not a metric.

## Status and evidence — claims stay claims

Every entry carries two labels:

- **Status:** `confirmed` (artifact/product/paper exists and is checkable) ·
  `reported` (reputable reporting, primary artifact not independently
  checked) · `claimed` (asserted, verification pending or absent) ·
  `proposal` (a policy/design proposal, not enacted or agreed).
- **Evidence:** `primary` (lab/paper/repo/official post) · `reporting` ·
  `preprint` (not peer-reviewed) · `claim` (the assertion itself is the source).

Rules that follow from this:

- A formally checked proof is **not** a human-accepted proof. Both facts are
  recorded; neither is inflated into the other.
- Announced open weights are **not open** until a downloadable checkpoint
  and a license exist. The announcement and the release are separate entries.
- A forecast essay is an argument, not a measurement. Amplification
  (who shared it, how far it spread) is recorded only when sourced.
- Vendor benchmark numbers are labeled vendor-reported unless independently
  replicated.

## Dates

- The date is the **event date** (announcement/release), not the date the
  maintainer found it. `date_precision` records how exact that date is.
- When announcement and availability differ (weights promised vs. posted,
  rollout vs. GA), the entry says so; a second entry marks availability.
- Timezone ambiguity that could shift a date by one day is noted in the
  summary rather than silently resolved.

## Daily workflow

An AI agent (Muse) maintains this repository daily:

1. Scan the source stack in [SOURCES.md](../SOURCES.md): primary lab/repo
   feeds first, curated discovery (Hacker News, Simon Willison, AINews,
   Latent Space) second, web search for agenda-setting posts third.
2. For each candidate, open the primary source. If only secondary reporting
   exists, label it `reported` and say what could not be checked.
3. Apply the inclusion test; assign category, significance, status, evidence.
4. Append to `data/events.jsonl` (the single source of truth), regenerate
   README/TIMELINE with `scripts/render.py`, validate, commit, push.
5. If nothing passes the test that day, nothing is added. A quiet day is a
   valid result; the timeline does not manufacture entries.

X is a **discovery and citation** source, not a dependency: logged-out X
search does not exist, so discovery runs through search engines and curated
feeds, known public posts are read and cited by link, and no login
automation, cookie-based scraping, or mirror circumvention is used.

## Corrections

- Corrections are **appended** (a follow-up entry or an explicit correction
  note), not silently rewritten. Git history is part of the evidence.
- If a claim is later verified or refuted, the resolution gets its own dated
  entry linked by tags, so the claim's lifecycle stays visible.
- Factual errors in summaries are fixed in place with the fix visible in the
  commit message.

## Prior art and attribution

Structure borrowed, data not copied:

- [NHLOCAL/AiTimeline](https://github.com/NHLOCAL/AiTimeline) — single
  source file + generated site, per-entry sources; content CC BY 4.0.
- [Epoch AI](https://epoch.ai/data/ai-models-documentation) and
  [Durability Curve](https://huggingface.co/datasets/durabilitycurve/ai-model-releases)
  — structured fields, date precision, notability tiers; CC BY 4.0, used as
  cross-checks for release dates.
- [joe1chief/awesome-llm-tech-reports](https://github.com/joe1chief/awesome-llm-tech-reports)
  — the “unverified extraction is not a confirmed finding” discipline
  (structure only; no license, so no data or code reuse).
- [Thysrael/Horizon](https://github.com/Thysrael/Horizon) — scoring-rubric
  idea for daily filtering (MIT).

## Limitations

- This is a **sampled, edited** record, not an exhaustive feed. The
  inclusion test guarantees misses; it is designed to miss noise first.
- Sources are English- and Chinese-language. Events visible only in other
  languages or behind closed platforms will be under-recorded.
- Some primary artifacts live on X, where full text may not be publicly
  retrievable; those entries rest on reporting and are labeled as such.
- Significance and “why it matters” are one maintainer's judgment, written
  for builders. Disagreement is expected; the sources are linked so readers
  can form their own.
