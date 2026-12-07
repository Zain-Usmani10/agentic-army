# Free LLM APIs shrank; route around it

As of 6 December 2026, a usable free fallback router can be built from about a dozen direct providers. Four of them have recurring free quotas and carry most of the load. **Google AI Studio** offers Gemini 4 Hydrogen, 3.x Flash and Flash-Lite, Gemma 4, embeddings and TTS. **NVIDIA NIM** offers Kimi K3.1 Pro, GLM-5.3-Flash, MiniMax M3.1 Flash and Mistral Large 4 at roughly 40 RPM. **Groq** offers gpt-oss and Qwen3.8-27B, but its free tier drops to a reported 10 RPM and 100 requests/day on 14 December. **Cloudflare Workers AI** gives 10,000 "neurons" (Cloudflare's usage unit) per day shared across all models. Behind them sit smaller recurring sources: OVHcloud's keyless anonymous tier (2 RPM per model, data not stored), Z.ai's three GLM Flash models, Cohere's 1,000-call trial key, SambaNova (20 requests/day), and newer gateways such as AxForge, Runcrate, Gonka and Kilo. The strongest free models by function are:

| Function | Best free models |
|---|---|
| Agentic coding | Gemini 4 Hydrogen, then Kimi K3.1 Pro on NIM |
| Computer use | Gemini 3.6 Flash and Qwen3.8-27B |
| Embeddings | `gemini-embedding-001` |

Several free sources the reader may have been told about are now gone. GitHub Models was retired on 30 July 2026. Mistral's free plan returns HTTP 402 on every completion. Cerebras, Chutes, Together, Ollama Cloud, LLM7, AI21, Reka and Hugging Face's free credits are all paid or gone. Not every provider signals exhaustion with 429. Mistral, SambaNova and Pollinations return 402, Alibaba returns 403, and Nebius returns 529, so a router that fails over only on 429 will stall. Free quotas are small and rate limits are mostly unpublished. The free tiers of Google and NVIDIA allow training on your prompts. Treat this router as a supplement to Claude Code Pro, not a replacement.

## Evidence flags show how far to trust each figure

The research behind this report was done on 6 December 2026. It used official docs and live public `/v1/models` endpoints where possible, and aggregators elsewhere. The best-known community list (cheahjs/free-llm-api-resources) returned 404 and could not be used. Every figure carries a source flag:

| Flag | Meaning |
|---|---|
| **[V]** | Vendor-official doc |
| **[L]** | Live API query on 6 Dec 2026 |
| **[3P]** | Third-party aggregator, blog or community thread |
| **[U]** | Unverified: inferred, from background knowledge, or sources conflict |

Benchmark scores carry their own flags:

| Flag | Meaning |
|---|---|
| **[SR]** | Self-reported by the vendor |
| **[IND]** | Independent run, such as Artificial Analysis or a verified OSWorld run |

The most important general caveat is that Google, NVIDIA, Groq and Z.ai do not publish free-tier RPM/RPD numbers for most text models. The real limits appear only in each account's console. Google states that limits are "not guaranteed" and apply per project, not per key ([Gemini rate limits](https://aistudio.google.com/docs/rate-limits)). NVIDIA staff say the old credit system was replaced by unpublished per-model rate limits ([Aliteq](https://aliteq.com/nvidia-build-free-hosted-models)). Your router should therefore read `x-ratelimit-*` and `retry-after` headers rather than hard-code quotas. It should also re-pull each provider's `/v1/models` at start-up, because catalogs are churning fast. NVIDIA's free catalog fell from **80 model IDs on 3 October to 32 on 6 December** ([NVIDIA live /v1/models](https://integrate.api.nvidia.com/v1/models)).

## Four backbone providers and a long tail of recurring free quotas

### Google AI Studio is the deepest free pool but trains on your data

Google's pricing page lists these as "Free of charge" [V]:

| Type | Model IDs |
|---|---|
| Text | `gemini-4-hydrogen`, `gemini-3.8-flash`, `gemini-3.6-flash`, `gemini-3-flash-preview`, `gemini-3.5-flash-lite`, `gemini-3.1-flash-lite`, `gemini-2.5-flash-lite` |
| Gemma (free-only, no paid tier) | `gemma-4-31b-it`, `gemma-4-26b-a4b-it` |
| Embeddings | `gemini-embedding-2` (multimodal), `gemini-embedding-001` |
| TTS | `gemini-3.8-flash-tts`, `gemini-3.8-flash-lite-tts`, and others |
| Transcription | `gemini-3.5-transcribe` |
| Live and translate | Live API and translate models |

Every free model is marked "used to improve our products" ([Gemini pricing](https://aistudio.google.com/docs/pricing)). The following are paid-only:

| Paid-only item | Detail |
|---|---|
| Pro-class models | `gemini-4-carbon`, `-neon`, `-argon`, `gemini-3.1-pro-preview` |
| Media generation | All image and video generation |
| Computer use | The Computer Use tool. The only computer-use model ID, `gemini-2.5-computer-use-preview-10-2025`, is shut down ([Gemini models](https://aistudio.google.com/docs/models)). |

Note one conflict: some 2026 blogs dispute whether Hydrogen is free ([freeinference.dev](https://freeinference.dev/providers/google-ai-studio--gemini-api/)). The official pricing page says it is, and that page wins.

The OpenAI-compatible base URL is `https://generativelanguage.googleapis.com/v1beta/openai/` [V]. It supports `tools`/`tool_choice`, base64 image input, `reasoning_effort`, structured output, streaming and `/embeddings`. Parallel tool calls are undocumented. Thinking cannot be disabled on Gemini 3 or 4 models; only `gemini-2.5-flash-lite` accepts `reasoning_effort: none` ([Gemini OpenAI compat](https://aistudio.google.com/docs/openai)). Gemini 4 models have a **1M-token context** [V]. Context windows for 3.x Flash, Flash-Lite and Gemma 4 were not stated on the pages fetched. Artificial Analysis lists Gemma 4 26B at 256K ([AA leaderboard](https://artificialanalysis.ai/leaderboards/models)).

Free RPM/RPD figures are unpublished. Third-party estimates range from about 10 RPM / 1,500 RPD down to 5 RPM / 20 RPD on Flash, and 3,000 RPD for Gemma 4. All are [3P/U] ([Klymentiev](https://klymentiev.com/blog/gemini-api-free-tier); [agentdeals](https://agentdeals.dev/gemini-api-pricing-2026); [gemma4-ai.com](https://gemma4-ai.com/blog/gemma4-free-api-limits)).

### NVIDIA NIM hosts the strongest free open model but is prototyping-only

The live NIM catalog at `https://integrate.api.nvidia.com/v1` includes these chat models [L]:

| Model ID | Notes |
|---|---|
| `moonshotai/kimi-k3.1-pro` | API metadata confirms 1,048,576 context, tools, vision and thinking |
| `z-ai/glm-5.3-flash` | |
| `minimaxai/minimax-m3.1-flash` | |
| `mistralai/mistral-large-4-1t-a52b` | |
| `nvidia/nemotron-3-ultra-550b-a55b` | |
| `nvidia/nemotron-3.5-super-vl-120b-a12b` | |
| `nvidia/nemotron-3.5-lightning-30b-a3b` | |
| `nvidia/nemotron-3-nano-omni-30b-a3b-reasoning` | |
| `stepfun-ai/step-5-preview` | |
| `thinkingmachines/inkling-2-small` | |
| `poolside/laguna-xs-2.1` | Coding model |
| `google/gemma-3-12b-it`, `google/gemma-3-4b-it` | |

It also lists six text embedders (including `nvidia/nemotron-3.5-embed-8b`), two multimodal embedders, three guard models and `fastino/gliner2-pii`. Only Kimi's capabilities are confirmed by API metadata. Tool and vision support for every other NIM model is [U] ([NVIDIA live /v1/models](https://integrate.api.nvidia.com/v1/models)). **No DeepSeek, Qwen, Llama chat or gpt-oss models remain on NIM**, so older configs that reference them will 404.

The commonly cited 40 RPM limit is community-reported [3P] ([NVIDIA forums](https://forums.developer.nvidia.com/t/request-to-increase-nvidia-nim-api-rate-limit-from-40-rpm-to-200rpm/379705)). Use is limited to "internal testing and evaluation purposes, not in production". The terms let NVIDIA collect content to improve its models ([Aliteq](https://aliteq.com/nvidia-build-free-hosted-models)). One aggregator claims NIM is now a one-time credit. That conflicts with the NVIDIA staff statement and is [U] ([FreeLLMAPIHub](https://freellmapihub.com/p/nvidia-nim)).

### Groq is fast but its token caps make it useless for big prompts

Groq's free table lists these models, all with a **131,072-token context** [V]:

| Model ID | Notes |
|---|---|
| `openai/gpt-oss-120b`, `openai/gpt-oss-20b` | Tools, no parallel calls. Built-in browser search and code execution. |
| `qwen/qwen3.8-27b` | Parallel tools. Up to 3 images per request, each counted as 2,048 tokens. Max output 16,384. |
| `openai/gpt-oss-safeguard-20b` | Safety classifier |
| `meta-llama/llama-prompt-guard-2-22m`, `-86m` | Prompt-injection detection |
| `whisper-large-v3`, `whisper-large-v3-turbo` | Speech-to-text |
| `canopylabs/orpheus-v1-english`, `canopylabs/orpheus-arabic-saudi` | TTS |

Sources: [Groq models](https://console.groq.com/docs/models), [Groq tool use](https://console.groq.com/docs/tool-use), [Groq vision](https://console.groq.com/docs/vision).

Today's chat limits are **30 RPM, 1K RPD, 8K TPM and 200K TPD** per model, per organization [V]. A third-party summary of a Groq email reports that from **14 December every free model gets 10 RPM and 100 RPD**, with token caps unchanged [3P] ([Klymentiev](https://klymentiev.com/blog/groq-pricing)). The 8K tokens-per-minute cap matters more than the request caps: one prompt carrying a few source files exhausts a minute's budget. That rules Groq out for repo reading and long documents.

Llama 3.x, Llama 4, Kimi K2 and the compound systems are gone from the free table. `minimaxai/minimax-m2.7` and `meta-models/muse-spark-open` appear on the models page but not in the rate-limit table, so treat them as paid or gated [U].

### Cloudflare's shared neuron budget favours small models

Every Cloudflare account gets **10,000 neurons/day free**, shared across all models [V] ([CF pricing](https://developers.cloudflare.com/workers-ai/platform/pricing/)). The base URL is `https://api.cloudflare.com/client/v4/accounts/{account_id}/ai/v1` [V]. Setting `options.rejectIfBusy` makes busy requests fail fast instead of queueing, which suits a router ([CF OpenAI compat](https://developers.cloudflare.com/workers-ai/configuration/open-ai-compatibility/)). Requests/day below is a [U] calculation, assuming 1,000 input and 500 output tokens per request:

| Model | Notes | Est. requests/day |
|---|---|---|
| `@cf/ibm-granite/granite-4.0-h-micro` | Function calling | ~1,500 |
| `@cf/qwen/qwen3-30b-a3b-fp8` | | ~500 |
| `@cf/zai-org/glm-4.7-flash` | 131K context, multi-turn tool calling | ~420 |
| `@cf/openai/gpt-oss-20b` | | ~315 |
| `@cf/mistralai/mistral-small-3.1-24b-instruct` | Vision, 128K context | ~175 |
| `@cf/meta/llama-4-scout-17b-16e-instruct` | Image input | ~160 |
| `@cf/openai/gpt-oss-120b` | | ~150 |
| `@cf/qwen/qwen3.8-27b` | Vision, agentic | ~54 |

DeepSeek V4.x, GLM-5.x and Kimi K2.6/K2.7 on Cloudflare need paid billing. The free embeddings are cheap: `@cf/google/embeddinggemma-2` comes to roughly **65M tokens/day**, and `@cf/baai/bge-m3` to about 9.3M. The exact error returned when neurons run out was not verified. Cloudflare's data policy was not checked in 2026 [U].

### The smaller recurring sources, ranked by usefulness

| Provider | Base URL | Free limit | Models (exact IDs) | Tools / vision | Data caveat |
|---|---|---|---|---|---|
| **OVHcloud anonymous** | `https://oai.endpoints.kepler.ai.cloud.ovh.net/v1`, no key | **2 RPM per IP per model** [V]; 2 MB payload (10 MB for VLMs) | `Qwen3.8-27B` (262K), `DeepSeek-V4.1-Flash-1017` (1,048,576), `Qwen3.5-397B-A17B` (262K), `gpt-oss-120b`, `gpt-oss-20b`, `gemma-4-26b-a4b`, `Mistral-Small-3.2-24B-Instruct-2506`, `Meta-Llama-3_3-70B-Instruct`, `qwen3-vl-30b-a3b`, `Qwen2.5-VL-72B-Instruct`, `laguna-xs-2.1`, `Qwen3-Embedding-8B`, `bge-m3`, `whisper-large-v3`, `nvr-tts-*`, `Qwen3Guard-Gen-8B` [L] | Tools are a platform feature; per-model support is [U]. Vision on the Qwen VL / 3.8 / 3.5 models. | "Not stored or shared", EU-hosted [V] |
| **Z.ai** | `https://api.z.ai/api/paas/v4` | Free status [V]; ~1 concurrent request, ~1 req/s, ~1,000 req/day [3P] | `glm-4.7-flash` (128K or 200K, sources conflict), `glm-4.5-flash` (retiring), `glm-4.6v-flash` (vision) | Tools unconfirmed | Not checked. `glm-5.3-flash` is **paid** on Z.ai intl ([Z.ai pricing](https://docs.z.ai/guides/overview/pricing)) |
| **Cohere trial** | `https://api.cohere.ai/compatibility/v1` | **1,000 calls/month**, all endpoints; chat 20/min, embed 2,000 inputs/min [V] | `command-a-03-2025` (256K, tools), `command-a-plus-05-2026` (128K, vision, agentic), `command-a-reasoning-08-2025`, `north-mini-code-1.0` (256K, agentic coding), `embed-v5.0-pro`, `embed-v4.0`, `rerank-v5.0-pro`, `cohere-transcribe-03-2026` | Tools yes, **no `parallel_tool_calls`** | Non-commercial [3P]. Over-limit message is "Trial keys are throttled". |
| **SambaNova** | `https://api.sambanova.ai/v1` [U] | **20 RPM, 20 RPD, 200K TPD per model** without a card [V] | `gpt-oss-120b` (128K), `gemma-4-31B-it` (128K, vision) | Not stated | Preview models only. A community thread reports a daily limit that failed to reset (402) |
| **AxForge** | `https://api.axforge.ai/v1` | 3M tokens / 30 days [3P] | `qwen3.8-27b`, `qwen3.8-flash-next`, `glm-5.3-flash`, `mimo-v2.6-flash` | All text+vision | Claims no storage or training; card check, no charge |
| **Runcrate** | `https://api.runcrate.ai/v1` | Weekly allowance per GitHub account at least 30 days old; amount unstated [3P] | `deepseek-ai/DeepSeek-V4.1-Flash`, `zai-org/GLM-5.3`, `zai-org/GLM-5.3-Flash`, `Qwen/Qwen3.8-Flash`, `openai/gpt-oss-120b` | Vision on DeepSeek and GLM-Flash | Not stated |
| **Gonka Broker** | `https://proxy.gonkabroker.com/v1` | ~1M tokens/month [3P]; non-VoIP SMS | `MiniMaxAI/MiniMax-M2.7`, `deepseek-ai/DeepSeek-V4-Flash-0731`, `zai-org/GLM-5.3-Flash`, `BAAI/bge-m3` | Untested | Decentralized network |
| **Kilo Gateway** | `https://api.kilo.ai/api/gateway` (a second source gives `https://ai-gateway.kilo.ai/api/v1`) | Keyless, **200 req/hr per IP** [3P] | `nvidia/nemotron-3-ultra-550b-a55b:free`, `nvidia/nemotron-3.5-super-vl:free`, `nvidia/nemotron-3.5-lightning:free`, `kilo-auto/free`; the set rotates | Vision on super-vl and nano-omni | Auto-router may send prompts to providers that log |
| **Vercel AI Gateway** | `https://ai-gateway.vercel.sh` (`/v1` path [U]) | $5 per 30 days on `freeTier=true` models [V]; renewal disputed [3P] | Subset, not retrieved | — | No zero-data-retention on free credits |
| **Inferbase** | not in sources | 5,000 req/month + $0.50/day [3P] | GPT-OSS 120B, DeepSeek V4 Flash, Kimi K2.7 Code | — | — |
| **Pollinations anonymous** | `https://text.pollinations.ai/openai` | 100 replies/day, 45 s spacing, 1,500-token replies; **402 when exhausted** [3P] | "GPT-6 Luna" | Not documented | Not documented |

Sources for the table: [OVH capabilities](https://docs.ovhcloud.com/en/guides/public-cloud/ai-machine-learning/ai-endpoints-capabilities.md), [OVH /v1/models](https://oai.endpoints.kepler.ai.cloud.ovh.net/v1/models), [free-llm.com Z.AI](https://free-llm.com/api/z-ai), [Cohere rate limits](https://docs.cohere.com/docs/rate-limits), [Cohere compat](https://docs.cohere.com/docs/compatibility-api), [Cohere models](https://docs.cohere.com/docs/models), [SambaNova rate limits](https://docs.sambanova.ai/docs/en/models/rate-limits.md), [mnfst/awesome-free-llm-apis](https://github.com/mnfst/awesome-free-llm-apis), [Vercel pricing](https://vercel.com/docs/ai-gateway/pricing), [Vercel community](https://community.vercel.com/t/ai-gateway-5-monthly-free-credit-not-renewed/51695), [free-llm.com Nov 2026](https://free-llm.com/guides/free-llm-apis-november-2026-what-changed), [Pollinations APIDOCS](https://raw.githubusercontent.com/pollinations/pollinations/master/APIDOCS.md), [SambaNova community](https://community.sambanova.ai/t/the-daily-limit-is-not-resetting-after-24-hours/1704).

Several more free sources exist but are too weak or narrow to rely on:

| Provider | Offer | Problem |
|---|---|---|
| Aion Labs (`https://api.aionlabs.ai/v1`) | 15 RPM, 20K tokens/day | Built for roleplay |
| Inpherio | 100 calls/day | Models of 2B parameters and below |
| OpenTyphoon | Typhoon 2.5 at 200 RPM | Thai/English only |
| Agnes AI | ~30 RPM | [3P] only |
| Novita | Apodex 1.1 Mini at $0 | Single small model |

Some free models cannot be called from your own router at all. OpenCode Zen's free models state that **"Other clients can't use them"**, and Cline's free model is tied to Cline ([OpenCode Zen docs](https://opencode.ai/docs/zen/)). FreeInference (Harvard, Anthropic-compatible) and Zro (a daily allowance on GLM-5.3 Flash and DeepSeek V4.1 Flash, with a Claude Code launcher) are real, but no base URL or limits were found for either [3P]. ModelScope, SiliconFlow's free models and iFlytek Spark Lite require Chinese real-name verification, which makes them effectively unusable from outside China ([mnfst list](https://github.com/mnfst/awesome-free-llm-apis)).

## One-time trial credits are small and mostly card-gated

None of these renews. Use them to evaluate a model, or as a last-resort tier that will die.

| Provider | Grant | Conditions | Useful models | Exhaustion signal / caveat |
|---|---|---|---|---|
| Alibaba Model Studio (intl) | ~1M tokens **per eligible model and per snapshot**, 90 days [V] | Singapore region only; account info required | `qwen3.8-max`, likely `qwen3.8-flash` and `qwen3.8-27b` [3P]. `qwen3.8-max-0902` lost its quota on 15 Nov. | Enable "Free Quota Only", which makes exhaustion return **HTTP 403 `AllocationQuota.FreeTierOnly`**. Without it, usage past the quota is billed. Base URL `https://dashscope-intl.aliyuncs.com/compatible-mode/v1` [U] |
| Cerebras | $5, expires 30 days after activation [V] | Payment method required | `gpt-oss-120b` (5 RPM, 1M TPD, 65K context on trial), `qwen-3.8-27b` (300 RPM, no daily cap, 64K, vision) | Base URL `https://api.cerebras.ai/v1` [U] |
| Scaleway | 1M tokens + 60 audio minutes [V]; whether it recurs is unknown | Card required for real-time use | `qwen3.8-27b` (256K, parallel tools, vision), `deepseek-v4.1-flash-1017` (256K, tools, vision), `glm-5.3` (256K, tools), `qwen3-embedding-8b` | `https://api.scaleway.ai/v1`. End-of-life model IDs are **silently re-routed** to successors. Paris-hosted. |
| SambaNova | $5, 30 days [V, search snippet] | — | Adds `MiniMax-M3.1-Flash` and `GLM-5.3` (1M context) [U] | — |
| Nebius Token Factory | Builder program $25 + $25 [V]; signup credit unspecified | Card mandatory | Kimi K3.1 Pro, GLM-5.3, DeepSeek V4.x, Qwen3.8-27B, all with 1M context and tools | **529 "System is overloaded"**. Stores prompts for speculative decoding unless zero data retention is enabled. |
| OVHcloud Public Cloud | Up to $200 [3P] | Public Cloud account with card | Same catalog at 400 RPM | — |
| Regolo.ai | 30 days × 1M tokens/day [3P] | No card; EU, zero retention | Not listed | — |
| Hyperbolic | $1 after phone verification [3P] | — | — | `api.hyperbolic.ai/inference/v1` |
| SiliconFlow intl | $1 [V] | — | — | — |
| Novita | $10 per referral [U] | — | — | — |
| Moonshot, MiniMax, Baidu Qianfan, Doubao, iFlytek | ¥15 vouchers, 0.5–1M tokens per model [3P, conflicting] | China platforms, real-name verification | — | Not usable internationally |

Sources: [Alibaba new free quota](https://www.alibabacloud.com/help/en/model-studio/new-free-quota), [Cerebras pricing](https://www.cerebras.ai/pricing), [Cerebras rate limits](https://inference-docs.cerebras.ai/support/rate-limits), [Scaleway FAQ](https://www.scaleway.com/en/docs/generative-apis/faq.md), [Scaleway supported models](https://github.com/scaleway/docs-content/blob/main/pages/generative-apis/model-capabilities/supported-models.mdx), [Nebius billing](https://docs.tokenfactory.nebius.com/other-capabilities/billing-new.md), [Nebius rate limits](https://docs.tokenfactory.nebius.com/ai-models-inference/rate-limits.md), [SiliconFlow pricing](https://www.siliconflow.com/pricing), [china-llm.com](https://china-llm.com/blog/chinese-llm-api-free-tiers).

## No longer free in 2026: drop these from your config

The advice the reader received earlier was largely accurate for 2024–25 and is now wrong. The table lists what changed and what each provider returns if you still call it.

| Provider / offer | Status in Dec 2026 | What you will see | Source |
|---|---|---|---|
| **Mistral La Plateforme** (Experiment tier) | Free plan covers Vibe/Studio only, **no API** | `GET /v1/models` returns 200, but completions return **402** `billing_no_api_budget_configured` (code 2314) | [Mistral tiers](https://docs.mistral.ai/deployment/ai-studio/tier); [GitHub issue](https://github.com/EPF-MDE/MATHutrice/issues/105) |
| **GitHub Models** | **Fully retired 30 Jul 2026**, including for existing users | `models.github.ai` and `models.inference.ai.azure.com` are gone | [GitHub changelog](https://github.blog/changelog/2026-07-30-github-models-is-now-retired/) |
| **Chutes** | "We do not offer a free tier"; pay-as-you-go only | — | [Chutes pricing](https://chutes.ai/pricing) |
| **Together AI** | No free trials; $25–50 credit claims are stale | — | [pricepertoken](https://pricepertoken.com/free-ai-api) |
| **Cerebras** recurring 1M tokens/day | Ended ~21 Jul 2026; replaced by the $5 card-gated trial | — | [Cerebras pricing](https://www.cerebras.ai/pricing) |
| **Hugging Face** Inference Providers | Free users get **no** monthly credit; 0 of 102 router models are flagged `is_free` | — | [HF pricing](https://huggingface.co/docs/inference-providers/pricing) |
| **Ollama Cloud** | Pay-as-you-go; last free model went paid 21 Nov | — | [Ollama pricing](https://ollama.com/pricing) |
| **LLM7.io** | Prepaid balance since 19 Nov | Keyless `turbo` models answered keyless requests on 19 Nov, but free access is undocumented | [free-llm.com](https://free-llm.com/guides/free-llm-apis-november-2026-what-changed) |
| **AI21** Jamba API | Sunset 9 Aug 2026 | — | same |
| **Reka** | $10/month credit delisted Aug 2026 | — | [awesome-free-ai-coding](https://awesome.ecosyste.ms/lists/mvalentsev%2Fawesome-free-ai-coding) |
| **DeepInfra, Nebius, Nscale, Onomeo** | Card or prepayment required | — | [free-llm.com](https://free-llm.com/guides/free-llm-apis-november-2026-what-changed) |
| **xAI** "$25/month" credits | Stale; treat as paid | — | [xAI docs](https://docs.grok.com/docs/models) |
| **DeepSeek, Moonshot, MiniMax** first-party | No confirmed international free credit | — | [DeepSeek pricing](https://api-docs.deepseek.com/quick_start/pricing) |
| **Alibaba** open-ended Qwen free tier | Ended ~15 Apr 2026 [3P]; now the 90-day trial only | — | [freellmapi](https://freellmapi.net/) |
| **Gemini** Pro models / computer use / 2.5 Pro and Flash | Pro paid since Apr 2026; computer use not on free; 2.5 Pro/Flash deprecated 1 Dec with routing | — | [Gemini pricing](https://aistudio.google.com/docs/pricing) |
| **Groq** Llama 3.1 8B / 3.3 70B / Llama 4 / Kimi K2 / compound | Removed from free; Llama stopped 16 Aug [3P] | — | [Klymentiev](https://klymentiev.com/blog/groq-pricing) |
| **NVIDIA NIM** DeepSeek / Qwen / Llama chat / gpt-oss | Pruned from catalog between Oct and Dec | 404 | [NVIDIA live](https://integrate.api.nvidia.com/v1/models) |
| **SambaNova** DeepSeek / Llama / Qwen | Not in current catalog. pricepertoken still lists DeepSeek-V3.1 and Llama 3.3 free; the official docs win. | — | [SambaCloud models](https://docs.sambanova.ai/docs/en/models/sambacloud-models.md) |
| **Scaleway** GLM-5.2 free period | Ended 16 Nov | — | [free-llm.com](https://free-llm.com/guides/free-llm-apis-november-2026-what-changed) |
| **Cloudflare** DeepSeek V4, GLM-5.x, Kimi K2.6/2.7 | Paid billing required | — | [CF pricing](https://developers.cloudflare.com/workers-ai/platform/pricing/) |

## Ranking by function: a few models cover most categories

### What the benchmarks support

Most benchmark numbers in circulation are self-reported. SWE-bench Verified is saturated at 78–82% and no longer separates models. On mutated tasks, scores fall 10–25 points, which suggests contamination ([AgentsPulse](https://agentspulse.github.io/tutorials/best-open-weight-models/)). The rankings below therefore weight the independent Artificial Analysis Intelligence Index, the OSWorld-Verified board, and agentic benchmarks such as Terminal-Bench. The table covers only models with a free route.

| Model | Free route | AA Index v5 [IND] | Agentic / coding signal | OSWorld-Verified | Speed |
|---|---|---|---|---|---|
| Gemini 4 Hydrogen | Google | **54** | Google positions it for "everyday coding and agentic" work | — | — |
| Kimi K3.1 Pro | NVIDIA NIM | **47** (top open-weight) | Terminal-Bench 4.1 68.2 [SR]; AutomationBench-AA 73.3 [IND] | OSWorld v2.1 79.6 [SR] | **31 tok/s (slow)** |
| DeepSeek V4.1 Flash 1017 | OVH anon, Runcrate; trial on Scaleway | 32 | MaxxBench 77.0 → 59.0 mutated [3P] | — | 184 tok/s |
| GLM-5.3 / GLM-5.3 Flash | Runcrate (full); NIM, AxForge, Gonka (Flash) | — | DeepSWE 69.5 [SR]; MaxxBench Flash 63.4 → 55.1 | — | — |
| Qwen3.8-27B | Groq, OVH anon, AxForge, Cloudflare | — | — | **84.3%** [SR] | — |
| Gemini 3.6 Flash | Google | — | — | **83%** (BenchLM) | — |
| MiMo-V2.6-Flash | AxForge | — | — | 80.8% (BenchLM) | — |
| Gemini 3.5 Flash-Lite | Google | — | — | 74% (BenchLM) | — |
| Mistral Large 4 | NIM | 26 | — | — | 103 tok/s |
| Nemotron 3.5 Super VL | NIM, Kilo | 14 | — | — | 316 tok/s |
| gpt-oss-120b, Gemma 4 26B | Groq, OVH, CF, SambaNova, Google | 4 each | Absent from SWE and OSWorld leaders | — | — |

Sources: [AA leaderboard](https://artificialanalysis.ai/leaderboards/models), [AA open-source](https://artificialanalysis.ai/models/open-source), [DigitalApplied](https://www.digitalapplied.com/blog/minimax-m4-vs-kimi-k3-1-pro-vs-amazon-ergo-vs-glm-5-4), [BenchLM OSWorld-Verified](https://benchlm.ai/benchmarks/osworld-verified), [llm-stats OSWorld](https://llm-stats.com/benchmarks/osworld-verified).

The low AA scores of gpt-oss and Gemma 4 come from an index that compresses the lower end. Their weakness at agentic tool use is an inference from their absence on the coding and computer-use leaderboards, not a measured tool-call failure rate [U].

### (1) Agentic coding and repo editing

This category needs reliable tool calls, a large context, and a tokens-per-minute budget that can absorb file contents. **Gemini 4 Hydrogen** leads on independent intelligence scores and has 1M context, but its free RPD is unknown and it always thinks. **Kimi K3.1 Pro** on NIM is the strongest open model and the only NIM model with confirmed tools. Its 31 tok/s speed makes long edit loops slow. Next come **Gemini 3.8 Flash** and the DeepSeek V4.1 Flash / GLM-5.3 tier on Runcrate and OVH. Groq's Qwen3.8-27B has parallel tools, but its 8K TPM cap means it can only take small-context turns.

For proprietary code, keep in mind that Google and NVIDIA may train on what you send. OVH anonymous and AxForge are the privacy-preserving legs, and Claude Code Pro remains the right tool for sensitive repos.

### (2) Browser and computer-use control

Google offers no free computer-use tool, so you must drive a browser harness with screenshots plus your own tool schema. **Gemini 3.6 Flash** (83% OSWorld-Verified) and **Qwen3.8-27B** (84.3% [SR]) are the best-evidenced free vision+tool models. Both have practical limits: Gemini's OpenAI-compatible endpoint accepts only base64 images, and Groq counts every screenshot as 2,048 tokens against an 8K TPM budget, which allows about three screenshots per minute. Kimi K3.1 Pro (vision and tools confirmed) and Gemini 4 Hydrogen (strongest generalist, no OSWorld number) follow. AxForge's `mimo-v2.6-flash` (80.8%) and OVH's Qwen3.8-27B are the slow but private fallbacks.

### (3) General reasoning and planning

The ranking follows the AA index: Hydrogen, then Kimi K3.1 Pro, then Gemini 3.8 Flash, then DeepSeek V4.1 Flash and GLM-5.3. MiniMax M3.1 Flash, Mistral Large 4 and Nemotron 3 Ultra on NIM come next. gpt-oss-120b on Groq is fast but scores lowest on the index.

### (4) Fast bulk text

Pick on throughput and quota, not intelligence:

| Model | Why |
|---|---|
| `gemini-2.5-flash-lite` | The only Gemini model whose thinking can be turned off |
| `gemini-3.5-flash-lite`, `gemini-3.1-flash-lite` | Cheap, fast Flash-Lite tier |
| Gemma 4 on Google | Possibly the most generous RPD [U] |
| Groq gpt-oss-20b / 120b | 200K TPD |
| Cloudflare `granite-4.0-h-micro` and `llama-3.1-8b-instruct-fp8-fast` | Hundreds to ~1,500 requests/day |
| NIM `nemotron-3.5-lightning-30b-a3b` | Fast small model |

### (5) Long-context document reading

Only these free routes carry ~1M tokens:

| Route | Context | Constraint |
|---|---|---|
| Gemini 4 Hydrogen | 1M | Unpublished daily limit |
| Kimi K3.1 Pro on NIM | 1,048,576 | Slow |
| OVH `DeepSeek-V4.1-Flash-1017` | 1,048,576 | The 2 MB anonymous payload limit caps real prompts well below 1M [U], at 2 RPM |

Cohere's `command-a-03-2025` (256K) and OVH's Qwen3.8-27B (262K) are the 256K tier. Groq (8K TPM), Cerebras (65K on trial) and Z.ai (128K) are unsuitable. Gemini 3.x Flash context was not stated on the pages fetched, so verify it before ranking it here.

### (6) Embeddings

Embedding fallback is different from chat fallback. **Vectors from different models are not interchangeable**, so a router must never fail over to a different embedding model for an existing index. Pick one model and give it fallbacks that serve the *same* weights:

| Model | Same weights available on | Notes |
|---|---|---|
| `bge-m3` | Cloudflare, OVH anonymous, Gonka | Most fallback routes |
| `Qwen3-Embedding-8B` | OVH anonymous, Scaleway trial | MTEB English v2 75.23, near the top of the open board ([presenc.ai](https://presenc.ai/research/best-open-weight-embedding-models-2026)) |
| `gemini-embedding-001` | Google only | Simplest high-quality choice, but no fallback route |
| `embeddinggemma-2` | Cloudflare | ~65M tokens/day |
| Cohere `embed-v5.0` | Cohere | 1,000 calls/month cap; **`rerank-v5.0-pro`** is the only free reranker found |

### (7) Speech, TTS, guard and other models

| Function | Free routes |
|---|---|
| Speech-to-text | Groq Whisper (20 RPM, 2K RPD, 28,800 audio-seconds/day officially; a third party reports 2 hours/day after 14 Dec); Cloudflare Whisper (~240 min/day); OVH anonymous Whisper; Gemini `gemini-3.5-transcribe`; Cohere transcribe |
| Text-to-speech | Gemini `gemini-3.8-flash-tts` and siblings; Cloudflare `melotts` (~537 min/day) and Deepgram Aura; Groq Orpheus (100 RPD); OVH `nvr-tts-*` |
| Guard and safety | Groq Prompt Guard 2 (14.4K RPD) and `gpt-oss-safeguard-20b`; Cloudflare `llama-guard-3-8b`; NIM `nemotron-3.5-content-safety`, `llama-3.1-nemotron-safety-guard-8b-v3`, `llama-3.1-nemoguard-8b-topic-control`, `gliner2-pii`; OVH `Qwen3Guard-Gen-8B` / `-0.6B` |
| Real-time voice | Gemini Live models (`gemini-4-live`: 65K TPM, image input) |

### Consolidated ranked fallback chains

| Rank | 1 Coding | 2 Computer use | 3 Reasoning | 4 Bulk | 5 Long context |
|---|---|---|---|---|---|
| 1 | google `gemini-4-hydrogen` | google `gemini-3.6-flash` | google `gemini-4-hydrogen` | google `gemini-2.5-flash-lite` | google `gemini-4-hydrogen` |
| 2 | nvidia `moonshotai/kimi-k3.1-pro` | google `gemini-4-hydrogen` | nvidia `moonshotai/kimi-k3.1-pro` | google `gemini-3.5-flash-lite` | nvidia `moonshotai/kimi-k3.1-pro` |
| 3 | google `gemini-3.8-flash` | nvidia `moonshotai/kimi-k3.1-pro` | google `gemini-3.8-flash` | google `gemma-4-26b-a4b-it` | ovh `DeepSeek-V4.1-Flash-1017` |
| 4 | runcrate `deepseek-ai/DeepSeek-V4.1-Flash` | groq `qwen/qwen3.8-27b` | runcrate `zai-org/GLM-5.3` | groq `openai/gpt-oss-20b` | google `gemini-3.8-flash` [U ctx] |
| 5 | runcrate `zai-org/GLM-5.3` | axforge `qwen3.8-27b` | runcrate `deepseek-ai/DeepSeek-V4.1-Flash` | groq `openai/gpt-oss-120b` | cohere `command-a-03-2025` |
| 6 | nvidia `z-ai/glm-5.3-flash` | axforge `mimo-v2.6-flash` | nvidia `minimaxai/minimax-m3.1-flash` | nvidia `nvidia/nemotron-3.5-lightning-30b-a3b` | ovh `Qwen3.8-27B` |
| 7 | nvidia `minimaxai/minimax-m3.1-flash` | google `gemini-3.8-flash` | nvidia `mistralai/mistral-large-4-1t-a52b` | cloudflare `@cf/meta/llama-3.1-8b-instruct-fp8-fast` | google `gemma-4-31b-it` |
| 8 | axforge `glm-5.3-flash` | google `gemini-3.5-flash-lite` | ovh `DeepSeek-V4.1-Flash-1017` | cloudflare `@cf/ibm-granite/granite-4.0-h-micro` | — |
| 9 | ovh `DeepSeek-V4.1-Flash-1017` | ovh `Qwen3.8-27B` | nvidia `nvidia/nemotron-3-ultra-550b-a55b` | ovh `gpt-oss-20b` | — |
| 10 | groq `qwen/qwen3.8-27b` (small turns) | nvidia `nvidia/nemotron-3.5-super-vl-120b-a12b` | groq `openai/gpt-oss-120b` | kilo `nvidia/nemotron-3.5-lightning:free` | — |
| 11 | zai `glm-4.7-flash` | zai `glm-4.6v-flash` | zai `glm-4.7-flash` | — | — |
| 12 | cloudflare `@cf/zai-org/glm-4.7-flash` | cloudflare `@cf/meta/llama-4-scout-17b-16e-instruct` | sambanova `gpt-oss-120b` | — | — |
| 13 | groq `openai/gpt-oss-120b` | cohere `command-a-plus-05-2026` | cohere `command-a-reasoning-08-2025` | — | — |

## Router mechanics: fail over on 402, 403, 404 and 529 too

The exhaustion signals differ by provider:

| Status | Who sends it | Meaning |
|---|---|---|
| 429 | Groq, Google, NVIDIA, OVH, Vercel, Nebius, Cloudflare (rate) | Rate or quota hit. Honour `retry-after`. |
| **402** | Mistral (no API budget), Pollinations (daily cap), SambaNova (daily cap, per community report) | Quota or billing exhausted. Skip until the next day. |
| **403** | Alibaba `AllocationQuota.FreeTierOnly` | Free quota gone. Disable until reset; it never resets for a trial. |
| 404 | NVIDIA (pruned models), any provider with rotated IDs | Model removed. Drop it from the chain and re-pull `/v1/models`. |
| **529** | Nebius ("System is overloaded") | Shared capacity full. The vendor recommends falling back to another model. |
| Throttle message | Cohere ("Trial keys are throttled") | Monthly cap hit. Disable until the 1st. |
| 200 with a different model | Scaleway end-of-life IDs, Gemini deprecated IDs | Silent re-route. Check the `model` field in the response. |

Sources: [Groq rate limits](https://console.groq.com/docs/rate-limits.md), [Alibaba quota](https://www.alibabacloud.com/help/en/model-studio/new-free-quota), [Nebius rate limits](https://docs.tokenfactory.nebius.com/ai-models-inference/rate-limits.md), [Pollinations](https://raw.githubusercontent.com/pollinations/pollinations/master/APIDOCS.md), [Mistral tiers](https://docs.mistral.ai/deployment/ai-studio/tier).

Four structural rules matter as much as the status codes:

- **Know where each quota is counted.** Google counts per project, so extra keys in one project add nothing. Groq counts per organization. OVH and Kilo count per IP.
- **Serialize calls to Z.ai.** Concurrency there is 1.
- **Pre-check prompt size against Groq.** Skip Groq when the prompt exceeds about 6K tokens instead of letting it 429.
- **Treat "daily cooldown" separately from "back off for seconds".** A 402 should park a model until the provider's reset time. Google resets at midnight Pacific; Pollinations resets at 00:00 UTC.

### models.yaml starting point

```yaml
# Free LLM fallback router config - state as of 2026-12-06. Re-verify monthly.
# fail_over_on: statuses that move to the next entry; cooldown: how long to park the model.
defaults:
  fail_over_on: [402, 403, 404, 408, 429, 500, 502, 503, 504, 529]
  cooldown:
    "429": retry_after_or_60s
    "402": until_daily_reset
    "403": until_manual_reenable
    "404": remove_until_catalog_refresh
    "529": 120s
  check_response_model_field: true   # catches silent re-routes (Scaleway, Gemini deprecations)

providers:
  google:     {base_url: "https://generativelanguage.googleapis.com/v1beta/openai/", key_env: GEMINI_API_KEY, data: "trains on free tier", reset: "00:00 America/Los_Angeles"}
  nvidia:     {base_url: "https://integrate.api.nvidia.com/v1", key_env: NVIDIA_API_KEY, data: "may train; non-production", rpm_hint: 40}
  groq:       {base_url: "https://api.groq.com/openai/v1", key_env: GROQ_API_KEY, rpm_hint: 10, rpd_hint: 100, tpm: 8000, max_prompt_tokens: 6000}
  cloudflare: {base_url: "https://api.cloudflare.com/client/v4/accounts/${CF_ACCOUNT_ID}/ai/v1", key_env: CF_API_TOKEN, daily_neurons: 10000, extra_body: {options: {rejectIfBusy: true}}}
  ovh:        {base_url: "https://oai.endpoints.kepler.ai.cloud.ovh.net/v1", key_env: null, rpm_hint: 2, max_payload_mb: 2, data: "not stored, EU"}
  zai:        {base_url: "https://api.z.ai/api/paas/v4", key_env: ZAI_API_KEY, max_concurrency: 1}
  cohere:     {base_url: "https://api.cohere.ai/compatibility/v1", key_env: COHERE_API_KEY, monthly_calls: 1000, parallel_tool_calls: false}
  sambanova:  {base_url: "https://api.sambanova.ai/v1", key_env: SAMBANOVA_API_KEY, rpd_hint: 20}   # base URL unverified
  axforge:    {base_url: "https://api.axforge.ai/v1", key_env: AXFORGE_API_KEY, monthly_tokens: 3000000}
  runcrate:   {base_url: "https://api.runcrate.ai/v1", key_env: RUNCRATE_API_KEY}
  kilo:       {base_url: "https://api.kilo.ai/api/gateway", key_env: null, rph_hint: 200, data: "may log"}  # alt: https://ai-gateway.kilo.ai/api/v1

chains:
  coding:
    - google/gemini-4-hydrogen
    - nvidia/moonshotai/kimi-k3.1-pro
    - google/gemini-3.8-flash
    - runcrate/deepseek-ai/DeepSeek-V4.1-Flash
    - runcrate/zai-org/GLM-5.3
    - nvidia/z-ai/glm-5.3-flash
    - nvidia/minimaxai/minimax-m3.1-flash
    - axforge/glm-5.3-flash
    - ovh/DeepSeek-V4.1-Flash-1017
    - groq/qwen/qwen3.8-27b
    - zai/glm-4.7-flash
    - cloudflare/@cf/zai-org/glm-4.7-flash
    - groq/openai/gpt-oss-120b
  computer_use:          # requires vision + tools; send screenshots as base64
    - google/gemini-3.6-flash
    - google/gemini-4-hydrogen
    - nvidia/moonshotai/kimi-k3.1-pro
    - groq/qwen/qwen3.8-27b
    - axforge/qwen3.8-27b
    - axforge/mimo-v2.6-flash
    - google/gemini-3.8-flash
    - google/gemini-3.5-flash-lite
    - ovh/Qwen3.8-27B
    - nvidia/nvidia/nemotron-3.5-super-vl-120b-a12b
    - zai/glm-4.6v-flash
    - cloudflare/@cf/meta/llama-4-scout-17b-16e-instruct
  reasoning:
    - google/gemini-4-hydrogen
    - nvidia/moonshotai/kimi-k3.1-pro
    - google/gemini-3.8-flash
    - runcrate/zai-org/GLM-5.3
    - runcrate/deepseek-ai/DeepSeek-V4.1-Flash
    - nvidia/minimaxai/minimax-m3.1-flash
    - nvidia/mistralai/mistral-large-4-1t-a52b
    - ovh/DeepSeek-V4.1-Flash-1017
    - nvidia/nvidia/nemotron-3-ultra-550b-a55b
    - groq/openai/gpt-oss-120b
    - zai/glm-4.7-flash
    - sambanova/gpt-oss-120b
  bulk:
    - google/gemini-2.5-flash-lite      # send reasoning_effort: none
    - google/gemini-3.5-flash-lite
    - google/gemma-4-26b-a4b-it
    - groq/openai/gpt-oss-20b
    - groq/openai/gpt-oss-120b
    - nvidia/nvidia/nemotron-3.5-lightning-30b-a3b
    - cloudflare/@cf/meta/llama-3.1-8b-instruct-fp8-fast
    - cloudflare/@cf/ibm-granite/granite-4.0-h-micro
    - ovh/gpt-oss-20b
    - kilo/nvidia/nemotron-3.5-lightning:free
  long_context:
    - google/gemini-4-hydrogen
    - nvidia/moonshotai/kimi-k3.1-pro
    - ovh/DeepSeek-V4.1-Flash-1017      # 2 MB payload cap
    - google/gemini-3.8-flash           # context unverified
    - cohere/command-a-03-2025
    - ovh/Qwen3.8-27B
  embeddings_bge_m3:     # never mix embedding models within one index
    - cloudflare/@cf/baai/bge-m3
    - ovh/bge-m3
  embeddings_qwen3_8b:
    - ovh/Qwen3-Embedding-8B
  embeddings_gemini:
    - google/gemini-embedding-001
  stt:
    - groq/whisper-large-v3-turbo
    - cloudflare/@cf/openai/whisper-large-v3-turbo
    - ovh/whisper-large-v3
  tts:
    - google/gemini-3.8-flash-tts
    - cloudflare/@cf/myshell-ai/melotts
    - groq/canopylabs/orpheus-v1-english
  guard:
    - groq/meta-llama/llama-prompt-guard-2-86m
    - nvidia/nvidia/nemotron-3.5-content-safety
    - cloudflare/@cf/meta/llama-guard-3-8b
    - ovh/Qwen3Guard-Gen-8B
```

Four things in this config still need checking:

- Whether Gemini 4 Hydrogen and 3.8 Flash have usable free RPD on your project. Check the AI Studio rate-limit page.
- Whether NIM models other than Kimi accept `tools`.
- Whether OVH's anonymous tier actually serves the large models and accepts `tools`.
- The exact `/v1` paths for Kilo and Vercel.

Send a one-token probe with a dummy tool at start-up for each entry, and drop any that fail.

## Conclusion

The free-LLM landscape of December 2026 differs from 2025 in kind, not just degree. The generous "free forever" tiers (Mistral Experiment, GitHub Models, Cerebras 1M/day, Chutes, Groq's 14.4K RPD) have collapsed into three things: a Google tier that pays for itself with your data, an NVIDIA tier that is legally prototyping-only, and a scatter of small gateways whose terms change monthly. The practical consequence is that a router's value now lies less in its rank order than in its error handling and catalog hygiene. Status codes 402, 403, 404, 529 and silent re-routes will each strand a 429-only router within days, and hard-coded model IDs will rot within weeks.

The free tiers are also strong enough to change how Claude Code Pro fits in. The free router can handle subagent fan-out, bulk summarisation, embeddings, transcription and guard checks at zero cost. Kimi K3.1 Pro and Gemini 4 Hydrogen are good enough to draft code. Claude's quota should go to the multi-file editing and judgement calls where a failed tool call costs more than the tokens saved, and to any repository you would not hand to Google or NVIDIA for training.
