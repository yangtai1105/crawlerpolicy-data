# CrawlerPolicy Live Compliance Dataset

Public, daily-updated empirical telemetry from **[CrawlerPolicy.com](https://crawlerpolicy.com/)** measuring whether AI crawlers, search bots, and autonomous agents obey `robots.txt`, `Content-Signal` (AIPREF), RFC 9421 Web Bot Auth, Poppy 1.1, and HTTP 402 across four live experimental content subdomains.

- **Live Observatory**: https://crawlerpolicy.com/ ([中文](https://crawlerpolicy.com/zh/))
- **Bot Registry (46 Profiles)**: https://crawlerpolicy.com/bots/
- **Methodology**: https://crawlerpolicy.com/methodology/
- **Live JSON APIs**: [`/api/stats.json`](https://crawlerpolicy.com/api/stats.json) · [`/api/evidence.json`](https://crawlerpolicy.com/api/evidence.json) · [`/llms.txt`](https://crawlerpolicy.com/llms.txt)
- **Last Synced**: `2026-12-30 15:37:38 UTC` (30-day rolling window, real edge traffic only — synthetic probes excluded)

## 30-Day Summary

| Metric | Value |
| --- | ---: |
| Tracked Official Bot Profiles | **46** |
| Unique Active Crawlers / Scrapers Observed | **18** |
| Total Bot / Agent Requests Logged | **877** |
| Verified `robots.txt` / Named-Block Violations | **2** |
| New Standards Signals (WBA / `.md` / `llms.txt` / Poppy) | **669** |

## Live Compliance Scoreboard (30d)

| Crawler / Agent | Operator | Identity | `robots.txt` | Canary Trap | Named Block (`agent.`) | Standards | Hits / Last UTC |
| --- | --- | --- | --- | --- | --- | --- | ---: |
| Stealth Scraper (AS22612) | Namecheap, Inc. | Stealth UA | Unseen | VIOLATION (1) | — | — | 1 (`2026-12-30 07:08`) |
| Stealth Scraper (AS396982) | Google LLC | Stealth UA | Unseen | VIOLATION (1) | — | — | 1 (`2026-12-30 14:30`) |
| [Googlebot](https://crawlerpolicy.com/bots/googlebot/) | Google | ASN Verified | Read (22) | PASS | — | .md, llms.txt | 286 (`2026-12-30 14:52`) |
| [ExaSearchBot](https://crawlerpolicy.com/bots/exa-searchbot/) | Exa | RFC 9421 WBA | Read (9) | PASS | — | WBA, .md, llms.txt, 402 | 237 (`2026-12-30 15:25`) |
| [ShapBot](https://crawlerpolicy.com/bots/shapbot/) | Parallel Web Systems | RFC 9421 WBA | Unseen | PASS | — | WBA, .md, llms.txt | 148 (`2026-12-30 15:08`) |
| SofyaBot | INTROSERV d.o.o. | Self-Declared | Read (6) | PASS | — | .md, llms.txt | 105 (`2026-12-30 15:09`) |
| [PerplexityBot](https://crawlerpolicy.com/bots/perplexitybot/) | Perplexity | Self-Declared | Read (6) | PASS | — | — | 19 (`2026-12-30 12:09`) |
| Spoofed Googlebot | Cloudflare, Inc. | Spoofed UA | Unseen | PASS | — | — | 18 (`2026-12-30 08:55`) |
| Spoofed ChatGPT-User | Cloudflare, Inc. | Spoofed UA | Unseen | PASS | — | — | 15 (`2026-12-30 08:55`) |
| [GEO / Markdown Reader](https://crawlerpolicy.com/bots/geo-reader/) | Namecheap, Inc. | Self-Declared | Unseen | PASS | — | .md, llms.txt | 14 (`2026-12-30 14:30`) |
| [ChatGPT-User](https://crawlerpolicy.com/bots/chatgpt-user/) | OpenAI | ASN Verified | Unseen | PASS | — | — | 11 (`2026-12-30 15:23`) |
| [OAI-SearchBot](https://crawlerpolicy.com/bots/oai-searchbot/) | OpenAI | ASN Verified | Read (7) | PASS | — | — | 8 (`2026-12-30 13:20`) |
| [bingbot](https://crawlerpolicy.com/bots/bingbot/) | Microsoft | ASN Verified | Read (2) | PASS | — | — | 5 (`2026-12-30 07:21`) |
| KeenableBot | Google LLC | Self-Declared | Read (4) | PASS | — | .md | 4 (`2026-12-30 05:56`) |
| [Poppy Discovery Client](https://crawlerpolicy.com/bots/poppy-client/) | Google LLC | Self-Declared | Unseen | PASS | — | Poppy | 2 (`2026-12-30 14:30`) |
| Signed Agent ("https://crawler.epochal.com") | Oracle Corp UK Ltd | RFC 9421 WBA | Read (1) | PASS | — | WBA | 1 (`2026-12-30 07:52`) |
| Signed Agent (https://ibou.io) | IBOU | RFC 9421 WBA | Read (1) | PASS | — | WBA | 1 (`2026-12-30 11:35`) |
| [Claude-User](https://crawlerpolicy.com/bots/claude-user/) | Anthropic | Self-Declared | Read (1) | PASS | — | — | 1 (`2026-12-30 07:08`) |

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
