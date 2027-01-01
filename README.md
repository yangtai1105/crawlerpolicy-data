# CrawlerPolicy Live Compliance Dataset

Public, daily-updated empirical telemetry from **[CrawlerPolicy.com](https://crawlerpolicy.com/)** measuring whether AI crawlers, search bots, and autonomous agents obey `robots.txt`, `Content-Signal` (AIPREF), RFC 9421 Web Bot Auth, Poppy 1.1, and HTTP 402 across four live experimental content subdomains.

- **Live Observatory**: https://crawlerpolicy.com/ ([中文](https://crawlerpolicy.com/zh/))
- **Bot Registry (46 Profiles)**: https://crawlerpolicy.com/bots/
- **Methodology**: https://crawlerpolicy.com/methodology/
- **Live JSON APIs**: [`/api/stats.json`](https://crawlerpolicy.com/api/stats.json) · [`/api/evidence.json`](https://crawlerpolicy.com/api/evidence.json) · [`/llms.txt`](https://crawlerpolicy.com/llms.txt)
- **Last Synced**: `2027-01-01 16:10:40 UTC` (30-day rolling window, real edge traffic only — synthetic probes excluded)

## 30-Day Summary

| Metric | Value |
| --- | ---: |
| Tracked Official Bot Profiles | **46** |
| Unique Active Crawlers / Scrapers Observed | **43** |
| Total Bot / Agent Requests Logged | **3883** |
| Verified `robots.txt` / Named-Block Violations | **19** |
| New Standards Signals (WBA / `.md` / `llms.txt` / Poppy) | **2131** |

## Live Compliance Scoreboard (30d)

| Crawler / Agent | Operator | Identity | `robots.txt` | Canary Trap | Named Block (`agent.`) | Standards | Hits / Last UTC |
| --- | --- | --- | --- | --- | --- | --- | ---: |
| Stealth Scraper (AS396982) | Google LLC | Stealth UA | Unseen | VIOLATION (9) | — | 402 | 10 (`2027-01-01 11:06`) |
| Stealth Scraper (AS132203) | 6 COLLYER QUAY | Stealth UA | Unseen | VIOLATION (4) | — | 402 | 5 (`2027-01-01 05:28`) |
| [Meta-ExternalAgent](https://crawlerpolicy.com/bots/meta-externalagent/) | Meta | ASN Verified | Read (3) | VIOLATION (3) | — | .md, llms.txt, 402 | 331 (`2026-12-31 09:39`) |
| [Meta-WebIndexer](https://crawlerpolicy.com/bots/meta-webindexer/) | Meta | ASN Verified | Read (5) | VIOLATION (1) | — | .md, llms.txt | 266 (`2027-01-01 13:00`) |
| [Claude-User](https://crawlerpolicy.com/bots/claude-user/) | Anthropic | Self-Declared | Read (9) | VIOLATION (1) | — | .md | 65 (`2027-01-01 14:08`) |
| Stealth Scraper (AS22612) | Namecheap, Inc. | Stealth UA | Unseen | VIOLATION (1) | — | — | 1 (`2026-12-30 07:08`) |
| [Googlebot](https://crawlerpolicy.com/bots/googlebot/) | Google | ASN Verified | Read (86) | PASS | — | .md, llms.txt, 402 | 652 (`2027-01-01 16:08`) |
| [ExaSearchBot](https://crawlerpolicy.com/bots/exa-searchbot/) | Exa | RFC 9421 WBA | Read (11) | PASS | — | WBA, .md, llms.txt, 402 | 393 (`2027-01-01 11:22`) |
| [GPTBot](https://crawlerpolicy.com/bots/gptbot/) | OpenAI | ASN Verified | Unseen | PASS | — | .md, llms.txt, 402 | 338 (`2027-01-01 00:15`) |
| [PerplexityBot](https://crawlerpolicy.com/bots/perplexitybot/) | Perplexity | Self-Declared | Read (29) | PASS | — | .md, llms.txt | 254 (`2027-01-01 15:38`) |
| MJ12bot | Telenor Norge AS | Self-Declared | Read (18) | PASS | — | .md, llms.txt, 402 | 252 (`2027-01-01 00:06`) |
| [ShapBot](https://crawlerpolicy.com/bots/shapbot/) | Parallel Web Systems | RFC 9421 WBA | Read (7) | PASS | — | WBA, .md, llms.txt | 198 (`2027-01-01 15:20`) |
| Signed Agent ("https://crawler.epochal.com") | Oracle Public Cloud | RFC 9421 WBA | Read (25) | PASS | — | WBA, .md, llms.txt | 175 (`2027-01-01 15:17`) |
| [GEO / Markdown Reader](https://crawlerpolicy.com/bots/geo-reader/) | web2objects GmbH | Self-Declared | Unseen | PASS | — | .md, llms.txt | 164 (`2027-01-01 11:06`) |
| Signed Agent ("https://ahrefs.com") | OVH US LLC | RFC 9421 WBA | Read (8) | PASS | — | WBA, .md, llms.txt | 157 (`2027-01-01 04:55`) |
| SofyaBot | INTROSERV d.o.o. | Self-Declared | Read (10) | PASS | — | .md, llms.txt | 123 (`2027-01-01 07:39`) |
| [ChatGPT-User](https://crawlerpolicy.com/bots/chatgpt-user/) | OpenAI | ASN Verified | Read (1) | PASS | — | — | 96 (`2027-01-01 15:23`) |
| ContextDevBot | 111 8th Avenue, New York, NY 10011 | Self-Declared | Read (21) | PASS | — | .md | 69 (`2027-01-01 15:45`) |
| Signed Agent ("https://cartographer.so") | X-Zone IT S.R.L | RFC 9421 WBA | Read (1) | PASS | — | WBA, .md | 69 (`2026-12-31 11:07`) |
| [OAI-SearchBot](https://crawlerpolicy.com/bots/oai-searchbot/) | OpenAI | ASN Verified | Read (30) | PASS | — | llms.txt | 63 (`2027-01-01 13:24`) |
| Signed Agent ("https://epochal-user.crawler.epochal.com") | Oracle Public Cloud | RFC 9421 WBA | Unseen | PASS | — | WBA | 40 (`2026-12-30 20:16`) |
| Spoofed Googlebot | Cloudflare, Inc. | Spoofed UA | Unseen | PASS | — | — | 21 (`2026-12-31 01:25`) |
| [bingbot](https://crawlerpolicy.com/bots/bingbot/) | Microsoft | ASN Verified | Read (9) | PASS | — | — | 20 (`2027-01-01 15:42`) |
| Spoofed ChatGPT-User | Cloudflare, Inc. | Spoofed UA | Unseen | PASS | — | — | 19 (`2026-12-31 01:25`) |
| [Amazonbot](https://crawlerpolicy.com/bots/amazonbot/) | Amazon | ASN Verified | Read (5) | PASS | — | — | 17 (`2027-01-01 15:36`) |
| OusanBot | Virtual Systems LLC | Self-Declared | Unseen | PASS | — | — | 16 (`2027-01-01 07:48`) |
| AgentNativeBot | Hetzner Online GmbH | Self-Declared | Read (1) | PASS | — | llms.txt | 15 (`2027-01-01 00:51`) |
| Signed Agent ("https://kwelux.com") | ReliableSite.Net LLC | RFC 9421 WBA | Read (1) | PASS | — | WBA | 12 (`2027-01-01 04:07`) |
| [Poppy Discovery Client](https://crawlerpolicy.com/bots/poppy-client/) | Google LLC | Self-Declared | Unseen | PASS | — | Poppy | 10 (`2027-01-01 11:06`) |
| curl | TELUS Communications Inc. | Self-Declared | Unseen | PASS | — | .md | 5 (`2027-01-01 05:26`) |
| KeenableBot | Google LLC | Self-Declared | Read (4) | PASS | — | .md | 4 (`2026-12-30 05:56`) |
| Reflectionbot | ReflectionAI Inc | Self-Declared | Read (2) | PASS | — | — | 4 (`2027-01-01 11:04`) |
| Mozilla | TINP | Self-Declared | Unseen | PASS | — | — | 3 (`2027-01-01 05:31`) |
| BraveSearchBot | Brave Software, Inc. | Self-Declared | Read (1) | PASS | — | — | 2 (`2026-12-31 17:08`) |
| Signed Agent ("https://apryco.com") | Hetzner Online GmbH | RFC 9421 WBA | Read (1) | PASS | — | WBA | 2 (`2026-12-31 12:04`) |
| Signed Agent ("https://bot.duckduckgo.com") | Microsoft Corporation | RFC 9421 WBA | Unseen | PASS | — | WBA | 2 (`2026-12-31 19:23`) |
| Signed Agent (https://ibou.io) | L'ile aux surfers s.a.r.l. | RFC 9421 WBA | Read (2) | PASS | — | WBA | 2 (`2026-12-30 18:44`) |
| [DuckAssistBot](https://crawlerpolicy.com/bots/duckassistbot/) | DuckDuckGo | RFC 9421 WBA | Read (2) | PASS | — | WBA | 2 (`2026-12-31 16:53`) |
| [ExaUser](https://crawlerpolicy.com/bots/exa-user/) | Exa | RFC 9421 WBA | Read (2) | PASS | — | WBA | 2 (`2026-12-31 22:48`) |
| [Amzn-SearchBot](https://crawlerpolicy.com/bots/amzn-searchbot/) | Amazon | ASN Verified | Unseen | PASS | — | — | 1 (`2027-01-01 11:36`) |
| [Applebot](https://crawlerpolicy.com/bots/applebot/) | Apple | ASN Verified | Read (1) | PASS | — | — | 1 (`2027-01-01 01:59`) |
| Signed Agent (sig1="https://crolbot.cloro.com/.well-known/http-message-signatures-directory") | WorldStream B.V. | RFC 9421 WBA | Read (1) | PASS | — | WBA | 1 (`2027-01-01 10:36`) |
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
