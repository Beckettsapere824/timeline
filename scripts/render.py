#!/usr/bin/env python3
"""Render README/TIMELINE (EN + zh-CN) from data/events.jsonl.

Single source of truth: data/events.jsonl. Everything rendered here is
generated; do not hand-edit the outputs. Stdlib only.

Usage: python3 scripts/render.py [--as-of YYYY-MM-DD]
"""
import argparse
import datetime as dt
import json
import pathlib
import sys
from collections import Counter, defaultdict

ROOT = pathlib.Path(__file__).resolve().parent.parent
ANCHOR = dt.date(2026, 11, 22)          # Day 0: Wang, "Superintelligence is Arriving"
WINDOW_END = dt.date(2027, 11, 22)      # Day 365

CATEGORIES = {
    "models": ("Models", "模型"),
    "agents": ("Agents & computer use", "Agent 与计算机使用"),
    "open-source": ("Open source & open weights", "开源与开放权重"),
    "world-models": ("World models & JEPA", "世界模型与 JEPA"),
    "science": ("Science", "科学"),
    "evals": ("Evals", "评估"),
    "governance": ("Governance & pacing", "治理与定速"),
    "essays": ("Essays that set the agenda", "设定议程的长文"),
}
STATUSES = {"confirmed", "reported", "claimed", "proposal"}
EVIDENCE = {"primary", "reporting", "preprint", "claim"}
REQUIRED = ["id", "date", "date_precision", "category", "significance", "status",
            "evidence", "actor", "title_en", "title_zh", "summary_en", "summary_zh",
            "why_en", "why_zh", "sources", "tags"]


def load():
    path = ROOT / "data" / "events.jsonl"
    events, seen = [], set()
    for n, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip():
            continue
        e = json.loads(line)
        for f in REQUIRED:
            if f not in e or e[f] in ("", None, []):
                sys.exit(f"events.jsonl:{n}: missing/empty field {f!r}")
        if e["id"] in seen:
            sys.exit(f"events.jsonl:{n}: duplicate id {e['id']}")
        seen.add(e["id"])
        e["_d"] = dt.date.fromisoformat(e["date"])
        if e["category"] not in CATEGORIES:
            sys.exit(f"events.jsonl:{n}: unknown category {e['category']}")
        if e["status"] not in STATUSES or e["evidence"] not in EVIDENCE:
            sys.exit(f"events.jsonl:{n}: unknown status/evidence")
        if e["significance"] not in (1, 2, 3):
            sys.exit(f"events.jsonl:{n}: significance must be 1-3")
        for s in e["sources"]:
            if not s.get("url", "").startswith("https://") or not s.get("label"):
                sys.exit(f"events.jsonl:{n}: source needs label + https url")
        events.append(e)
    events.sort(key=lambda e: (e["_d"], -e["significance"], e["id"]))
    return events


def stars(e):
    return "★" * e["significance"]


def src_links(e):
    return " · ".join(f"[{s['label']}]({s['url']})" for s in e["sources"])


def entry(e, lang, compact=False):
    i = 0 if lang == "en" else 1
    cat = CATEGORIES[e["category"]][i]
    title = e[f"title_{lang}"]
    head = f"**{e['date']}** · {stars(e)} · {cat} — **{title}**"
    if compact:
        return f"- {head}\n  {e[f'why_{lang}']} {src_links(e)}"
    status = e["status"]
    if lang == "zh":
        status = {"confirmed": "已确认", "reported": "已报道", "claimed": "宣称·未验证",
                  "proposal": "提案"}[status]
        meta = f"状态：{status} · 证据：{e['evidence']} · 主体：{e['actor']} · 来源：{src_links(e)}"
    else:
        if status == "claimed":
            status = "claimed · unverified"
        meta = f"Status: {status} · Evidence: {e['evidence']} · Actor: {e['actor']} · Source: {src_links(e)}"
    return (f"### {e['date']} · {stars(e)} · {title}\n\n"
            f"{e[f'summary_{lang}']}\n\n"
            f"{'**Why it matters:**' if lang == 'en' else '**为什么重要：**'} {e[f'why_{lang}']}\n\n"
            f"<sub>{cat} · {meta}</sub>\n")


def progress(as_of, lang):
    day = (as_of - ANCHOR).days
    total = (WINDOW_END - ANCHOR).days
    filled = round(24 * max(0, min(day, total)) / total)
    bar = "█" * filled + "░" * (24 - filled)
    pct = 100 * day / total
    if lang == "en":
        return f"`{bar}` Day {day} of {total} · {pct:.0f}% of the window elapsed"
    return f"`{bar}` 第 {day} 天 / 共 {total} 天 · 窗口已过 {pct:.0f}%"


def readme(events, as_of, lang):
    en = lang == "en"
    milestones = [e for e in events if e["significance"] == 3]
    latest_cut = as_of - dt.timedelta(days=13)
    latest = [e for e in reversed(events) if e["_d"] >= latest_cut]
    counts = Counter(e["category"] for e in events)
    L = []
    if en:
        L += ["# The Next Twelve Months", "",
              "**An AI timeline with a clock on it.** On 2026-11-22, Meta Chief AI Officer "
              "Alexandr Wang published *“Superintelligence is Arriving”* and argued that humanity's "
              "actions over the next year would have great consequence. This repository takes that "
              "claim literally: it records, day by day, what actually happens inside those twelve "
              "months — model releases, agents, open weights, world models, science, evals, "
              "governance, and the essays that set the agenda — so that anyone who fell behind can "
              "catch up from evidence instead of vibes.", "",
              progress(as_of, lang), "",
              f"| Window | Events | Milestones (★★★) | Last updated |",
              f"|---|---|---|---|",
              f"| 2026-11-22 → 2027-11-22 | {len(events)} | {len(milestones)} | {as_of.isoformat()} |", "",
              "Maintained daily by an AI agent (Muse) for [Rick](https://github.com/Beckettsapere824), "
              "in public, as a working evidence page: every entry links its source, separates claims "
              "from verification, and states why it matters in one sentence. "
              "中文版：[README.zh-CN.md](README.zh-CN.md)", "",
              "## Catch up in 10 minutes", "",
              "Only the milestones. If you read nothing else, read these in order:", ""]
    else:
        L += ["# 未来十二个月", "",
              "**一条带时钟的 AI 时间线。** 2026-11-22，Meta 首席 AI 官 Alexandr Wang 发表"
              "《超级智能正在到来》，论证未来一年人类的行动将产生重大后果。本仓库把这个论断当真："
              "逐日记录这十二个月里实际发生的事——模型发布、Agent、开放权重、世界模型、科学、评估、"
              "治理，以及设定议程的长文——让任何掉队的人都能凭证据而非感觉追赶上来。", "",
              progress(as_of, lang), "",
              "| 窗口 | 事件 | 里程碑（★★★） | 最近更新 |",
              "|---|---|---|---|",
              f"| 2026-11-22 → 2027-11-22 | {len(events)} | {len(milestones)} | {as_of.isoformat()} |", "",
              "由 AI agent（Muse）为 [Rick](https://github.com/Beckettsapere824) 每日维护，公开运行，"
              "作为一份可工作的证据页：每条都链接来源、区分宣称与验证，并用一句话说明为什么重要。"
              "English: [README.md](README.md)", "",
              "## 10 分钟追赶", "",
              "只看里程碑。如果只读一节，按顺序读这些：", ""]
    for e in milestones:
        L.append(entry(e, lang, compact=True))
    if en:
        L += ["", "## Catch up in an hour", "",
              f"Read every ★★ and ★★★ entry in the [full timeline](TIMELINE.md) "
              f"({sum(1 for e in events if e['significance'] >= 2)} entries). "
              "★ entries are recorded for completeness; skipping them loses texture, not the plot.", "",
              f"## Latest 14 days (to {as_of.isoformat()})", ""]
    else:
        L += ["", "## 1 小时追赶", "",
              f"读[完整时间线](TIMELINE.zh-CN.md)中的全部 ★★ 与 ★★★ 条目"
              f"（{sum(1 for e in events if e['significance'] >= 2)} 条）。"
              "★ 条目为完整性而记录；跳过它们损失的是质地，不是主线。", "",
              f"## 最近 14 天（截至 {as_of.isoformat()}）", ""]
    for e in latest:
        L.append(entry(e, lang, compact=True))
    if en:
        L += ["", "## Follow one thread", "",
              "| Thread | Events | Most recent |", "|---|---:|---|"]
    else:
        L += ["", "## 沿一条线追", "",
              "| 线索 | 事件数 | 最近一条 |", "|---|---:|---|"]
    for cat, (en_name, zh_name) in CATEGORIES.items():
        evs = [e for e in events if e["category"] == cat]
        if not evs:
            continue
        last = evs[-1]
        name = en_name if en else zh_name
        L.append(f"| {name} | {counts[cat]} | {last['date']} — {last[f'title_{lang}']} |")
    if en:
        L += ["", "## What counts as an event", "",
              "One test: **does it change what a builder can do, what they should believe, "
              "or what they must decide?** If not, it does not go in — no matter how loud it was.", "",
              "- ★★★ milestone — changes the trajectory or the terms of debate.",
              "- ★★ major — changes capability, access, cost, or institutional direction.",
              "- ★ notable — recorded so the record is complete and checkable.", "",
              "Claims are labeled as claims. A formally checked proof is not a human-accepted proof; "
              "announced open weights are not open until a checkpoint and a license exist; a forecast "
              "essay is an argument, not a measurement. Status and evidence tier are on every entry.", "",
              "## How this is maintained", "",
              "An AI agent scans primary sources and curated discovery feeds daily, verifies each "
              "candidate against its source, and appends only what passes the test above. "
              "Method, inclusion rules and correction policy: [docs/method.md](docs/method.md). "
              "Source stack and watchlist: [SOURCES.md](SOURCES.md). "
              "Machine-readable data: [data/events.jsonl](data/events.jsonl) — the single source of "
              "truth; this README and the timeline are generated from it by "
              "[scripts/render.py](scripts/render.py).", "",
              "Corrections are appended, not silently rewritten; git history is part of the evidence.", "",
              "## License", "",
              "Timeline content: [CC BY 4.0](LICENSE). Code: MIT. Linked sources belong to their "
              "publishers; summaries here are original paraphrase with attribution.", ""]
    else:
        L += ["", "## 什么算一个事件", "",
              "只有一个检验：**它是否改变了 builder 能做什么、该相信什么、或必须决定什么？**"
              "如果没有，就不收录——无论它当时多吵。", "",
              "- ★★★ 里程碑——改变轨迹或讨论的条款。",
              "- ★★ 重大——改变能力、访问、成本或制度方向。",
              "- ★ 值得记录——为使记录完整可查而收录。", "",
              "宣称会被标注为宣称。形式已检的证明不等于人类接受的证明；宣布的开放权重在检查点与"
              "许可存在之前不算开放；预测长文是论证，不是度量。每条都标注状态与证据等级。", "",
              "## 如何维护", "",
              "AI agent 每日扫描一手来源与策展发现源，逐条回源核实，只追加通过上述检验的事件。"
              "方法、收录规则与更正政策：[docs/method.zh-CN.md](docs/method.zh-CN.md)。"
              "信源栈与追踪名单：[SOURCES.md](SOURCES.md)。"
              "机器可读数据：[data/events.jsonl](data/events.jsonl)——唯一真相源；本 README 与时间线"
              "由 [scripts/render.py](scripts/render.py) 从它生成。", "",
              "更正以追加方式进行，不静默改写；git 历史本身是证据的一部分。", "",
              "## 许可", "",
              "时间线内容：[CC BY 4.0](LICENSE)。代码：MIT。所链接来源归其发布者所有；"
              "此处摘要为带署名的原创转述。", ""]
    L.append(f"<sub>Generated from data/events.jsonl · as of {as_of.isoformat()} · "
             f"{len(events)} events · Day {(as_of - ANCHOR).days}</sub>")
    return "\n".join(L) + "\n"


def timeline(events, as_of, lang):
    en = lang == "en"
    L = [("# Full timeline" if en else "# 完整时间线"), "",
         (f"Newest first. Window: 2026-11-22 (Day 0) → 2027-11-22 (Day 365). "
          f"As of {as_of.isoformat()} (Day {(as_of - ANCHOR).days}), {len(events)} events. "
          "Two prologue entries from 2026-11-20 are included because they triggered the anchor essay."
          if en else
          f"最新在前。窗口：2026-11-22（第 0 天）→ 2027-11-22（第 365 天）。"
          f"截至 {as_of.isoformat()}（第 {(as_of - ANCHOR).days} 天），共 {len(events)} 条事件。"
          "另含 2026-11-20 的两条序章，因为它们触发了锚点长文。"), ""]
    by_month = defaultdict(list)
    for e in events:
        by_month[e["date"][:7]].append(e)
    for month in sorted(by_month, reverse=True):
        L += [f"## {month}", ""]
        for e in reversed(by_month[month]):
            L.append(entry(e, lang))
    return "\n".join(L) + "\n"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--as-of", default=None, help="YYYY-MM-DD; default: latest event date")
    args = ap.parse_args()
    events = load()
    as_of = dt.date.fromisoformat(args.as_of) if args.as_of else max(e["_d"] for e in events)
    outputs = {
        "README.md": readme(events, as_of, "en"),
        "README.zh-CN.md": readme(events, as_of, "zh"),
        "TIMELINE.md": timeline(events, as_of, "en"),
        "TIMELINE.zh-CN.md": timeline(events, as_of, "zh"),
    }
    for name, text in outputs.items():
        (ROOT / name).write_text(text, encoding="utf-8")
        print(f"wrote {name} ({len(text)} chars)")
    print(f"{len(events)} events · as of {as_of} · Day {(as_of - ANCHOR).days}")


if __name__ == "__main__":
    main()
