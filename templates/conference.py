"""
Conference template — Conference oral presentations (NeurIPS, ICML, ACL, etc.).

Structure: Title → Problem → Approach → Key Results → Takeaway
Time brackets: 10, 12, 15 minutes (~1.5 min per slide)
Tight, punchy, focused on impact. No deep method walkthrough.
"""

from .base_style import BaseTemplate, SlideBudget, SlideSpec


class ConferenceTemplate(BaseTemplate):

    TIME_BRACKETS = [10, 12, 15]

    BUDGETS = {
        10: SlideBudget(total=10, title=1, motivation=1, background=0, method=2, experiments=0, results=3, analysis=1, conclusion=1, qa=1),
        12: SlideBudget(total=12, title=1, motivation=1, background=1, method=2, experiments=1, results=3, analysis=1, conclusion=1, qa=1),
        15: SlideBudget(total=15, title=1, motivation=1, background=1, method=3, experiments=1, results=4, analysis=1, conclusion=2, qa=1),
    }

    def get_name(self) -> str:
        return "Conference Talk"

    def get_slide_budget(self, time_minutes: int) -> SlideBudget:
        nearest = self.snap_time(time_minutes, self.TIME_BRACKETS)
        return self.BUDGETS[nearest]

    def get_structure(self) -> list[SlideSpec]:
        return [
            SlideSpec(
                slot="title",
                title_hint="Paper title + authors + venue + session",
                content_type="text",
                notes_hint="Quick intro. 30 seconds max. State the paper title and your affiliation.",
            ),
            SlideSpec(
                slot="motivation",
                title_hint="The problem in one sentence (action title: what's broken)",
                content_type="split",
                figure_type="diagram",
                notes_hint="Hook the audience in 60 seconds. Why should they care? Real-world impact.",
            ),
            SlideSpec(
                slot="background",
                title_hint="What others tried and why it's insufficient (action title: the gap)",
                content_type="text",
                notes_hint="Brief — 2-3 key prior works. Don't linger. The audience knows the field.",
            ),
            SlideSpec(
                slot="method",
                title_hint="Your approach at a high level (action title: the key idea)",
                content_type="split",
                figure_type="diagram",
                notes_hint="One diagram, one idea. Conference audiences lose you if you go into details.",
            ),
            SlideSpec(
                slot="results",
                title_hint="Main result (action title: headline number or comparison)",
                content_type="figure",
                figure_type="chart",
                notes_hint="Lead with the punchline. 'We achieve X, which is Y% better than Z.'",
            ),
            SlideSpec(
                slot="results_detail",
                title_hint="Supporting evidence (action title: robustness or ablation claim)",
                content_type="figure",
                figure_type="chart",
                notes_hint="One additional chart. Show it's not a fluke.",
            ),
            SlideSpec(
                slot="analysis",
                title_hint="What this means (action title: implication for the field)",
                content_type="text",
                notes_hint="Limitations + future directions. Be honest. Reviewers appreciate honesty.",
            ),
            SlideSpec(
                slot="conclusion",
                title_hint="Takeaway (action title: the one thing to remember)",
                content_type="text",
                notes_hint="One sentence takeaway. Repeat the headline result. Leave this slide up.",
            ),
            SlideSpec(
                slot="qa",
                title_hint="Questions? (show conclusion + contact info)",
                content_type="text",
                notes_hint="Keep conclusion visible. Add paper link / QR code if space permits.",
            ),
        ]

    def get_design_rules(self) -> list[str]:
        rules = super().get_design_rules()
        rules.extend([
            "Max 6 bullets per slide — conference audiences scan, not read",
            "Every chart must have a 'punchline annotation' — arrow or callout pointing to the key result",
            "No slide should take more than 90 seconds to present",
        ])
        return rules
