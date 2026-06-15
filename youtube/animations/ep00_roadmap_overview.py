"""
ep00_roadmap_overview.py — The cold-open + map for the whole series.

Story beats animated here:
  1. Hook: a salary jumps from ₹X to ₹80L+ — what's the gap?
  2. The 5-layer pyramid assembles, bottom to top.
  3. The "money layer" (LLM Engineering) lights up.
  4. The full journey timeline sweeps across.

Render:
    manim -pqh animations/ep00_roadmap_overview.py RoadmapOverview
    manim -pqh animations/ep00_roadmap_overview.py SalaryHook
    manim -pqh animations/ep00_roadmap_overview.py FiveLayers
    manim -pqh animations/ep00_roadmap_overview.py JourneyTimeline
"""

import sys, os
sys.path.append(os.path.dirname(__file__))
from manim import *
from common import (
    BrandScene, apply_theme, title, subtitle, label, kicker, chip,
    caption, fit_width, reveal, pop, draw, emphasize,
    INK, MUTED, GOLD, DANGER, OK, BG, GRID,
    L1_MLOPS, L2_CLOUD, L3_LLM, L4_PLATFORM, L5_CS,
)


class SalaryHook(BrandScene):
    """Open on the number. Numbers stop the scroll."""

    def construct(self):
        before = title("₹12L", color=MUTED, size=72)
        arrow = Arrow(LEFT, RIGHT, color=GOLD, stroke_width=8).scale(1.4)
        after = title("₹80L+", color=GOLD, size=90)

        group = VGroup(before, arrow, after).arrange(RIGHT, buff=0.7)
        group.move_to(ORIGIN)

        self.play(reveal(before))
        self.wait(0.3)
        self.play(GrowArrow(arrow))
        self.play(pop(after))
        self.play(emphasize(after))

        q = subtitle("What actually closes this gap?", color=INK, size=34)
        q.next_to(group, DOWN, buff=0.9)
        self.play(reveal(q))
        self.wait(1.5)

        # The one-word answer flashes in.
        ans = title("Skills. In the right order.", color=L3_LLM, size=40)
        ans.move_to(q)
        self.play(FadeOut(q, shift=UP * 0.2), reveal(ans))
        self.wait(2)


class FiveLayers(BrandScene):
    """The skill pyramid assembles bottom-up, then the money layer ignites."""

    def construct(self):
        head = kicker("THE SYSTEM", color=GOLD).to_edge(UP, buff=0.6)
        head2 = title("5 Layers to ₹80L+", size=44).next_to(head, DOWN, buff=0.25)
        self.play(reveal(head), Write(head2))

        # Each layer is a horizontal bar; widths taper to imply a pyramid.
        rows = [
            ("Layer 1 · Core MLOps", "K8s · Helm · MLflow · Docker · CI/CD", L1_MLOPS, 6.8),
            ("Layer 2 · Cloud Platforms", "AWS · Azure · GCP · Certifications", L2_CLOUD, 6.1),
            ("Layer 3 · LLM Engineering", "RAG · Fine-tuning · vLLM · Agents", L3_LLM, 5.4),
            ("Layer 4 · Platform Engineering", "Distributed Systems · IaC · Observability", L4_PLATFORM, 4.7),
            ("Layer 5 · CS Fundamentals", "DSA · System Design · Python · SQL", L5_CS, 4.0),
        ]

        bars = VGroup()
        for name, detail, color, w in rows:
            box = RoundedRectangle(corner_radius=0.12, width=w, height=0.98,
                                   stroke_color=color, stroke_width=3,
                                   fill_color=color, fill_opacity=0.14)
            nm = label(name, size=21, weight=BOLD)
            fit_width(nm, w - 0.5)
            nm.move_to(box).shift(UP * 0.21)
            dt = label(detail, color=MUTED, size=15)
            fit_width(dt, w - 0.5)
            dt.move_to(box).shift(DOWN * 0.24)
            bars.add(VGroup(box, nm, dt))

        bars.arrange(DOWN, buff=0.16).next_to(head2, DOWN, buff=0.38)

        # Build bottom (foundation) to top — the order you should learn them.
        for layer in reversed(bars):
            self.play(reveal(layer, 0.45))
        self.wait(1)

        # Ignite the money layer (Layer 3).
        money = bars[2]
        glow = SurroundingRectangle(money, color=GOLD, stroke_width=5, buff=0.08)
        tag = label("← ₹80L+ lives here", color=GOLD, size=20, weight=BOLD)
        fit_width(tag, 3.0)
        tag.next_to(money, RIGHT, buff=0.25)
        self.play(draw(glow), reveal(tag))
        self.play(emphasize(money))
        self.wait(2)


class JourneyTimeline(BrandScene):
    """A sweeping timeline from today to the target offer."""

    def construct(self):
        head = title("The 18–24 Month Path", size=44).to_edge(UP, buff=0.7)
        self.play(Write(head))

        line = Line(LEFT * 6, RIGHT * 6, color=GRID, stroke_width=6)
        self.play(draw(line))

        milestones = [
            ("Now\n2026", "Foundations\n+ LeetCode", L5_CS, -6),
            ("Sep '26", "CKA\nCertified", L1_MLOPS, -3),
            ("Dec '26", "AWS ML +\nProjects 1–2", L2_CLOUD, 0),
            ("Q2 '27", "₹30–40L\nSwitch", L4_PLATFORM, 3),
            ("2028+", "₹80L+\nLLM Infra", GOLD, 6),
        ]

        for when, what, color, x in milestones:
            dot = Dot(point=[x, 0, 0], radius=0.14, color=color)
            w = label(when, color=color, size=20, weight=BOLD).next_to(dot, UP, buff=0.35)
            wh = label(what, color=MUTED, size=18).next_to(dot, DOWN, buff=0.35)
            self.play(pop(dot, 0.3), reveal(w, 0.3), reveal(wh, 0.3), run_time=0.6)

        flag = label("🎯 Target Offer", color=GOLD, size=26, weight=BOLD)
        flag.next_to(head, DOWN, buff=0.2).to_edge(RIGHT, buff=0.8)
        self.wait(2)


class RoadmapOverview(BrandScene):
    """Full cold-open: chains the hook → layers → timeline into one render."""

    def construct(self):
        # Reuse the beats so the opener stays in sync with the standalone clips.
        SalaryHook.construct(self)
        self.clear()
        apply_theme()
        FiveLayers.construct(self)
        self.clear()
        apply_theme()
        JourneyTimeline.construct(self)
