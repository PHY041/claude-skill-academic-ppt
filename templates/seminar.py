"""
Seminar template — Research seminars, invited talks, reading groups.

Structure: Title → Context → Deep Method → Detailed Results → Discussion → Future Work
Time brackets: 30, 40, 45 minutes (~1 min per slide, deeper content per slide)
The audience expects detail. Take your time.
"""

from .base_style import BaseTemplate, SlideBudget, SlideSpec


class SeminarTemplate(BaseTemplate):

    TIME_BRACKETS = [30, 40, 45]

    BUDGETS = {
        30: SlideBudget(total=25, title=1, motivation=2, background=3, method=5, experiments=2, results=5, analysis=3, conclusion=2, qa=1, extra=1),
        40: SlideBudget(total=30, title=1, motivation=2, background=4, method=6, experiments=3, results=6, analysis=4, conclusion=2, qa=1, extra=1),
        45: SlideBudget(total=35, title=1, motivation=2, background=5, method=7, experiments=3, results=7, analysis=5, conclusion=3, qa=1, extra=1),
    }

    def get_name(self) -> str:
        return "Research Seminar"

    def get_slide_budget(self, time_minutes: int) -> SlideBudget:
        nearest = self.snap_time(time_minutes, self.TIME_BRACKETS)
        return self.BUDGETS[nearest]

    def get_structure(self) -> list[SlideSpec]:
        return [
            SlideSpec(
                slot="title",
                title_hint="Paper title + author + affiliation + talk context",
                content_type="text",
                notes_hint="Welcome the audience. Set expectations for talk length and Q&A policy.",
            ),
            SlideSpec(
                slot="outline",
                title_hint="Talk outline (roadmap for the audience)",
                content_type="text",
                notes_hint="Show what you'll cover. Helps audience follow a longer talk.",
            ),
            SlideSpec(
                slot="motivation",
                title_hint="Why this problem matters (action title: the real-world impact)",
                content_type="split",
                figure_type="diagram",
                notes_hint="Take 2-3 minutes here. Build the case. Use a concrete example.",
            ),
            SlideSpec(
                slot="motivation_detail",
                title_hint="Concrete example of the problem (action title: specific instance)",
                content_type="figure",
                figure_type="chart",
                notes_hint="Show a real data point or scenario. Make the problem tangible.",
            ),
            SlideSpec(
                slot="background",
                title_hint="Related work overview (action title: what the field has tried)",
                content_type="text",
                notes_hint="Seminar audience wants depth. Cover 5-8 key papers. Group by approach.",
            ),
            SlideSpec(
                slot="background_detail",
                title_hint="Key prior methods (action title: specific techniques and their limitations)",
                content_type="split",
                figure_type="diagram",
                notes_hint="Go deeper than a conference talk. Show equations or pseudocode if needed.",
            ),
            SlideSpec(
                slot="background_gap",
                title_hint="The remaining gap (action title: what's still unsolved)",
                content_type="text",
                notes_hint="Transition to your contribution. Make the gap crystal clear.",
            ),
            SlideSpec(
                slot="method_overview",
                title_hint="Your approach — high level (action title: the key idea)",
                content_type="split",
                figure_type="diagram",
                notes_hint="Start with the intuition. Why would this approach work?",
            ),
            SlideSpec(
                slot="method_detail",
                title_hint="Technical details (action title: the mechanism)",
                content_type="split",
                figure_type="diagram",
                notes_hint="Equations, algorithms, architecture details. The audience can handle it.",
            ),
            SlideSpec(
                slot="method_implementation",
                title_hint="Implementation details (action title: practical considerations)",
                content_type="text",
                figure_type="code_snippet",
                notes_hint="Training procedure, hyperparameters, infrastructure. Reproducibility matters.",
            ),
            SlideSpec(
                slot="experiments",
                title_hint="Experimental setup (action title: how you designed the evaluation)",
                content_type="text",
                notes_hint="Datasets, metrics, baselines, compute budget. Be exhaustive.",
            ),
            SlideSpec(
                slot="results_main",
                title_hint="Main results (action title: headline finding)",
                content_type="figure",
                figure_type="chart",
                notes_hint="Lead with the most impressive result. Walk through the table/chart carefully.",
            ),
            SlideSpec(
                slot="results_ablation",
                title_hint="Ablation study (action title: contribution of each component)",
                content_type="figure",
                figure_type="chart",
                notes_hint="Show what happens when you remove each piece. Builds credibility.",
            ),
            SlideSpec(
                slot="results_qualitative",
                title_hint="Qualitative examples (action title: what the model actually produces)",
                content_type="figure",
                figure_type="diagram",
                notes_hint="Show real outputs. Success cases AND failure cases. Honesty wins trust.",
            ),
            SlideSpec(
                slot="analysis",
                title_hint="Analysis and interpretation (action title: why the method works)",
                content_type="split",
                figure_type="chart",
                notes_hint="Go beyond 'it works.' Explain the mechanism. Offer intuition.",
            ),
            SlideSpec(
                slot="limitations",
                title_hint="Limitations (action title: where the method fails or underperforms)",
                content_type="text",
                notes_hint="Be honest. Seminar audiences respect self-awareness. Preempt tough questions.",
            ),
            SlideSpec(
                slot="discussion",
                title_hint="Broader implications (action title: what this means for the field)",
                content_type="text",
                notes_hint="Connect to bigger picture. How does this change how we think about the problem?",
            ),
            SlideSpec(
                slot="future_work",
                title_hint="Future directions (action title: what comes next)",
                content_type="text",
                notes_hint="Concrete next steps, not vague 'more research needed.' Name specific experiments.",
            ),
            SlideSpec(
                slot="conclusion",
                title_hint="Summary (action title: the 3 things to remember)",
                content_type="text",
                notes_hint="3-4 bullets. Restate contributions. This stays visible during Q&A.",
            ),
            SlideSpec(
                slot="qa",
                title_hint="Questions & Discussion",
                content_type="text",
                notes_hint="Keep summary visible. Have backup slides ready for anticipated deep questions.",
            ),
        ]

    def get_design_rules(self) -> list[str]:
        rules = super().get_design_rules()
        rules.extend([
            "Include an outline slide early — helps audience track a 30+ min talk",
            "Equations are OK — the seminar audience can handle formal notation",
            "Include qualitative examples alongside quantitative results",
            "Have 3-5 backup slides for anticipated deep-dive questions",
        ])
        return rules
