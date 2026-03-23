"""
Defense template — Thesis defense / FYP defense presentations.

Structure: Title → Motivation → Background → Method → Experiments → Results → Analysis → Conclusion → Q&A
Time brackets: 10, 15, 20 minutes (~1.5 min per slide)
"""

from .base_style import BaseTemplate, SlideBudget, SlideSpec


class DefenseTemplate(BaseTemplate):

    TIME_BRACKETS = [10, 15, 20]

    BUDGETS = {
        10: SlideBudget(total=10, title=1, motivation=1, background=1, method=2, experiments=0, results=3, analysis=0, conclusion=1, qa=1),
        15: SlideBudget(total=15, title=1, motivation=1, background=2, method=3, experiments=1, results=4, analysis=1, conclusion=1, qa=1),
        20: SlideBudget(total=20, title=1, motivation=1, background=3, method=4, experiments=1, results=5, analysis=2, conclusion=2, qa=1),
    }

    def get_name(self) -> str:
        return "Thesis Defense"

    def get_slide_budget(self, time_minutes: int) -> SlideBudget:
        nearest = self.snap_time(time_minutes, self.TIME_BRACKETS)
        return self.BUDGETS[nearest]

    def get_structure(self) -> list[SlideSpec]:
        """Return the defense deck structure. Caller should expand repeated slots based on budget."""
        return [
            SlideSpec(
                slot="title",
                title_hint="Paper title + author + affiliation + date",
                content_type="text",
                notes_hint="Introduce yourself. State the title. Thank the committee.",
            ),
            SlideSpec(
                slot="motivation",
                title_hint="State the core problem this work addresses (action title: what is broken/missing)",
                content_type="split",
                figure_type="diagram",
                notes_hint="Explain why this problem matters. Who is affected? What is the cost of the status quo?",
            ),
            SlideSpec(
                slot="background",
                title_hint="Summarize prior work and what gap remains (action title: what others missed)",
                content_type="text",
                notes_hint="Position your work relative to existing literature. Be fair to prior work but clear about the gap.",
            ),
            SlideSpec(
                slot="method",
                title_hint="Describe your approach (action title: what your method does differently)",
                content_type="split",
                figure_type="diagram",
                notes_hint="Walk through the method step by step. Use the diagram as a visual anchor.",
            ),
            SlideSpec(
                slot="method_detail",
                title_hint="Technical detail of the key innovation (action title: the mechanism that makes it work)",
                content_type="split",
                figure_type="diagram",
                notes_hint="This is the technical meat. Committee will ask questions here. Be precise.",
            ),
            SlideSpec(
                slot="experiments",
                title_hint="Experimental setup (action title: how you tested the hypothesis)",
                content_type="text",
                notes_hint="Datasets, baselines, metrics, hardware. Be specific enough to reproduce.",
            ),
            SlideSpec(
                slot="results",
                title_hint="Main results (action title: quantitative claim, e.g., 'Method X achieves Y% on Z')",
                content_type="figure",
                figure_type="chart",
                notes_hint="Lead with the headline number. Then walk through the chart. Anticipate 'is this significant?'",
            ),
            SlideSpec(
                slot="results_detail",
                title_hint="Detailed comparison / ablation (action title: what each component contributes)",
                content_type="figure",
                figure_type="chart",
                notes_hint="Show that the improvement is not from one trick. Each component matters.",
            ),
            SlideSpec(
                slot="analysis",
                title_hint="Analysis / discussion (action title: what the results mean for the field)",
                content_type="split",
                figure_type="chart",
                notes_hint="Interpret the results. Acknowledge limitations honestly. Suggest future work.",
            ),
            SlideSpec(
                slot="conclusion",
                title_hint="Conclusion (action title: restate the main contribution in one sentence)",
                content_type="text",
                notes_hint="3-4 bullet points max. This slide stays up during Q&A. Make it count.",
            ),
            SlideSpec(
                slot="qa",
                title_hint="Anticipated Questions & Suggested Responses",
                content_type="text",
                notes_hint="Prepare 3-5 likely questions. Have data/slide numbers ready for each.",
            ),
        ]
