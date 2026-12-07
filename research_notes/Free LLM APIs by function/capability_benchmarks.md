# Capability Benchmarks of Free-Tier-Available Models by Function (as of Dec 6, 2026)

Method note: 16 searches and fetches on Dec 6, 2026. Most numbers come from aggregators (llm-stats, BenchLM, Artificial Analysis) and vendor reports, not from primary leaderboards. The primary boards (swebench.com, gorilla BFCL, gui-agent grounding board, HF MTEB) either returned no table or were not fetched. **Treat every SWE-bench and OSWorld number below as vendor self-reported unless it is marked otherwise.**

Several candidate names in the brief are already out of date. Qwen has shipped Qwen4 (Qwen 3.8 came before it). Kimi is at K3.1 Pro, GLM at 5.3/5.4, MiniMax at M4, DeepSeek at V4.1, and Gemini at 4 (Carbon/Neon/Hydrogen) with 3.8 Flash. Details are in Q1.

---

## Q1. What are the latest versions of each open model family as of Dec 2026, with release dates?

### Takeaway
The newest open-weight frontier releases are Kimi K3.1 Pro (weights Nov 4, 2026), Amazon Ergo (Dec 1), Tencent Hy4 (Nov), DeepSeek V4.1 Flash 1017 (Oct 17), GLM-5.3 (Aug 18), MiniMax M3.1 Flash (Oct 23), Qwen 3.8 27B (Aug) and Qwen4 35B-A3B (Dec 4, Apache 2.0). MiniMax M4 (Dec 3) and GLM-5.4 (early Dec) are API-only for now, with weights "promised".

### Cited Findings
**Kimi (Moonshot)**
- Kimi K3.1 Pro was announced Oct 24, 2026, and its weights have been on Hugging Face since early November. It uses a custom "Kimi K3.1 Pro License" with a $20M model-as-a-service clause. Context is 1,048,576 tokens, input is text/image/video, and the price is $2/$10 per 1M tokens — [DigitalApplied](https://www.digitalapplied.com/blog/minimax-m4-vs-kimi-k3-1-pro-vs-amazon-ergo-vs-glm-5-4)
- Sources disagree on the launch day (Oct 23 vs Oct 24). The weights date is given as Nov 4, 2026 — [AgentsPulse](https://agentspulse.github.io/tutorials/best-open-weight-models/); [search summary incl. the-decoder](https://the-decoder.com/minimax-m4-ties-kimi-k3-1-pro-as-the-top-open-chinese-ai-model-while-cutting-task-costs-by-more-than-half/)
- Kimi K3.1 Pro is "the highest-ranked open weights model" on the AA Intelligence Index v5.0.2, with a score of 47 — [Artificial Analysis](https://artificialanalysis.ai/models/open-source)
- Older versions still cited on boards: Kimi K3 (OSWorld-Verified 84.8%, per an Oct 2026 snapshot), Kimi K2.6 and Kimi K2.5 — [LLMLearner](https://llmlearner.com/rankings/osworld-verified); [llm-stats](https://llm-stats.com/benchmarks/swe-bench-verified)

**MiniMax**
- MiniMax M4 launched Dec 3, 2026 by API. Its weights are not yet released; MiniMax says "within the next few weeks" after security reviews, and has restricted the model's cyber capabilities. Context is 1M, input is text/image/video, and the price is $0.80/$3.10 — [BetaNews](https://betanews.com/article/minimax-m4-model-api-launch/); [DigitalApplied](https://www.digitalapplied.com/blog/minimax-m4-vs-kimi-k3-1-pro-vs-amazon-ergo-vs-glm-5-4)
- The latest downloadable MiniMax model is M3.1 Flash, with weights from Oct 23, 2026 — [AgentsPulse](https://agentspulse.github.io/tutorials/best-open-weight-models/)
- The-decoder reports that M4 ties Kimi K3.1 Pro as the top open Chinese model, and AA scores both at 47 — [the-decoder](https://the-decoder.com/minimax-m4-ties-kimi-k3-1-pro-as-the-top-open-chinese-ai-model-while-cutting-task-costs-by-more-than-half/); [AA leaderboard](https://artificialanalysis.ai/leaderboards/models)

**GLM (Zhipu / Z.ai)**
- GLM-5.4 was opened to the Coding Plan on Nov 23 and to the API around Dec 2–4. It has no public weights and no published licence. Context is 1M, input is text/image/video/file, and the price is $1.40/$4.40 — [DigitalApplied](https://www.digitalapplied.com/blog/minimax-m4-vs-kimi-k3-1-pro-vs-amazon-ergo-vs-glm-5-4)
- The latest open-weight GLM is GLM-5.3, with weights from Aug 18, 2026; a GLM-5.3 Flash variant also exists — [AgentsPulse](https://agentspulse.github.io/tutorials/best-open-weight-models/)
- AA lists "GLM-5.4 Max" at 42 on the Intelligence Index — [AA leaderboard](https://artificialanalysis.ai/leaderboards/models)
- No source covered the current GLM vision model (the GLM-xV line).

**Qwen (Alibaba)**
- Qwen4 35B-A3B was released Dec 4, 2026 as open weights under Apache 2.0. It scores 25 on AA (Xhigh), runs at 230 tok/s, and has a 984k context — [AgentsPulse](https://agentspulse.github.io/tutorials/best-open-weight-models/); [AA open-source](https://artificialanalysis.ai/models/open-source)
- Qwen4 Max scores 43 on AA and is closed and API-only — [AA leaderboard](https://artificialanalysis.ai/leaderboards/models); [search summary](https://www.digitalapplied.com/blog/minimax-m4-vs-kimi-k3-1-pro-vs-amazon-ergo-vs-glm-5-4)
- Qwen 3.8 27B shipped open in Aug 2026. Qwen3.8 Max and Qwen3.8 Flash Next also exist — [AgentsPulse](https://agentspulse.github.io/tutorials/best-open-weight-models/); [BenchLM OSWorld-Verified](https://benchlm.ai/benchmarks/osworld-verified)
- Earlier models still on boards: Qwen3.7 Max/Plus, Qwen3.6 Plus, Qwen3.6-27B, and Qwen3.5-397B-A17B/122B/35B/27B — [llm-stats](https://llm-stats.com/benchmarks/swe-bench-verified)
- No dated release info was found for a Qwen 3.8 Coder or Qwen 3.8 VL model.

**DeepSeek**
- DeepSeek V4.1 Flash 1017 has open weights from Oct 17, 2026. It scores 32 on AA (Max), runs at 184 tok/s, and has a 1M context — [AgentsPulse](https://agentspulse.github.io/tutorials/best-open-weight-models/); [AA open-source](https://artificialanalysis.ai/models/open-source)
- DeepSeek V4 Pro (versions 0424 and 0813) and V4 Flash (0423 and 0731) also exist. AA lists V4 Pro 0813 Max at only 23 — [AA leaderboard](https://artificialanalysis.ai/leaderboards/models); [llm-stats](https://llm-stats.com/benchmarks/swe-bench-verified)
- No source mentioned a new R-series model in 2026.

**Other open-weight models**
- Amazon Ergo: weights since Dec 1, 2026 (626 GB in MXFP4) under a custom licence; text only; 1M context; $1/$3 on Bedrock; AA 38, 326 tok/s — [DigitalApplied](https://www.digitalapplied.com/blog/minimax-m4-vs-kimi-k3-1-pro-vs-amazon-ergo-vs-glm-5-4); [AA open-source](https://artificialanalysis.ai/models/open-source)
- Tencent Hy4 (Nov 2026; AA 35); Inkling 2 Small (Nov 12; AA 31); Beam 1.0 from Reflection AI (AA 18, 344 tok/s) — [AgentsPulse](https://agentspulse.github.io/tutorials/best-open-weight-models/); [AA open-source](https://artificialanalysis.ai/models/open-source)
- Mistral Large 4 (High) scores 26 on AA, runs at 103 tok/s, and has a 1M context. Mistral Medium 3.5 also exists — [AA open-source](https://artificialanalysis.ai/models/open-source); [llm-stats](https://llm-stats.com/benchmarks/swe-bench-verified)
- NVIDIA Nemotron 3.5 Super VL: AA 14, 316 tok/s, 1M context — [AA open-source](https://artificialanalysis.ai/models/open-source)
- Gemma 4: AA lists "Gemma 4 26B A4B Reasoning" at 4, with a 256k context — [AA leaderboard](https://artificialanalysis.ai/leaderboards/models)
- gpt-oss-120b (High) scores 4 on AA v5, with a 131k context. Llama 4 Scout is listed (10M context) without an index score — [AA leaderboard](https://artificialanalysis.ai/leaderboards/models)
- Xiaomi MiMo-V2.6-Pro/Flash, Meta Muse Spark 1.1 and Muse Glimmer 30B appear on OSWorld boards. Meta's open/closed status was not confirmed — [BenchLM](https://benchlm.ai/benchmarks/osworld-verified)

**Gemini / Google (proprietary, but with a free tier)**
- The official model list shows gemini-4-carbon (strongest reasoning), gemini-4-neon, gemini-4-hydrogen ("everyday coding and agentic"), all with 1M context. Also listed: gemini-3.8-flash (stable), gemini-3.6-flash (stable), gemini-3.5-flash-lite and gemini-3.1-flash-lite (stable), and gemini-3.1-pro-preview. gemini-4-argon is deprecated and routes to carbon after Dec 15, 2026. gemini-2.5-pro and 2.5-flash are deprecated and routed elsewhere. Embedding models listed: gemini-embedding-2 (multimodal) and gemini-embedding-001 — [Google AI Studio docs](https://aistudio.google.com/docs/models)
- On the free tier, blogs consistently list 3.5/3.1 Flash-Lite and Gemma 4 (Gemma is free-only). 3.8 Flash and 3.6 Flash are reported free, with tight limits on 3.8 Flash (about 5 RPM, 20 RPD). Sources conflict on whether Gemini 4 Hydrogen is free — [Klymentiev](https://klymentiev.com/blog/gemini-api-free-tier); [imisofts](https://imisofts.com/blog/gemini-api-free-tier-limits/); [freeinference.dev](https://freeinference.dev/providers/google-ai-studio--gemini-api/)
- AA scores: Gemini 4 Neon Xhigh 62, Carbon High 60, Hydrogen Xhigh 54 — [AA leaderboard](https://artificialanalysis.ai/leaderboards/models)

**Grok**
- Grok 4.7 Xhigh: AA 35, 500k context — [AA leaderboard](https://artificialanalysis.ai/leaderboards/models)

### Inferences
- Only two families in the brief have a downloadable model at the frontier right now: Kimi (K3.1 Pro) and, to a lesser degree, DeepSeek (V4.1 Flash). The newest MiniMax and GLM models are API-only for now.
- Free-API hosts (OpenRouter, NVIDIA NIM, Groq, Cerebras and similar) will most likely carry the downloadable versions: Kimi K3.1 Pro, DeepSeek V4.1 Flash, GLM-5.3, MiniMax M3.1 Flash, Qwen 3.8 27B and Qwen4 35B-A3B, and Ergo.

### Gaps
- No exact release dates were found for Gemini 4 models, Gemini 3.8 Flash, Gemma 4, Mistral Large 4, Grok 4.7 or Nemotron 3.5.
- Nothing current was found on Devstral, Codestral, Magistral, Pixtral, Cohere Command A, Llama 4 updates, or GitHub Models' GPT-4.1/4o/5-mini.
- AA v5.0.2 compresses scores: gpt-oss-120b gets 4. Earlier index versions are not comparable.

---

## Q2. Which open-weight models lead on SWE-bench Verified and OSWorld as of late 2026? (Categories 1 and 2: coding and computer use)

### Takeaway
SWE-bench Verified is saturated in the high 70s to low 80s, and every visible score is self-reported. Open-weight leaders include Beam 1.0 (81.6%), DeepSeek-V4-Pro-Max (80.6%), MiniMax M3 (80.5%) and Kimi K2.6 (80.2%); newer models report on harder benchmarks instead (Terminal-Bench 4.x, DeepSWE, SWE-Pro). On OSWorld-Verified, the top open or open-ish models are Kimi K3 (84.8%), Qwen3.8-27B (84.3%) and Holo3-35B-A3B (82.6%). Holo3 is the only one of these from an independent benchmark run.

### Cited Findings
**SWE-bench Verified** (llm-stats, all marked self-reported)
- Beam 1.0 (Reflection AI) scores 0.816, rank #8 overall, and is flagged as the top open-weight model — [llm-stats](https://llm-stats.com/benchmarks/swe-bench-verified)
- Other scores: DeepSeek-V4-Pro-Max 0.806; MiniMax M3 0.805; Qwen3.7 Max 0.804 (closed); MiniMax M2.5 0.802; Kimi K2.6 0.802; DeepSeek-V4-Flash-Max 0.790; Qwen3.6 Plus 0.788; DeepSeek-V4-Flash-0423 0.786; GLM-5 0.778; Mistral Medium 3.5 0.776; Qwen3.6-27B 0.772; Kimi K2.5 0.768; Qwen3.5-397B-A17B 0.764; GLM-4.7 0.738. For comparison: Gemini 3.1 Pro 0.806, Gemini 3 Flash 0.780 — [llm-stats](https://llm-stats.com/benchmarks/swe-bench-verified)
- None of gpt-oss, Devstral, Gemma, Grok, Nemotron or Llama appears in the visible top 50 of 125 — [llm-stats](https://llm-stats.com/benchmarks/swe-bench-verified)
- Another aggregator claims "Ornith-1.5-397B" scores 86% (updated Dec 1, 2026). This was not corroborated anywhere else — [ai-tldr.dev](https://ai-tldr.dev/models/best/open-source-coding/)
- A guide states that "self-hostable" models top out around 71–72% — [DigitalApplied](https://www.digitalapplied.com/blog/best-open-weight-coding-models-self-host-hardware-match-2026)

**Newer coding and agentic benchmarks** (self-reported in vendor reports)
- MiniMax M4 technical report, comparing M4 / Kimi K3.1 Pro / GLM-5.3: Terminal Bench 4.1 56.6 / 68.2 / 40.9; Frontier SWE-v2 38.8 / 34.4 / 30.2; SWE-Marathon 44.0 / 39.2 / 32.9; ProgramBench 40.0 / 31.5 / 19.0; OSWorld v2.1 80.0 / 79.6 / no score — [DigitalApplied](https://www.digitalapplied.com/blog/minimax-m4-vs-kimi-k3-1-pro-vs-amazon-ergo-vs-glm-5-4)
- Amazon Ergo card, comparing Ergo / Kimi K3.1 Pro / GLM 5.3: DeepSWE 74.2 / 77.9 / 69.5; Terminal-Bench 4.0 46.2 / 63.3 / 36.9; AutomationBench-AA (independent) 70.0 / 73.3 / 62.2 — [DigitalApplied](https://www.digitalapplied.com/blog/minimax-m4-vs-kimi-k3-1-pro-vs-amazon-ergo-vs-glm-5-4)
- The two vendor reports give different Kimi scores on the same-named benchmarks: Frontier SWE-v2 is 34.4 in one and 29.3 in the other — [same source](https://www.digitalapplied.com/blog/minimax-m4-vs-kimi-k3-1-pro-vs-amazon-ergo-vs-glm-5-4)
- unLAP MaxxBench (third party, mutated DeepSWE tasks; original → mutated): DeepSeek V4.1 Flash 1017 77.0 → 59.0; GLM-5.3 69.0 → 56.7; DeepSeek V4.1 Flash 74.2 → 55.6; GLM-5.3 Flash 63.4 → 55.1; Qwen3.8 Flash Next 58.7 → 46.1; DeepSeek V4 Flash 0731 53.3 → 28.1 — [AgentsPulse](https://agentspulse.github.io/tutorials/best-open-weight-models/)

**OSWorld-Verified** (BenchLM, Dec 6, 2026)
- Qwen3.8 Max 86.1% (self-reported; open status unclear); Qwen3.8-27B 84.3% (self-reported); Gemini 3.6 Flash 83%; Holo3-35B-A3B (H Company) 82.6% (independent benchmark run, rank 1 of the verified runs); MiMo-V2.6-Pro 82%; MiMo-V2.6-Flash 80.8%; Holo3-122B-A10B 78.8%; Gemini 3.5 Flash 78.4%; Tencent UI-Mate-27B 77%; Gemini 3.5 Flash-Lite 74%; Qwen3.7 Plus 73.3%; Kimi K2.6 73.1%; GPT-5.4 mini 72.1%; MiniMax M3 70.1%; UI-Mate-9B 66.2%; Kimi K2.5 63.3%; Qwen3.5-397B 62.2%; Qwen3.5-27B 56.2%; Qwen3.5-35B-A3B 54.5% — [BenchLM](https://benchlm.ai/benchmarks/osworld-verified)
- llm-stats (updated Nov 2026) names Qwen3.8-27B (84.3%) the top open-source model on OSWorld-Verified, at rank #3 — [llm-stats OSWorld-Verified](https://llm-stats.com/benchmarks/osworld-verified)
- An Oct 2026 snapshot lists Kimi K3 at 84.8%, the best open-weights score, behind Claude Fable 5 at 85.0% — [LLMLearner](https://llmlearner.com/rankings/osworld-verified); [Respan](https://www.respan.ai/models/benchmarks/osworld-verified)
- UI-TARS, OpenCUA and GLM are absent from BenchLM's OSWorld-Verified list — [BenchLM](https://benchlm.ai/benchmarks/osworld-verified)

**ScreenSpot-Pro / GUI grounding**
- ScreenSpot-Pro has 1,581 instructions across 23 professional apps. It measures grounding only, not task completion. On llm-stats, GPT-5.2 leads at 0.863 (self-reported). Tencent POINTS-GUI-G-8B scores 59.9 — [llm-stats ScreenSpot-Pro](https://llm-stats.com/benchmarks/screenspot-pro); [arXiv 2504.07981](https://arxiv.org/abs/2504.07981v1)

### Inferences
- Ranking for agentic coding among free or open models, based on the evidence above: **Kimi K3.1 Pro > MiniMax M4 (API) ≈ DeepSeek V4.1 Flash > GLM-5.3 ≈ Ergo > Qwen 3.8/4 mid-size > Mistral Medium/Large > gpt-oss / Gemma / Llama 4.** Among free Gemini models, Gemini 4 Hydrogen is positioned for agentic coding, if it is in fact free. Otherwise, 3.8 Flash.
- Ranking for computer use / OSWorld: **Qwen3.8 (Max/27B) ≈ Kimi K3/K3.1 Pro ≈ MiniMax M4 > Holo3-35B-A3B (small, independently verified) ≈ Gemini 3.6/3.5 Flash > Xiaomi MiMo-V2.6 > Kimi K2.6 / MiniMax M3.** Holo3-35B-A3B and Qwen3.8-27B are the strongest small, self-hostable computer-use models.
- SWE-bench Verified no longer separates frontier models well. Terminal-Bench 4.x and mutated-task benchmarks such as MaxxBench do, and they suggest contamination: scores drop 10–25 points on mutated tasks.

### Gaps
- swebench.com, tbench.ai and os-world.github.io were not fetched directly, so no independently verified scores were obtained for most models.
- No current Aider Polyglot or LiveCodeBench rankings were found.
- No WebVoyager, Online-Mind2Web or BrowseComp numbers were found for open models.
- No browser-use library benchmark was found that names the best-performing models.
- No current ScreenSpot-Pro scores were found for Holo3, UI-TARS or OpenCUA.

---

## Q3. Which models are known to be poor at tool calling despite good chat scores? (Category 3: function calling, plus categories 4–7)

### Takeaway
There is little hard 2026 evidence about which specific models are poor at tool calling. Research shows open-weight models gain the most when tool calls move away from rigid JSON schemas, which implies more schema errors at baseline. BFCL v4 snapshots conflict, and no tau2-bench open-model numbers were found.

### Cited Findings
**Tool and function calling**
- BFCL v4, April 2026 snapshot: Claude Opus 4.5 (FC) 77.47%, Claude Sonnet 4.5 73.24%, GLM-4.6 (FC thinking) 72.38% (open, MIT, top 5) — [agentsdirectory.dev](https://agentsdirectory.dev/benchmarks/bfcl/)
- BenchLM's July 24, 2026 snapshot puts Qwen3.7 Max first at 75.0% and Qwen3.7 Plus at 72.9%. This conflicts with the April snapshot above — [BenchLM BFCL v4](https://benchlm.ai/benchmarks/bfclV4)
- The official Gorilla page returned no table — [Gorilla BFCL](https://gorilla.cs.berkeley.edu/leaderboard.html)
- A study of 10 models over 6,400 trials found that open-weight models gain the most from natural-language tool formats instead of rigid JSON, sometimes surpassing closed flagships. It also found that "even state-of-the-art models frequently fail to make accurate tool calls" — [arXiv 2510.14453](https://arxiv.org/html/2510.14453v1)
- ToolFailBench separates three failure modes: never calling a needed tool, calling it but ignoring the result, and fabricating information. It notes that aggregate scores hide these differences — [ToolFailBench](https://www.alphaxiv.org/abs/2607.04686.md)
- On τ²-Bench Airline, OpenRouter shows GPT-5.1 at 80.0%. No open-model numbers were confirmed — [OpenRouter](https://openrouter.ai/benchmarks/tau2-bench-airline)
- AutomationBench-AA (independent), testing agentic tool workflows: Kimi K3.1 Pro 73.3, Ergo 70.0, GLM 5.3 62.2 — [DigitalApplied](https://www.digitalapplied.com/blog/minimax-m4-vs-kimi-k3-1-pro-vs-amazon-ergo-vs-glm-5-4)

**General reasoning: AA Intelligence Index v5.0.2**
- Kimi K3.1 Pro 47, MiniMax-M4 47, Qwen4 Max 43, GLM-5.4 Max 42, Ergo 38, Hy4 35, Grok 4.7 35, DeepSeek V4.1 Flash 32, Mistral Large 4 26, Qwen4 35B-A3B 25, DeepSeek V4 Pro 0813 23, Beam 18, Nemotron 3.5 Super VL 14, gpt-oss-120b 4, Gemma 4 26B A4B 4. Frontier references: Gemini 4 Neon 62, Claude Fable 5.2 Max 65 — [AA leaderboard](https://artificialanalysis.ai/leaderboards/models); [AA open-source](https://artificialanalysis.ai/models/open-source)

**Fast bulk text: AA output speed, tok/s**
- Beam 1.0 344, Ergo 326, Nemotron 3.5 Super VL 316, K2 Horizon 375B 304, Qwen4 35B-A3B 230, DeepSeek V4.1 Flash 184, ERNIE 5.5 Flash 163, Mistral Large 4 103, Hy4 96, Kimi K3.1 Pro 31 (slow) — [AA open-source](https://artificialanalysis.ai/models/open-source)

**Long context (advertised windows)**
- Most current models advertise 1M: Kimi K3.1 Pro, MiniMax M4, GLM-5.4, Ergo, DeepSeek V4.x, Mistral Large 4, Nemotron 3.5, Gemini 4. Qwen4 has 984k, Grok 4.7 500k, Gemma 4 256k, gpt-oss 131k, and Llama 4 Scout 10M — [AA leaderboard](https://artificialanalysis.ai/leaderboards/models)

**Embeddings (MTEB)**
- On MTEB English v2 (checked Oct 14, 2026), the top open models are QZhou-Embedding at 75.97 and Qwen3-Embedding-8B at 75.23, both Apache 2.0 — [presenc.ai](https://presenc.ai/research/best-open-weight-embedding-models-2026)
- Microsoft Harrier-OSS v1 27B is reported first at 74.27 as of Nov 18, 2026. This may refer to the multilingual board — [modelmenu.dev](https://modelmenu.dev/benchmarks/mteb)
- Gemini Embedding had the top Borda rank on MTEB(Eng, v2) at its 2025 release. Google now also offers gemini-embedding-2 (multimodal) — [arXiv 2503.07891](https://arxiv.org/pdf/2503.07891); [Google AI Studio docs](https://aistudio.google.com/docs/models)

### Inferences
- These models score well enough to be tempting but are likely weak for agentic tool use: **gpt-oss-120b/20b, Gemma 4, Llama 4 Maverick/Scout and Nemotron 3.5**. They score very low on AA v5, which is agent-heavy, and none appears among SWE-bench or OSWorld leaders. This is an inference from their absence, not a measured tool-call failure rate.
- Kimi K3.1 Pro is slow at 31 tok/s, so it is a poor fit for bulk text. For bulk throughput, the strongest options are Ergo, Qwen4 35B-A3B, DeepSeek V4.1 Flash and Gemini Flash-Lite.
- For embeddings, the best free or open options are Qwen3-Embedding-8B and gemini-embedding-001/2 (via the free Gemini tier).

### Gaps
- No 2026 tool-call malformation data was found for any named model, including gpt-oss and Llama 4.
- No current tau2-bench, BFCL or LMArena numbers were found for Kimi K3.1, MiniMax M4, GLM-5.x or Qwen 3.8/4.
- No RULER, MRCR or Fiction.LiveBench results were found for 2026 models; only advertised windows are known.
- No GPQA, AIME or HLE per-model numbers were found for the 2026 models.
- No current MTEB scores were found for Mistral embed, Cohere embed, BGE or nomic, and the official HF MTEB board was not fetched.
