"""
common.py — Shared animation style toolkit for the MLOps Career Roadmap series.

This module is the "brand kit" for every video. Import from here so every
episode shares the same colors, fonts, spacing, and reusable animated widgets.
That visual consistency is what makes a channel feel professional and what
helps viewers learn (the same idea always looks the same way).

Built for Manim Community Edition (v0.18+). Uses Text (Pango) only — no LaTeX
required — so you can render on any machine with just Python + ffmpeg.

Render examples (from the youtube/ folder):
    manim -pqh animations/ep00_roadmap_overview.py RoadmapOverview
    manim -pqk animations/ep03_rag_pipeline.py RAGPipeline   # 4K for final cut
"""

from manim import *

# ---------------------------------------------------------------------------
# 1. BRAND PALETTE
# ---------------------------------------------------------------------------
# A dark, high-contrast "engineering terminal" look. Each roadmap layer gets a
# signature accent color so viewers learn to associate a hue with a topic.

BG          = "#0B1221"   # deep navy background
INK         = "#E6EDF3"   # near-white primary text
MUTED       = "#8B98A9"   # secondary / captions
GRID        = "#1C2A3F"   # faint structural lines

# Layer accents (match the roadmap's 5 layers)
L1_MLOPS    = "#36C5F0"   # cyan      — Core MLOps
L2_CLOUD    = "#A78BFA"   # violet    — Cloud Platforms
L3_LLM      = "#34D399"   # emerald   — LLM Engineering (the money layer)
L4_PLATFORM = "#FBBF24"   # amber     — Platform Engineering
L5_CS       = "#F472B6"   # pink      — CS Fundamentals

GOLD        = "#FFD166"   # highlight / "the ₹80L insight"
DANGER      = "#EF4444"   # gaps / what most engineers miss
OK          = "#22C55E"   # done / checkmarks

FONT        = "Sans"      # safe default; swap to "Inter"/"Poppins" if installed
MONO        = "Monospace"


def apply_theme():
    """Call once at the top of every scene's construct() to set the background."""
    config.background_color = BG


# ---------------------------------------------------------------------------
# 2. TEXT HELPERS
# ---------------------------------------------------------------------------

def title(text, color=INK, size=48):
    return Text(text, font=FONT, weight=BOLD, color=color).scale(size / 48)


def subtitle(text, color=MUTED, size=28):
    return Text(text, font=FONT, color=color).scale(size / 28)


def label(text, color=INK, size=24, weight=NORMAL):
    return Text(text, font=FONT, weight=weight, color=color).scale(size / 24)


def code(text, color=INK, size=22):
    return Text(text, font=MONO, color=color).scale(size / 22)


def kicker(text, color=GOLD):
    """Small uppercase eyebrow label that sits above a title."""
    return Text(text.upper(), font=FONT, weight=BOLD, color=color).scale(0.5)


def fit_width(mobj, max_width):
    """Shrink a mobject to fit within max_width (never enlarges). Returns it."""
    if mobj.width > max_width:
        mobj.scale(max_width / mobj.width)
    return mobj


def caption(text, color=GOLD, size=24):
    """A bottom caption guaranteed to fit inside the frame. Use everywhere so
    no line ever runs off the edge."""
    t = label(text, color=color, size=size)
    fit_width(t, config.frame_width - 1.2)
    t.to_edge(DOWN, buff=0.5)
    return t


# ---------------------------------------------------------------------------
# 3. REUSABLE WIDGETS
# ---------------------------------------------------------------------------

def chip(text, accent=L1_MLOPS, text_color=INK, width=None, height=0.7):
    """A rounded 'pill' card — the atomic building block of these videos."""
    txt = label(text, color=text_color, size=24)
    w = width if width else txt.width + 0.6
    box = RoundedRectangle(
        corner_radius=0.18, width=w, height=height,
        stroke_color=accent, stroke_width=3, fill_color=accent, fill_opacity=0.12,
    )
    txt.move_to(box.get_center())
    return VGroup(box, txt)


def node(text, accent=L1_MLOPS, radius=0.55):
    """A circular node for graphs / pipelines."""
    circ = Circle(radius=radius, stroke_color=accent, stroke_width=4,
                  fill_color=accent, fill_opacity=0.15)
    txt = label(text, size=20).scale(0.9)
    if txt.width > radius * 1.7:
        txt.scale(radius * 1.7 / txt.width)
    txt.move_to(circ.get_center())
    return VGroup(circ, txt)


def flow_arrow(start, end, color=MUTED):
    return Arrow(start, end, color=color, stroke_width=4,
                 buff=0.15, max_tip_length_to_length_ratio=0.12)


def check_item(text, color=INK, done=False):
    """A checklist row with an animated box; pair with `tick()` to mark done."""
    box = Square(side_length=0.34, stroke_color=OK if done else MUTED, stroke_width=3)
    box.set_fill(OK, opacity=0.9 if done else 0.0)
    txt = label(text, color=color, size=26).next_to(box, RIGHT, buff=0.3)
    return VGroup(box, txt)


# ---------------------------------------------------------------------------
# 4. ANIMATION PRESETS
# ---------------------------------------------------------------------------
# Naming your transitions keeps pacing consistent across dozens of videos.

def reveal(mobj, run_time=0.6):
    return FadeIn(mobj, shift=UP * 0.25, run_time=run_time)


def pop(mobj, run_time=0.5):
    return GrowFromCenter(mobj, run_time=run_time)


def draw(mobj, run_time=0.8):
    return Create(mobj, run_time=run_time)


def emphasize(mobj):
    """Use on the single most important thing on screen."""
    return Indicate(mobj, color=GOLD, scale_factor=1.15)


# ---------------------------------------------------------------------------
# 5. SCENE SCAFFOLDING
# ---------------------------------------------------------------------------

class BrandScene(Scene):
    """Base scene that applies the theme and offers a consistent title card."""

    def setup(self):
        apply_theme()

    def title_card(self, kicker_text, title_text, accent=GOLD, hold=1.5):
        k = kicker(kicker_text, color=accent).to_edge(UP, buff=1.4)
        t = title(title_text, size=56)
        underline = Line(LEFT, RIGHT, color=accent, stroke_width=6)
        underline.set_width(t.width * 0.5)
        underline.next_to(t, DOWN, buff=0.3)

        self.play(reveal(k, 0.5))
        self.play(Write(t, run_time=1.0))
        self.play(draw(underline, 0.6))
        self.wait(hold)
        self.play(FadeOut(VGroup(k, t, underline), shift=UP * 0.3))

    def lower_third(self, text, accent=L3_LLM):
        """Recurring caption bar at the bottom — keeps the brand on screen."""
        bar = Rectangle(width=config.frame_width, height=0.9,
                        stroke_width=0, fill_color=BG, fill_opacity=0.85)
        bar.to_edge(DOWN, buff=0)
        accent_line = Line(bar.get_left(), bar.get_right(),
                           color=accent, stroke_width=4).move_to(bar.get_top())
        txt = label(text, color=INK, size=26).move_to(bar.get_center())
        return VGroup(bar, accent_line, txt)
