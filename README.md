# CrawlerPolicy Live Compliance Dataset

Public, daily-updated empirical telemetry from **[CrawlerPolicy.com](https://crawlerpolicy.com/)** measuring whether AI crawlers, search bots, and autonomous agents obey `robots.txt`, `Content-Signal` (AIPREF), RFC 9421 Web Bot Auth, Poppy 1.1, and HTTP 402 across four live experimental content subdomains.

- **Live Observatory**: https://crawlerpolicy.com/ ([中文](https://crawlerpolicy.com/zh/))
- **Bot Registry (46 Profiles)**: https://crawlerpolicy.com/bots/
- **Methodology**: https://crawlerpolicy.com/methodology/
- **Live JSON APIs**: [`/api/stats.json`](https://crawlerpolicy.com/api/stats.json) · [`/api/evidence.json`](https://crawlerpolicy.com/api/evidence.json) · [`/llms.txt`](https://crawlerpolicy.com/llms.txt)
- **Last Synced**: `2026-12-31 15:50:06 UTC` (30-day rolling window, real edge traffic only — synthetic probes excluded)

## 30-Day Summary

| Metric | Value |
| --- | ---: |
| Tracked Official Bot Profiles | **46** |
| Unique Active Crawlers / Scrapers Observed | **33** |
| Total Bot / Agent Requests Logged | **3035** |
| Verified `robots.txt` / Named-Block Violations | **14** |
| New Standards Signals (WBA / `.md` / `llms.txt` / Poppy) | **1909** |

## Live Compliance Scoreboard (30d)

| Crawler / Agent | Operator | Identity | `robots.txt` | Canary Trap | Named Block (`agent.`) | Standards | Hits / Last UTC |
| --- | --- | --- | --- | --- | --- | --- | ---: |
| Stealth Scraper (AS396982) | Google LLC | Stealth UA | Unseen | VIOLATION (7) | — | 402 | 8 (`2026-12-31 07:36`) |
| [Meta-ExternalAgent](https://crawlerpolicy.com/bots/meta-externalagent/) | Meta | ASN Verified | Read (3) | VIOLATION (3) | — | .md, llms.txt, 402 | 331 (`2026-12-31 09:39`) |
| Stealth Scraper (AS132203) | 6 COLLYER QUAY | Stealth UA | Unseen | VIOLATION (2) | — | 402 | 3 (`2026-12-31 05:16`) |
| [Meta-WebIndexer](https://crawlerpolicy.com/bots/meta-webindexer/) | Meta | ASN Verified | Read (3) | VIOLATION (1) | — | .md, llms.txt | 216 (`2026-12-31 15:15`) |
| Stealth Scraper (AS22612) | Namecheap, Inc. | Stealth UA | Unseen | VIOLATION (1) | — | — | 1 (`2026-12-30 07:08`) |
| [Googlebot](https://crawlerpolicy.com/bots/googlebot/) | Google | ASN Verified | Read (55) | PASS | — | .md, llms.txt, 402 | 485 (`2026-12-31 15:44`) |
| [ExaSearchBot](https://crawlerpolicy.com/bots/exa-searchbot/) | Exa | RFC 9421 WBA | Read (10) | PASS | — | WBA, .md, llms.txt, 402 | 389 (`2026-12-31 15:33`) |
| [GPTBot](https://crawlerpolicy.com/bots/gptbot/) | OpenAI | ASN Verified | Unseen | PASS | — | .md, llms.txt | 327 (`2026-12-31 00:13`) |
| [PerplexityBot](https://crawlerpolicy.com/bots/perplexitybot/) | Perplexity | Self-Declared | Read (21) | PASS | — | .md, llms.txt | 241 (`2026-12-31 13:52`) |
| [ShapBot](https://crawlerpolicy.com/bots/shapbot/) | Parallel Web Systems | RFC 9421 WBA | Read (6) | PASS | — | WBA, .md, llms.txt | 189 (`2026-12-31 15:14`) |
| Signed Agent ("https://crawler.epochal.com") | Oracle Public Cloud | RFC 9421 WBA | Read (11) | PASS | — | WBA, .md, llms.txt | 158 (`2026-12-31 14:26`) |
| Signed Agent ("https://ahrefs.com") | OVH US LLC | RFC 9421 WBA | Read (6) | PASS | — | WBA, .md, llms.txt | 154 (`2026-12-31 13:11`) |
| [GEO / Markdown Reader](https://crawlerpolicy.com/bots/geo-reader/) | web2objects GmbH | Self-Declared | Unseen | PASS | — | .md, llms.txt | 136 (`2026-12-31 15:37`) |
| SofyaBot | INTROSERV d.o.o. | Self-Declared | Read (9) | PASS | — | .md, llms.txt | 119 (`2026-12-31 14:24`) |
| Signed Agent ("https://cartographer.so") | X-Zone IT S.R.L | RFC 9421 WBA | Read (1) | PASS | — | WBA, .md | 69 (`2026-12-31 11:07`) |
| [ChatGPT-User](https://crawlerpolicy.com/bots/chatgpt-user/) | OpenAI | ASN Verified | Read (1) | PASS | — | — | 64 (`2026-12-31 15:23`) |
| Signed Agent ("https://epochal-user.crawler.epochal.com") | Oracle Public Cloud | RFC 9421 WBA | Unseen | PASS | — | WBA | 40 (`2026-12-30 20:16`) |
| Spoofed Googlebot | Cloudflare, Inc. | Spoofed UA | Unseen | PASS | — | — | 21 (`2026-12-31 01:25`) |
| Spoofed ChatGPT-User | Cloudflare, Inc. | Spoofed UA | Unseen | PASS | — | — | 19 (`2026-12-31 01:25`) |
| [OAI-SearchBot](https://crawlerpolicy.com/bots/oai-searchbot/) | OpenAI | ASN Verified | Read (15) | PASS | — | — | 17 (`2026-12-31 13:14`) |
| AgentNativeBot | Hetzner Online GmbH | Self-Declared | Read (1) | PASS | — | llms.txt | 10 (`2026-12-31 13:01`) |
| OusanBot | Virtual Systems LLC | Self-Declared | Unseen | PASS | — | — | 8 (`2026-12-30 21:31`) |
| [bingbot](https://crawlerpolicy.com/bots/bingbot/) | Microsoft | ASN Verified | Read (3) | PASS | — | — | 7 (`2026-12-31 13:20`) |
| [Poppy Discovery Client](https://crawlerpolicy.com/bots/poppy-client/) | Google LLC | Self-Declared | Unseen | PASS | — | Poppy | 6 (`2026-12-31 07:36`) |
| KeenableBot | Google LLC | Self-Declared | Read (4) | PASS | — | .md | 4 (`2026-12-30 05:56`) |
| [Claude-User](https://crawlerpolicy.com/bots/claude-user/) | Anthropic | Self-Declared | Read (3) | PASS | — | — | 3 (`2026-12-31 11:25`) |
| curl | TELUS Communications Inc. | Self-Declared | Unseen | PASS | — | .md | 2 (`2026-12-31 03:35`) |
| Signed Agent ("https://apryco.com") | Hetzner Online GmbH | RFC 9421 WBA | Read (1) | PASS | — | WBA | 2 (`2026-12-31 12:04`) |
| Signed Agent (https://ibou.io) | L'ile aux surfers s.a.r.l. | RFC 9421 WBA | Read (2) | PASS | — | WBA | 2 (`2026-12-30 18:44`) |
| [Amazonbot](https://crawlerpolicy.com/bots/amazonbot/) | Amazon | ASN Verified | Unseen | PASS | — | — | 1 (`2026-12-31 11:33`) |
| Signed Agent ("https://bot.duckduckgo.com") | Microsoft Corporation | RFC 9421 WBA | Unseen | PASS | — | WBA | 1 (`2026-12-31 13:57`) |
| [ExaUser](https://crawlerpolicy.com/bots/exa-user/) | Exa | RFC 9421 WBA | Read (1) | PASS | — | WBA | 1 (`2026-12-31 00:18`) |
| [Sogou web spider](https://crawlerpolicy.com/bots/sogou-web/) | Tencent | RFC 9421 WBA | Read (1) | PASS | — | WBA | 1 (`2026-12-31 14:31`) |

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
