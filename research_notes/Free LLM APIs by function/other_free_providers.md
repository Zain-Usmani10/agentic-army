# Other Free LLM API Providers (inference hosts, small/community APIs, coding-tool gateways) — state as of Dec 2026

Scope: everything except OpenRouter (excluded at the user's request), and except the big first-party free tiers (Gemini, Groq, Cerebras, Mistral, NVIDIA NIM, Cloudflare, GitHub Models), which other researchers presumably cover; those are mentioned only where a source compared them. Research date: 2026-12-06. Many details come from aggregators (awesome lists, free-llm.com, pricepertoken.com), and model IDs there are snapshots that change weekly. "Unverified" means I could not confirm it on an official page.

## Q1: Which providers have permanent free tiers and which only give one-time credits, late 2026?

### Takeaway
2026 was a contraction year. Several former free tiers went paid-only: Chutes, Ollama Cloud, LLM7 (prepaid balance from Nov 19), AI21 (API sunset), Reka, Together and probably DeepInfra. The remaining recurring free quotas from this group are: Vercel AI Gateway ($5 per 30 days, documented but renewal is disputed), Kilo Gateway free models (200 req/hr/IP), Cline/OpenCode free models (time-limited promos), Inferbase, Gonka Broker, AxForge, Runcrate, Aion Labs, Cohere trial, Z.ai Flash models, OVHcloud anonymous, Pollinations anonymous, Inpherio, ModelScope and SambaNova. One-time credits are now small: Hyperbolic $1, Fireworks ~$1 (historical), Cerebras $5, OVHcloud $200 Public Cloud trial, Regolo 30 days x 1M tokens/day, Novita referral $10.

### Cited Findings

**(a) Recurring or permanent free quotas**
- **Vercel AI Gateway**: Every Vercel team gets a free tier limited to a subset of models (filter `freeTier=true` in the model list). The free tier has lower per-model rate limits than paid, and going over returns HTTP `429`. Free credits start at the first AI Gateway request. Buying credits moves the team to the paid tier, and "the monthly free credit no longer applies." Free credits can't be used for ZDR. Docs updated 2026-11-13. Base URL `https://ai-gateway.vercel.sh`, with OpenAI-compatible `/v1` paths per Vercel docs; the exact `/v1` path is unverified on the page I fetched. — [Vercel AI Gateway Pricing](https://vercel.com/docs/ai-gateway/pricing)
  - Amount: $5 every 30 days per the documented policy. Community threads report non-renewal, one support agent calling it a "one-time promotional grant," and a card being required to unlock it. — [Vercel community: $5 not renewed](https://community.vercel.com/t/ai-gateway-5-monthly-free-credit-not-renewed/51695); [Vercel community: free credits without card](https://community.vercel.com/t/ai-gateway-free-credits-on-hobby-without-a-credit-card/49074)
- **Kilo Code Gateway (free models)**: No API key or card needed. 200 requests/hour per IP. Base URL `https://api.kilo.ai/api/gateway`. Free model IDs listed: `nvidia/nemotron-3-ultra-550b-a55b:free`, `nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free` (multimodal), `nvidia/nemotron-3.5-lightning:free`, `nvidia/nemotron-3.5-super-vl:free` (multimodal), `kilo-auto/free`, `stealth/glyph-cluster`. Kilo warns the auto-router "may route your requests to providers that log prompts and outputs." NVIDIA endpoints log and may use data. — [mnfst/awesome-free-llm-apis](https://github.com/mnfst/awesome-free-llm-apis)
  - The other awesome list gives a different snapshot: up to 1M context, with IDs `recursive/flint-v1.0:free` and `dots-studio/dots-3-note-preview:free`. — [open-free-llm-api/awesome-freellm-apis](https://github.com/open-free-llm-api/awesome-freellm-apis)
  - Kilo's own docs say the free set rotates; type "free" in the model picker to filter it. Aggregators also give the base URL as `https://ai-gateway.kilo.ai/api/v1`. — [Kilo docs: Using Kilo for free](https://kilo.ai/docs/getting-started/using-kilo-for-free); [free-llm.com Kilo](https://free-llm.com/api/kilo-gateway)
- **OpenCode Zen / OpenCode Console free models**: Official docs list the free IDs `big-pickle`, `tinsel-alpha-free` (Responses API, region-limited), `tidepool-alpha-free`, `seaglass-alpha-free`, `iceman-free`, `deepseek-v4.1-flash-free`, `flint-40b-free`, `hy4-flash-free`, `mimo-v2.6-flash-free`, `nemotron-3.5-lightning-free`, `nemotron-3.5-super-vl-free`, `subq-savant-1.4-free` (has its own daily request cap) and `jev-1.13-free` (System One API, not chat). Endpoint `https://opencode.ai/inference/openai/v1/chat/completions`. Most are free "for a limited time." **"Free chat models require OpenCode. Other clients can't use them,"** so they can't be used from a custom router. Data handling per model:
  - Zero retention: `deepseek-v4.1-flash-free`, `hy4-flash-free`
  - Not trained on, retained 30 days: `tinsel-alpha-free`
  - May be used for training: `big-pickle`, `tidepool`, `seaglass`, `iceman`, `flint-40b`
  - NVIDIA trial terms (logged, no confidential data): the Nemotron models
  — [OpenCode Zen docs](https://opencode.ai/docs/zen/)
  - The aggregator lists base URL `https://opencode.ai/zen/v1` and 18 models. This conflicts with the official docs path above. — [open-free-llm-api list](https://github.com/open-free-llm-api/awesome-freellm-apis)
- **Cline**: Free model `nvidia/nemotron-3.5-lightning-free` (text and vision), registration required. No base URL or limits listed. — [open-free-llm-api list](https://github.com/open-free-llm-api/awesome-freellm-apis)
- **Inferbase** (new in 2026): 5,000 requests/month plus $0.50 of model usage per day. Covers managed models under $2/M output tokens, e.g. GPT-OSS 120B, DeepSeek V4 Flash, Kimi K2.7 Code. No card, no time limit. — [free-llm.com Nov 2026 report](https://free-llm.com/guides/free-llm-apis-november-2026-what-changed)
- **Gonka Broker** (new, decentralized Gonka network): about 1M tokens/month, no rollover. Free-funded requests have a lower `maxRpm`, visible at `/test-auth`. Base URL `https://proxy.gonkabroker.com/v1`. Models: `MiniMaxAI/MiniMax-M2.7`, `deepseek-ai/DeepSeek-V4-Flash-0731`, `zai-org/GLM-5.3-Flash`, plus `BAAI/bge-m3` for embeddings; the lineup rotates. Needs SMS verification with a non-VoIP number, one grant per number. — [mnfst list](https://github.com/mnfst/awesome-free-llm-apis); [free-llm.com](https://free-llm.com/guides/free-llm-apis-november-2026-what-changed)
- **AxForge** (Stockholm): 3M tokens per 30 days, shared across models. Base `https://api.axforge.ai/v1`. Models `qwen3.8-27b`, `qwen3.8-flash-next`, `glm-5.3-flash`, `mimo-v2.6-flash`, all text and vision. Says prompts and completions are not stored, logged or trained on. Card check required, nothing charged. — [mnfst list](https://github.com/mnfst/awesome-free-llm-apis)
- **Runcrate**: Weekly allowance per GitHub account (account must be at least 30 days old), resets Mondays. Base `https://api.runcrate.ai/v1`. Models `deepseek-ai/DeepSeek-V4.1-Flash` (text and image), `zai-org/GLM-5.3-Flash` (text and image), `zai-org/GLM-5.3`, `Qwen/Qwen3.8-Flash`, `openai/gpt-oss-120b`. Google sign-ups need a card. — [mnfst list](https://github.com/mnfst/awesome-free-llm-apis)
- **Aion Labs**: 15 RPM, 20K tokens/day. Base `https://api.aionlabs.ai/v1`. Models `aion-labs/aion-3.0`, `aion-labs/aion-3.0-mini`, `aion-labs/aion-2.0`, `aion-labs/aion-rp-llama-3.1-8b`. Built for roleplay and storytelling. Card verification required. — [mnfst list](https://github.com/mnfst/awesome-free-llm-apis)
- **Inpherio**: Up to 100 calls/day. Models `qwen3.5:2b` and `qwen3.5:0.8b` (both vision, 30 req/hr each) and `granite3.3:2b` (15 req/hr). One request at a time. Runs on independent hosts' hardware, and a safety classifier screens every request. Base `https://inpherio.co.uk/v1`. Email-only account. — [mnfst list](https://github.com/mnfst/awesome-free-llm-apis)
- **Cohere trial key**: 1,000 calls/month, 20 RPM, non-commercial use only, no card. OpenAI-compatible base `https://api.cohere.ai/compatibility/v1`. Vision models: Command A Vision, Aya Vision 32B, Command A+. — [mnfst list](https://github.com/mnfst/awesome-free-llm-apis)
- **Z.ai (Zhipu) Flash models**: GLM-4.7-Flash (200K), GLM-4.6V-Flash (vision), GLM-4.5-Flash (retiring). Limit is 1 concurrent request. Base `https://api.z.ai/api/paas/v4` (intl) or `https://open.bigmodel.cn/api/paas/v4`. No card; overseas phone numbers OK. — [mnfst list](https://github.com/mnfst/awesome-free-llm-apis)
- **OVHcloud AI Endpoints, anonymous tier**: 2 RPM per IP per model, no account needed, EU-hosted. Base `https://oai.endpoints.kepler.ai.cloud.ovh.net/v1`. Models: `gpt-oss-120b`, `gpt-oss-20b`, `Qwen3.5-397B-A17B` (vision), `Qwen3.8-27B` (vision), `Meta-Llama-3_3-70B-Instruct` and others. — [mnfst list](https://github.com/mnfst/awesome-free-llm-apis)
- **SambaNova Free tier**: Production models DeepSeek-V3.1, Llama 3.3 70B and gpt-oss-120b; preview models DeepSeek-V3.2 and Gemma 4 31B. No card. Rate limits not stated. Verified Nov 2026. — [pricepertoken](https://pricepertoken.com/free-ai-api)
- **Novita AI**: One $0 model, Apodex 1.1 Mini. No card needed. — [pricepertoken](https://pricepertoken.com/free-ai-api)
- **ModelScope** (China): 2,000 RPD per user total, up to 500 RPD per model. Requires Alibaba Cloud real-name verification, which is effectively unusable outside mainland China. — [mnfst list](https://github.com/mnfst/awesome-free-llm-apis)
- **SiliconFlow**: Real-name verification since 2026-05-15, which is effectively China-only. — [mnfst list](https://github.com/mnfst/awesome-free-llm-apis)
- **OpenTyphoon (SCB 10X)**: Free "research showcase" API serving Typhoon 2.5 (Thai/English) at 200 RPM. — [free-llm.com](https://free-llm.com/guides/free-llm-apis-november-2026-what-changed)
- **Zro (MoonMath)**: Daily allowance (no number given) on GLM-5.3 Flash and DeepSeek V4.1 Flash. Zero retention. Ships a CLI that launches Claude Code. — [free-llm.com](https://free-llm.com/guides/free-llm-apis-november-2026-what-changed)
- **Alibaba Model Studio**: Newer models (Qwen3.8 Flash and Max) get about 1M free tokens for 90 days. The older-model quota was removed 2026-10-29. This is effectively a one-time trial. — [free-llm.com](https://free-llm.com/guides/free-llm-apis-november-2026-what-changed)

**(c) One-time signup credits**
- **Hyperbolic**: Relaunched serverless inference at `api.hyperbolic.ai/inference/v1`. Phone verification unlocks the API and adds $1. — [free-llm.com](https://free-llm.com/guides/free-llm-apis-november-2026-what-changed)
- **Cerebras**: $5, 30-day trial, granted only after adding a verified payment method. — [pricepertoken](https://pricepertoken.com/free-ai-api)
- **Fireworks**: No credit in current docs. ~$1 was reported historically. Without a card you're limited to 10 req/min. — [pricepertoken](https://pricepertoken.com/free-ai-api)
- **OVHcloud**: Up to $200 trial for new Public Cloud accounts. — [mnfst list](https://github.com/mnfst/awesome-free-llm-apis)
- **Regolo.ai** (Italy, EU, zero retention): 30 days at 1M tokens/day, no card. — [free-llm.com](https://free-llm.com/guides/free-llm-apis-november-2026-what-changed)
- **Novita**: Referral gives $10 to both parties. Signup credit may be $1 (unclear). — [search summary of Novita blog](https://blogs.novita.ai/are-there-any-open-source-llm-api-keys-available/), unverified
- **xAI**: One aggregator lists "$25/month free credits" with `grok-2` and `grok-2-mini`, which is stale. Official xAI docs (now at docs.grok.com) mention no free credits. Current models are grok-4.7, 4.6 and 4.5 (500K context) and grok-4.3 and grok-4.20-0309-* (1M context), all with image input. free-llm.com lists Grok 4.7 as closed and paid. Treat xAI as **paid only**. The old data-sharing credit program is unverified for 2026. — [xAI models docs](https://docs.grok.com/docs/models); [open-free-llm-api list (stale)](https://github.com/open-free-llm-api/awesome-freellm-apis); [free-llm.com](https://free-llm.com/guides/free-llm-apis-november-2026-what-changed)

**Providers that are now NO free (paid or prepaid only)**
- **Chutes**: "We do not offer a free tier at this time." Monthly subscriptions discontinued; PAYG only. Base `https://llm.chutes.ai/v1`. TEE-suffixed models run on confidential compute. — [Chutes pricing](https://chutes.ai/pricing)
  - The open-free-llm-api list still lists Chutes as "Permanent, no card." That entry is stale. — [list](https://github.com/open-free-llm-api/awesome-freellm-apis)
- **Ollama Cloud**: Pricing page lists only "Pay as you go" at $0/month plus per-token charges, with 3 concurrent requests. "Prompt or response data is never logged or trained on." Beam, the last free model, went paid on 2026-11-21. Local Ollama remains free. — [Ollama pricing](https://ollama.com/pricing); [free-llm.com](https://free-llm.com/guides/free-llm-apis-november-2026-what-changed)
  - The open-free-llm-api list still shows "session/weekly limits" free. That entry is stale. — [list](https://github.com/open-free-llm-api/awesome-freellm-apis)
- **LLM7.io**: Moved to a prepaid balance under its Nov 19 terms, and four models were removed. — [free-llm.com](https://free-llm.com/guides/free-llm-apis-november-2026-what-changed)
  - "`turbo` models answered keyless requests as of 2026-11-19," but free access is undocumented and "could end without notice." Keys from dash.llm7.io carry per-token pricing. Base `https://api.llm7.io/v1`. — [mnfst list](https://github.com/mnfst/awesome-free-llm-apis)
- **Together AI**: "Does not currently offer free trials" (verified Nov 2026). Affiliate sites claiming $25–50 signup credits conflict with this and look stale. — [pricepertoken](https://pricepertoken.com/free-ai-api); [getaiperks (conflicting)](https://www.getaiperks.com/en/blogs/23-together-ai-free-credits)
- **DeepInfra**: No confirmed 2026 credit; requires a card or prepayment. A Novita blog's claim of a "$10 monthly" allowance is unverified and conflicts. — [pricepertoken](https://pricepertoken.com/free-ai-api)
- **AI21 Labs**: Jamba API, Maestro and the file library were sunset 2026-08-09. — [free-llm.com](https://free-llm.com/guides/free-llm-apis-november-2026-what-changed)
- **Reka**: The recurring $10/month credit was delisted Aug 2026; now PAYG. — [awesome-free-ai-coding via search](https://awesome.ecosyste.ms/lists/mvalentsev%2Fawesome-free-ai-coding)
- **Nebius**: Card mandatory, signup credit no longer documented. **Nscale**: $5 prepaid top-up required. **Onomeo**: all API models paid. — [free-llm.com](https://free-llm.com/guides/free-llm-apis-november-2026-what-changed)
- **Mistral**: No API credits; the free mode covers Vibe/Studio only, with no API access. Other aggregators conflict with this, so verify. — [pricepertoken](https://pricepertoken.com/free-ai-api)

### Inferences
- For a 429-failover router, the realistic key-based free legs from this group are: Vercel AI Gateway (if the $5 renews), Kilo Gateway (keyless, 200/hr/IP), Inferbase, Gonka Broker, AxForge, Runcrate, Cohere trial, Z.ai GLM Flash, SambaNova and OVHcloud anonymous. Use the Gemini/Groq/Cerebras/NVIDIA/Cloudflare tiers covered elsewhere as the backbone.
- OpenCode Zen and Cline free models are best treated as tied to their own tools, not router targets. OpenCode explicitly blocks other clients.
- One-time credits ($1–$5) are too small to plan around. The exceptions are OVHcloud's $200 (needs Public Cloud signup) and Regolo's 30M tokens over 30 days.

### Gaps
- Vercel's free-tier model list and per-model RPM numbers weren't retrieved; see the vercel.com/ai-gateway/models?freeTier=true page.
- No current official confirmation for Featherless, Kluster.ai, Upstage ($10 / 3-month trial reported earlier in 2026, not reconfirmed), Perplexity, Replicate, Modal or Lepton. I found no evidence of current free LLM API credits for any of them; Lepton was absorbed by NVIDIA in 2025, which is background knowledge, not verified here. Featherless is flat-rate subscription, and a compliance table flags its individual plans as prototyping-only. Kluster terms are "ambiguous on API use." — [search result summary](https://openrouter.ai/blog/tutorials/free-llm-apis-compared/), weak sourcing
- I couldn't retrieve the cheahjs/free-llm-api-resources README: GitHub returned 404 and the mintlify mirror returned 410. The repo may have moved or been removed.

## Q2: Which free endpoints support tool calling and/or vision?

### Takeaway
Few free-tier sources state tool calling explicitly. Vision is better documented. Puter.js explicitly documents OpenAI-style `tools` / `tool_calls` and image/video input, but it is browser and user-pays oriented. For agentic use, the safest free tool-calling bets are the OpenAI-compatible gateways serving modern models (Kilo, Vercel, Inferbase, AxForge, Runcrate, Gonka), but each must be tested per model.

### Cited Findings
- **Puter.js**: `tools` array of JSON-Schema functions → `message.tool_calls` → reply with `role: "tool"`. OpenAI models have a built-in `web_search` tool. Vision via the `media` arg (URL, Puter path or File). Over 500 models, including `gpt-5.4-nano` (default), `claude-sonnet-4-6` and `gemini-3.5-flash-lite`. Failed requests can retry on another provider, up to 3 attempts. Node.js is listed as a platform, but all examples are browser-based. No OpenAI-compatible REST endpoint is mentioned. — [Puter AI chat docs](https://docs.puter.com/AI/chat/)
- **Puter "User-Pays" model**: Each signed-in Puter user has a free monthly allowance (amount unstated) and pays their own usage. The developer pays $0 for users but pays their own usage "like any other user." So a solo developer's own agent draws on the developer's personal allowance. — [Puter user-pays docs](https://docs.puter.com/user-pays-model/)
- **Pollinations, anonymous**: Single text model "GPT-6 Luna", no reasoning. Prompts capped at 16,000 chars, replies at 1,500 tokens. One request at a time per IP with 45 s spacing, 100 text replies/day (resets 00:00 UTC). Over the limit it returns **HTTP 402** with Retry-After, not 429 (HEAD returns 429). The router must treat 402 as rate-limited. OpenAI-style POST to `text.pollinations.ai/openai` or `/v1/chat/completions`. An enter.pollinations.ai key removes the IP limit and unlocks all models, but that is paid; x402 at $0.01/request in USDC on Base. Tool calling, vision and logging are not documented on that page. — [Pollinations APIDOCS](https://raw.githubusercontent.com/pollinations/pollinations/master/APIDOCS.md)
- **Vision-capable free models in this group**:
  - Kilo: `nemotron-3.5-super-vl:free`, `nemotron-3-nano-omni-30b-a3b-reasoning:free`
  - OpenCode: `nemotron-3.5-super-vl-free`
  - Cline: nemotron-3.5-lightning-free, listed as Text+Vision
  - AxForge: all four models
  - Runcrate: DeepSeek-V4.1-Flash, GLM-5.3-Flash
  - Inpherio: qwen3.5 models
  - OVHcloud: Qwen3.5-397B, Qwen3.8-27B, Qwen2.5-VL-72B, Mistral-Small-3.2
  - Z.ai: GLM-4.6V-Flash
  - Cohere: Command A Vision, Aya Vision
  — [mnfst list](https://github.com/mnfst/awesome-free-llm-apis); [OpenCode docs](https://opencode.ai/docs/zen/); [open-free-llm-api list](https://github.com/open-free-llm-api/awesome-freellm-apis)
- **Ollama Cloud** supports tool calling ("cloud models trained for tools are tested with agent workflows"), but it is no longer free. — [Ollama pricing](https://ollama.com/pricing)
- **LLM7** docs have "Function calling" and "Image recognition" guides, but don't say which models support them. — [LLM7 docs](https://docs.llm7.io/)
- **FreeInference** (Harvard SEAS MadSys Lab) offers both OpenAI- and Anthropic-compatible endpoints and works with Claude Code via two env vars, which implies tool-use support. The lab studies agent traffic, so don't send private data. — [free-llm.com](https://free-llm.com/guides/free-llm-apis-november-2026-what-changed)

### Inferences
- Coding-agent gateways (Kilo, OpenCode, Cline, Zro, FreeInference) are built for agentic tool use, so tool calling is very likely supported on their free models. Only FreeInference and Zro are usable from arbitrary clients with an explicit Claude-Code-style integration.
- Pollinations' anonymous tier (1 model, 1,500-token replies, 45 s spacing) is unsuitable for agentic repo editing.

### Gaps
- No official per-model tool-calling matrix exists for Kilo, Vercel's free tier, Inferbase, Gonka, AxForge or Runcrate. Test with a probe request in the router.
- Puter's exact monthly free allowance and whether it works headless or server-side are undocumented on the pages fetched.

## Q3: New free providers in 2026 not on the usual lists; reliability and privacy risks of community endpoints

### Takeaway
New in 2026: FreeInference (Harvard), Inferbase, Zro/MoonMath, Gonka Broker, OpenTyphoon, AxForge, Runcrate, Inpherio, Agnes AI and Perch AI. Also mentioned but undetailed: AnyAPI, GonkaRouter, NovAI and Vectoree, plus a Regolo trial. Community and keyless endpoints (Pollinations, LLM7 turbo, Kilo keyless, Glhf, Inpherio, Gonka) carry real risks: logging, sudden shutdown, non-standard error codes and rotating models.

### Cited Findings
- free-llm.com's Nov 2026 report names as newly free: FreeInference, AnyAPI, Zro, Inferbase, Gonka Broker and OpenTyphoon. New trials: Regolo, GonkaRouter, NovAI and Vectoree. Free-LLM.com tracks 88 providers and 460 free models. — [free-llm.com](https://free-llm.com/guides/free-llm-apis-november-2026-what-changed)
- **Agnes AI**: Base `https://apihub.agnes-ai.com/v1`. Models `agnes-3.0-flash`, `agnes-2.5-flash` (multimodal). About 30 RPM, dynamic. — [open-free-llm-api list](https://github.com/open-free-llm-api/awesome-freellm-apis)
- **Perch AI**: Models `perch-ai/glm-5.3-flash`, `perch-ai/crouton-alpha`. No base URL listed. — [open-free-llm-api list](https://github.com/open-free-llm-api/awesome-freellm-apis)
- **Glhf.chat**: Claims "unlimited for free models." Base `https://glhf.chat/api/openai/v1`. Lists old Llama 3.1 70B, so this entry may be stale. — [open-free-llm-api list](https://github.com/open-free-llm-api/awesome-freellm-apis)
- The open-free-llm-api list (snapshot 2026-12-06, 23 providers) has self-reported limits and conflicting context values, and points to freellm.net for live status. — [open-free-llm-api list](https://github.com/open-free-llm-api/awesome-freellm-apis)
- Free-status churn in Nov 2026:
  - DeepSeek V4.1 Flash, Gemma 4 and GPT-OSS moved to paid on one platform; the source is ambiguous about which.
  - Gemini 2.5 is closed to new accounts.
  - Scaleway's GLM-5.2 free period ended Nov 16.
  — [free-llm.com](https://free-llm.com/guides/free-llm-apis-november-2026-what-changed)
- Privacy:
  - Kilo auto-free may route to providers that log.
  - NVIDIA-backed free models are logged.
  - OpenCode's `big-pickle`, `tidepool`, `seaglass`, `iceman` and `flint` may be used for training.
  - FreeInference studies agent traffic.
  - Zero-retention options: Zro, Regolo, AxForge (self-claimed), OpenCode `deepseek-v4.1-flash-free` and `hy4-flash-free` (OpenCode-only), and Ollama Cloud (paid).
  — sources as cited above

### Inferences
- For a privacy-sensitive repo, prefer AxForge, Zro, Regolo (trial) or the Vercel AI Gateway paid ZDR. Avoid Kilo auto-free, NVIDIA-backed `:free` models, FreeInference and Pollinations for proprietary code.
- Router design: treat 402 (Pollinations), "quota exhausted" 403s and queue-full rejections as failover signals, not just 429. Use model-list endpoints at startup, because free catalogs rotate weekly.

### Gaps
- No base URLs, numeric limits or tool-calling details found for FreeInference, Zro, AnyAPI, GonkaRouter, NovAI or Vectoree.
- No r/LocalLLaMA or HN primary threads were retrieved; the search returned only roundups.
