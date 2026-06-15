"""
ep03_rag_pipeline.py — Layer 3 (the money layer): how a production RAG system
works, and why LLM inference optimization is the ₹80L+ skill.

Scenes:
  RAGPipeline   — query → embed → vector search → context → LLM → answer
  LLMInference  — naive vs batched/quantized serving (latency + throughput)

Render:
    manim -pqh animations/ep03_rag_pipeline.py RAGPipeline
    manim -pqh animations/ep03_rag_pipeline.py LLMInference
"""

import sys, os
sys.path.append(os.path.dirname(__file__))
from manim import *
from common import (
    BrandScene, apply_theme, title, label, kicker, chip, node, flow_arrow,
    caption, fit_width, reveal, pop, draw, emphasize,
    INK, MUTED, GOLD, OK, DANGER, GRID, BG,
    L3_LLM, L2_CLOUD, L4_PLATFORM,
)


class RAGPipeline(BrandScene):
    """The retrieval-augmented generation flow, step by step."""

    def construct(self):
        head = kicker("LAYER 3 · LLM ENGINEERING", color=L3_LLM).to_edge(UP, buff=0.5)
        head2 = title("How RAG Actually Works", size=40).next_to(head, DOWN, buff=0.2)
        self.play(reveal(head), Write(head2))

        # Pipeline stages left to right.
        stages = [
            ("User\nQuery", L3_LLM),
            ("Embed\nModel", L2_CLOUD),
            ("Vector DB\n(top-k)", L4_PLATFORM),
            ("Build\nContext", L2_CLOUD),
            ("LLM\n(vLLM)", L3_LLM),
            ("Grounded\nAnswer", OK),
        ]
        cards = VGroup()
        for name, color in stages:
            cards.add(node(name, accent=color, radius=0.7))
        cards.arrange(RIGHT, buff=0.9).shift(DOWN * 0.3)
        cards.scale_to_fit_width(12.5)

        self.play(pop(cards[0]))
        for i in range(1, len(cards)):
            arrow = flow_arrow(cards[i-1].get_right(), cards[i].get_left())
            self.play(draw(arrow, 0.3), pop(cards[i], 0.3), run_time=0.5)

        # Show the vector DB pulling chunks.
        db = cards[2]
        chunks = VGroup(*[
            RoundedRectangle(corner_radius=0.06, width=1.5, height=0.32,
                             stroke_color=L4_PLATFORM, stroke_width=2,
                             fill_color=L4_PLATFORM, fill_opacity=0.2)
            for _ in range(3)
        ]).arrange(DOWN, buff=0.15).next_to(db, DOWN, buff=0.5)
        self.play(LaggedStart(*[reveal(c, 0.3) for c in chunks], lag_ratio=0.2))
        chunk_labels = VGroup()
        for c in chunks:
            lab = label("retrieved chunk", size=12, color=INK)
            fit_width(lab, c.width - 0.15)
            lab.move_to(c)
            chunk_labels.add(lab)
        self.play(FadeIn(chunk_labels, run_time=0.3))

        cap = caption("The LLM never 'memorizes' your data — you retrieve it and ground the answer.",
                      color=GOLD, size=22)
        self.play(reveal(cap))
        self.play(emphasize(cards[5]))
        self.wait(2)


class LLMInference(BrandScene):
    """Naive serving vs optimized serving — the bar chart that sells the skill."""

    def construct(self):
        head = kicker("LAYER 3 · THE ₹80L+ SKILL", color=GOLD).to_edge(UP, buff=0.5)
        head2 = title("Inference Optimization", size=40).next_to(head, DOWN, buff=0.2)
        self.play(reveal(head), Write(head2))

        # Two columns: naive vs optimized.
        def column(title_text, color, throughput, items):
            box = RoundedRectangle(corner_radius=0.15, width=5.2, height=4.2,
                                   stroke_color=color, stroke_width=3,
                                   fill_color=color, fill_opacity=0.07)
            t = label(title_text, color=color, size=24, weight=BOLD)
            fit_width(t, 4.6)
            t.move_to(box).shift(UP * 1.55)
            # Throughput bar grows to represent req/s.
            bar_bg = Rectangle(width=4.0, height=0.5, stroke_color=GRID,
                               stroke_width=2, fill_opacity=0)
            bar = Rectangle(width=4.0 * throughput, height=0.5, stroke_width=0,
                            fill_color=color, fill_opacity=0.85)
            bar.align_to(bar_bg, LEFT)
            bargroup = VGroup(bar_bg, bar).move_to(box).shift(UP * 0.7)
            bar.align_to(bar_bg, LEFT)
            feats = VGroup(*[label(x, size=18, color=INK) for x in items])
            feats.arrange(DOWN, buff=0.28, aligned_edge=LEFT)
            for f in feats:
                fit_width(f, box.width - 0.7)
            feats.move_to(box).shift(DOWN * 0.95)
            return VGroup(box, t, bargroup, feats), bar, bar_bg

        naive, naive_bar, naive_bg = column(
            "Naive Serving", DANGER, 0.18,
            ["• 1 request at a time", "• full fp16 weights", "• GPU mostly idle", "• ~5 req/s"])
        opt, opt_bar, opt_bg = column(
            "Optimized (vLLM)", OK, 0.95,
            ["• continuous batching", "• INT8 / INT4 quant", "• paged KV-cache", "• ~80 req/s"])

        naive.to_edge(LEFT, buff=0.7).shift(DOWN * 0.3)
        opt.to_edge(RIGHT, buff=0.7).shift(DOWN * 0.3)

        self.play(draw(naive, 0.7))
        # Grow the naive bar from zero.
        naive_bar.stretch_to_fit_width(0.001).align_to(naive_bg, LEFT)
        self.play(naive_bar.animate.stretch_to_fit_width(4.0 * 0.18).align_to(naive_bg, LEFT),
                  run_time=0.8)

        self.play(draw(opt, 0.7))
        opt_bar.stretch_to_fit_width(0.001).align_to(opt_bg, LEFT)
        self.play(opt_bar.animate.stretch_to_fit_width(4.0 * 0.95).align_to(opt_bg, LEFT),
                  run_time=1.0)

        punch = caption("Same GPU. ~16× throughput. THIS is what gets you hired.",
                        color=GOLD, size=24)
        self.play(reveal(punch), emphasize(opt))
        self.wait(2)
