# 🗺️ Series Plan — "MLOps to ₹80L+" (Animated)

This maps **every topic in the career roadmap** to a planned video. The 8
flagship scenes already built (EP00, EP01, EP03) are the template; the rest
follow the same recipe — a `BrandScene` subclass + a narration script.

**Format:** 8–14 min animated explainers. Cold-open hook → animated teaching →
"what most engineers miss" → action step. One accent color per layer (defined
in `common.py`) so viewers subconsciously learn the map.

**Channel promise:** *"The MLOps skills that actually move salary — drawn out,
not just talked about."*

---

## Season 1 — The Map & The Foundation

| # | Title | Built? | Key animated scenes | Roadmap source |
|---|-------|--------|---------------------|----------------|
| EP00 | **₹12L → ₹80L+: The Whole Map in 10 Minutes** | ✅ | `SalaryHook`, `FiveLayers`, `JourneyTimeline` | Endgame + 5 Layers |
| EP01 | **Layer 1: Core MLOps — The Loop That Never Ends** | ✅ | `MLOpsLifecycle`, `KubernetesArchitecture` | Layer 1 |
| EP02 | **Kubernetes for MLOps — Pass the CKA** | ▢ | K8s objects (Pod→Deployment→Service→Ingress), scheduling, RBAC | Layer 1 + CKA |
| EP03 | **Layer 3: LLM Engineering — Where ₹80L+ Lives** | ✅ | `RAGPipeline`, `LLMInference` | Layer 3 |

## Season 2 — Cloud & Certifications (Layer 2)

| # | Title | Built? | Key animated scenes | Roadmap source |
|---|-------|--------|---------------------|----------------|
| EP04 | **The Cloud Cert Roadmap: CKA → AWS → Azure → GCP** | ▢ | Animated cert-path timeline, value-vs-effort quadrant | Layer 2 + Cert Priority |
| EP05 | **AWS for MLOps — SageMaker, EKS, the Whole Stack** | ▢ | SageMaker training→endpoint flow, EKS + IRSA diagram | Layer 2 / AWS |
| EP06 | **Multi-Cloud ML: Azure ML & GCP Vertex AI Side by Side** | ▢ | Three-column service-equivalence map | Layer 2 / Azure + GCP |

## Season 3 — The Money Layer, Deep (Layer 3)

| # | Title | Built? | Key animated scenes | Roadmap source |
|---|-------|--------|---------------------|----------------|
| EP07 | **Transformers & Attention, Animated** | ▢ | Token→embedding→attention heads→output, animated matrix flow | Layer 3 / LLM Arch |
| EP08 | **Fine-Tuning: LoRA & QLoRA Without the Hype** | ▢ | Frozen base weights + low-rank adapter matrices growing | Layer 3 / Fine Tuning |
| EP09 | **Vector Databases & Chunking Strategies** | ▢ | Embedding space, nearest-neighbor search, chunk overlap | Layer 3 / RAG + Vector DBs |
| EP10 | **Serving LLMs in Production: vLLM, Batching, Quantization** | ▢ | Extend `LLMInference`: paged KV-cache animation | Layer 3 / LLM Inference |
| EP11 | **Agentic AI: Tools, Memory, Multi-Agent Loops** | ▢ | Agent reasoning loop, tool-call routing, shared memory | Layer 3 / Agentic Systems |
| EP12 | **Evaluating LLMs: RAGAS, LLM-as-Judge** | ▢ | Faithfulness/relevance score bars, judge pipeline | Layer 3 / Evaluation |

## Season 4 — Platform Engineering (Layer 4)

| # | Title | Built? | Key animated scenes | Roadmap source |
|---|-------|--------|---------------------|----------------|
| EP13 | **Distributed Systems for ML: CAP, Consistency, Raft** | ▢ | CAP triangle, Raft leader election animation | Layer 4 / Distributed Systems |
| EP14 | **Observability: Metrics, Logs, Traces with OpenTelemetry** | ▢ | A request traced across services, span waterfall | Layer 4 / Observability |
| EP15 | **Data Engineering for ML: Spark, Kafka, Airflow** | ▢ | Streaming vs batch, Kafka topic partitions, DAG run | Layer 4 / Data Engineering |
| EP16 | **Infrastructure as Code: Terraform from Zero** | ▢ | Plan→apply state diff, resource graph building | Layer 4 / IaC |

## Season 5 — CS Fundamentals (Layer 5)

| # | Title | Built? | Key animated scenes | Roadmap source |
|---|-------|--------|---------------------|----------------|
| EP17 | **DSA for MLOps Interviews: The 6 Patterns** | ▢ | Sliding window, two-pointer, BFS/DFS animations | Layer 5 / DSA |
| EP18 | **ML System Design: Design a Feature Store** | ▢ | Online/offline store, point-in-time join animation | Layer 5 / System Design |
| EP19 | **ML System Design: Model Serving at Scale** | ▢ | Load balancer, cache, A/B traffic split | Layer 5 / System Design |
| EP20 | **Advanced Python: Async, Generators, Decorators** | ▢ | Event loop animation, generator lazy-evaluation | Layer 5 / Python |

## Season 6 — Build in Public (Portfolio Projects)

| # | Title | Built? | Key animated scenes | Roadmap source |
|---|-------|--------|---------------------|----------------|
| EP21 | **Project 1: End-to-End MLOps Pipeline on K8s** | ▢ | Reuse `MLOpsLifecycle` + `KubernetesArchitecture` | Project 1 |
| EP22 | **Project 2: Production RAG System with RAGAS** | ▢ | Reuse `RAGPipeline` + eval bars | Project 2 |
| EP23 | **Project 3: LLM Fine-Tuning Pipeline (QLoRA + vLLM)** | ▢ | Reuse LoRA + serving scenes | Project 3 |
| EP24 | **Project 4: Real-Time Model Monitoring & Drift** | ▢ | Drift distribution shift, alert firing animation | Project 4 |
| EP25 | **Projects 5 & 6: Multi-Cloud Deploy + Agentic System** | ▢ | Terraform graph + agent loop | Projects 5–6 |

## Season 7 — The Game Plan

| # | Title | Built? | Key animated scenes | Roadmap source |
|---|-------|--------|---------------------|----------------|
| EP26 | **The 18-Month Study Plan, Week by Week** | ▢ | Animated calendar / phase timeline | Week-by-Week Plan |
| EP27 | **The Daily 4-Hour System (How I Actually Study)** | ▢ | Animated daily schedule ring | Daily Study Schedule |
| EP28 | **Job-Switch Readiness: The Checklist** | ▢ | Animated checklist ticking to "ready" | Readiness Checklist |
| EP29 | **The One Insight: Why LLM Infra = ₹80L+** | ▢ | Callback to `FiveLayers`, money layer ignites | "Most Important Insight" |

---

## Production order (recommended)

Don't film in episode order — film in **dependency order** so reusable scenes
get built early:

1. **EP00** (the map) — your channel trailer / pinned video. *(done)*
2. **EP01 + EP03** — your two strongest hooks; post these to test the format. *(done)*
3. **EP29** (the insight) — short, punchy, links back to EP00. High shareability.
4. Then fill **Season 3 (LLM)** — highest search demand + highest salary topic.
5. Backfill Seasons 2, 4, 5 as evergreen reference content.
6. **Season 6 (projects)** doubles as your *actual* portfolio — film while you build.

## Naming & SEO conventions

- **Titles:** lead with the outcome or the number ("Pass the CKA", "₹80L+",
  "in 10 minutes"). Avoid vague titles like "MLOps Tutorial 4".
- **Thumbnails:** one big number/word + the layer accent color. Consistency
  trains the algorithm and the viewer.
- **Chapters:** add YouTube chapters matching the narration script's `[BEAT]`
  markers — boosts watch-time and search.
- **Series playlist:** "MLOps to ₹80L+" — pin it; cross-link every episode's
  end screen to the next.
