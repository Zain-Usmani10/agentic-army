# Free API Access from Chinese Model Labs and Inference Platforms (as of Dec 2026)

Scope note: Research done 2026-12-06 with about 15 tool calls. Two official pricing/quota pages were fetched directly (Z.ai pricing, Alibaba Model Studio new-user free quota) along with the DeepSeek pricing doc and SiliconFlow's international pricing page. Most other figures come from third-party aggregators, which often contradict each other. Every item says whether it is OFFICIAL or THIRD-PARTY. The cheahjs/free-llm-api-resources GitHub README returned 404 at both the repo URL and the raw URL, so it could not be used.

## Router-ready summary (best current evidence)

PERMANENTLY FREE (no expiry stated by the official source):
| Provider | Model ID | Context | Tools | Vision | Reasoning | Base URL | Free limits | Confidence |
|---|---|---|---|---|---|---|---|---|
| Z.ai (intl) | `glm-4.7-flash` | 128K (3rd-party) | not confirmed | No | Yes ("Code, Reasoning") | `https://api.z.ai/api/paas/v4` | ~1 concurrent request; ~1 req/s; ~1,000 req/day (3rd-party, unverified) | Free status OFFICIAL; limits THIRD-PARTY |
| Z.ai (intl) | `glm-4.5-flash` | 128K (3rd-party) | not confirmed | No | not stated | same | same | Free status OFFICIAL |
| Z.ai (intl) | `glm-4.6v-flash` | not stated | not confirmed | Yes | not stated | same | same | Free status OFFICIAL |
| iFlytek | Spark Lite | not found | not found | No | No | not found | "free to use" per HTTP API docs (3rd-party report) | THIRD-PARTY, unverified |
| ModelScope (Alibaba community hub, not Model Studio) | e.g. `Qwen/Qwen2.5-Coder-32B-Instruct`, QwQ-32B | — | — | — | — | `https://api-inference.modelscope.cn/v1` | 2,000 req/day total, 500/day per model | THIRD-PARTY |
| SiliconFlow (.cn) | small models, e.g. `Qwen/Qwen3-8B`, `deepseek-ai/DeepSeek-R1-Distill-Qwen-7B`, `THUDM/GLM-4-9B-0414` (lists conflict) | — | — | — | some (R1 distills) | `https://api.siliconflow.cn/v1` | Often quoted 1,000 RPM / 50K TPM, but probably not an official free-tier number | THIRD-PARTY, conflicting |

ONE-TIME TRIAL CREDITS:
| Provider | Grant | Expiry | Region / ID | Confidence |
|---|---|---|---|---|
| Alibaba Model Studio (intl, Singapore) | ~1M tokens per eligible model, counted separately per model and per snapshot | 90 days | Singapore region only | OFFICIAL (per-model list not confirmed) |
| SiliconFlow international (siliconflow.com) | "$1 in free credits" | not stated | — | OFFICIAL (pricing FAQ) |
| SiliconFlow China (.cn) | ¥14 (3rd-party) | not stated | Likely needs Chinese phone (not confirmed) | THIRD-PARTY |
| Baidu Qianfan | 1M tokens for each of 17 preset models | 3 months | not stated | THIRD-PARTY |
| ByteDance Doubao (Volcengine) | 500K tokens per model | not stated | ID verification needed to continue | THIRD-PARTY |
| iFlytek | 80 CNY credit | 3 months | — | THIRD-PARTY |
| Moonshot | ¥15 (~3 months) OR 1M / 5M tokens (sources conflict) | ~3 months | platform.moonshot.cn wants personal/enterprise verification | THIRD-PARTY, conflicting |
| MiniMax | ¥15 voucher, 2 months | 2 months | — | THIRD-PARTY, contradicted |
| DeepSeek | No confirmed signup credit | — | — | OFFICIAL doc mentions only a "granted balance" |

## Qwen 3.8 family: models, release dates, open-weight status, free API routes

### Takeaway
Qwen 3.8 launched in August–September 2026. It includes qwen3.8-max (open-weighted as Qwen3.8-2.4T-A95B, 2.4T total / 95B active, custom license), Qwen3.8-27B (Apache 2.0, multimodal), qwen3.8-flash (hosted version of open Qwen3.8-Flash-Next, 125B-A6B), plus Omni-Flash and LiveTranslate. The only official free API route is Model Studio's Singapore new-user quota (~1M tokens per model, 90 days). Per the official page, qwen3.8-max-0902 lost its free quota on 2026-11-15. Alibaba's old open-ended free tier reportedly ended on 15 April 2026. Note that Qwen4-Max reportedly launched on 2026-11-16.

### Cited Findings
- Official Model Studio deep-thinking docs list the model IDs `qwen3.8-max`, `qwen3.8-flash`, `qwen3.8-27b`, `qwen3.8-2.4t-a95b`. The model list describes qwen3.8-flash as "Fast and low-cost" and also lists `qwen4-max` (under visual understanding) — [Alibaba Cloud deep thinking](https://www.alibabacloud.com/help/en/model-studio/deep-thinking); [Model Studio models](https://www.alibabacloud.com/help/en/model-studio/models) (seen via search summary, not fetched directly)
- Qwen3.8-Max: API ID `qwen3.8-max`; open weights `Qwen3.8-2.4T-A95B`; 2.4T total / 95B active; API released Aug 3, 2026. Context is 1M by default on the hosted API and 262,144 native for the open weights. Open weights are text-only; the hosted version adds vision input and a non-thinking mode. Open weights always think. Reasoning effort is adjustable. License is the custom "Qwen3.8-Max License", which requires a separate license for model-as-a-service or assistant businesses above $50M revenue. Price is $2/$6 per M tokens in Singapore and $1.65/$4.951 in US Virginia — [Lindy](https://www.lindy.ai/blog/qwen-3-8)
- Qwen3.8-27B: dense, released Aug 14, 2026, Apache 2.0. Takes text, image and video input. Context is 262,144 native, up to ~1M. Thinking can be switched off per request. Hosted as `qwen3.8-27b` in Singapore only at $0.50/$3 — [Lindy](https://www.lindy.ai/blog/qwen-3-8). Wikipedia also lists the 27B on Aug 14, 2026 — [Wikipedia: Qwen](https://en.wikipedia.org/wiki/Qwen)
- Qwen3.8-Flash-Next: open weights, 125B total / 6B active MoE (~180B counting 51B n-gram embedding params), released Aug 26, 2026, Qwen Community License 1.0. Hosted as `qwen3.8-flash` with a 1M context and built-in tools, at $0.15/$0.47 in Singapore and $0.113/$0.382 in US Virginia — [Lindy](https://www.lindy.ai/blog/qwen-3-8)
- `qwen3.8-omni-flash` (Sept 18, 2026) has a 1M context and takes text/image/audio/video input. Lindy says it is excluded from the free trial. `qwen3.8-livetranslate-flash-realtime` also launched Sept 18 — [Lindy](https://www.lindy.ai/blog/qwen-3-8)
- No Qwen3.8 coder or VL-branded models appeared in the sources found. Vision comes through the hosted Max, the 27B and Omni-Flash.
- QwenCloud says qwen3.8-flash is reachable through an OpenAI-compatible Singapore endpoint and is "fully compatible with both OpenAI and Anthropic API protocols" — [QwenCloud Qwen3.8-Flash](https://www.qwencloud.com/models/qwen3.8-flash)
- OFFICIAL free quota (page updated Nov 28, 2026): each eligible model typically gets 1M tokens. Quotas cannot be merged or transferred, and each snapshot counts as a separate model. Validity is 90 days from the latest of Model Studio activation, the model's release date, or request approval. Free quotas exist only in the Singapore region. Account info must be completed before activation (required since Sept 15), and the quota appears automatically within about 2 hours. It covers real-time inference only, not batch, and RAM users share it. The "Free Quota Only" toggle is off by default. When it is on, calls return HTTP 403 `AllocationQuota.FreeTierOnly` once the quota runs out; when it is off, usage past the quota is billed. qwen3.8-max is named as an example. `qwen3.8-max-0902` is on the removed-quota list dated 2026-11-15 — [Alibaba Cloud new free quota](https://www.alibabacloud.com/help/en/model-studio/new-free-quota)
- Third-party sources say qwen3.8-max, qwen3.8-27b and qwen3.8-flash each get 1M tokens for 90 days in Singapore — [Lindy](https://www.lindy.ai/blog/qwen-3-8); [Layer3 Labs](https://www.layer3labs.io/guides/how-to-use-qwen-3-8-max). The official page does not confirm per-model eligibility for flash or 27b.
- The old open-ended Qwen free tier reportedly ended on 15 April 2026 — [freellmapi/aggregator search summary](https://freellmapi.net/) (THIRD-PARTY)
- ModelScope's API inference (`https://api-inference.modelscope.cn/v1`) offers 2,000 req/day (500/day per model) on Qwen models such as `Qwen/Qwen2.5-Coder-32B-Instruct` and QwQ-32B. The FAQ says email signup works without a Chinese ID — [freellm.net](https://freellm.net/blog/china-free-llm-ecosystem) (THIRD-PARTY)

### Inferences
- A router should treat Qwen as trial-only. Turn on "Free Quota Only" so the quota cannot silently turn into a bill. It also means the exhausted state comes back as HTTP 403, not 429, so the router must fail over on 403 `AllocationQuota.FreeTierOnly` too.
- Each snapshot gets its own quota, so calling a dated snapshot after the alias quota runs out may give extra free tokens. This is not verified, and removed snapshots such as qwen3.8-max-0902 get nothing.
- The official intl OpenAI-compatible base URL is normally `https://dashscope-intl.aliyuncs.com/compatible-mode/v1`. That comes from prior knowledge and was not re-verified in this session.

### Gaps
- No official per-model free-quota list for Qwen3.8 was retrieved, and the free-tier RPM was not found.
- Data-logging terms for Model Studio were not checked.
- No official Alibaba release announcement was found. Dates come from Lindy and Wikipedia.
- No information was found on whether Qwen3.8 coder or VL variants exist.

## Z.ai: which GLM models are free forever, and their limits

### Takeaway
The official Z.ai (international) pricing lists exactly three free models: GLM-4.7-Flash, GLM-4.5-Flash and GLM-4.6V-Flash (vision). All three are free for input, cached input and output. GLM-5.3-Flash and GLM-5.3-FlashX are PAID despite the "Flash" name. Free-tier limits are not officially published. Third-party reports say 1 concurrent request, ~1 req/s and ~1,000 req/day.

### Cited Findings
- OFFICIAL pricing: GLM-4.7-Flash, GLM-4.5-Flash and GLM-4.6V-Flash are "Free" for input, cached input and output. GLM-5.3-Flash costs $0.15/$0.50, GLM-4.7-FlashX $0.07/$0.40, GLM-4.6V-FlashX $0.04/$0.40. The flagship GLM-5.4 costs $1.4/$4.4 — [Z.ai pricing](https://docs.z.ai/guides/overview/pricing)
- Model IDs are `glm-4.7-flash` (128K context, code and reasoning), `glm-4.5-flash` (128K) and `glm-4.6v-flash` (vision). Base URL is `https://api.z.ai/api/paas/v4`. Limits are "~1 request/second" and "~1,000 requests/day". The free tier is called "Permanent" but also "subject to change", and its limits "have changed more than once in the past year". No card is required. Last updated December 2026 — [free-llm.com Z.AI](https://free-llm.com/api/z-ai) (THIRD-PARTY)
- Most sources put free GLM-4.7-Flash at 1 concurrent request — [toolnavs](https://toolnavs.com/en/article/1100-zai-released-glm-47-flash-weights-and-api-free-tier-1-concurrency-and-launched-f); [developersdigest](https://www.developersdigest.tech/models/free-api/zai). Another source says no RPM/TPM/concurrency values are published and the rate-limit docs point to a logged-in console page. A July 2026 report says Zhipu raised default GLM API concurrency, without clarity on whether that covers the free tier — [startupfortune](https://startupfortune.com/?p=15269)
- Phone verification is reportedly needed on the China-side Zhipu BigModel platform (open.bigmodel.cn) — [free-llm.com Zhipu BigModel](https://free-llm.com/api/zhipu-bigmodel)
- Conflict: freellm.net says GLM-5.3-Flash is free on `https://open.bigmodel.cn/api/paas/v4` — [freellm.net](https://freellm.net/blog/china-free-llm-ecosystem). Official Z.ai intl pricing lists GLM-5.3-Flash as paid. The China BigModel platform may differ; this was not verified.

### Inferences
- For a router, rank `glm-4.7-flash` first among the Z.ai free models, then `glm-4.5-flash`, and use `glm-4.6v-flash` for image inputs. With concurrency at 1, parallel calls will 429 quickly, so the router should serialize calls to Z.ai.
- The China-side BigModel console may offer more free Flash models but likely needs a Chinese phone. Use api.z.ai from outside China.

### Gaps
- No official docs page was retrieved for free-tier rate limits, tool-calling support or the context of glm-4.6v-flash. Fetching the docs.z.ai GLM-4.7-Flash page returned 404.
- Z.ai data retention and training-use terms for free models were not checked.

## SiliconFlow: permanently free models and RPM/TPM

### Takeaway
On the official international pricing page (siliconflow.com), no models are marked Free. The only grant is "$1 in free credits". Free models appear to exist mainly on the China platform (siliconflow.cn, `https://api.siliconflow.cn/v1`), and third-party lists of them conflict. The widely quoted "1,000 RPM / 50K TPM" figure is probably the L0 tier ceiling for paid models, not an official free-tier number.

### Cited Findings
- OFFICIAL intl pricing: no model is marked Free. The FAQ says you "can start with $1 in free credits". No base URL is on the page; it links to docs.siliconflow.com — [SiliconFlow pricing](https://www.siliconflow.com/pricing)
- Third-party free-model lists for .cn conflict: `Qwen/Qwen3-8B` (most cited), DeepSeek-R1-Distill-Qwen-7B, DeepSeek-OCR, `THUDM/GLM-4-9B-0414`, Hunyuan-MT-7B, Xing4.0-29B and BAAI embeddings — [search summary of xyzs996, therouter.ai, freellmapihub (checked 2026-12-01), yangmao](https://freellmapihub.com/p/siliconflow); [therouter.ai](https://therouter.ai/blog/siliconflow-free-models-routing-guide/)
- freellm.net lists `deepseek-ai/DeepSeek-R1-Distill-Qwen-32B`, `Qwen/Qwen2.5-7B-Instruct` and `BAAI/bge-large-zh-v1.5` as free, with 1,000 RPM / 50,000 TPM, base URL `https://api.siliconflow.cn/v1`, and no card — [freellm.net](https://freellm.net/blog/china-free-llm-ecosystem) (updated Nov 7, 2026)
- One source says the 1,000 RPM figure is the L0 paid ceiling and that free models have fixed per-model limits shown on their model pages. Generic docs give 1,000–10,000 RPM and 50K–5M TPM — [therouter.ai guide](https://therouter.ai/blog/siliconflow-api-complete-guide/)
- yangmao.ai (updated 2026-06-24) gives ¥14 credit on signup for .cn, with RPM/TPM that "varies", and also mentions other conflicting offers (20M tokens over 14 days; 2M tokens) — [yangmao.ai](https://yangmao.ai/en/providers/siliconflow/free-tier/)

### Inferences
- Outside China, siliconflow.com offers only $1 in trial credit. The .cn free models historically required a Chinese phone number to register. That comes from prior knowledge, not a source confirmed this session. Free models on SiliconFlow are small (≤9B, or distills), so they belong at the bottom of a fallback list.

### Gaps
- No authoritative current list of free models or per-model limits was found. The official model-square page was not fetched.

## Do DeepSeek, Moonshot, MiniMax give free signup credits to international users?

### Takeaway
DeepSeek: the official docs show no signup credit, only a "granted balance" mechanism, so treat it as paid-only. Moonshot and MiniMax: third-party claims of ¥15 vouchers or 1M–5M tokens exist, but these appear tied to the China platforms, conflict with each other, and one aggregator treats both as paid-only internationally. Assume no reliable free international credit.

### Cited Findings
- OFFICIAL DeepSeek: model IDs are `deepseek-flash` (DeepSeek-V4.1-Flash-1017; the aliases `deepseek-v4-flash` and `deepseek-v4-flash-vision-exp` map to it) and `deepseek-v4-pro` (V4-Pro-0813). Both have a 1M context and 384K max output. Both support thinking and non-thinking modes (thinking is the default), tool calls, JSON output, and the Responses and Anthropic APIs. Only flash supports vision. Flash costs $0.15/$0.6 off-peak and $0.3/$1.2 peak; off-peak is half price. Base URLs are `https://api.deepseek.com` and `https://api.deepseek.com/anthropic`. There is no free-credit offer, only a "granted balance" that is used first — [DeepSeek pricing](https://api-docs.deepseek.com/quick_start/pricing)
- freellm.net says the official DeepSeek API requires paid top-ups. Free DeepSeek access is through third parties: NVIDIA NIM (`deepseek-ai/deepseek-v4.1-flash`, 1,000 credits, `https://integrate.api.nvidia.com/v1`), Chutes and Cloudflare Workers AI — [freellm.net](https://freellm.net/blog/china-free-llm-ecosystem)
- china-llm.com lists a DeepSeek "new-account sign-up credit" whose amount could not be verified. It lists Moonshot (platform.moonshot.ai) and MiniMax (platform.minimax.io) as "no standing free tier confirmed" and paid-only. Its dates are unclear (updated Sept 16, 2026; verified 2026-06-26) — [china-llm.com](https://china-llm.com/blog/chinese-llm-api-free-tiers)
- Moonshot claims: ¥15 on signup at platform.moonshot.cn, which requires personal or enterprise verification, valid ~3 months. Other pages say 5M or 1M tokens for new developers — [yangmao Kimi](https://yangmao.ai/en/providers/kimi/); [yangmao deal](https://yangmao.ai/en/deals/moonshot-kimi-free-api-credits-2026/)
- MiniMax claim: a ¥15 voucher valid 2 months — [aifreeplan](https://aifreeplan.com/en/guides/free-ai-api-tokens-2026) (THIRD-PARTY)

### Inferences
- For a free router, DeepSeek, Kimi and MiniMax models are better reached through third-party free hosts (NVIDIA NIM, OpenRouter :free and similar) than through first-party APIs. Those hosts are outside this file's scope.

### Gaps
- The official platform.moonshot.ai and platform.minimax.io pricing/promotion pages were not fetched because of the tool budget. Current model IDs, contexts and international signup credits for Kimi and MiniMax remain unverified.

## Other providers: Baidu Qianfan, Tencent Hunyuan, ByteDance Volcengine/BytePlus, StepFun, iFlytek Spark

### Takeaway
Evidence is thin and entirely third-party. Baidu reportedly gives 1M tokens per model across 17 preset models for 3 months, and ERNIE is said to have been "free since April 2025", which conflicts with the per-model grant. Doubao reportedly gives 500K tokens per model with ID verification. iFlytek Spark Lite is reportedly free, plus 80 CNY of credit for 3 months. No API free tier was found for Tencent Hunyuan, and nothing was found for StepFun.

### Cited Findings
- Baidu Qianfan: 1M tokens for each of 17 preset models, 3 months from first activation, no card. ERNIE "free since April 2025", API-only. Doubao: 500K free tokens per model for new accounts, ID verification needed to continue, possibly China-only. iFlytek Spark Lite is "free to use" per the official HTTP API docs, plus 80 CNY of credit for 3 months. Tencent Hunyuan: free only through the Yuanbao app and WeChat — [search summary citing freellmapi.net, pickurai.ai, china-llm.com, free-llm.com](https://freellmapi.net/); [pickurai](https://pickurai.ai/ai-use-cases/chinese-ai-models-pricing) (all THIRD-PARTY, unverified)

### Inferences
- Most of these platforms (Volcengine, Qianfan China, iFlytek, Tencent Cloud China) historically need Chinese real-name or phone verification. That comes from prior knowledge, not a source confirmed this session, so they are low-value for a user outside China.

### Gaps
- No exact model IDs, base URLs, RPM, context, or international (BytePlus ModelArk, Qianfan intl) terms were found for Baidu, Tencent, ByteDance, StepFun or iFlytek. Official pages would need to be fetched to fill these gaps.
