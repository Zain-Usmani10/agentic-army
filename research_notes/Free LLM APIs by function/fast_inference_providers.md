# Fast-Inference Providers: Free API Tiers (Groq, Cerebras, SambaNova Cloud, Cloudflare Workers AI) — as of 2026-12-06

Research date: 2026-12-06. Official docs fetched directly where possible. Some figures are not on official pages and are marked third-party or unverified. All four providers expose OpenAI-compatible chat-completions endpoints.

Summary for a 429-failover router:
- **Recurring free quota:** Groq (per-model RPM, RPD, TPM, TPD, cut on 2026-12-14), SambaNova (Free Tier, 20 RPD per model) and Cloudflare (10,000 neurons/day shared by all models).
- **Trial credit only:** Cerebras. Since about July 2026 it gives a one-time $5 credit that expires after 30 days and requires a payment method. There is no recurring free quota.

## Groq — full free-tier model list and per-model limits

### Takeaway
Groq's free API is down to roughly 10 models: gpt-oss-120b, gpt-oss-20b, gpt-oss-safeguard-20b, qwen/qwen3.8-27b, Whisper large-v3 and v3-turbo, Orpheus TTS (2 voices) and Prompt Guard 2 (2 sizes). The Llama 3.x chat models, Llama 4, Kimi K2 and compound systems are gone from the rate-limit table. Before 2026-12-14 the chat models allowed 30 RPM, 1K RPD, 8K TPM and 200K TPD. Third-party reports of a Groq email say that from **2026-12-14** every free model gets **10 RPM and 100 RPD**, with token caps unchanged.

### Cited Findings
**Base URL and API behavior**
- The base URL is `https://api.groq.com/openai/v1`, for example `/chat/completions` — [Groq Vision docs](https://console.groq.com/docs/vision)
- Limits apply per organization, not per user. Whichever threshold is hit first triggers the limit. Cached tokens do not count toward limits. Some organizations see separate ITPM and OTPM limits — [Groq rate limits](https://console.groq.com/docs/rate-limits.md)
- Hitting a limit returns HTTP 429. The `retry-after` header (in seconds) is set only on 429 responses. The `x-ratelimit-*` headers are always present. In those headers, the request counters refer to RPD and the token counters refer to TPM — [Groq rate limits](https://console.groq.com/docs/rate-limits.md)
- The official rate-limit page calls its table "base limits for the Developer plan", and the fetched text had no separate Free Plan table. The page says exact org limits are on the console Limits page and that exceptions may apply — [Groq rate limits](https://console.groq.com/docs/rate-limits)

**Official rate-limit table (fetched 2026-12-06; matches the pre-Dec-14 free figures reported by third parties)**

| Model ID | RPM | RPD | TPM | TPD | ASH | ASD |
|---|---|---|---|---|---|---|
| openai/gpt-oss-120b | 30 | 1K | 8K | 200K | – | – |
| openai/gpt-oss-20b | 30 | 1K | 8K | 200K | – | – |
| openai/gpt-oss-safeguard-20b | 3 | 1K | 2K | 200K | – | – |
| qwen/qwen3.8-27b | 30 | 1K | 8K | 200K | – | – |
| meta-llama/llama-prompt-guard-2-22m | 30 | 14.4K | 15K | 500K | – | – |
| meta-llama/llama-prompt-guard-2-86m | 30 | 14.4K | 15K | 500K | – | – |
| canopylabs/orpheus-v1-english (TTS) | 10 | 100 | 1.2K | 3.6K | – | – |
| canopylabs/orpheus-arabic-saudi (TTS) | 10 | 100 | 1.2K | 3.6K | – | – |
| whisper-large-v3 | 20 | 2K | – | – | 7.2K | 28.8K |
| whisper-large-v3-turbo | 20 | 2K | – | – | 7.2K | 28.8K |

Source: [Groq rate limits](https://console.groq.com/docs/rate-limits.md)

**December 2026 change (third-party, not verified on an official page)**
- From 2026-12-14, every free model is reported to get 10 RPM and 100 RPD per organization. Token caps stay the same: 8K TPM and 200K TPD for gpt-oss and Qwen, and 2K TPM for safeguard. Whisper stays capped at 30 audio minutes per hour and 2 hours per day. The source cites a Groq email dated 2026-12-01, "GroqCloud rate limit update effective December 14", which calls the figures "a high level summary" — [klymentiev.com (third-party, updated 2026-12-01)](https://klymentiev.com/blog/groq-pricing)
- A second December 2026 post also reports a 100-requests-per-model daily cap from 14 December. Older posts list 30 RPM and 1K RPD, and one lists 6K TPM — [search summary: activepieces, tokenmix, plugsky, getoffgridai](https://www.activepieces.com/blog/groq-free-tier-daily-request-limits-2026-guide)
- Llama 3.1 8B and Llama 3.3 70B reportedly stopped working on free and Developer accounts on 2026-08-16. Qwen 3.6 27B was reportedly shut down in September 2026 — [klymentiev.com (third-party)](https://klymentiev.com/blog/groq-pricing)

**Models page: context windows**

| Model ID | Status | Context | Max output |
|---|---|---|---|
| openai/gpt-oss-120b | Production | 131,072 | 65,536 |
| openai/gpt-oss-20b | Production | 131,072 | 65,536 |
| openai/gpt-oss-safeguard-20b | Preview | 131,072 | 65,536 |
| qwen/qwen3.8-27b | Preview | 131,072 | 16,384 |
| meta-llama/llama-prompt-guard-2-22m / -86m | Preview | 512 | 512 |
| canopylabs/orpheus-v1-english / orpheus-arabic-saudi | Preview | 4,000 | 50,000 (column mapping unclear) |
| llama-3.1-8b-instant, llama-3.3-70b-versatile | Production | 131,072 | 131,072 / 32,768 |
| minimaxai/minimax-m2.7 | Preview | 196,608 | 131,072 |
| meta-models/muse-spark-open | Preview | 131,072 | 131,072 |

Source: [Groq models](https://console.groq.com/docs/models)

The last three rows are on the models page but **not** in the rate-limit table. They are probably paid or limited-access only.

- Preview models "should not be used in production environments as they may be discontinued at short notice." Whisper accepts files up to 100 MB, and Qwen3.8-27B accepts files up to 20 MB — [Groq models](https://console.groq.com/docs/models)

**Tool calling and built-in tools**
- "All models hosted on Groq support tool use." gpt-oss-120b, gpt-oss-20b and gpt-oss-safeguard-20b do tool use and JSON mode but not parallel tool calls. qwen3.8-27b, minimax-m2.7 and muse-spark-open also support parallel tool calls. Built-in tools (browser search, code execution) are available only on gpt-oss-120b and gpt-oss-20b — [Groq tool use](https://console.groq.com/docs/tool-use)

**Vision**
- `qwen/qwen3.8-27b` accepts up to 3 images per request. Image URLs can be at most 20 MB, and each image counts as 2,048 input tokens — [Groq Vision](https://console.groq.com/docs/vision)
- `meta-models/muse-spark-open` accepts up to 5 images per request, but it is in limited preview and access requires contacting Groq — [Groq Vision](https://console.groq.com/docs/vision)

### Inferences
- **Reasoning models:** gpt-oss-120b, gpt-oss-20b and gpt-oss-safeguard-20b are reasoning models. Reasoning tokens count toward TPM.
- **Qwen 3.8 reasoning:** qwen3.8-27b is probably a hybrid reasoning model, but this was not confirmed on a Groq page.
- **Guard models:** gpt-oss-safeguard-20b is a policy or safety classifier, and Prompt Guard 2 detects prompt injection and jailbreaks. Neither is a general chat fallback.
- **Router impact:** after Dec 14, 100 RPD per model means about 400 chat requests per day across the 4 chat models. The 8K TPM cap is the real ceiling for long prompts, since one request with about 8K or more input tokens hits it. Read `retry-after` on 429 responses.
- **Missing models:** Kimi K2, Llama 4 (Scout and Maverick), groq/compound and compound-mini, and PlayAI TTS do not appear on the current models or rate-limit pages. Treat them as retired for free use.

### Gaps
- The official page I fetched showed only one table, labeled Developer plan. I could not confirm an official Free Plan table or the Dec-14 numbers from Groq itself. The source is a third-party summary of an email.
- **Data and logging:** not fetched. Groq historically does not train on API data, and zero data retention is a setting for paid orgs. This is unverified for 2026.
- I found no explicit lower limits for new accounts beyond the Dec-14 cut.

## Cerebras — free-tier models, daily token limits, context caps

### Takeaway
Cerebras no longer has a recurring free tier. Around 2026-07-20/21 it replaced the free tier with a **one-time $5 trial credit**. The credit requires a payment method and expires 30 days after activation, and API access stops when it runs out. Trial-era limits:
- **Models:** 2 models.
- **gpt-oss-120b:** 5 RPM, 30K uncached TPM, 1M TPD.
- **qwen-3.8-27b:** 300 RPM, with no daily caps.
- **Free context caps:** about 65K tokens for gpt-oss-120b and 64K for qwen-3.8-27b.

Treat Cerebras as a short trial, not a permanent fallback.

### Cited Findings
**Trial credit terms**
- The one-time $5 promotional credit requires a valid payment method and expires 30 days after activation. You are not automatically enrolled in paid usage. When the credit is used up or expires, API and Playground access pauses until you buy PayGo credits. The credit can be revoked for fraud, abuse or duplicate accounts — [Cerebras pricing](https://www.cerebras.ai/pricing)

**Free Trial limits**

| Model ID | RPM | Uncached TPM | Total TPM | TPH | TPD |
|---|---|---|---|---|---|
| `gpt-oss-120b` | 5 | 30K | 90K | 1M | 1M |
| `qwen-3.8-27b` | 300 | 150K | 750K (temporarily raised from 450K) | N/A | N/A |

Source: [Cerebras rate limits](https://inference-docs.cerebras.ai/support/rate-limits)

- No hourly or daily token caps apply to Qwen 3.8 27B on either tier. qwen-3.8-27b accepts images, with up to 2 per request and a 10 MiB total payload — [Cerebras rate limits](https://inference-docs.cerebras.ai/support/rate-limits)

**Models and context**

| Model ID | Context (free / paid) | Speed |
|---|---|---|
| `gpt-oss-120b` | 65K / 131K | about 3,000 tok/s |
| `qwen-3.8-27b` | 64K / 128K | about 1,850 tok/s |

Source: [Cerebras models overview](https://inference-docs.cerebras.ai/models/overview)

**Timeline of the change (aggregators)**
- The free tier ended on 2026-07-21 (another source says about 2026-07-20) and was replaced by the $5 trial — [usagepricing.com](https://www.usagepricing.com/blueprint/activity/cerebras-2026-07-21-free-tier-credit-trial)
- One source says the trial and paid Developer tiers merged into one pay-as-you-go tier with a $5 starter credit on about 2026-10-05 — [search summary incl. markaicode](https://markaicode.com/pricing/cerebras-pricing/)
- Pages that still claim a permanent "1M tokens/day free, no card" tier (for example getaiperks.com) are **stale** — [getaiperks (stale)](https://www.getaiperks.com/en/ai/cerebras-free-tier-guide); contradicted by [Cerebras pricing](https://www.cerebras.ai/pricing)

### Inferences
- The base URL is `https://api.cerebras.ai/v1`, which is OpenAI-compatible. This comes from prior knowledge, since the fetched pages did not state it.
- gpt-oss-120b is a reasoning model with tool calling. qwen-3.8-27b supports vision.
- In a router, Cerebras is useful only while the $5 credit lasts, and its 5 RPM on gpt-oss-120b means frequent 429s.

### Gaps
- Tool-calling support per model and the data retention policy were not confirmed on Cerebras pages.
- There are no speech, embedding or guard models.
- Whether the October 2026 merge happened is reported only by aggregators.

## SambaNova Cloud — free-tier models and limits

### Takeaway
SambaCloud's Free Tier applies when no payment method is linked. It gives **20 RPM, 20 RPD and 200K TPD per model** for `gpt-oss-120b` and `gemma-4-31B-it`. Linking a card moves the account to the Developer Tier: 60 RPM, 12K RPD, and 20M tokens per day across all models. All SambaCloud models are Preview and not meant for production. New developers also get $5 credit that expires in 30 days, according to the plans page.

### Cited Findings
**Rate limits**

| Model ID | Free RPM | Free RPD | Free TPD | Dev RPM | Dev RPD |
|---|---|---|---|---|---|
| `gpt-oss-120b` | 20 | 20 | 200,000 | 60 | 12,000 |
| `gemma-4-31B-it` | 20 | 20 | 200,000 | 60 | 12,000 |

Source: [SambaNova rate limits](https://docs.sambanova.ai/docs/en/models/rate-limits.md)

- The Free Tier applies with no payment method linked. The Developer Tier is capped at 20M tokens/day across all models. All SambaCloud models are Preview models, for evaluation and experimentation only, with limited capacity, and may be removed at short notice — [SambaNova rate limits](https://docs.sambanova.ai/docs/en/models/rate-limits.md)

**Model catalog**

| Model ID | Context | Input | Notes |
|---|---|---|---|
| `gpt-oss-120b` | 128K | text | in the free rate-limit table |
| `gemma-4-31B-it` | 128K | image + text (no audio) | in the free rate-limit table |
| `MiniMax-M3.1-Flash` | 1M | image + video | not in the free table |
| `GLM-5.3` | 1M | text | reasoning via `reasoning_effort` low/high/max, default max; not in the free table |

Source: [SambaCloud models](https://docs.sambanova.ai/docs/en/models/sambacloud-models.md)

- The catalog lists no speech, embedding or guard models — [SambaCloud models](https://docs.sambanova.ai/docs/en/models/sambacloud-models.md)
- The plans page says "all developers get $5 of free credit, expiring in 30 days." This was seen in a search snippet, not a direct fetch — [cloud.sambanova.ai/plans](https://cloud.sambanova.ai/plans)
- A community report describes a free-tier daily limit not resetting after 24 hours (HTTP 402) — [SambaNova community](https://community.sambanova.ai/t/the-daily-limit-is-not-resetting-after-24-hours/1704)
- Third-party trackers conflict: one lists about 20 RPM, 20 RPD and 200K TPD (matches the docs), and another lists Llama 3.1 405B at 30 RPM (stale) — [yangmao.ai](https://yangmao.ai/en/providers/sambanova/free-tier/)

### Inferences
- DeepSeek, Llama and Qwen models are **no longer** in the SambaCloud catalog. Older lists that include them are stale.
- The base URL is `https://api.sambanova.ai/v1`, which is OpenAI-compatible. This comes from prior knowledge and was not on the fetched pages.
- The free tier is tiny (20 RPD) but recurring, so SambaNova fits only as a last-resort fallback slot.
- `MiniMax-M3.1-Flash` and `GLM-5.3` are probably reachable on the free tier, because the Free Tier only distinguishes accounts with or without a card. However, they are not in the published free table, so this is unverified.

### Gaps
- Tool-calling support, max output tokens, and the data/logging policy are not stated on the fetched pages.
- Free-tier access to MiniMax-M3.1-Flash and GLM-5.3 is unconfirmed.

## Cloudflare Workers AI — 10,000 neurons/day, LLMs, requests/day, OpenAI endpoint

### Takeaway
Every Cloudflare account, on Workers Free or Paid, gets **10,000 neurons per day free**. Usage beyond that costs $0.011 per 1K neurons, on Paid only. The allowance is shared across all models. Models marked `*` in the pricing table (DeepSeek V4, GLM-5.2/5.3, Kimi K2.6/K2.7, Inkling) need a paid billing method or AI Gateway credits. The OpenAI-compatible base URL is `https://api.cloudflare.com/client/v4/accounts/{account_id}/ai/v1`. Free-allowance capacity is roughly:
- about 450–500 requests/day on small models such as Llama 3.1 8B fp8-fast, Qwen3-30B-A3B and GLM-4.7-flash
- about 150 requests/day on gpt-oss-120b
- about 50 requests/day on Kimi K2.5

### Cited Findings
**Pricing and allowance**
- The 10,000 neurons/day are free on both Workers Free and Workers Paid. Usage beyond that costs $0.011 per 1,000 neurons. Models marked `*` require a paid billing method or AI Gateway credits — [CF Workers AI pricing](https://developers.cloudflare.com/workers-ai/platform/pricing/)

**OpenAI-compatible endpoints**
- The base URL is `https://api.cloudflare.com/client/v4/accounts/{account_id}/ai/v1` — [CF OpenAI compatibility](https://developers.cloudflare.com/workers-ai/configuration/open-ai-compatibility/)
- `/chat/completions` works for most text models, and `/embeddings` serves embedding models. `/responses` works only for `@cf/openai/gpt-oss-120b` and `@cf/openai/gpt-oss-20b`, and only non-streaming — [CF OpenAI compatibility](https://developers.cloudflare.com/workers-ai/configuration/open-ai-compatibility/)
- Setting `options.rejectIfBusy` makes a request fail fast instead of waiting in the capacity queue, which is useful for a router — [CF OpenAI compatibility](https://developers.cloudflare.com/workers-ai/configuration/open-ai-compatibility/)

**Free-usable LLMs and estimated requests/day**

Neuron rates are from the [pricing page](https://developers.cloudflare.com/workers-ai/platform/pricing/). Capabilities are from model descriptions on the [models catalog](https://developers.cloudflare.com/workers-ai/models/). Requests/day is **my calculation**, assuming 1,000 input and 500 output tokens per request.

| Model ID | Neurons/M in / out | Capabilities noted | Est. req/day on 10K neurons |
|---|---|---|---|
| @cf/ibm-granite/granite-4.0-h-micro | 1,542 / 10,158 | function calling | ~1,500 |
| @cf/meta/llama-3.2-1b-instruct | 2,457 / 18,252 | – | ~860 |
| @cf/meta/llama-3.2-3b-instruct | 4,625 / 30,475 | – | ~500 |
| @cf/qwen/qwen3-30b-a3b-fp8 | 4,625 / 30,475 | reasoning, agentic | ~500 |
| @cf/meta/llama-3.1-8b-instruct-fp8-fast | 4,119 / 34,868 | – | ~460 |
| @cf/google/gemma-4-26b-a4b-it | 9,091 / 27,273 | – | ~440 |
| @cf/zai-org/glm-4.7-flash | 5,500 / 36,400 | multi-turn tool calling; 131K context | ~420 |
| @cf/openai/gpt-oss-20b | 18,182 / 27,273 | reasoning, agentic | ~315 |
| @cf/meta/llama-3.2-11b-vision-instruct | 4,410 / 61,493 | vision | ~285 |
| @cf/mistralai/mistral-small-3.1-24b-instruct | 31,876 / 50,488 | vision; 128K context | ~175 |
| @cf/meta/llama-4-scout-17b-16e-instruct | 24,545 / 77,273 | multimodal (image) | ~160 |
| @cf/openai/gpt-oss-120b | 31,818 / 68,182 | reasoning, agentic | ~150 |
| @cf/qwen/qwq-32b | 60,000 / 90,909 | reasoning | ~95 (fewer with long reasoning) |
| @cf/nvidia/nemotron-3-120b-a12b | 45,455 / 136,364 | agentic | ~90 |
| @cf/meta/llama-3.3-70b-instruct-fp8-fast | 26,668 / 204,805 | – | ~77 |
| @cf/qwen/qwen3.8-27b | 40,909 / 290,909 | vision, agentic | ~54 |
| @cf/moonshotai/kimi-k2.5 | 54,545 / 272,727 | – | ~52 |
| @cf/deepseek-ai/deepseek-r1-distill-qwen-32b | 45,170 / 443,756 | reasoning | ~37 (fewer in practice) |

Other models without a `*` are also usable on the free allowance: llama-3.1-8b-instruct (and its -fp8 and -awq variants), llama-3-8b(-awq), llama-2-7b-chat-fp16, mistral-7b-instruct-v0.1, qwen2.5-coder-32b-instruct, gemma-3-12b-it, gemma-sea-lion-v4-27b-it and phonellm-mini-alpha-2 — [CF pricing](https://developers.cloudflare.com/workers-ai/platform/pricing/)

Paid-only models (`*`):

| Model ID | Notes |
|---|---|
| deepseek-v4-flash-0731 | – |
| deepseek-v4.1-flash-1017 | image input; 1M context |
| deepseek-v4-pro-0813 | – |
| glm-5.2 | – |
| glm-5.3 | – |
| glm-5.3-flash | – |
| kimi-k2.6 | vision, tools; 262K context |
| kimi-k2.7-code | vision, tools; 262K context |
| inkling-2-small | – |

Source: [CF pricing](https://developers.cloudflare.com/workers-ai/platform/pricing/), [CF models](https://developers.cloudflare.com/workers-ai/models/)

**Guard, speech, embeddings and TTS**

| Model ID | Neuron rate | Est. free capacity/day |
|---|---|---|
| @cf/meta/llama-guard-3-8b (guard) | 44,003 / 2,730 per M | ~225 checks of 1K tokens |
| @cf/openai/whisper (STT) | 41.14 per audio min | ~240 min |
| @cf/openai/whisper-large-v3-turbo (STT) | 46.63 per audio min | ~214 min |
| @cf/google/embeddinggemma-2 | 154 per M tokens | ~65M tokens |
| @cf/baai/bge-m3 | 1,075 per M tokens | ~9.3M tokens |
| @cf/qwen/qwen3-embedding-0.6b | 1,075 per M tokens | ~9.3M tokens |
| @cf/baai/bge-small-en-v1.5 | 1,841 per M tokens | – |
| @cf/baai/bge-base-en-v1.5 | 6,058 per M tokens | – |
| @cf/baai/bge-large-en-v1.5 | 18,582 per M tokens | – |
| @cf/pfnet/plamo-embedding-1b | 1,689 per M tokens | – |
| @cf/myshell-ai/melotts (TTS) | 18.63 per audio min | ~537 min |
| @cf/deepgram/aura-1 (TTS) | 1,363.64 per 1K chars | ~7.3K chars |
| @cf/deepgram/aura-2-en, aura-2-es (TTS) | 2,727.27 per 1K chars | ~3.7K chars |

Source: [CF pricing](https://developers.cloudflare.com/workers-ai/platform/pricing/)

- Cloudflare also lists its own models (clef, clef-flash, clef-omni, clairic, clairic-flash) and apertus/eurollm. The latter require an access form. Their neuron prices were not in the pricing table — [CF models](https://developers.cloudflare.com/workers-ai/models/)

### Inferences
- **Strongest free picks for a router:** gpt-oss-120b and gpt-oss-20b (reasoning and tools), glm-4.7-flash (tools), llama-4-scout and mistral-small-3.1 (vision), and qwen3-30b-a3b (cheap reasoning).
- **Which error to fail over on:** when the daily neurons run out on Workers Free, requests fail until the daily reset (00:00 UTC per prior knowledge, not verified here). Your router should treat that error as an exhausted-quota signal as well as plain 429s.
- **Per-model context windows:** mostly not captured, except where noted above.

### Gaps
- The per-model RPM limits for Workers AI (historically about 300 RPM for text generation) and the exact error code when neurons run out were not verified in this session.
- I found no tool-calling flag for every model, because the catalog descriptions are inconsistent.
- **Data policy:** Cloudflare historically states it does not train on customer Workers AI data. Not verified here.

## Cross-provider notes (third-party aggregator lists)
- github.com/cheahjs/free-llm-api-resources returned 404 at the fetched URL, so I could not use it this session.
- Many 2026 blog posts (tokenmix, getaiperks, older plugsky versions) list stale figures: Groq 14.4K RPD on Llama 3.1 8B, and a Cerebras 1M tokens/day permanent free tier. Prefer the official tables above.
