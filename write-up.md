# Write-Up: Design Rationale for the Daily Reflection Tree

*Part A · DeepThought Fellowship Assignment*

---

## Why These Questions

The hardest part of this assignment was writing questions that **feel like a conversation**, not a personality test. Most self-assessment tools fail because they ask people to judge themselves ("How well did you manage your emotions today? 1–5") rather than asking them to *remember* something specific. Judgment activates defensiveness; memory activates honesty.

So I designed every question around a concrete moment:

- *"When something went well today, what made it happen?"* — not "Do you have an internal locus of control?"
- *"In your most memorable interaction, what was mainly on your mind?"* — not "Are you contribution-oriented?"
- *"Whose experience came to mind first?"* — not "How empathetic are you?"

The options are calibrated so that no answer reads as obviously "correct." A person answering "I got lucky" (external) isn't wrong — they're honest. The tree doesn't shame that; it reflects it back gently. This is the distinction the assignment called for: **a wise colleague, not a therapist**.

---

## How the Branching Was Designed

### The Two-Level Probe

Each axis uses a two-level probe:

1. **Opening question** → routes to a *high-valence* or *low-valence* follow-up  
2. **Follow-up question** → sets the signal and routes to the reflection

This allows the tree to meet the employee where they are. Someone who had a "Frustrating" day gets a question calibrated to difficulty (`A1_Q2_LOW`); someone who had a "Productive" day gets a question calibrated to success (`A1_Q2_HIGH`). The psychology being probed is the same — locus of control — but the framing respects the emotional state they arrived with.

### The Signal System

Rather than binary branching on every question, I accumulate signals (`axis1:internal`, `axis2:contribution`, `axis3:altrocentric`) and only split the output at the final summary node. This means:

- Intermediate reflections are always axis-specific and non-judgmental
- The final summary captures the *pattern* across all three axes
- The two summary variants (A = growth-oriented, B = awareness-oriented) are both supportive — they differ in tone, not in judgment

The threshold is ≥ 2 of 3 positive signals for Summary A. This means a person who leaned "victim" but contributed and saw others still gets an affirming summary — because two out of three dimensions matter.

### Trade-offs

The main trade-off was **depth vs. length**. A richer tree could have 3 questions per axis and cross-axis routing (e.g., if someone showed strong external locus *and* entitlement, a special bridge could name that combination). I kept the tree at 2 questions per axis for two reasons: (a) a tired employee at 7pm will not tolerate 12 questions, and (b) the assignment asked for at least 8 question nodes across all paths, which my design satisfies at 9 reachable question nodes.

---

## Psychological Sources

**Axis 1 — Locus of Control (Rotter, 1954):** Rotter's original scale asks people to choose between paired statements like "What happens to me is my own doing" vs "Sometimes I feel I don't have enough control over the direction my life is taking." My question design borrows this paired-contrast logic but makes it situational ("today") rather than dispositional ("in general"). This reduces social desirability bias — people answer more honestly about a specific day than about their general character.

**Axis 1 — Growth Mindset (Dweck, 2006):** The "I adapted when plans changed" option on `A1_Q2_HIGH` specifically targets growth mindset — the belief that ability is flexible and situations can be navigated. Dweck distinguishes this from fixed mindset, which treats setbacks as evidence of innate limitation. Options like "I got lucky" or "I felt stuck" gently surface fixed/external framing without labeling it.

**Axis 2 — Psychological Entitlement (Campbell et al., 2004):** Entitlement is invisible to the person holding it — this is what makes it so hard to address. The question "What was at the center of your frustration?" works because entitlement *feels* like justice — the person isn't thinking "I'm entitled," they're thinking "I deserved better." The options "My effort wasn't noticed" and "Others weren't pulling their weight" are entitlement-leaning without sounding pathological.

**Axis 2 — Organizational Citizenship Behavior (Organ, 1988):** The key insight from OCB research is that high-performing teams are full of people who do things "beyond the formal job" — helping a colleague, improving a process, mentoring a junior. The question "What was the real driver behind your effort?" surfaces whether the contribution was intrinsic (caring, stepping up) or performance-oriented (recognition, expectation).

**Axis 3 — Self-Transcendence (Maslow, 1969):** Maslow's later work argued that the highest level of human development is not self-actualization but *self-transcendence* — orienting toward something larger than oneself. The spectrum question "Whose experience came to mind first?" operationalizes this: from "Just mine" (narrow radius) to "The people our work is meant to serve" (wide radius). The follow-up probes whether the awareness was acted upon or merely noticed — because Maslow's transcendence is active, not passive.

---

## What I'd Improve With More Time

**1. Deeper cross-axis integration.** The bridges between axes (`BRIDGE_1_2`, `BRIDGE_2_3`) are currently fixed text. A more sophisticated tree would use state to make them dynamic — e.g., "You said you felt '{A1_Q1.answer}'. Let's see if that shows up in what you gave today." This would make the conversation feel genuinely connected rather than three sequential quizzes.

**2. More nuanced signal accumulation.** Currently, each signal key is binary (fired or not). A weighted system (e.g., "I adapted" = +2, "I got lucky" = -1) would allow finer-grained summary routing and more personalized reflections.

**3. Longitudinal streaks.** A reflection tool is most valuable when used daily. If the agent tracked signals across sessions (stored in a local JSON file), it could surface patterns: "Three days running, your first instinct has been external attribution. Worth noticing." This is the difference between a survey and a coaching tool.

**4. Richer summary variants.** Currently, SUMMARY_D produces one of two summaries. With more time, I'd design 8 summaries — one per combination of the three binary axes — each acknowledging the specific *combination* the employee showed that day.

---

*Word count: ~880 words (within the 2-page limit)*
