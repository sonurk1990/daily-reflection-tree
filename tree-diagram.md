# Daily Reflection Tree — Visual Diagram

```mermaid
flowchart TD
    START(["🌿 START\nGood evening..."])

    subgraph AX1 ["⬡  Axis 1 — Locus: Victim vs Victor"]
        A1_Q1["Q: How would you describe\nyour day in one word?\n📌 Productive / Tough / Mixed / Frustrating"]
        A1_D1{{"D: Positive\nor Difficult?"}}
        A1_Q2_HIGH["Q: When something went well,\nwhat made it happen?\n📌 Prepared / Team / Adapted / Lucky"]
        A1_Q2_LOW["Q: When things got hard,\nwhere did your mind go?\n📌 What I could do / Others / Adapt / Unfair"]
        A1_R_INT(["💡 You stayed in the\ndriver's seat today..."])
        A1_R_EXT(["💡 Today circumstances\nfelt real..."])
    end

    subgraph AX2 ["⬡  Axis 2 — Orientation: Contribution vs Entitlement"]
        A2_Q1["Q: In your key interaction,\nwhat was mainly on your mind?\n📌 Their need / My need / Fairness / Efficiency"]
        A2_D1{{"D: Giving or\nReceiving?"}}
        A2_Q2_HIGH["Q: What was the real driver\nbehind your effort?\n📌 Cared / Team / Recognition / Expected"]
        A2_Q2_LOW["Q: What was at the center\nof your frustration?\n📌 Not noticed / Others / System / Gap to fix"]
        A2_R_CONTRIB(["💡 Contribution is a\nposture, not just an action..."])
        A2_R_ENTITL(["💡 Noticing what you receive\nisn't wrong — it's human..."])
    end

    subgraph AX3 ["⬡  Axis 3 — Radius: Self-Centrism vs Altrocentrism"]
        A3_Q1["Q: Whose experience came to\nmind first today?\n📌 Mine / Team / Colleague / Customer"]
        A3_D1{{"D: Self or\nOthers?"}}
        A3_Q2_HIGH["Q: You noticed others.\nDid you act on it?\n📌 Checked in / Shaped my actions / Noticed only / Moved on"]
        A3_Q2_LOW["Q: If today were a story,\nwho is the main character?\n📌 Me / Me + few / Team / The work itself"]
        A3_R_WIDE(["💡 You see beyond\nyour own frame..."])
        A3_R_NARROW(["💡 Today your focus\nstayed close..."])
    end

    SUMMARY_D{{"D: Positive signals\n≥ 2 of 3 axes?"}}
    SUMMARY_A["📋 Summary A\nGrowth-oriented reflection\n(Agency + Contribution + Altrocentrism)"]
    SUMMARY_B["📋 Summary B\nAwareness-oriented reflection\n(Honest acknowledgement)"]
    END(["🌙 END\nGood night."])

    %% Flow
    START --> A1_Q1
    A1_Q1 -->|all 4 options| A1_D1
    A1_D1 -->|Productive / Mixed| A1_Q2_HIGH
    A1_D1 -->|Tough / Frustrating| A1_Q2_LOW

    A1_Q2_HIGH -->|"Prepared / Team / Adapted → internal"| A1_R_INT
    A1_Q2_HIGH -->|"Lucky → external"| A1_R_EXT
    A1_Q2_LOW  -->|"What I could do / Adapt → internal"| A1_R_INT
    A1_Q2_LOW  -->|"Others' fault / Unfair → external"| A1_R_EXT

    A1_R_INT --> BRIDGE12(["🌉 Bridge: 'Now let's look\nat what you gave.'"])
    A1_R_EXT --> BRIDGE12

    BRIDGE12 --> A2_Q1
    A2_Q1 -->|all 4 options| A2_D1
    A2_D1 -->|"Their need → giving"| A2_Q2_HIGH
    A2_D1 -->|"Others → receiving"| A2_Q2_LOW

    A2_Q2_HIGH -->|"Cared / Stepped up → contribution"| A2_R_CONTRIB
    A2_Q2_HIGH -->|"Recognition / Expected → entitlement"| A2_R_ENTITL
    A2_Q2_LOW  -->|"System / Gap → contribution"| A2_R_CONTRIB
    A2_Q2_LOW  -->|"Not noticed / Others → entitlement"| A2_R_ENTITL

    A2_R_CONTRIB --> BRIDGE23(["🌉 Bridge: 'Who else was\nin the picture today?'"])
    A2_R_ENTITL  --> BRIDGE23

    BRIDGE23 --> A3_Q1
    A3_Q1 -->|all 4 options| A3_D1
    A3_D1 -->|"Just mine → self"| A3_Q2_LOW
    A3_D1 -->|"Team / Colleague / Customer → others"| A3_Q2_HIGH

    A3_Q2_HIGH -->|"Checked in / Shaped actions → altrocentric"| A3_R_WIDE
    A3_Q2_HIGH -->|"Noticed but moved on → self-centric"| A3_R_NARROW
    A3_Q2_LOW  -->|"Team / Work → altrocentric"| A3_R_WIDE
    A3_Q2_LOW  -->|"Me / Me + few → self-centric"| A3_R_NARROW

    A3_R_WIDE   --> SUMMARY_D
    A3_R_NARROW --> SUMMARY_D

    SUMMARY_D -->|"≥ 2 positive signals"| SUMMARY_A
    SUMMARY_D -->|"< 2 positive signals"| SUMMARY_B

    SUMMARY_A --> END
    SUMMARY_B --> END

    %% Styling
    classDef question fill:#1e3a5f,stroke:#4a9ede,color:#fff
    classDef decision fill:#5c3317,stroke:#e07b39,color:#fff
    classDef reflection fill:#1a4731,stroke:#3dba7a,color:#fff
    classDef bridge fill:#3b2d5c,stroke:#9b6dff,color:#fff
    classDef summary fill:#1a3a4a,stroke:#66ccdd,color:#fff
    classDef endpoint fill:#111,stroke:#888,color:#ccc

    class A1_Q1,A1_Q2_HIGH,A1_Q2_LOW,A2_Q1,A2_Q2_HIGH,A2_Q2_LOW,A3_Q1,A3_Q2_HIGH,A3_Q2_LOW question
    class A1_D1,A2_D1,A3_D1,SUMMARY_D decision
    class A1_R_INT,A1_R_EXT,A2_R_CONTRIB,A2_R_ENTITL,A3_R_WIDE,A3_R_NARROW reflection
    class BRIDGE12,BRIDGE23 bridge
    class SUMMARY_A,SUMMARY_B summary
    class START,END endpoint
```

## Node Count Summary

| Type        | Count | Node IDs |
|-------------|-------|----------|
| `start`     | 1     | START |
| `question`  | 9     | A1_Q1, A1_Q2_HIGH, A1_Q2_LOW, A2_Q1, A2_Q2_HIGH, A2_Q2_LOW, A3_Q1, A3_Q2_HIGH, A3_Q2_LOW |
| `decision`  | 4     | A1_D1, A2_D1, A3_D1, SUMMARY_D |
| `reflection`| 6     | A1_R_INT, A1_R_EXT, A2_R_CONTRIB, A2_R_ENTITL, A3_R_WIDE, A3_R_NARROW |
| `bridge`    | 2     | BRIDGE_1_2, BRIDGE_2_3 |
| `summary`   | 2     | SUMMARY_A, SUMMARY_B |
| `end`       | 1     | END |
| **TOTAL**   | **25** | |

## Possible Conversation Paths

Every employee walks exactly **3 question nodes** (one opening + one follow-up per axis). Given 4 options per opening and 4 per follow-up, there are **4 × 4 × 4 = 64 distinct paths** through the tree, but only **2 distinct summary outcomes** — determined by how many of the 3 positive signals (`axis1:internal`, `axis2:contribution`, `axis3:altrocentric`) were accumulated.
