"""
ep01_mlops_lifecycle.py — Layer 1: how the MLOps loop actually flows, and
where Kubernetes sits inside it.

Two scenes:
  MLOpsLifecycle      — the continuous train→track→package→deploy→monitor loop
  KubernetesArchitecture — control plane vs worker nodes, animated request flow

Render:
    manim -pqh animations/ep01_mlops_lifecycle.py MLOpsLifecycle
    manim -pqh animations/ep01_mlops_lifecycle.py KubernetesArchitecture
"""

import sys, os
sys.path.append(os.path.dirname(__file__))
from manim import *
from common import (
    BrandScene, apply_theme, title, label, kicker, node, flow_arrow,
    caption, fit_width, reveal, pop, draw, emphasize,
    INK, MUTED, GOLD, OK, GRID, BG,
    L1_MLOPS, L3_LLM, L4_PLATFORM,
)


class MLOpsLifecycle(BrandScene):
    """The loop that never ends — the core mental model of MLOps."""

    def construct(self):
        head = kicker("LAYER 1 · CORE MLOPS", color=L1_MLOPS).to_edge(UP, buff=0.6)
        head2 = title("The MLOps Lifecycle", size=42).next_to(head, DOWN, buff=0.2)
        self.play(reveal(head), Write(head2))

        stages = [
            ("Data", 90), ("Train", 162), ("Track\n(MLflow)", 234),
            ("Package\n(Docker)", 306), ("Deploy\n(K8s+Helm)", 18), ("Monitor", -54),
        ]
        radius = 2.4
        nodes = VGroup()
        positions = []
        for name, angle in stages:
            rad = angle * DEGREES
            pos = np.array([radius * np.cos(rad), radius * np.sin(rad) - 0.4, 0])
            positions.append(pos)
            n = node(name, accent=L1_MLOPS, radius=0.62).move_to(pos)
            nodes.add(n)

        for n in nodes:
            self.play(pop(n, 0.3))

        # Connect them in a directed cycle.
        arcs = VGroup()
        for i in range(len(positions)):
            start = positions[i]
            end = positions[(i + 1) % len(positions)]
            a = CurvedArrow(start, end, angle=-TAU / 8, color=MUTED, stroke_width=3)
            arcs.add(a)
        self.play(LaggedStart(*[draw(a, 0.4) for a in arcs], lag_ratio=0.3))

        # A "data packet" travels the loop to show it's continuous.
        packet = Dot(color=GOLD, radius=0.12)
        self.play(MoveAlongPath(packet, arcs[0], run_time=0.5))
        for a in arcs[1:]:
            self.play(MoveAlongPath(packet, a, run_time=0.5))

        cap = caption("Monitoring drift feeds back into retraining — it's a loop, not a line.",
                      color=GOLD, size=24)
        self.play(reveal(cap))
        self.wait(2)


class KubernetesArchitecture(BrandScene):
    """Control plane vs worker nodes, with a live request routed to a pod."""

    def construct(self):
        head = kicker("LAYER 1 · KUBERNETES (CKA)", color=L1_MLOPS).to_edge(UP, buff=0.4)
        self.play(reveal(head))

        # Control plane box (left). The header lives INSIDE the box so nothing
        # above it can collide with the kubectl callout.
        cp = RoundedRectangle(corner_radius=0.15, width=3.3, height=3.9,
                              stroke_color=L4_PLATFORM, stroke_width=3,
                              fill_color=L4_PLATFORM, fill_opacity=0.08)
        cp.to_edge(LEFT, buff=0.9).shift(DOWN * 0.55)
        cp_title = label("Control Plane", color=L4_PLATFORM, size=20, weight=BOLD)
        fit_width(cp_title, cp.width - 0.4)
        cp_title.move_to(cp.get_top()).shift(DOWN * 0.4)
        cp_parts = VGroup(*[label(t, size=18) for t in
                          ["API Server", "Scheduler", "etcd", "Controller Mgr"]])
        for p in cp_parts:
            fit_width(p, cp.width - 0.5)
        cp_parts.arrange(DOWN, buff=0.32).move_to(cp).shift(DOWN * 0.35)

        self.play(draw(cp))
        self.play(reveal(cp_title))
        self.play(LaggedStart(*[reveal(p, 0.3) for p in cp_parts], lag_ratio=0.2))

        # Two worker nodes (right).
        workers = VGroup()
        for i in range(2):
            wn = RoundedRectangle(corner_radius=0.15, width=3.5, height=1.55,
                                  stroke_color=L1_MLOPS, stroke_width=3,
                                  fill_color=L1_MLOPS, fill_opacity=0.08)
            wt = label(f"Worker Node {i+1}", color=L1_MLOPS, size=18, weight=BOLD)
            fit_width(wt, wn.width - 0.4)
            wt.move_to(wn).shift(UP * 0.45)
            pods = VGroup(*[
                RoundedRectangle(corner_radius=0.08, width=0.85, height=0.55,
                                 stroke_color=L3_LLM, stroke_width=2,
                                 fill_color=L3_LLM, fill_opacity=0.18)
                for _ in range(3)
            ]).arrange(RIGHT, buff=0.25).move_to(wn).shift(DOWN * 0.2)
            pod_labels = VGroup(*[label("pod", size=14, color=INK).move_to(p) for p in pods])
            workers.add(VGroup(wn, wt, pods, pod_labels))
        workers.arrange(DOWN, buff=0.45).to_edge(RIGHT, buff=0.9).shift(DOWN * 0.55)

        self.play(LaggedStart(*[draw(w, 0.5) for w in workers], lag_ratio=0.3))

        # Animate kubectl request → API server → scheduled onto a pod.
        kubectl = label("kubectl apply", color=GOLD, size=20, weight=BOLD)
        kubectl.next_to(cp, UP, buff=0.45)
        self.play(reveal(kubectl))
        a1 = flow_arrow(kubectl.get_bottom(), cp_parts[0].get_top(), color=GOLD)
        self.play(draw(a1, 0.4))

        target_pod = workers[0][2][1]
        a2 = Arrow(cp.get_right(), target_pod.get_left(), color=GOLD, stroke_width=4, buff=0.1)
        self.play(draw(a2, 0.6))
        self.play(Indicate(target_pod, color=OK, scale_factor=1.3))

        cap = caption("API Server takes the desired state; the Scheduler places pods on nodes.",
                      color=MUTED, size=22)
        self.play(reveal(cap))
        self.wait(2)
