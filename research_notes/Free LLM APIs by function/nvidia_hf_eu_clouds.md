# Free API access: NVIDIA NIM, Hugging Face Inference Providers, Scaleway, OVHcloud AI Endpoints, Nebius Token Factory (as of 2026-12-06)

Method note: besides official docs, live public `/v1/models` endpoints were queried directly on 2026-12-06 (NVIDIA `https://integrate.api.nvidia.com/v1/models`, OVHcloud `https://oai.endpoints.kepler.ai.cloud.ovh.net/v1/models`, HF `https://router.huggingface.co/v1/models`, all callable without a key). Scaleway docs pages are behind a bot shield, so the source markdown was read from the official `scaleway/docs-content` GitHub repo (validation date 2026-10-23 on the rate-limits page). The community list github.com/cheahjs/free-llm-api-resources returned HTTP 404 (repo and raw README both gone/renamed) and could not be used.

---

## NVIDIA NIM (build.nvidia.com): which models are free, the 40 RPM rule vs credits, and is it still free in late 2026?

### Takeaway
Still free for Developer Program members for prototyping/evaluation only (not production). The credit system (formerly 1,000 credits, up to 5,000) was replaced by per-model rate limits in about September 2025. ~40 RPM is the widely reported default but NVIDIA does not publish it. The live free catalog shrank sharply: 32 model IDs on 2026-12-06, down from 80 on 2026-10-03. It now contains Kimi K3.1 Pro, GLM-5.3-Flash, MiniMax M3.1 Flash, Mistral Large 4, Nemotron 3 / 3.5, Gemma 3, Step-5-preview and Inkling-2-small, but no DeepSeek, Qwen (no Qwen 3.8), Llama chat or gpt-oss models.

### Cited Findings
**Access, limits, terms**
- Developer Program members get "free access to NIM API endpoints for prototyping." Without a subscription, use is limited to "internal testing and evaluation purposes, not in production." NVIDIA may call the service pre-release and may end it at any time. — [Aliteq (quotes NVIDIA FAQ/Trial Terms; checked 2026-12-06)](https://aliteq.com/nvidia-build-free-hosted-models)
- NVIDIA staff on the forum (around September 2025): "We no longer use a credit-based system for build.nvidia.com"; credits were "replaced by rate limits for trial usage." Limits vary by model, are not published, and your maximum is shown at the top right of build.nvidia.com. Going over returns HTTP 429. — [Aliteq](https://aliteq.com/nvidia-build-free-hosted-models); [AY Automate, "No Credits Since 2025"](https://www.ayautomate.com/free-models/nvidia-nim)
- The 40 RPM figure is community-reported: many 2026 forum threads ask for 40 → 200 RPM increases, and one thread is titled "API Rate Limit Increase is NOT granted by requesting it here." — [NVIDIA forums](https://forums.developer.nvidia.com/t/request-to-increase-nvidia-nim-api-rate-limit-from-40-rpm-to-200rpm/379705); [NVIDIA forums](https://forums.developer.nvidia.com/t/api-rate-limit-increase-is-not-granted-by-requesting-it-here/368420)
- Community reply (May 2026): "free for short-term project (unlimited but RPM)"; "not for production it's in ToS". Not staff replies. — [NVIDIA forum "Is NIM free?"](https://forums.developer.nvidia.com/t/is-nim-free/369368)
- **Conflict:** FreeLLMAPIHub (2026-11-27) says "No. NVIDIA NIM gives a one-time trial credit, not an ongoing free tier." On 2026-11-20 it changed the limits to "not published", where it had said "Up to 40 requests/min and 10,000 requests/day". Its change history flips phone verification yes → "not stated" and card no → "not stated". It also says the 2026-10-08 version noted "reduced context windows on the trial." — [FreeLLMAPIHub](https://freellmapihub.com/p/nvidia-nim). This contradicts NVIDIA staff's "no longer credit-based" statement as reported by Aliteq/AY Automate.
- Account: no card is needed; "Get API Key" on a model page plus an email enrolls you in the Developer Program. Phone verification is not mentioned in the sources Aliteq read. — [Aliteq](https://aliteq.com/nvidia-build-free-hosted-models)
- Data: the terms let NVIDIA collect user and generated content to improve products, including AI models, and log use for abuse monitoring. Another clause says content is not stored after a session, which Aliteq calls contradictory. FreeLLMAPIHub says "NVIDIA trains on prompts and generated content." — [Aliteq](https://aliteq.com/nvidia-build-free-hosted-models); [FreeLLMAPIHub](https://freellmapihub.com/p/nvidia-nim)
- Base URL: `https://integrate.api.nvidia.com/v1` (OpenAI-compatible, `POST /v1/chat/completions`). — [Aliteq](https://aliteq.com/nvidia-build-free-hosted-models)
- The public `/v1/models` returned 80 IDs on 2026-10-03, 32 of them NVIDIA-owned. — [Aliteq](https://aliteq.com/nvidia-build-free-hosted-models)

**Live free catalog: `GET https://integrate.api.nvidia.com/v1/models` on 2026-12-06 returned 32 IDs** — [NVIDIA API (live query)](https://integrate.api.nvidia.com/v1/models)

Only `moonshotai/kimi-k3.1-pro` returned capability metadata. All other capability columns below are inferred from the model name, marked (inf.), and are unverified.

| Exact model ID | Type | Context | Tools | Vision | Reasoning |
|---|---|---|---|---|---|
| `moonshotai/kimi-k3.1-pro` | chat VLM | 1,048,576 (API metadata) | yes (API metadata) | yes (`model_type: vlm`) | yes (`supports_thinking`) |
| `z-ai/glm-5.3-flash` | chat | ? | ? | ? (HF lists it as text+image via Nebius) | likely (HF/Nebius lists reasoning) |
| `minimaxai/minimax-m3.1-flash` | chat | ? | ? | ? (HF lists text+image) | likely |
| `mistralai/mistral-large-4-1t-a52b` | chat | ? | ? | ? | ? |
| `stepfun-ai/step-5-preview` | chat | ? | ? | ? | ? |
| `thinkingmachines/inkling-2-small` | chat | ? | ? | ? (HF lists text+image) | likely |
| `poolside/laguna-xs-2.1` | coding LLM | ? (OVH lists 131,072 for same model) | ? | ? | ? |
| `nvidia/nemotron-3-ultra-550b-a55b` | chat | ? | ? | ? | likely (inf.) |
| `nvidia/nemotron-3.5-super-vl-120b-a12b` | chat VLM | ? | ? | yes (inf., "VL") | likely |
| `nvidia/nemotron-3.5-lightning-30b-a3b` | chat | ? | ? | ? | ? |
| `nvidia/nemotron-3-nano-omni-30b-a3b-reasoning` | omni (text/image/audio, inf.) | ? | ? | yes (inf.) | yes (in name) |
| `nvidia/nemotron-3.5-bolt-e4b` | small chat (inf.) | ? | ? | ? | ? |
| `nvidia/cosmos-reason2-8b` | vision-language reasoning (physical AI) | ? | ? | yes (inf.) | yes (inf.) |
| `google/gemma-3-12b-it`, `google/gemma-3-4b-it` | chat | ? | ? | yes (Gemma 3 is multimodal, inf.) | no |
| `bigcode/starcoder2-15b` | code completion | ? | no (inf.) | no | no |
| `nvidia/riva-translate-4b-instruct-v2` | translation | ? | – | – | – |
| `nvidia/nemotron-3.5-embed-1b`, `nvidia/nemotron-3.5-embed-8b`, `nvidia/llama-3.2-nv-embedqa-1b-v1`, `nvidia/nv-embedqa-mistral-7b-v2`, `nvidia/embed-qa-4`, `snowflake/arctic-embed-l` | text embeddings | ? | – | – | – |
| `nvidia/llama-3.2-nemoretriever-1b-vlm-embed-v1`, `nvidia/nvclip` | multimodal embeddings | ? | – | image | – |
| `nvidia/nemotron-3.5-content-safety`, `nvidia/llama-3.1-nemotron-safety-guard-8b-v3`, `nvidia/llama-3.1-nemoguard-8b-topic-control` | guardrail classifiers | – | – | – | – |
| `fastino/gliner2-pii` | PII NER | – | – | – | – |
| `nvidia/ising-calibration-1.5-31b` | specialised (quantum calibration, inf.) | – | – | – | – |
| `nvidia/ai-synthetic-video-detector` | video deepfake detector | – | – | video | – |
| `perplexity-ai/pplx-decider-v1.3` | non-chat (`/v1/decisions`, `/v1/systemone` endpoints only) | – | – | – | – |

### Inferences
- NVIDIA has evidently pruned build.nvidia.com hard (80 → 32 IDs in two months). Older router configs that reference `deepseek-ai/*`, `qwen/*`, `meta/llama-*`, or `openai/gpt-oss-*` on NIM will probably 404 now. Re-pull `/v1/models` at router start-up rather than hard-coding.
- Rate limits are per model (staff statement), so a router can treat each NIM model as a separate 40-RPM-ish bucket. Expect 429 under agentic bursts.
- The clearest frontier picks on NIM today are `moonshotai/kimi-k3.1-pro` (1M context, tools, vision, thinking), `z-ai/glm-5.3-flash`, `minimaxai/minimax-m3.1-flash`, `mistralai/mistral-large-4-1t-a52b` and `nvidia/nemotron-3-ultra-550b-a55b`.
- Do not send sensitive data: the terms allow training on content.

### Gaps
- No official NVIDIA page states the RPM number, daily cap, or per-model context and tool support. These must be read from each model card or account UI (build.nvidia.com is JS-rendered and was not fetched).
- Phone verification is unresolved: an aggregator says it was "yes" before 2026-11-20 and "not stated" after.
- The aggregator reports of "one-time trial credit" and "reduced context windows on the trial" conflict with the staff "no credits" statement and could not be verified against an official page.
- Whether every ID listed in `/v1/models` is callable on the free tier was not tested (no key).

---

## Hugging Face Inference Providers: how much free monthly credit, which providers/models, and the router URL?

### Takeaway
As of December 2026 free HF accounts get **no** monthly Inference Providers credit. Only PRO ($2.00/month in compute credits) and Team/Enterprise ($2.00 per seat) get recurring credits. The OpenAI-compatible router at `https://router.huggingface.co/v1` serves 102 chat models across about 47 providers. None of the router's catalog entries are flagged `is_free`, so for free-tier users HF is effectively not a free source.

### Cited Findings
- Official table: Free Users get "None" monthly credits ("credits purchase required"); PRO users get "$2.00"; Team or Enterprise get "$2.00 per seat". Credits are "credited every month" and can be spent on Inference Providers, Inference Endpoints, Spaces hardware/ZeroGPU and Jobs. HF charges provider rates with no markup. — [HF Inference Providers Pricing](https://huggingface.co/docs/inference-providers/pricing)
- OpenAI-compatible base URL is `https://router.huggingface.co/v1` with the HF token as API key. Org billing uses the `X-HF-Bill-To` header. — [HF Pricing docs](https://huggingface.co/docs/inference-providers/pricing)
- `hf-inference` (the former "Inference API (serverless)") is billed by compute time × hardware price. Since July 2025 it focuses mostly on CPU inference (embeddings, text-ranking, classification, small legacy LLMs). — [HF Pricing docs](https://huggingface.co/docs/inference-providers/pricing)
- A live `GET https://router.huggingface.co/v1/models` (2026-12-06) returned 102 models with per-provider metadata: `context_length`, `supports_tools`, `supports_structured_output`, `is_free`, pricing, latency/throughput and uptime. **Zero provider entries had `is_free: true`.** — [HF router (live query)](https://router.huggingface.co/v1/models)
- Providers on the router (count of models): deepinfra 63, parasail 35, venice 31, coreweave 24, nebius 19, together 18, baseten 14, amazon-bedrock 13, digitalocean 13, fireworks-ai 13, relace 12, primeintellect 11, wafer 11, modal 11, akashml 10, featherless-ai 10, makora 9, reka 9, inference-net 8, cloudflare 8, crusoe 8, river 7, cohere 7, groq 6, nextbit 6, inceptron 6, plus smaller ones (cerebras, sambanova, mistral, google-vertex, azure, friendli, liquid, and others). — [HF router (live query)](https://router.huggingface.co/v1/models)
- Router model IDs include `Qwen/Qwen3.8-27B`, `Qwen/Qwen3.8-2.4T-A95B`, `Qwen/Qwen4-35B-A3B`, `deepseek-ai/DeepSeek-V4-Pro-0813`, `deepseek-ai/DeepSeek-V4.1-Flash-1017`, `moonshotai/Kimi-K3`, `moonshotai/Kimi-K3.1-Pro`, `zai-org/GLM-5.3`, `zai-org/GLM-5.3-Flash`, `MiniMaxAI/MiniMax-M3`, `MiniMaxAI/MiniMax-M3.1-Flash`, `openai/gpt-oss-120b`, `openai/gpt-oss-20b`, `meta-llama/Llama-3.3-70B-Instruct`, `meta-llama/Llama-4-Maverick-17B-128E-Instruct`, `mistralai/Mistral-Large-4-1T-A52B`, `nvidia/NVIDIA-Nemotron-3-Ultra-550B-A55B-BF16`, `google/gemma-4-31B-it`, `ByteDance-Seed/UI-TARS-1.5-7B` (GUI agent), `Qwen/Qwen3-VL-235B-A22B-Instruct`, `Qwen/Qwen2.5-VL-72B-Instruct`, `thinkingmachines/Inkling-2-Small` and others (102 total). — [HF router (live query)](https://router.huggingface.co/v1/models)
- Example of router metadata: `Qwen/Qwen4-35B-A3B` has input modalities text+image, optional reasoning (default effort "high"), and on provider akashml 1,048,576 context, tools true, `is_free: false`. — [HF router (live query)](https://router.huggingface.co/v1/models)

### Inferences
- For a fallback router, HF is a paid aggregator. It is useful only with a PRO subscription ($2/month credit, roughly a few million tokens of cheap models) or purchased credit, but its `/v1/models` metadata (tools, context, uptime) is a convenient machine-readable capability source.
- You can pin a provider by suffixing the model ID with `:provider` (standard HF router convention). This is from background knowledge and was not re-verified in this session.

### Gaps
- Whether HF still applies any per-user rate limit or tiny free allowance to free accounts (historically about $0.10/month) is not stated on the current pricing page. The page says "None". I found no source for the earlier figure in this session.
- HF's own data-retention policy for router traffic was not checked. It depends on the downstream provider.

---

## Scaleway Generative APIs: free tier, model list, rate limits

### Takeaway
Scaleway gives a Free Tier of 1,000,000 tokens (plus 60 audio-transcription minutes). Real-time use needs a validated payment method (card), and identity verification (KYC) raises limits. With a card: 200k TPM and 300 RPM per model; with KYC: 400k–2M TPM and 600 RPM. All models are hosted in Paris. Base URL is `https://api.scaleway.ai/v1`. It is not documented whether the 1M tokens refresh monthly or are one-time.

### Cited Findings
- "The Free Tier allows you to process, without incurring any costs, up to: 1,000,000 tokens for models billed by tokens; 60 minutes of audio transcription for models billed by audio minutes." It is applied "to the most expensive tokens first". The minimum billing unit is 1,000 tokens. With several projects, the free tier is split proportionally. — [Scaleway Generative APIs FAQ](https://www.scaleway.com/en/docs/generative-apis/faq.md)
- "Base Organization limits (quotas) apply automatically if you registered a valid payment method, and are upgraded when you verify your identity." Limits are per Organization, shared by all its Projects. Page validated 2026-10-23. — [Scaleway rate-limits doc (GitHub source)](https://github.com/scaleway/docs-content/blob/main/pages/generative-apis/costs-and-limits/rate-limits.mdx)
- Rate-limit headers are `x-ratelimit-limit-requests`, `x-ratelimit-remaining-requests`, `x-ratelimit-reset-requests` and their `-tokens` equivalents. The example call uses `https://api.scaleway.ai/v1/chat/completions` with Bearer `$SCW_SECRET_KEY`. The Batches API has no rate limit and a 50% discount. — [Scaleway rate-limits doc](https://github.com/scaleway/docs-content/blob/main/pages/generative-apis/costs-and-limits/rate-limits.mdx)
- Org quotas, as TPM (card / card+KYC): glm-5.2 200k/1,000k; gemma-4-26b-a4b-it 200k/2,000k; gemma-3-27b-it 200k/400k; llama-3.3-70b-instruct 200k/400k; mistral-medium-3.5-128b 200k/1,000k; mistral-small-3.2-24b-instruct-2506 200k/2,000k; voxtral-small-24b-2507 200k/400k; pixtral-12b-2409 200k/400k; qwen3.6-35b-a3b 200k/2,000k; qwen3.5-397b-a17b 200k/2,000k; qwen3-235b-a22b-instruct-2507 200k/1,000k; qwen3-embedding-8b 200k/1,000k; qwen3-coder-30b-a3b-instruct 200k/400k; gpt-oss-120b 200k/1,000k; holo2-30b-a3b 200k/400k; bge-multilingual-gemma2 200k/400k. RPM is 300 with a card and 600 with KYC (glm-5.2, gemma-4, gemma-3, llama-3.3, mistral-small-3.2, mistral-medium-3.5, voxtral listed). Audio: 1,800 seconds per minute with a card, 3,600 with KYC (voxtral, whisper-large-v3). The table is partly stale: it still lists models that reached EOL and omits glm-5.3, qwen3.8-27b and deepseek-v4.x. — [Scaleway Organization quotas (GitHub source)](https://github.com/scaleway/docs-content/blob/main/pages/organizations-and-projects/organization/organization-quotas.mdx)
- All Serverless models are hosted in Paris (OPCORE data center). Scaleway commits that `api.scaleway.ai` models remain hosted in Europe. — [Scaleway FAQ](https://www.scaleway.com/en/docs/generative-apis/faq.md)
- Serverless models currently available ("Available in Serverless? = Yes"), with context, function calling, reasoning efforts and max output, from the supported-models page:

| Exact model ID | Modalities | Context | Tools | Reasoning efforts | Max out (Serverless) | Notes |
|---|---|---|---|---|---|---|
| `qwen3.8-27b` | text, code, vision | 256k | yes (parallel) | none/low/medium/xhigh | 32k | Qwen 3.8 is present |
| `qwen3.6-35b-a3b` | text, code, vision | 256k | yes (parallel) | none/low/medium/high | 32k | |
| `qwen3.5-397b-a17b` | text, code, vision (+video) | 250k | yes (parallel) | none/low/medium/high | 16k | |
| `qwen3-235b-a22b-instruct-2507` | text | 250k | yes | – | 16k | |
| `deepseek-v4.1-flash-1017` | text, code, vision | 256k | yes | none/low/high/max | 32k | |
| `deepseek-v4-flash-0731` | text, code | 256k | yes | none/low/high/max | 32k | |
| `glm-5.3` | text, code | 256k | yes | none/low/high/max | 24k | |
| `glm-5.2` | text, code | 256k | yes | none/high/max | 16k | deprecated 2026-10-16, EOL 2026-11-16 → routed to glm-5.3 |
| `gpt-oss-120b` | text | 128k | yes | low/medium/high | 32k | |
| `llama-3.3-70b-instruct` | text | 100k | yes | – | 16k | |
| `mistral-medium-3.5-128b` | text, vision | 180k | yes | none/high | 16k | |
| `mistral-small-3.2-24b-instruct-2506` | text, vision | 128k | yes | – | 32k | |
| `gemma-4-26b-a4b-it` | text, vision | 256k | yes | none/low/medium/high | 32k | |
| `gemma-3-27b-it` | text, vision | 40k | partial | – | 8k | EOL 2026-08-01 → routed to gemma-4-26b-a4b-it |
| `devstral-2-123b-instruct-2512` | text, code | 200k | yes | – | 16k | EOL 2026-08-01 → routed to qwen3.5-397b-a17b |
| `pixtral-12b-2409` | text, vision | 128k | yes | – | 4k | EOL 2026-10-01 → mistral-small-3.2 |
| `qwen3-coder-30b-a3b-instruct` | code | 128k | yes | – | 32k | EOL 2026-10-01 → qwen3.6-35b-a3b |
| `holo2-30b-a3b` | text, vision (GUI-agent model, H Company) | 22k | no | – | 32k | EOL 2026-08-09 → qwen3.6-35b-a3b |
| `voxtral-small-24b-2507` | text, audio | 32k | yes | – | 16k | EOL 2026-08-01 → whisper-large-v3 |
| `whisper-large-v3` | audio transcription | – | – | – | – | |
| `lightonocr-3-0.8b` | OCR | – | no | – | – | |
| `qwen3-embedding-8b` | embeddings | 32k | – | – | – | |
| `bge-multilingual-gemma2` | embeddings | 8k | – | – | – | |
— [Scaleway supported models (GitHub source)](https://github.com/scaleway/docs-content/blob/main/pages/generative-apis/model-capabilities/supported-models.mdx)
- Newer Scaleway pages say you need to "set up your credit card and pass the KYC process to benefit from the official rate limits"; accounts without a valid payment method get stricter limits. — [Scaleway docs via search snippet](https://scaleway.com/en/docs/generative-apis/reference-content/rate-limits/) (snippet only; the page was bot-blocked)

### Inferences
- Scaleway is effectively a one-time or limited trial for a free router unless the 1M tokens recur monthly. Treat it as a low-priority fallback that you can burn through quickly.
- EOL model strings are silently re-routed to successors, so a 200 response does not guarantee the requested model answered. Use the current IDs.

### Gaps
- Whether the 1M-token Free Tier is monthly-recurring or lifetime is not stated in the FAQ text retrieved.
- Exact limits for accounts with no payment method are not published, and it is unclear whether such accounts can call the API at all.
- The Scaleway prompt logging/retention policy for Serverless was not found in the FAQ text retrieved.

---

## OVHcloud AI Endpoints: anonymous free endpoint, model list, rate limits

### Takeaway
OVHcloud allows **anonymous, keyless** calls at 2 requests/min per IP per model, which is a true recurring free route with no account. Authenticated calls (400 RPM per project per model) need a Public Cloud project with a payment method and are pay-per-token. OVH states data "is not stored or shared." The base URL is `https://oai.endpoints.kepler.ai.cloud.ovh.net/v1`. The live catalog (2026-12-06) has 32 models, including Qwen3.8-27B, DeepSeek-V4.1-Flash, gpt-oss-120b/20b, Qwen3.5-397B, Gemma 4, Llama 3.3 70B, Mistral Small 3.2, Whisper, TTS and embeddings.

### Cited Findings
- "Anonymous: 2 requests per minute, per IP and per model. Authenticated with an API access key: 400 requests per minute, per Public Cloud project and per model. If you exceed this limit, a 429 error code will be returned." — [OVHcloud AI Endpoints capabilities](https://docs.ovhcloud.com/en/guides/public-cloud/ai-machine-learning/ai-endpoints-capabilities.md). Note that an earlier search summary said the English page omitted the anonymous tier. The `.md` version fetched on 2026-12-06 does include it.
- Payload limits are 2 MB per request (10 MB for VLMs). There are no usage limits other than rate and payload. Function calling (tools) is listed as a platform feature. — [OVHcloud capabilities](https://docs.ovhcloud.com/en/guides/public-cloud/ai-machine-learning/ai-endpoints-capabilities.md)
- "Data is not stored or shared during or after model use"; infrastructure is hosted in Europe. — [OVHcloud capabilities](https://docs.ovhcloud.com/en/guides/public-cloud/ai-machine-learning/ai-endpoints-capabilities.md)
- API keys need a Public Cloud project with a payment method. Projects in Discovery mode (no payment method) cannot use the service. — [OVHcloud getting started (via search summary)](https://docs.ovhcloud.com/en/guides/public-cloud/ai-machine-learning/ai-endpoints-getting-started)
- **Live catalog (`GET https://oai.endpoints.kepler.ai.cloud.ovh.net/v1/models`, 2026-12-06)**. Columns are exact ID, context_length, max_completion_tokens, and paid price (USD per token, in/out), which applies only to authenticated use. — [OVH /v1/models (live)](https://oai.endpoints.kepler.ai.cloud.ovh.net/v1/models)
  - LLMs: `Qwen3.8-27B` (262,144 / 262,144; 4.7e-7/3.19e-6); `Qwen3.6-27B` (262,144 / 262,144); `qwen3.6-35b-a3b` (262,144 / 65,536); `Qwen3.5-397B-A17B` (262,144 / 262,144; 7.1e-7/4.25e-6); `Qwen3.5-9B` (262,144 / 65,536); `DeepSeek-V4.1-Flash-1017` (1,048,576 / 262,144; 3.1e-7/1.25e-6); `gpt-oss-120b` (131,072 / 131,072); `gpt-oss-20b` (131,072 / 65,536); `Meta-Llama-3_3-70B-Instruct` (131,072 / 131,072); `Mistral-Small-3.2-24B-Instruct-2506` (131,072 / 131,072); `gemma-4-26b-a4b` (262,144 / 65,536); `nemotron3-nano-30b` (262,144 / 65,536); `laguna-xs-2.1` (poolside coding; 131,072 / 65,536); `Olala-v1.0-mini-7A1B`, `Olala-v1.0-summarise` (32,768 / 16,384) and `Olala-v1.0-translate` (8,192 / 8,192), which are OVHcloud's own models priced at 0.
  - Vision/omni: `qwen3-vl-30b-a3b` (32,768 / 16,384); `Qwen2.5-VL-72B-Instruct` (32,768 / 32,768); `nemotron3-omni-30b` (131,072 / 65,536).
  - Guard: `Qwen3Guard-Gen-8B`, `Qwen3Guard-Gen-0.6B` (32,768).
  - Embeddings: `bge-m3` (8,192), `bge-multilingual-gemma2` (8,192), `Qwen3-Embedding-8B` (32,768); reranker/other: `clef-flash` (Cloudflare, 16,384).
  - Speech: `whisper-large-v3`, `whisper-large-v3-turbo`, `solaria-3` (Gladia) for ASR; `nvr-tts-en-us`, `nvr-tts-es-es`, `nvr-tts-it-it`, `nvr-tts-de-de` (NVIDIA Riva TTS).
  - Image generation: `stable-diffusion-xl-base-v10`.

### Inferences
- Anonymous limits are per model, so a router can spread load across about 15 OVH chat models at 2 RPM each (about 30 RPM total per IP). That suits low-volume fallback, not a primary.
- For the OVH models, tool-calling and reasoning support per model are not in `/v1/models`. gpt-oss, Qwen3.x, DeepSeek-V4.1 and Nemotron 3 are reasoning-capable families (background knowledge, unverified for OVH's deployment).

### Gaps
- Per-model tool-calling and vision flags for OVH are not exposed in the catalog JSON. The OVH catalog page (ovhcloud.com/…/ai-endpoints/catalog) was not fetched.
- Anonymous access was not test-called to confirm it works for every model (for example, audio and TTS) or for large models like Qwen3.5-397B.

---

## Nebius AI Studio / Token Factory: free credits and models

### Takeaway
Nebius Token Factory has no recurring free tier. Onboarding requires a bank card, and new-account credit is unspecified ("some initial credits"; a third party says about $1). The Nebius Builder program gives verified members $25 + $25 (max $50) in Token Factory credits. Serverless models (seen via HF router) include Kimi K3/K3.1-Pro, GLM-5.3, DeepSeek-V4-Pro/V4.1-Flash, Qwen3.8-27B, MiniMax-M3.1-Flash, gpt-oss-120b and Nemotron 3.5, mostly with 1M context and tools. Inputs and outputs are retained for speculative decoding unless Zero Data Retention is enabled.

### Cited Findings
- "Billing setup is mandatory—you cannot complete onboarding without it. Setting up a billing account requires a bank card." Promo codes give free credits and usually expire. — [Nebius Token Factory Billing](https://docs.tokenfactory.nebius.com/other-capabilities/billing-new.md)
- Builder program terms: verified members get USD $25 in Token Factory credits, plus another $25 about 30 days later, capped at $50. — [Nebius Builder Program terms (via search summary)](https://nebius.com/builders-terms-and-conditions)
- A third-party price site says about $1 of trial credit and no card needed. This conflicts with the official "bank card required" statement. — [pricepertoken (via search summary)](https://pricepertoken.com/endpoints/nebius/free); contradicted by [Nebius Billing](https://docs.tokenfactory.nebius.com/other-capabilities/billing-new.md)
- The Nebius AI Cloud free trial (a separate product) was suspended as of 2026-07-13. — [Nebius docs free-trial (via search summary)](https://docs.nebius.com/signup-billing/free-trial)
- Rate limits are dynamic and scale with usage. Defaults are shown in the console. Over-limit requests return 429 and carry `Retry-After` and `x-ratelimit-*` headers. Shared public endpoints can return **HTTP 529 "System is overloaded"**, and the docs recommend falling back to another model. — [Nebius rate limits](https://docs.tokenfactory.nebius.com/ai-models-inference/rate-limits.md)
- Data: unless Zero Data Retention is enabled, prompts and outputs "may be stored and used for Speculative Decoding" (stored in Finland). Content "is not used to train any models in either mode". ZDR can be enabled on the account profile page. Public endpoints have "Global" processing region. — [Nebius Legal Quick Guide](https://docs.tokenfactory.nebius.com/legal/legal-quick-guide.md)
- The API is OpenAI-compatible, and `/v1/models` lives at `https://api.tokenfactory.nebius.com/v1/models` (it returned an auth error without a token, which confirms the host). The legacy host `api.studio.nebius.com` also still responds. — [Nebius API examples](https://docs.tokenfactory.nebius.com/api-reference/examples/overview.md); live query 2026-12-06
- Nebius-served models seen via the HF router (HF model IDs; native Nebius IDs may differ), with context, tools, inputs, reasoning and $/M in/out: `Qwen/Qwen3.8-27B` 1,000,000, tools, text+image, reasoning, 0.45/3; `deepseek-ai/DeepSeek-V4.1-Flash-1017` 1,048,576, tools, text+image, reasoning, 0.3/1.2; `deepseek-ai/DeepSeek-V4-Flash-0731` 1M, tools, text, reasoning, 0.14/0.28; `deepseek-ai/DeepSeek-V4-Pro-0813` 1M, tools, reasoning, 1.32/3.96; `moonshotai/Kimi-K3.1-Pro` 1M, tools, text+image, reasoning, 2/10; `moonshotai/Kimi-K3` 1M, 3/15; `zai-org/GLM-5.3` 1M, tools, reasoning, 1.4/4.4; `zai-org/GLM-5.3-Flash` 1M, tools, text+image, 0.15/0.5; `zai-org/GLM-5.2` 1M; `MiniMaxAI/MiniMax-M3.1-Flash` 1M, tools, text+image, 0.15/0.6; `thinkingmachines/Inkling-2-Small` 1M, tools, text+image, 0.3/1; `meta-models/Muse-Spark-Open-816B-A42B` 1M, tools, text+image; `reflection/Beam-1.0-501B-A23B` 1M, tools; `nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16` 1M, tools, text+image, 0.3/0.9; `nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16` 262k, tools, 0.06/0.24; `openai/gpt-oss-120b` 131k, tools, 0.15/0.6; `Qwen/Qwen3-30B-A3B-Instruct-2507` 262k, tools, 0.1/0.3; `google/gemma-3-27b-it` 110k, no tools, text+image; `NousResearch/Hermes-4-405B` 131k, no tools. — [HF router (live query)](https://router.huggingface.co/v1/models)

### Inferences
- Nebius is useful for a free router only if you hold Builder-program or promo credits. Once those run out it is pay-as-you-go on a card. Treat its credits as one-time.
- Handle 529 as well as 429 as a failover signal when routing to Nebius.

### Gaps
- The official new-account credit amount is not published ("initial credits" only). The $1 figure is unverified.
- The full native Nebius model list (embeddings, image, vision) requires an API key and was not retrieved. The list above covers only Nebius models exposed via HF.
- The exact Nebius OpenAI base URL path (`https://api.tokenfactory.nebius.com/v1/`) is inferred from the live `/v1/models` response, not from a docs page.
