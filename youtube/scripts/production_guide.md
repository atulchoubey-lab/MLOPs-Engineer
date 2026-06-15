# 🎬 Production Guide — Animated MLOps Teaching Channel

How to take a scene in `animations/` + a script in `scripts/` and turn it into a
finished YouTube video. Optimized for a solo creator who is also working a
full-time job (i.e. you).

---

## The 6-step pipeline per episode

```
 1. SCRIPT      write/finalize scripts/epNN_narration.md   (the [BEAT] markers)
 2. RECORD VO   record narration audio, clean, one take per beat
 3. DRAFT       render scene at -ql, watch against the VO
 4. SYNC        adjust self.wait(...) in the .py so visuals hit the words
 5. FINAL       render at -qh (1080p60) → import VO + B-roll in editor
 6. PUBLISH     title, thumbnail, chapters, end screen, playlist
```

> **Golden rule:** Narration is the master clock. Record audio *first*, then
> bend the animation timing to the audio — never the other way around. It's a
> one-line change (`self.wait`) in Manim; re-recording your voice is not.

---

## 1. Recording the voiceover

- **Mic:** anything USB-condenser and up is fine (a Samson Q2U / Rode NT-USB is
  plenty). Record in a soft room — a closet of clothes beats an empty office.
- **Software:** Audacity (free) or Reaper. Record at 48kHz mono.
- **Cleanup chain:** noise reduction → light compression → de-ess →
  −16 LUFS normalize (YouTube's target). Audacity's built-in effects cover all
  of this.
- **Delivery:** read each `[BEAT]` as its own clip. If you fumble, pause, repeat
  the sentence — you'll cut the bad take in editing. Energy slightly higher than
  feels natural; the mic flattens enthusiasm.

## 2. Syncing animation to audio

Manim timing lives in two places inside each scene:

- `run_time=` on each animation — how long a transition takes.
- `self.wait(seconds)` — how long the scene *holds* before the next beat.

Workflow: lay your VO on the editor timeline, note the timestamp where each
`[BEAT]` lands, then set the matching `self.wait()` so the animation reaches that
state at that moment. Re-render `-ql` until it lines up, *then* go `-qh`.

For frame-accurate control you can also use Manim's
[`add_sound()`](https://docs.manim.community/) to embed the VO directly and let
Manim itself enforce timing — useful for short scenes.

## 3. Quality & render settings

| Stage    | Command flag | Why |
|----------|--------------|-----|
| Drafting | `-ql` (480p15) | Renders in seconds; iterate fast |
| Review   | `-qm` (720p30) | Check readability on a phone |
| Final    | `-qh` (1080p60)| **Upload this.** Smooth, crisp, YouTube-native |
| Premium  | `-qk` (4K60)   | Future-proof; slower renders |

Disable Manim's cache while iterating on layout with `--disable_caching`
(otherwise it may serve a stale frame). Re-enable for final renders to save time.

## 4. The editor stage (Act assembly)

Recommended free/cheap editors: **DaVinci Resolve** (free, pro-grade) or
**CapCut**. Per episode:

1. Drop the cleaned VO on the timeline.
2. Drop each rendered scene `.mp4` above it; align to the `[BEAT]` timestamps.
3. Add **B-roll** where the director notes suggest it (real terminals, the MLflow
   UI, a Grafana dashboard). 2–4 second cuts. This is what makes it feel
   *real* and not just slides.
4. Add subtle background music at **−24 to −28 dB** (YouTube Audio Library has
   free, monetization-safe tracks). Duck it under your voice.
5. Add captions/subtitles — huge for retention and accessibility. YouTube
   auto-captions, then *correct the technical terms* (it mangles "vLLM",
   "etcd", "Kubernetes").

## 5. Publishing checklist

- [ ] **Title:** outcome- or number-led (see `series_plan.md` conventions).
- [ ] **Thumbnail:** one big word/number + that episode's layer accent color.
      Keep a template so the channel looks like a *series*.
- [ ] **Chapters:** add timestamps in the description matching each `[BEAT]`
      ACT — boosts watch-time and gives you search-able sections.
- [ ] **Description:** 1–2 line hook, then links (your GitHub projects, the
      roadmap, tools mentioned), then chapters.
- [ ] **End screen:** link to the *next* episode + subscribe. Always.
- [ ] **Playlist:** add to "MLOps to ₹80L+". Pin EP00 to the channel.
- [ ] **Pinned comment:** the single most useful link or the "go build this"
      action step from the script's close.

---

## Brand consistency (don't skip this — it's your moat)

Everything visual flows from `animations/common.py`. To keep 30 videos looking
like *one channel*:

- **Never** hard-code a color in a scene. Import `L1_MLOPS … L5_CS` so each
  topic keeps its hue. Viewers learn "cyan = MLOps, green = LLMs" subconsciously.
- **Always** use `caption()` for bottom text and `fit_width()` for text inside
  boxes — that's what guarantees nothing runs off the 16:9 frame.
- Reuse widgets (`chip`, `node`, `flow_arrow`, `check_item`) instead of building
  shapes from scratch — consistency *and* speed.
- Pick one font and commit. Install **Inter** or **Poppins**, set `FONT` in
  `common.py` once, and every future video inherits it.

## A realistic cadence

With a full-time job, **one polished 10-minute episode every 1–2 weeks** is a
strong, sustainable pace. Batch the work: write 2–3 scripts in one sitting,
record VO for all of them in one session, then render and edit on weekends —
which lines up neatly with the "Weekend project building" block already in your
roadmap's daily schedule.

> Teaching a topic on camera is also the fastest way to *master* it for your own
> interviews. This channel and your career roadmap are the same project.
