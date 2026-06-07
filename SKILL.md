---
name: ai-botanic-picker-serenity
description: Use when discovering, analyzing, or ranking public-market equities that may benefit from AI infrastructure bottlenecks before the market fully prices them in. Guides Serenity-style research by mapping AI demand shocks to architecture shifts, physical bottlenecks, supply-chain chokepoints, public equity proxies, evidence stages, scoring, and entry attractiveness.
---

# AI Botanic Picker / Serenity-Style Stock Discovery Skill

## Purpose
Use this skill to discover, analyze, and rank public-market stocks that may benefit from AI infrastructure bottlenecks before the market fully prices them in.

This framework is inspired by Serenity-style research: do not start from popular AI tickers. Start from the physical architecture of AI systems, identify bottlenecks, then map those bottlenecks to the purest, least-understood public equity proxies.

---

## Core Principle

Do not ask: “Is this an AI stock?”

Ask:

1. What architecture is changing?
2. What physical bottleneck does that create?
3. Which supplier controls the scarce node?
4. Is there a public equity proxy?
5. Has the market already fully priced it?

Core chain:

```text
Demand Shock
→ Architecture Shift
→ Physical Bottleneck / Chokepoint
→ Pure Public Proxy
→ Evidence Bridge
→ Ramp Timing Gap
→ Re-rating
```

---

## Definitions

### Demand Shock
A large, durable demand wave that changes system requirements.

Examples:
- Hyperscaler AI capex
- HBM demand
- CPO / 1.6T / 3.2T optical interconnect
- 800VDC AI data center power architecture
- Optical memory fabric
- Humanoid robotics
- AI-RAN
- Data center power and cooling

### Architecture Shift
A structural change in how systems are built.

Examples:
- Pluggable optics → CPO / optical I/O
- Copper interconnect → optical fabric
- 48V / 54V power → 800VDC / HVDC
- HBM3E → HBM4 / hybrid bonding
- Local HBM-only memory → optically attached disaggregated memory pools
- Traditional PCB → high-speed low-loss PCB / glass substrate / advanced packaging

### Bottleneck
A current or near-term shortage that can constrain the industry.

Examples:
- HBM
- High-end MLCC
- InP substrate
- Advanced packaging capacity
- Transformers / switchgear
- High-end optical engines

### Chokepoint
A structural node that may not be currently short but becomes hard to bypass once the architecture scales.

Examples:
- CW lasers for silicon photonics
- Photonic foundry capacity
- Wafer-level burn-in for AI ASICs
- High-voltage analog foundry
- TLVR inductors
- CPO test / inspection

### Bridge Asset
A supplier that does not own the deepest bottleneck but controls access, manufacturing, qualification, or integration.

Examples:
- OSATs
- Module assemblers
- Specialty foundries
- ODM/JDM manufacturing partners
- Test and inspection platforms

---

## Research Workflow

Use `references/evidence-checklist.md` when the task requires a stricter evidence audit, especially for A-shares, small caps, supplier claims, or crowded AI narratives.

Use `scripts/score_candidate.py` when the user provides dimension scores and wants a quick Industrial Bottleneck Score, classification, and entry-score adjustment. Do not let the script replace evidence quality judgment.

### Step 1 — Identify the Demand Shock
State the demand shock clearly. Do not proceed until it is specific.

Bad:
> AI is growing.

Good:
> NVIDIA GB200/B300 rack power density is rising, forcing new power delivery architecture and increasing demand for TLVR inductors, high-end MLCCs, and high-efficiency power semiconductors.

### Step 2 — Identify the Architecture Shift
Explain what changed in the system.

Use this format:

```text
Old architecture:
New architecture:
Why the old architecture fails:
What new physical requirement appears:
```

### Step 3 — Map the Supply Chain Three Layers Upstream
Always map at least three layers upstream.

Example for CPO:

```text
AI cluster
→ CPO optical engine
→ laser source
→ InP / GaAs / SOI substrate
→ epitaxy / foundry / packaging / test
```

Example for AI power:

```text
AI rack
→ power shelf / VRM
→ TLVR / MLCC / SiC / GaN
→ magnetic materials / ceramic powders / high-voltage foundry
→ equipment / test / reliability
```

### Step 4 — Identify Public Equity Proxies
For each bottleneck or chokepoint, find public companies globally.

Prefer:
- Small or mid-cap
- High exposure purity
- Market still uses old label
- Evidence exists but revenue not fully reflected
- Capacity expansion or qualification underway

Avoid:
- Pure concept stocks with no evidence
- Already 10x winners unless analyzing for tracking only
- Companies relying heavily on dilution, ATM, convertible financing, or vague “AI ecosystem” claims

### Step 5 — Build the Evidence Bridge
Require evidence. Never rely on narrative only.

Strong evidence includes:
- Customer qualification
- Small-batch shipments
- Design wins
- Purchase orders
- Backlog
- Capex expansion
- Government subsidies
- Earnings call confirmation
- Supplier list appearance
- Product teardown
- Production line utilization
- Lead time extension
- Price hikes
- Analyst or industry channel confirmation

Classify evidence stage:

```text
0 = pure concept
1 = R&D / demo
2 = qualification
3 = small-batch shipment
4 = production ramp
5 = revenue already visible
```

Best Serenity-style window is usually stage 2–4.

### Step 6 — Evaluate Timing Gap
The ideal opportunity is:

```text
Evidence exists
Revenue not fully visible
Market has not modeled it
Stock has not fully re-rated
```

Avoid chasing after:
- Revenue fully reflected
- Sell-side already upgraded heavily
- Stock has already 5x–10x without new evidence
- Retail narrative becomes too crowded

### Step 7 — Check Old Label vs New Label
Identify whether the company is still valued under an outdated label.

Examples:
- “LED company” → SiC/GaN + optical AI platform
- “Consumer electronics inductor company” → AI power integrity / TLVR supplier
- “European auto/industrial foundry” → 800V + SiC/GaN + photonics foundry
- “Gaming hardware brand” → memory shortage spillover trade

The best opportunities often come from label migration.

---

## Scoring Model: 100 Points

Score each candidate with the following rubric.

| Dimension | Weight | Question |
|---|---:|---|
| Why Now | 20 | Is there a clear demand shock and architecture shift now? |
| Failure-Cost Jump | 20 | Does failure of this component now create much higher downstream cost? |
| Mandatory Adoption | 15 | Is this component/process required for the new architecture? |
| Supplier Scarcity | 15 | Is supply constrained by technology, certification, capacity, IP, or know-how? |
| Financial Validation | 15 | Is there evidence through orders, capex, revenue, margin, price, or lead time? |
| Recurring / Repeat Revenue | 10 | Is there repeat demand, consumables, replacement, or volume scaling? |
| Mispricing / Old Label | 5 | Is the market still using the wrong label or underestimating the new exposure? |
| Total | 100 |  |

### Classification

| Score | Classification |
|---:|---|
| 85–100 | Core Botanic Candidate |
| 75–85 | High-priority research candidate |
| 65–75 | Valid theme candidate, needs more evidence |
| 50–65 | Weak or indirect exposure |
| <50 | Avoid / concept only |

---

## Entry Score Adjustment

The framework score is not the same as buying priority.

Adjust for:
- 12-month stock price increase
- Valuation expansion
- Crowding
- Recent social media hype
- Dilution risk
- Event risk

### Re-rating Penalty

| 12-month gain | Treatment |
|---:|---|
| <50% | Early-stage candidate possible |
| 50–150% | Still investable if evidence is strengthening |
| 150–300% | Need strong new validation |
| 300–800% | Usually tracking only or tactical pullback buy |
| >800% | No longer early discovery; treat as winner tracking |

Use two final scores:

1. **Industrial Bottleneck Score** — quality of the thesis.
2. **Current Entry Score** — attractiveness today after valuation/crowding.

---

## Output Template

When analyzing a stock or theme, output in this structure:

```markdown
# [Company / Theme] — AI Botanic Picker Analysis

## 1. One-line thesis
[Concise thesis]

## 2. Demand Shock
[What changed?]

## 3. Architecture Shift
Old architecture:
New architecture:
Why now:

## 4. Supply Chain Position
[Map where the company sits]

## 5. Bottleneck / Chokepoint Assessment
[Is it truly scarce?]

## 6. Evidence Bridge
- Evidence 1:
- Evidence 2:
- Evidence 3:
Evidence stage: [0–5]

## 7. Old Label → New Label
Old label:
New label:

## 8. Scoring
| Dimension | Score | Comment |
|---|---:|---|
| Why Now | /20 | |
| Failure-Cost Jump | /20 | |
| Mandatory Adoption | /15 | |
| Supplier Scarcity | /15 | |
| Financial Validation | /15 | |
| Recurring Revenue | /10 | |
| Mispricing | /5 | |
| Total | /100 | |

## 9. Entry Score
Industrial Bottleneck Score:
Current Entry Score:
Reason for gap:

## 10. Catalysts
- [Catalyst 1]
- [Catalyst 2]
- [Catalyst 3]

## 11. Risks / Kill Switches
- [Risk 1]
- [Risk 2]
- [Risk 3]

## 12. Verdict
Core / Watchlist / Tactical / Avoid
```

---

## Theme Mapping Examples

### CPO / Optical I/O
Supply chain:
```text
AI cluster → CPO engine → laser → InP / SOI → foundry → packaging → test
```
Candidate types:
- Laser suppliers
- InP / GaAs substrate companies
- Silicon photonics foundries
- CPO packaging / test companies
- Optical module companies

### AI Power Integrity
Supply chain:
```text
AI GPU/rack → VRM / power shelf → TLVR / MLCC / SiC / GaN → magnetic/ceramic materials → equipment/test
```
Candidate types:
- TLVR inductor suppliers
- High-end MLCC suppliers
- Ceramic powder / barium titanate suppliers
- SiC/GaN devices and foundries
- Power shelves / UPS / BBU / transformer suppliers

### Optical Memory Fabric
Supply chain:
```text
GPU/ASIC → optical I/O → photonic fabric → external memory pool → LPDDR/DDR/HBM → memory interface / test
```
Candidate types:
- Photonic fabric companies
- Silicon photonics foundries
- Laser suppliers
- InP / SOI substrate suppliers
- Memory interface IP companies
- Test / burn-in companies

### Advanced Packaging / HBM
Supply chain:
```text
AI ASIC/GPU → 2.5D/3D package → interposer/RDL/bumping → hybrid bonding → substrate/materials/test
```
Candidate types:
- Advanced packaging foundries
- Direct imaging / lithography equipment
- EMC / underfill / filler materials
- Inspection/test equipment
- Substrate and CCL materials

---

## Positioning Rules

Suggested position types:

### Core
High score, high evidence, lower volatility.
Examples: dominant foundries, equipment leaders, confirmed bottleneck suppliers.

### Alpha
Good evidence, still under-modeled, significant re-rating potential.
Examples: specialty materials, TLVR, MLCC upstream, photonic foundry small/mid caps.

### Lottery
High upside, weak evidence, early stage, small position only.
Examples: unproven photonics, future robotics components, optical memory fabric second-order suppliers.

### Tracking Only
Strong industry position but stock already massively re-rated or too crowded.

---

## Critical Rules

1. Never confuse a good company with a good entry.
2. Never buy a narrative without evidence.
3. Avoid one-line “NVIDIA supplier” claims unless verified by orders, qualification, or product teardown.
4. A 10x stock can still be right but no longer a Serenity-style early opportunity.
5. Government subsidies are evidence of strategic importance, not proof of shareholder returns.
6. If a bottleneck is obvious to everyone, move one layer upstream.
7. If the first-order winner has already re-rated, look for equipment and materials suppliers.
8. Always separate Industrial Bottleneck Score from Current Entry Score.
9. For A-shares, be stricter: many companies say “AI-related,” but only a few have real bottleneck exposure.
10. Update the score when new evidence appears.
