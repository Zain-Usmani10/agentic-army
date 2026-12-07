# Free API tiers of the big labs: Google AI Studio (Gemini API), Mistral La Plateforme, Cohere trial, GitHub Models (state as of 6 Dec 2026)

**Main finding:** Two of the four providers no longer offer free API inference. **GitHub Models was retired on 30 Jul 2026.** **Mistral's Free plan now returns HTTP 402 on chat completions** unless pay-as-you-go is turned on. That leaves Google (Gemini API free tier) and Cohere (trial key, 1,000 calls per month) as the only usable free options here. A fallback router should treat Mistral and GitHub Models as unavailable for free use.

Research note: several Google docs pages have moved (ai.google.dev/gemini-api/docs/* now 301-redirects to aistudio.google.com/docs/*). All figures were fetched on 2026-12-06 unless stated otherwise.

---

## Q1. Gemini and Gemma models on the free tier: limits, OpenAI-compatible endpoint, computer use

### Takeaway
Google's pricing page lists about 20 text, live, TTS, embedding and robotics models as "Free of charge". The free text models are Gemini 4 Hydrogen, 3.8 Flash, 3.6 Flash, 3.5 Flash-Lite, 3.1 Flash-Lite, 3 Flash Preview, 2.5 Flash-Lite, and Gemma 4. All Pro-class models (Gemini 4 Carbon, Neon and Argon, 3.1 Pro Preview), all image, video and music generation, and computer use are paid only.

Google **no longer publishes per-model free-tier RPM/TPM/RPD values**, except a few Live and Decision models. You see them only in each project's AI Studio rate-limit page. Free-tier prompts and outputs are "used to improve our products". The OpenAI-compatible endpoint supports tools, image input, reasoning_effort, structured output, embeddings and streaming. There is no free computer-use model: the only computer-use model ID is shut down, and the computer-use tool is "Not available" on the free tier.

### Cited Findings

**Free-tier status per model** (from the official pricing page; "Used to improve our products" is **Yes** on the free tier for every free model listed — [Gemini API pricing](https://aistudio.google.com/docs/pricing))

| Model ID | Free tier | Notes |
|---|---|---|
| `gemini-4-hydrogen` | Free of charge | 1M input context; max output "64K / 1M"; image input yes ([Models](https://aistudio.google.com/docs/models)). Supports `reasoning_effort: xhigh`, and thinking cannot be turned off for Gemini 4 models ([OpenAI compat](https://aistudio.google.com/docs/openai)), so it is a reasoning model |
| `gemini-3.8-flash` | Free of charge | Stable. Thinking cannot be disabled on Gemini 3 models ([OpenAI compat](https://aistudio.google.com/docs/openai)). Deprecated `gemini-2.5-pro` calls route here from 1 Dec 2026 ([Models](https://aistudio.google.com/docs/models)) |
| `gemini-3.6-flash` | Free of charge | Stable |
| `gemini-3.5-flash-lite` | Free of charge | Stable. Deprecated `gemini-2.5-flash` routes here |
| `gemini-3.1-flash-lite` | Free of charge | Stable |
| `gemini-3-flash-preview` | Free of charge | Preview |
| `gemini-2.5-flash-lite` | Free of charge | "Served until further notice". This is the only 2.5 model where `reasoning_effort: none` turns thinking off |
| `gemini-4-live` | Free of charge | Live API. 128K input / 64K output, image input yes, configurable thinking |
| `gemini-4-live-translate` | Free of charge | 16K input / 32K output, audio and text |
| `gemini-3.8-live`, `gemini-3.8-live-extended-thinking` | Free of charge | Live API, stable |
| `gemini-3.1-flash-live-preview`, `gemini-2.5-flash-native-audio-preview-12-2025` | Free of charge | Live API, preview/legacy |
| `gemini-3.5-live-translate-preview` | Free of charge | Preview |
| `gemini-3.5-transcribe`, `gemini-3.5-transcribe-live` | Free of charge | Speech-to-text |
| `gemini-3.8-flash-tts`, `gemini-3.8-flash-lite-tts`, `gemini-3.1-flash-tts-preview`, `gemini-2.5-flash-preview-tts` | Free of charge | TTS (`gemini-2.5-pro-preview-tts` is **not** free) |
| `gemini-embedding-2` (multimodal), `gemini-embedding-001` (text) | Free of charge | Also served via the OpenAI-compatible `/embeddings` |
| `gemini-decision-1` | Free of charge | Decisions API, zero output tokens |
| `gemini-robotics-er-2-preview`, `gemini-robotics-er-2-streaming-preview` | Free of charge (standard tier) | No Search grounding or caching on free |
| Gemma 4: `gemma-4-31b-it`, `gemma-4-26b-a4b-it` | Free of charge, including context caching. No paid tier | IDs from [Gemma on Gemini API](https://ai.google.dev/gemma/docs/core/gemma_on_gemini_api?hl=en); free status from [pricing](https://aistudio.google.com/docs/pricing) |

**Paid only ("Not available" on free):** `gemini-4-carbon`, `gemini-4-neon`, `gemini-4-argon` (deprecated, routes to Carbon after 15 Dec 2026), `gemini-3.1-pro-preview`, `gemini-3.1-pro-preview-customtools`, all Nano Banana image models (`gemini-nano-banana-2.1`, `gemini-3.1-flash-image`, `gemini-3.1-flash-lite-image`, `gemini-3-pro-image`, `gemini-2.5-flash-image`), `gemini-omni-1.2-flash`, `genie-4`, and Lyria models — [pricing](https://aistudio.google.com/docs/pricing).

**Rate limits**
- The official rate-limits page publishes free-tier numbers for only a few models:
  - `gemini-4-live`: 65,000 TPM, RPM/RPD "not set"
  - `gemini-4-live-translate`: 20,000 TPM
  - Gemini Decision 1: 200 RPM / 50,000 TPM / 10,000 RPD

  Text, Gemma, embedding and TTS models have no published free values. Active limits are shown at aistudio.google.com/rate-limit ([Rate limits](https://aistudio.google.com/docs/rate-limits)).
- Limits apply per project, not per API key. RPD resets at midnight Pacific. Experimental and preview models have tighter limits, and limits are "not guaranteed" ([Rate limits](https://aistudio.google.com/docs/rate-limits)).
- Unofficial estimates conflict:
  - About 10 RPM / 1,500 RPD for 3.x Flash (benchlm.ai, Oct 2026, cited by [Klymentiev, updated 28 Nov 2026](https://klymentiev.com/blog/gemini-api-free-tier)). The author says Google does not confirm these.
  - About 5 RPM / 100 RPD after a spring-2026 cut, or 20 RPD on Flash and 500 RPD on 3.5/3.1 Flash-Lite (Sep–Oct readings), per aggregator blogs found in search ([agentdeals](https://agentdeals.dev/gemini-api-pricing-2026), [aifreeapi](https://www.aifreeapi.com/en/posts/google-gemini-api-free-tier)).
  - 3,000 RPD for Gemma 4, unverified ([gemma4-ai.com](https://gemma4-ai.com/blog/gemma4-free-api-limits)).

  None of these are official.
- Per-minute overages return HTTP 429 ([Klymentiev](https://klymentiev.com/blog/gemini-api-free-tier)).

**OpenAI-compatible endpoint** — [OpenAI compat docs](https://aistudio.google.com/docs/openai)
- Base URL: `https://generativelanguage.googleapis.com/v1beta/openai/`. Google describes it as beta.
- Supported:
  - `tools` / `tool_choice`. The page does not say whether parallel calls are supported.
  - Image input via base64 `image_url`, and audio via `input_audio`.
  - `reasoning_effort`. `xhigh` works only on 4-neon and 4-hydrogen. Thinking cannot be turned off on Gemini 3 or 4.
  - Thought summaries via `extra_body.thinking_config.include_thoughts`.
  - `response_format` structured output, streaming, embeddings, and a partial Batch API.

**Computer use**
- `gemini-2.5-computer-use-preview-10-2025` is listed as "Shut down" ([Models](https://aistudio.google.com/docs/models)).
- The Computer Use tool is "Not available" on the free tier and is billed at the model's token rates on paid tiers ([pricing](https://aistudio.google.com/docs/pricing)).

**Account and region**
- The pricing page says "Google AI Studio usage is free of charge in all available regions" ([pricing](https://aistudio.google.com/docs/pricing)).

**Changes in 2026 (mostly from secondary sources)**
- April 2026: free tier restricted to Flash and Flash-Lite, and 3.1 Pro launched as paid only.
- 1 Apr 2026: tiered spend caps enforced.
- From 2 Mar 2026: the free trial credit for new accounts can't pay for Gemini API usage ([agentdeals](https://agentdeals.dev/vendor/google-gemini-api)).
- 1 Dec 2026: `gemini-2.5-pro` and `gemini-2.5-flash` deprecated with routing ([Models](https://aistudio.google.com/docs/models)).
- Promotional pricing on 3.8 and 3.6 Flash ends 31 Dec 2026, which affects only paid users ([Klymentiev](https://klymentiev.com/blog/gemini-api-free-tier)).

### Inferences
- **Router order:** put `gemini-4-hydrogen` and `gemini-3.8-flash` first, then `gemini-3.6-flash`, `gemini-3-flash-preview`, the Flash-Lites, and `gemma-4-31b-it` / `gemma-4-26b-a4b-it` last.
  - Quotas are per project, so extra API keys in the same project do not add capacity.
  - Every Gemini 3 and 4 model always "thinks", so expect higher latency and token use even on simple tasks.
- Free-tier data is used for product improvement. Do not send sensitive data.

### Gaps
- **Official per-model free RPM/TPM/RPD:** only visible inside the AI Studio console, not published.
- **Context windows:** not stated for 3.x Flash, Flash-Lite and Gemma 4 on the pages fetched (only Gemini 4 models: 1M).
- **Tool calling:**
  - Parallel tool calling on the OpenAI-compatible endpoint is not documented.
  - Tool-calling support for Gemma 4 via the API was not confirmed.
- **EU/UK/CH restrictions:** whether the free tier still excludes or changes terms there was not found.
- **Phone or card requirements:** not found.

---

## Q2. Mistral La Plateforme free (Experiment) tier

### Takeaway
**The free "Experiment" API tier no longer exists.** Mistral's current "Free mode" gives a monthly allowance for Vibe and Studio but **no API usage**. API keys can still be created, and `GET /v1/models` works, but model requests fail with HTTP 402 until pay-as-you-go (prepaid credits) or a paid plan is enabled. No Mistral model (Large, Medium, Small, Codestral, Devstral, Pixtral, Magistral, Ministral, embed, OCR) is callable for free via the API.

### Cited Findings
- Official docs: "Free mode includes a monthly allowance for trying Vibe and Studio, but no API usage." Requests with Free-plan keys fail with HTTP 402 (code 2314). You must enable pay-as-you-go or upgrade to Pro, Education or Team. Limit types are listed (TPM, RPS per model, audio seconds, OCR pages per minute), but the values are only in Admin Panel › API › Rate limits — [Mistral docs: tiers](https://docs.mistral.ai/deployment/ai-studio/tier)
- User report, 5 Dec 2026:
  - Chat completions on a Free-plan account return HTTP 402 `{"type":"billing_no_api_budget_configured","message":"You need a subscription to access this API."}` while `GET /v1/models` returns 200.
  - After enabling "API pay-as-you-go" with a per-key spending limit, the same key returns 200 — [GitHub issue](https://github.com/EPF-MDE/MATHutrice/issues/105)
- The old Experiment plan (about 1 RPS, 500K TPM, 1B tokens per month, phone verification, no card) reportedly ran from 2024 to mid-2026, and its help pages now 404. The exact end date is unclear — [freellmapi.co](https://freellmapi.co/free-mistral-api), [aifreeapi](https://www.aifreeapi.com/en/posts/mistral-api-free-tier). Older aggregator pages still describe it as current, but they are stale ([free-llm.com](https://free-llm.com/provider/mistral-ai)).

### Inferences
- **Remove Mistral from the free router**, or add it only as a paid pay-as-you-go fallback with a spending cap.
- **Map 402 errors as well as 429** to "skip provider", because the Free plan still lists models but rejects completions.

### Gaps
- Exact date the Experiment plan ended.
- Whether any free monthly API allowance exists after enabling pay-as-you-go. Not stated.

---

## Q3. Cohere trial keys

### Takeaway
Trial keys are free and recurring, with **1,000 API calls per month across all endpoints**. On top of that are per-minute limits: chat 20/min, rerank 10/min, embed 2,000 inputs/min (images 5/min). An OpenAI-compatible endpoint exists (tools yes, parallel_tool_calls not supported). Trial keys are reportedly limited to non-commercial use.

### Cited Findings
- **Trial per-minute limits** ([Cohere rate limits](https://docs.cohere.com/docs/rate-limits)):
  - Chat (all models): 20 req/min
  - Embed: 2,000 inputs/min
  - Embed images: 5 inputs/min
  - EmbedJob: 5 req/min
  - Rerank: 10 req/min
  - Audio transcription: 5 req/min
  - Tokenize: 100 req/min
  - Parse: 500 req/min
  - Default (other endpoints): 500 req/min
- **Monthly cap:** "Trial keys (and prod keys on newer Chat model variants) are limited to 1,000 API calls a month" ([Cohere rate limits](https://docs.cohere.com/docs/rate-limits)).
  - The cap covers all endpoints. Overages return a "Trial keys are throttled" error ([Going Live](https://docs.cohere.com/docs/going-live), via search).
  - The count resets each calendar month, and trial calls are not billed (secondary: [apidog](https://apidog.com/blog/cohere-api)).
- **Non-commercial use** of trial keys is stated only by third parties ([pricepertoken](https://pricepertoken.com/endpoints/cohere/free), [benchlm](https://benchlm.ai/md/free-tier/cohere.md)). Not confirmed on an official page in this research.
- **Model catalog** ([Cohere models](https://docs.cohere.com/docs/models)): context / max output, then capabilities.
  - `command-a-plus-05-2026`: 128k / 64k. Vision yes, reasoning yes, agentic.
  - `command-a-03-2025`: 256k / 8k. Tool use yes.
  - `command-a-reasoning-08-2025`: 256k / 32k. Reasoning yes.
  - `command-a-vision-07-2025`: 128k / 8k. Vision yes.
  - `command-a-translate-08-2025`: 8k / 8k.
  - `command-r7b-12-2024`: 128k / 4k. Tool use yes.
  - `command-r-08-2024` and `command-r-plus-08-2024`: 128k / 4k.
  - `north-mini-code-1.0`: 256k / 64k. Agentic coding; "available on the Cohere API for evaluation".
  - `north-small-translate-1.0`: 16k / 16k.
  - Aya: `tiny-aya-global`, `tiny-aya-earth`, `tiny-aya-fire`, `tiny-aya-water` (8k / 8k); `c4ai-aya-expanse-32b` (128k / 4k); `c4ai-aya-vision-32b` (16k / 4k, vision).
  - Embed: `embed-v5.0-pro`, `embed-v5.0-fast`, `embed-v4.0` (128k, image input), and the v3.0 English/multilingual models, regular and light (512 tokens).
  - Rerank: `rerank-v5.0-pro`, `rerank-v5.0-fast`, `rerank-v4.0-pro`, `rerank-v4.0-fast` (32k); `rerank-v3.5`, `rerank-english-v3.0`, `rerank-multilingual-v3.0` (4k).
  - Other: `parse-v5.0`, `cohere-transcribe-03-2026`, `cohere-transcribe-arabic-07-2026`.
- **Production keys:** Command A+, Command A Reasoning, Command A Translate and Command A Vision are "contact sales". Production keys on these newer variants behave like trial keys ([rate limits](https://docs.cohere.com/docs/rate-limits)).
- **OpenAI compatibility** ([Compatibility API](https://docs.cohere.com/docs/compatibility-api)):
  - Base URL: `https://api.cohere.ai/compatibility/v1` (one example uses `api.cohere.com`).
  - Supported: `tools` (with `strict`), `response_format` JSON Schema, embeddings, and streaming.
  - `reasoning_effort` accepts only `none` or `high`.
  - **`parallel_tool_calls` is unsupported.** Image input is not documented on this page.

### Inferences
- With 1,000 calls per month (about 33 per day), Cohere suits only a low-priority fallback or embed/rerank use, not a main chat route.
- The table doesn't show which trial models offer tool calling. `command-a-03-2025` is the safest tool-calling choice.

### Gaps
- Official data-training or logging policy for trial keys was not found.
- Account requirements (phone, card) were not found.
- Whether every listed model, especially Command A+ and the North models, is callable with a trial key is not explicit.

---

## Q4. GitHub Models catalog and rate-limit tiers

### Takeaway
**GitHub Models is no longer available.**
- 16 Jun 2026: closed to new customers.
- 1 Jul 2026: full retirement announced.
- 16 and 23 Jul 2026: brownouts.
- **30 Jul 2026: fully retired.** The playground, catalog, inference API (models.github.ai / models.inference.ai.azure.com) and BYOK are all gone, including for existing users.

GitHub points users to Azure AI Foundry. Its free low/high/embedding rate-limit tiers are therefore historical only. No models are callable for free.

### Cited Findings
- "As of July 30, 2026, GitHub Models has been fully retired". The playground, model catalog, inference API and BYOK are no longer available. GitHub Models "was a separate service from GitHub Copilot", and the docs point to Azure AI Foundry — [GitHub Docs](https://docs.github.com/en/github-models/use-github-models/prototyping-with-ai-models)
- Changelog entries:
  - [No longer available to new customers (16 Jun 2026)](https://github.blog/changelog/2026-06-16-github-models-is-no-longer-available-to-new-customers)
  - [Being fully retired on July 30, 2026](https://github.blog/changelog/2026-07-01-github-models-is-being-fully-retired-on-july-30-2026)
  - [Now retired (30 Jul 2026)](https://github.blog/changelog/2026-07-30-github-models-is-now-retired/)
- Third-party migration guide: [dev.to](https://dev.to/ahab_indieseek/github-models-retirement-migrate-before-july-30-2026-6gf)

### Inferences
- Remove GitHub Models endpoints from the router entirely.
- Any community list (e.g., cheahjs/free-llm-api-resources) still showing GitHub Models is out of date.

### Gaps
- The pre-retirement catalog and tier limits were not re-collected, because they are no longer relevant to a working router.
- No sign of a free successor. Azure AI Foundry is a paid Azure service.
