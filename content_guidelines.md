# Content Guidelines — Academic Deck Engine

These guidelines are referenced by SKILL.md during content generation. They define the narrative framework, title conventions, and design rules for academic presentations.

## The Pyramid Principle (Barbara Minto)

Every academic presentation follows: **Situation → Complication → Resolution**

```
SITUATION:   What is the current state of knowledge?
                    ↓
COMPLICATION: What problem, gap, or contradiction exists?
                    ↓
RESOLUTION:   What does this work contribute to resolve it?
```

### Mapping to Slides

| Pyramid Element | Defense | Conference | Seminar |
|----------------|---------|------------|---------|
| Situation | Background (1-3 slides) | Problem (1 slide) | Context (3-5 slides) |
| Complication | Motivation (1 slide) | Problem (same slide) | Motivation (2 slides) |
| Resolution | Method + Results (5-10 slides) | Approach + Results (4-6 slides) | Deep Method + Results (10-15 slides) |

## Action Titles

**The single most important rule.** Every slide title is a complete sentence stating the takeaway.

### Examples

```
GOOD (action titles):
  "Pre-computed UI transition graphs reduce agent task completion time by 50%"
  "Existing web agents waste 40% of steps on navigation already seen"
  "URL-based state representations degrade at scale while tool-based remain robust"
  "DOM structure hashing captures state changes invisible to URL tracking"

BAD (topic labels):
  "Experimental Results"
  "Related Work"
  "System Architecture"
  "Ablation Study"
  "Conclusion"
```

### Ghost Deck Test

Read all titles in sequence without looking at slide content. They should tell the complete story:

```
1. "Web automation agents struggle with complex multi-step tasks"
2. "Current agents re-explore pages they've already visited, wasting 40% of steps"
3. "UI Transition Graphs pre-map website navigation as a reusable state graph"
4. "DOM structure hashing captures state changes invisible to URL tracking"
5. "UTG-augmented agents achieve 50% task completion vs 25.6% baseline"
6. "Tool-based representations remain robust as graph complexity increases"
7. "Pre-computed navigation eliminates redundant exploration at test time"
```

If the sequence doesn't flow as a coherent narrative, revise the titles.

## Slide Design Rules

### Content Rules
1. **One idea per slide** — If you need two ideas, make two slides
2. **One exhibit per results slide** — One chart/table with key findings annotated
3. **Max 6 bullets per slide** — If you need more, you need more slides
4. **No full sentences in body text** — Save complete sentences for titles and speaker notes
5. **Every number needs context** — "50%" means nothing without "vs 25.6% baseline"

### Visual Rules
6. **White background** — Always. No exceptions.
7. **Single sans-serif font** — Arial (universal) or Inter (if available). Never mix fonts.
8. **Max 3 colors** — Primary text (near-black), accent (navy), highlight (red). See `base_style.py`.
9. **No decorative elements** — No icons, no gradients, no clip art, no stock photos
10. **Figures are full-width** — Don't squeeze charts into half a slide

### Structural Rules
11. **Title slide** — Paper title, author(s), affiliation, date/venue
12. **Conclusion stays visible during Q&A** — Never end with "Thank You" or a blank slide
13. **References at the end** — Citations on borrowed figures; full references list as the last slide before Q&A
14. **Slide numbers** — Bottom-right, small, unobtrusive (except title slide)
15. **Speaker notes on every content slide** — What to say, anticipated questions, timing cues

## Speaker Notes Guidelines

Each slide's speaker notes should contain:

```
WHAT TO SAY:
  [2-3 sentences of what to communicate on this slide]

KEY POINT:
  [The one thing the audience must take away]

TIMING:
  [Approximate seconds/minutes for this slide]

TRANSITION:
  [How to move to the next slide naturally]

ANTICIPATED QUESTIONS:
  [1-2 questions the committee/audience might ask here]
```

## Q&A Prediction

For the Q&A preparation slide, generate 3-5 anticipated questions based on:

1. **Methodology questions** — "Why did you choose X over Y?"
2. **Validity questions** — "How do you know the improvement isn't from Z?"
3. **Scale questions** — "Does this work on larger/different datasets?"
4. **Comparison questions** — "How does this compare to [recent work]?"
5. **Future questions** — "What would you do differently?"

For each question, provide a suggested 2-3 sentence answer and reference the relevant slide number.

## Content Volume by Scene

| Scene | Words per slide | Bullets per slide | Figures total |
|-------|----------------|-------------------|---------------|
| Defense | 30-50 | 3-5 | 5-8 |
| Conference | 20-40 | 2-4 | 4-6 |
| Seminar | 40-60 | 4-6 | 8-12 |

## Language Conventions

### English (default)
- American English spelling
- Active voice ("We propose..." not "A method is proposed...")
- Present tense for established facts ("X achieves..." not "X achieved...")
- Past tense for your experiments ("We trained..." not "We train...")

### Chinese (zh)
- 简体中文
- 学术正式语体
- 图表标签使用英文（学术惯例）

### Bilingual (zh-en)
- 正文使用中文
- 图表标签、轴标签、变量名使用英文
- 参考文献使用原语言
- Speaker notes 使用中文
