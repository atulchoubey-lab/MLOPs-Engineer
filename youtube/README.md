# 🎬 MLOps → ₹80L+ — Animated YouTube Teaching Series

An animated explainer series that teaches the **MLOps / AI Infrastructure
career roadmap** in a clean, 3Blue1Brown-style motion-graphics format. Built
with **[Manim Community Edition](https://www.manim.community/)** so every
diagram is *code* — version-controlled, re-renderable, and consistent across
dozens of videos.

This folder contains everything you need to record the series: the reusable
animation toolkit, the animation scenes, the word-for-word narration scripts
(timed to the animation), and a full production guide.

---

## 📁 What's in here

```
youtube/
├── README.md                  ← you are here
├── requirements.txt           ← Manim + system-dependency notes
├── series_plan.md             ← the full episode map (every roadmap topic → a video)
├── animations/                ← the Manim scenes (the visuals)
│   ├── common.py              ← BRAND KIT: colors, fonts, reusable widgets, presets
│   ├── ep00_roadmap_overview.py
│   ├── ep01_mlops_lifecycle.py
│   └── ep03_rag_pipeline.py
├── scripts/                   ← narration + storyboards (what you SAY + when)
│   ├── ep00_narration.md
│   ├── ep01_narration.md
│   ├── ep03_narration.md
│   └── production_guide.md    ← recording, voiceover, editing, publishing
└── assets/                    ← (drop logos / thumbnails / music here)
```

> **The mental model:** `common.py` is your brand. Every scene imports from it,
> so all 30+ videos share one visual language. Change a color once → the whole
> channel updates.

---

## 🚀 Quick start

### 1. Install system dependencies (one time)

```bash
# Debian / Ubuntu
sudo apt install -y libcairo2-dev libpango1.0-dev ffmpeg pkg-config

# macOS
brew install cairo pango ffmpeg pkg-config
```

### 2. Install Manim

```bash
cd youtube
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
```

### 3. Render a scene

```bash
# -p = preview when done,  -ql = low quality (fast draft),  -qh = 1080p,  -qk = 4K
manim -pqh animations/ep00_roadmap_overview.py RoadmapOverview
```

Output lands in `media/videos/<file>/<quality>/<SceneName>.mp4`.

### Quality flags cheat-sheet

| Flag  | Resolution | FPS | Use for                  |
|-------|------------|-----|--------------------------|
| `-ql` | 480p       | 15  | Fast drafts while editing|
| `-qm` | 720p       | 30  | Review cuts              |
| `-qh` | 1080p      | 60  | **Final YouTube upload** |
| `-qk` | 2160p (4K) | 60  | Premium / future-proof   |

---

## 🎞️ Scene catalogue (rendered & verified)

| Episode | Scene class               | File                          | Teaches                                   |
|---------|---------------------------|-------------------------------|-------------------------------------------|
| EP00    | `SalaryHook`              | `ep00_roadmap_overview.py`    | The ₹12L → ₹80L+ hook                      |
| EP00    | `FiveLayers`              | `ep00_roadmap_overview.py`    | The 5-layer skill pyramid                 |
| EP00    | `JourneyTimeline`         | `ep00_roadmap_overview.py`    | The 18–24 month timeline                  |
| EP00    | `RoadmapOverview`         | `ep00_roadmap_overview.py`    | Full cold-open (all three chained)        |
| EP01    | `MLOpsLifecycle`          | `ep01_mlops_lifecycle.py`     | The continuous train→deploy→monitor loop  |
| EP01    | `KubernetesArchitecture`  | `ep01_mlops_lifecycle.py`     | Control plane vs worker nodes (CKA)       |
| EP03    | `RAGPipeline`             | `ep03_rag_pipeline.py`        | How retrieval-augmented generation works  |
| EP03    | `LLMInference`            | `ep03_rag_pipeline.py`        | Naive vs optimized serving (the ₹80L skill)|

Each `EP##` has a matching narration script in `scripts/` that you read aloud
while the scene plays. See `series_plan.md` for the remaining episodes
(Layers 2, 4, 5, the portfolio projects, and the study plan) — they follow the
exact same pattern, so extending the series is copy-the-template work.

---

## 🧩 How to add a new scene

1. Open `animations/common.py` and reuse the helpers (`title`, `chip`, `node`,
   `caption`, `reveal`, `pop`, `draw`, `emphasize`). Don't hand-pick colors —
   use the `L1_MLOPS … L5_CS` accents so the topic's color stays consistent.
2. Subclass `BrandScene` so the dark theme + title cards come for free.
3. Always wrap bottom text in `caption(...)` and constrain box text with
   `fit_width(...)` — that's what keeps text from running off the frame.
4. Draft-render with `-ql`, eyeball it, then final-render with `-qh`.
5. Write the matching narration in `scripts/`.

---

## ✅ Rendering notes

- These scenes use `Text()` (Pango), **not** `Tex()`/`MathTex()`, so **no LaTeX
  install is required**. If you later want crisp formulas, install a LaTeX
  distribution and switch those labels to `MathTex`.
- The `media/` output folder is git-ignored — videos are large; re-render from
  source instead of committing them.
- Fonts: scenes default to `"Sans"`/`"Monospace"` for portability. For a more
  branded look, install **Inter** or **Poppins** and set `FONT` in `common.py`.
