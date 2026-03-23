# Example Usage — Academic Deck Engine

## Quick Start

```bash
# From a LaTeX thesis (primary, highest quality)
/academic-ppt --latex paper/main.tex --scene defense --time 15min

# From a paper PDF (best-effort extraction)
/academic-ppt paper.pdf --scene defense --time 15min

# From a text description (no paper needed)
/academic-ppt "UI Transition Graphs for autonomous web agents — pre-computed navigation maps that reduce agent exploration by 50%" --scene conference --time 10min

# From LaTeX + code repo for experiment data
/academic-ppt --latex paper/main.tex --repo . --scene defense --time 20min

# Bilingual defense (Chinese content, English figure labels)
/academic-ppt --latex paper/main.tex --scene defense --time 20min --lang zh-en

# Seminar talk with more depth
/academic-ppt --latex paper/main.tex --scene seminar --time 30min

# Force Matplotlib-only mode (no Gemini API calls)
/academic-ppt --latex paper/main.tex --scene defense --no-gemini
```

## What You Get

```
./output/
├── defense_presentation.pptx     # The presentation
├── defense_figures/               # All generated PNGs (editable)
│   ├── results_bar_chart.png
│   ├── scaling_line_chart.png
│   ├── method_diagram.png
│   └── architecture.png
├── defense_matplotlib_code/       # Matplotlib scripts (tweakable)
│   ├── results_bar_chart.py
│   └── scaling_line_chart.py
└── defense_log.txt                # Run log (successes, failures, fallbacks)
```

## Example: Defense Deck from UTG Paper

Input: `paper/main.tex` (UTG crawler thesis)
Command: `/academic-ppt --latex paper/main.tex --scene defense --time 15min`

Expected output: 15 slides with action titles like:
1. "UI Transition Graphs: Pre-computed Navigation Maps for Autonomous Web Agents"
2. "Web automation agents waste 40% of steps re-exploring already-visited pages"
3. "Existing approaches lack persistent state memory across task episodes"
4. "UTG pre-maps website navigation as a reusable directed graph"
5. "DOM structure hashing captures state changes invisible to URL tracking"
6. "Dual exploration strategy: BFS for breadth, DFS for depth"
7. "120 Mind2Web tasks across 31 real websites evaluate UTG effectiveness"
8. "UTG-augmented agents achieve 50% task completion vs 25.6% baseline"
9. "Tool-based UTG representations remain robust as graph complexity increases"
10. "URL-based representations degrade from 50% to 24% at 100-page scale"
11. "Summary-only augmentation provides no significant benefit (+2.2pp, p=0.84)"
12. "Pre-computed navigation eliminates redundant exploration at test time"
13. "Contributions: UTG framework, dual-engine evaluation, scalability analysis"
14. "Anticipated Questions & Suggested Responses"
15. [Conclusion stays visible during Q&A]
