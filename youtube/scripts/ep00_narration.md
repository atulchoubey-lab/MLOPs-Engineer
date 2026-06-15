# 🎙️ EP00 — "₹12L → ₹80L+: The Whole Map in 10 Minutes"

**Animation file:** `animations/ep00_roadmap_overview.py`
**Scenes used:** `SalaryHook` → `FiveLayers` → `JourneyTimeline`
**Target length:** 8–10 min · **Accent:** Gold (the through-line of the series)

> **How to use this script:** Each `[BEAT]` lines up with one animation moment.
> Record narration first (audio-only), then render the scene and stretch/trim
> the `self.wait(...)` values in the Python so the visuals land on your words.
> The `(⏱ ~Xs)` is a rough target so the whole video paces correctly.

---

## COLD OPEN — `SalaryHook` (⏱ ~45s)

**[BEAT — "₹12L" fades in]**
> "This is roughly what a solid mid-level MLOps engineer earns in India today.
> Twelve lakhs. Good money. Comfortable."

**[BEAT — arrow grows, "₹80L+" pops]**
> "And *this* — eighty lakhs and up — is what engineers with almost the *same
> job title* are earning. Same field. Same number of years, sometimes fewer."

**[BEAT — "₹80L+" is emphasized / pulses gold]**
> "So the question that actually matters for your career isn't *'how do I work
> harder'* — it's: **what is the gap between these two numbers made of?**"

**[BEAT — "Skills. In the right order." replaces the question]**
> "And the answer is annoyingly simple. It's skills — specific ones — learned
> in the *right order*. Not random tutorials. A system. Let me draw you the
> whole system right now."

---

## ACT 1 — `FiveLayers` (⏱ ~3 min)

**[BEAT — title "5 Layers to ₹80L+" writes on]**
> "Everything you need fits into five layers. Think of it as a pyramid — you
> build from the bottom up, because each layer holds up the one above it."

**[BEAT — Layer 5 (CS Fundamentals, pink) appears at the base]**
> "The foundation is **Computer Science fundamentals.** Data structures,
> algorithms, system design, solid Python and SQL. This is the layer everyone
> *wants* to skip — and it's the exact layer that fails them in FAANG-style
> interviews. We don't skip it. We just don't *live* here either."

**[BEAT — Layer 4 (Platform Engineering, amber) appears]**
> "Above that, **Platform Engineering.** Distributed systems, observability,
> infrastructure as code, data pipelines. This is what separates someone who
> can *use* tools from someone who can *build the platform* other engineers
> stand on. This is your FAANG differentiator."

**[BEAT — Layer 2 (Cloud, violet) appears]**
> "Then **Cloud Platforms.** AWS first, then Azure and GCP. This is where your
> certifications live — and certs are the cheapest, fastest way to make a
> recruiter take your resume seriously."

**[BEAT — Layer 1 (Core MLOps, cyan) appears at the top of the build-up]**
> "**Core MLOps** — Kubernetes, Helm, MLflow, Docker, CI/CD. This is probably
> where you already are. The goal here isn't to *learn* it — it's to get
> genuinely *deep*. CKA-certified deep."

**[BEAT — camera settles; Layer 3 glows gold, tag "← ₹80L+ lives here"]**
> "And then there's this one. **Layer 3 — LLM Engineering.** Retrieval systems,
> fine-tuning, inference optimization, agents. Watch this layer light up,
> because here's the uncomfortable truth..."

**[BEAT — Layer 3 pulses / `emphasize`]**
> "**Most MLOps engineers cannot do this layer.** They can deploy a model. They
> *cannot* serve a large language model efficiently, or build a RAG system that
> actually works in production. That scarcity is exactly why this layer is where
> the eighty-lakh-plus salaries live. Master it and you stop competing with
> thousands of people — you start competing with dozens."

---

## ACT 2 — `JourneyTimeline` (⏱ ~3 min)

**[BEAT — title "The 18–24 Month Path", baseline draws]**
> "Okay — so how long does this take? Here's the honest timeline. Not a
> get-rich-quick promise. A plan."

**[BEAT — "Now / 2026" dot pops]**
> "You start where you are. Today. Foundations and a steady LeetCode habit
> running in the background — even just one problem a day."

**[BEAT — "Sep '26 · CKA Certified" dot pops]**
> "By around September, your first concrete win: the CKA. Certified Kubernetes
> Administrator. Now your Kubernetes knowledge is *provable*, not just claimed."

**[BEAT — "Dec '26 · AWS ML + Projects 1–2" dot pops]**
> "By the end of the year, AWS Machine Learning Specialty, plus your first two
> portfolio projects shipped on GitHub. Now you have certs *and* receipts."

**[BEAT — "Q2 '27 · ₹30–40L Switch" dot pops]**
> "Around the first half of 2027 — the first big lever. The job switch. Thirty
> to forty lakhs. This jump alone changes your trajectory, and it funds the
> next phase."

**[BEAT — "2028+ · ₹80L+ LLM Infra" gold dot pops]**
> "And then, the specialization. You go deep on LLM infrastructure — the layer
> nobody else wants to touch. That's the road to eighty lakhs and beyond at the
> companies you actually want to work for."

**[BEAT — full timeline on screen]**
> "Eighteen to twenty-four months to the first switch. Three to four years to
> the endgame. Fast enough to stay motivated. Long enough to be real."

---

## CLOSE (⏱ ~45s — over a hold on the full pyramid or a fade)
> "So that's the whole map. Five layers. One of them — LLM Engineering — is the
> one that actually moves the number. Over this series, we're going to draw out
> *every single one* of these, animated, until it's obvious.
>
> Next video, we go into Layer 1 — Core MLOps — and I'll show you the one loop
> that the entire field is built on. If this map helped, subscribe so the rest
> of it finds you. Let's build."

---

### 🎬 Director notes
- Hold ~1s longer than feels natural on each pyramid layer — viewers read slower
  than you talk.
- The gold "₹80L+" in the hook and the gold Layer 3 glow are the same color on
  purpose: it visually *promises* and then *pays off*. Don't change the hue.
- Optional B-roll: cut to a real `kubectl get pods` terminal for 2s when you say
  "Core MLOps" to ground the abstraction.
