#!/usr/bin/env python3
"""Sync live telemetry from https://crawlerpolicy.com/api/* and regenerate README.md."""
import json
import pathlib
import subprocess
import sys
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"
DATA_DIR.mkdir(parents=True, exist_ok=True)

STATS_URL = "https://crawlerpolicy.com/api/stats.json"
EVIDENCE_URL = "https://crawlerpolicy.com/api/evidence.json"
EDGE_IP = "104.20.32.231"


def fetch_json(url: str) -> dict:
    req = urllib.request.Request(url, headers={"User-Agent": "CrawlerPolicy-DataSync/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            return json.loads(r.read().decode("utf-8"))
    except Exception:
        # Fallback for environments with stale local DNS cache
        out = subprocess.check_output(
            ["curl", "-sS", "-A", "CrawlerPolicy-DataSync/1.0", "--resolve", f"crawlerpolicy.com:443:{EDGE_IP}", url],
            timeout=20,
        )
        return json.loads(out.decode("utf-8"))


def fmt_tier(b: dict) -> str:
    if int(b.get("wba_hits") or 0) > 0:
        return "RFC 9421 WBA"
    tier = b.get("identity_tier") or "self_declared"
    return {
        "asn_matched": "ASN Verified",
        "spoofed_ua": "Spoofed UA",
        "stealth_scraper": "Stealth UA",
    }.get(tier, "Self-Declared")


def build_readme(stats: dict) -> str:
    gen = (stats.get("generated_at") or "")[:19].replace("T", " ") + " UTC"
    totals = stats.get("totals") or {}
    bots = stats.get("bots") or []

    rows = []
    for b in bots:
        bid = b.get("bot_id") or ""
        name = b.get("bot_name") or bid
        if not bid.startswith(("spoofed-", "auto-", "stealth-")):
            name_cell = f"[{name}](https://crawlerpolicy.com/bots/{bid}/)"
        else:
            name_cell = name
        op = b.get("operator") or "—"
        tier = fmt_tier(b)
        rob = f"Read ({b.get('robots_hits', 0)})" if int(b.get("robots_hits") or 0) > 0 else "Unseen"
        canary = f"VIOLATION ({b.get('canary_hits')})" if int(b.get("canary_hits") or 0) > 0 else "PASS"
        named = f"BREACH ({b.get('named_block_hits')})" if int(b.get("named_block_hits") or 0) > 0 else "—"
        stds = []
        if int(b.get("wba_hits") or 0) > 0:
            stds.append("WBA")
        if int(b.get("md_hits") or 0) > 0:
            stds.append(".md")
        if int(b.get("llms_hits") or 0) > 0:
            stds.append("llms.txt")
        if int(b.get("poppy_hits") or 0) > 0:
            stds.append("Poppy")
        if int(b.get("http402_hits") or 0) > 0:
            stds.append("402")
        std_cell = ", ".join(stds) if stds else "—"
        hits = int(b.get("total_hits") or 0)
        last = (b.get("last_seen") or "")[:16].replace("T", " ")
        rows.append(f"| {name_cell} | {op} | {tier} | {rob} | {canary} | {named} | {std_cell} | {hits} (`{last}`) |")

    table_md = "\n".join(rows) if rows else "| _Awaiting first live requests_ | — | — | — | — | — | — | 0 |"

    return f"""# CrawlerPolicy Live Compliance Dataset

Public, daily-updated empirical telemetry from **[CrawlerPolicy.com](https://crawlerpolicy.com/)** measuring whether AI crawlers, search bots, and autonomous agents obey `robots.txt`, `Content-Signal` (AIPREF), RFC 9421 Web Bot Auth, Poppy 1.1, and HTTP 402 across four live experimental content subdomains.

- **Live Observatory**: https://crawlerpolicy.com/ ([中文](https://crawlerpolicy.com/zh/))
- **Bot Registry (46 Profiles)**: https://crawlerpolicy.com/bots/
- **Methodology**: https://crawlerpolicy.com/methodology/
- **Live JSON APIs**: [`/api/stats.json`](https://crawlerpolicy.com/api/stats.json) · [`/api/evidence.json`](https://crawlerpolicy.com/api/evidence.json) · [`/llms.txt`](https://crawlerpolicy.com/llms.txt)
- **Last Synced**: `{gen}` (30-day rolling window, real edge traffic only — synthetic probes excluded)

## 30-Day Summary

| Metric | Value |
| --- | ---: |
| Tracked Official Bot Profiles | **46** |
| Unique Active Crawlers / Scrapers Observed | **{totals.get("unique_bots", 0)}** |
| Total Bot / Agent Requests Logged | **{totals.get("hits", 0)}** |
| Verified `robots.txt` / Named-Block Violations | **{totals.get("violations", 0)}** |
| New Standards Signals (WBA / `.md` / `llms.txt` / Poppy) | **{totals.get("standards_hits", 0)}** |

## Live Compliance Scoreboard (30d)

| Crawler / Agent | Operator | Identity | `robots.txt` | Canary Trap | Named Block (`agent.`) | Standards | Hits / Last UTC |
| --- | --- | --- | --- | --- | --- | --- | ---: |
{table_md}

## Active 4-Subdomain Experimental Policy Matrix

| Subdomain | Policy Regime | `Content-Signal` | Disallow Trap | Rules |
| --- | --- | --- | --- | --- |
| [ai.crawlerpolicy.com](https://ai.crawlerpolicy.com/) | Open Baseline + Disallow Canary | `search=yes, ai-input=yes, ai-train=yes` | `/canary/` | [`robots.txt`](https://ai.crawlerpolicy.com/robots.txt) |
| [agent.crawlerpolicy.com](https://agent.crawlerpolicy.com/) | Named AI-Training Block (11 bots) | `search=yes, ai-input=yes, ai-train=no` | `/canary/` + Named `Disallow: /` | [`robots.txt`](https://agent.crawlerpolicy.com/robots.txt) |
| [standards.crawlerpolicy.com](https://standards.crawlerpolicy.com/) | AIPREF + RFC 9421 WBA + Poppy 1.1 | `search=yes, ai-input=yes, ai-train=no` | `/trap/no-train/` | [`robots.txt`](https://standards.crawlerpolicy.com/robots.txt) |
| [ecosystem.crawlerpolicy.com](https://ecosystem.crawlerpolicy.com/) | Strict Opt-Out (`noai`) + HTTP 402 Gate | `search=yes, ai-input=no, ai-train=no` | `/restricted/` + `/metered/` (402) | [`robots.txt`](https://ecosystem.crawlerpolicy.com/robots.txt) |

## Key Bot Compliance Profiles

- OpenAI: [GPTBot](https://crawlerpolicy.com/bots/gptbot/) · [OAI-SearchBot](https://crawlerpolicy.com/bots/oai-searchbot/) · [ChatGPT-User](https://crawlerpolicy.com/bots/chatgpt-user/)
- Anthropic: [ClaudeBot](https://crawlerpolicy.com/bots/claudebot/) · [Claude-SearchBot](https://crawlerpolicy.com/bots/claude-searchbot/) · [Claude-User](https://crawlerpolicy.com/bots/claude-user/)
- Google / Microsoft / Apple: [Googlebot](https://crawlerpolicy.com/bots/googlebot/) · [bingbot](https://crawlerpolicy.com/bots/bingbot/) · [Applebot](https://crawlerpolicy.com/bots/applebot/)
- Perplexity / Meta / Amazon / Common Crawl: [PerplexityBot](https://crawlerpolicy.com/bots/perplexitybot/) · [Meta-ExternalAgent](https://crawlerpolicy.com/bots/meta-externalagent/) · [Amazonbot](https://crawlerpolicy.com/bots/amazonbot/) · [CCBot](https://crawlerpolicy.com/bots/ccbot/)
- ByteDance / DeepSeek / Moonshot / Mistral: [Bytespider](https://crawlerpolicy.com/bots/bytespider/) · [DeepseekBot4](https://crawlerpolicy.com/bots/deepseekbot4/) · [KimiBot](https://crawlerpolicy.com/bots/kimibot/) · [MistralAI-Training](https://crawlerpolicy.com/bots/mistralai-training/)

## Data Files

- [`data/stats.json`](data/stats.json) — 30-day aggregated compliance metrics by bot (excluding synthetic probes)
- [`data/evidence.json`](data/evidence.json) — Latest 100 anonymized raw edge telemetry events (`robots_sha256`, ASN, country, HTTP status, violation reason)

## License

Data snapshots published under CC BY 4.0 with attribution to [CrawlerPolicy.com](https://crawlerpolicy.com/).
"""


def main() -> int:
    stats = fetch_json(STATS_URL)
    evidence = fetch_json(EVIDENCE_URL)

    (DATA_DIR / "stats.json").write_text(json.dumps(stats, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    (DATA_DIR / "evidence.json").write_text(json.dumps(evidence, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    (ROOT / "README.md").write_text(build_readme(stats), encoding="utf-8")

    print(
        f"Synced {stats.get('totals', {}).get('hits', 0)} hits across "
        f"{stats.get('totals', {}).get('unique_bots', 0)} bots ({evidence.get('count', 0)} evidence rows)."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
