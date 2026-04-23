# Daily Reflection Tree

**DeepThought Fellowship Assignment** — Role Simulation Submission  
*Sonu Kumar · Data Scientist Candidate*

---

## What This Is

An end-of-day reflection tool that walks an employee through a structured
conversation using a **deterministic decision tree**. The employee picks from
fixed options. The tree branches based on their answers. No LLM is called
at runtime — ever.

**The tree moves through three psychological axes:**

| Axis | Spectrum | Psychological Basis |
|------|----------|---------------------|
| 1 | Victim ← → Victor | Locus of Control (Rotter, 1954) + Growth Mindset (Dweck, 2006) |
| 2 | Entitlement ← → Contribution | Psychological Entitlement (Campbell et al., 2004) + OCB (Organ, 1988) |
| 3 | Self-Centrism ← → Altrocentrism | Self-Transcendence (Maslow, 1969) + Perspective-Taking (Batson, 2011) |

---

## Repository Structure

```
/tree/
  reflection-tree.json      ← Part A: the tree data (25 nodes, all axes)
  tree-diagram.md           ← Part A: Mermaid visual diagram + node table

/agent/
  agent.py                  ← Part B: Python CLI agent (no dependencies)

/transcripts/
  persona-1-transcript.md   ← Victim / Entitlement / Self-centric path
  persona-2-transcript.md   ← Victor / Contribution / Altrocentric path

write-up.md                 ← Part A: design rationale (< 2 pages)
README.md                   ← You are here
```

---

## Part A — Reading the Tree

Open `tree/reflection-tree.json`. Each object is a node:

```json
{
  "id": "A1_Q2_HIGH",
  "parentId": "A1_D1",
  "type": "question",
  "text": "You called it '{A1_Q1.answer}'. When something went well today, what made it happen?",
  "options": [
    { "text": "I had prepared for it",       "next": "A1_R_INT", "signal": "axis1:internal" },
    { "text": "The team came through for me", "next": "A1_R_INT", "signal": "axis1:internal" },
    { "text": "I adapted when plans changed", "next": "A1_R_INT", "signal": "axis1:internal" },
    { "text": "Honestly, I got lucky",        "next": "A1_R_EXT", "signal": "axis1:external" }
  ]
}
```

### Node Types

| Type | Behaviour | User input? |
|------|-----------|-------------|
| `start` | Opens session | None — auto-advances |
| `question` | Shows fixed options, records answer + signal | Employee picks 1–4 |
| `decision` | Evaluates routing rules, branches invisibly | None — auto-advances |
| `reflection` | Shows a reframe; employee reads and continues | Press Enter |
| `bridge` | Short transition between axes | None — auto-advances |
| `summary` | End-of-session synthesis | Press Enter |
| `end` | Closing message | None |

### Decision Node Routing

```json
{
  "id": "A1_D1",
  "type": "decision",
  "routing": [
    { "if": { "type": "answer_in", "node": "A1_Q1", "values": ["Productive", "Mixed"] },
      "target": "A1_Q2_HIGH" },
    { "if": { "type": "answer_in", "node": "A1_Q1", "values": ["Tough", "Frustrating"] },
      "target": "A1_Q2_LOW" }
  ]
}
```

Supported condition types:
- `answer_in` — checks if `state.answers[node]` is in `values`
- `signal_count_gte` — checks if N+ listed signal keys have been accumulated

### Text Interpolation

Any `{node_id.answer}` placeholder in a `text` field is replaced at
runtime with the employee's recorded answer for that node:

```
"You called it '{A1_Q1.answer}'."  →  "You called it 'Frustrating'."
```

### Node Count Summary

| Type | Count |
|------|-------|
| start | 1 |
| question | 9 |
| decision | 4 |
| reflection | 6 |
| bridge | 2 |
| summary | 2 |
| end | 1 |
| **Total** | **25** |

---

## Part B — Running the Agent

**Requirements:** Python 3.10+. No external packages needed.

```bash
# From the repo root
python agent/agent.py

# Specify a custom tree path
python agent/agent.py --tree path/to/reflection-tree.json

# Plain-text output (no ANSI colours — useful for piping)
python agent/agent.py --no-color
```

The agent:
1. Loads the tree from JSON
2. Starts at node `START`
3. Walks each node, dispatching on `type`
4. Accumulates state (answers + signals) as the employee answers
5. Resolves decision nodes against live state
6. Interpolates `{node_id.answer}` placeholders before display
7. Routes to one of two summary nodes based on accumulated signals

**No LLM calls. No randomness. Same answers → same path → same reflection.**

---

## Guardrails Against AI Hallucination

This tool is designed from the ground up to be hallucination-proof:

1. **No LLM at runtime.** The agent is pure Python + JSON lookups.
2. **Fixed options only.** No free-text input means no ambiguous NLP classification.
3. **Fully auditable paths.** Every branch is readable in the JSON — a human can trace any conversation path without running code.
4. **Deterministic state.** Signals are simple integer tallies. The summary routing is a threshold check (`>= 2`), not a model inference.
5. **Interpolation, not generation.** Reflection text uses `{placeholder}` substitution from recorded answers — the tree author controls all output text.

---

## Design Philosophy

> *"The hard part is not the code. The hard part is writing a question at 7pm  
> that makes a tired employee stop and think: 'Huh. I did have more control  
> today than I realized.'"*  
> — Assignment brief

The questions were designed around **specific remembered moments**, not abstract self-assessment. Judgment activates defensiveness; memory activates honesty. Every question asks the employee to recall something concrete from their day, then offers options that span the psychological spectrum without any option reading as obviously "correct."

See `write-up.md` for full design rationale and source citations.

---

*Submitted by Sonu Kumar — GitHub: sonurk1990*
