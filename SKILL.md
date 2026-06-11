---
name: investment-os
description: >-
  Investment OS v1.1.1 — Serenity/AI Botanic Picker 瓶颈挖掘框架（决定买什么：架构变迁→瓶颈/卡点映射→公开代理→证据桥→稀缺性经济学→双评分）
  × FrankTrading 市场结构择时框架（决定何时买、买多大：波动率 regime、相关性、gamma/vanna/charm、拥挤度、LETF 反身性）。
  用于分析任何股票、板块、主题或资产类别。
  触发：/investment-os、/serenity、「用 Serenity 框架分析」「瓶颈挖掘」「Investment OS」「bottom pick」。
  Use when discovering, analyzing, ranking, or timing public-market equities exposed to
  AI-infrastructure bottlenecks, architecture shifts, or scarcity economics.
---

# Investment OS Skill v1.1.1

## Purpose
Use this skill to analyze stocks, sectors, themes, or asset classes by combining two complementary frameworks:

1. **Serenity / AI Botanic Picker Framework** — decides *what to buy or research* by identifying misunderstood bottleneck assets created by AI infrastructure, architecture shifts, supply-chain constraints, and scarcity economics.
2. **FrankTrading / Regime-Switching Risk Framework** — decides *when and how aggressively to buy* by analyzing market structure, positioning, volatility regime, gamma/vanna/charm flows, crowded trades, leveraged ETF reflexivity, and left-tail liquidity risk.

Short version:

> Serenity tells us **what is structurally mispriced**.  
> Frank tells us **whether the market structure allows us to own it now**.

---

# Part I — Serenity / AI Botanic Picker Framework

## Core Philosophy
Do not start from tickers. Start from reality, architecture, and constraints.

The strongest opportunities often come from assets that are not yet obvious AI winners, but become critical because AI scale changes the physical architecture of computing, networking, memory, power, manufacturing, or automation.

The goal is to find:

> Small or mid-sized public proxies that control, enable, or are exposed to a scarce physical bottleneck before consensus models fully reflect it.

---

## Serenity Discovery Chain

```text
Reality Observation
→ Hypothesis Formation
→ Demand / Cost Shock
→ Architecture Shift
→ Bottleneck / Chokepoint Mapping
→ Public Proxy Discovery
→ Evidence Accumulation
→ Scarcity Economics
→ Market Recognition Gap
→ Re-rating
```

---

## 1. Reality Observation Layer
Look for signals before they appear in financial models.

Sources:
- Developer behavior
- YouTube tutorials
- GitHub projects
- Reddit / X / Discord discussions
- Small business usage
- Founder/customer anecdotes
- Supply-chain gossip
- Government documents
- Technical papers
- Procurement behavior
- Community experimentation

Key question:

> What are real users, engineers, builders, hyperscalers, or governments starting to do that consensus models have not recognized yet?

Examples:
- Raspberry Pi / Mac Mini suddenly used for AI orchestration.
- Builders using local AI hardware to avoid cloud inference costs.
- AI server power causing MLCC, TLVR, or transformer constraints.
- Hyperscalers moving from copper to optical fabric.

---

## 2. Hypothesis Formation Layer
Turn unstructured observations into a high-conviction but falsifiable hypothesis.

A strong hypothesis should be phrased like:

> If [architecture or behavior shift] accelerates, then [previously overlooked component / material / equipment / supplier] becomes structurally more valuable.

Examples:
- If AI inference cost explodes, then local/edge inference hardware becomes a new demand vector.
- If CPO becomes necessary, then laser sources, InP substrates, photonic foundries, and optical test equipment become chokepoints.
- If AI racks move toward 800VDC, then high-voltage power semis, TLVR inductors, MLCCs, and power-system components re-rate.
- If HBM becomes too expensive for memory capacity, then NAND/HBF, memory controllers, and optical memory fabric become strategic.

---

## 3. Demand Shock / Cost Shock
Identify whether the opportunity is driven by demand growth or cost pressure.

### Demand Shock
Examples:
- AI capex
- HBM demand
- CPO / 1.6T / 3.2T optical interconnect
- 800VDC rack power
- humanoid robots
- AI-RAN
- sovereign AI

### Cost Shock
Examples:
- Token costs becoming unsustainable
- HBM / DRAM becoming too expensive
- Power costs rising
- Cooling constraints
- Inference economics deteriorating

Cost shock often creates new bottlenecks by forcing architecture optimization.

---

## 4. Architecture Shift
This is the most important layer.

Do not ask only whether demand grows. Ask whether the system architecture changes.

Examples:

| Old Architecture | New Architecture | New Bottlenecks |
|---|---|---|
| Pluggable optics | CPO / optical I/O | lasers, InP, FAU, photonic packaging, testing |
| 54V power | 800VDC rack power | GaN/SiC, TLVR, MLCC, transformers, protection ICs |
| HBM-only near memory | memory hierarchy / optical memory fabric | HBF/NAND, controllers, optical fabric, memory IP |
| Organic substrate | glass substrate / advanced packaging | glass processing, inspection, materials, LDI |
| Central cloud inference | edge/local AI inference | AI PC, edge SoC, local memory/storage |
| Traditional automation | humanoid / physical AI | sensors, actuators, local compute, power systems |

Key question:

> What changes from optional to mandatory because the architecture changes?

---

## 5. Bottleneck / Chokepoint Mapping
Map at least three layers upstream.

Example: CPO

```text
CPO system
→ optical engine
→ laser source / modulator / photodiode
→ InP / SOI / SiN substrate
→ epitaxy / foundry / packaging / test
```

Example: AI rack power

```text
AI rack
→ power shelf / 800VDC distribution
→ SiC/GaN / power module
→ gate driver / TLVR / MLCC / magnetics
→ materials / equipment / test
```

Example: MLCC

```text
AI server / EV / humanoid
→ high-end MLCC demand
→ MLCC producers
→ barium titanate / ceramic powder / nickel / silver / slurry
→ MLCC production equipment / inspection / sintering
```

---

## 6. Bottleneck vs Chokepoint vs Bridge Asset

### Bottleneck
Currently constraining supply or creating long lead times.

Examples:
- HBM
- high-end MLCC
- transformers
- specific optical components

### Chokepoint
Not necessarily constrained today, but structurally hard to replace once the architecture scales.

Examples:
- InP substrate
- silicon photonics foundry
- optical memory fabric
- TLVR inductors
- CPO inspection

### Bridge Asset
Controls integration, allocation, or customer access between layers.

Examples:
- ODM / EMS / OSAT
- advanced packaging houses
- photonic module assemblers
- protocol/controller vendors

---

## 7. Public Proxy Discovery
Look for the cleanest public expression of the bottleneck.

Preference order:
1. Pure-play small/mid-cap bottleneck owner
2. Under-recognized supplier with old label mismatch
3. Upstream material/equipment supplier
4. Foundry/platform that enables multiple winners
5. Large-cap quality compounder
6. Theme ETF or basket

Serenity-style candidates usually have:
- Small or mid-sized market cap
- High exposure purity
- Old label mismatch
- Evidence appearing before revenue recognition
- Low consensus coverage
- Customer or government validation
- Scarcity or allocation dynamics

Avoid:
- Companies already up 10x with consensus fully aware
- Fake AI linkage
- Pure narrative with no evidence bridge
- Large dilution / ATM risk
- Companies where the bottleneck can be easily bypassed

---

## 8. Evidence Accumulation / Bayesian Update
Do not require 100% proof before forming a view. Treat each piece of evidence as a probability update.

Evidence types:
- Customer qualification
- Design win
- Purchase order
- Backlog
- Capex expansion
- Lead time extension
- ASP increases
- Government funding / CHIPS Act / EU Chips Act
- Technical roadmap references
- Partner lists
- Supply-chain documents
- Patent / process documentation
- Earnings call language changes
- Hiring patterns
- Online adoption signals

Bayesian staging:

| Probability | Action |
|---:|---|
| 20–30% | Research / watchlist |
| 30–50% | Small tracking position |
| 50–70% | Build alpha position |
| 70–85% | Core alpha position |
| 85%+ | Consensus may be near; assess crowding |

---

## 9. Scarcity Economics
When a component is scarce, traditional TAM modeling can be misleading.

Ask:

> If this asset controls a scarce allocation point, what would hyperscalers, governments, or strategic customers pay to secure it?

Do not rely only on static TAM estimates if:
- Supply is structurally constrained
- Customers cannot easily substitute
- Downstream failure cost is massive
- Time-to-capacity is long
- Geopolitical security matters
- The asset controls allocation into a supercycle

Examples:
- InP substrates for photonics
- HBM allocation
- high-end MLCC capacity
- 800V power infrastructure
- photonic fabric supply chain

---

## 10. Old Label → New Label Re-rating
Identify market label mismatch.

Examples:
- “LED company” → SiC/GaN + optical AI infrastructure platform
- “consumer inductor company” → AI power integrity / TLVR supplier
- “European auto foundry” → 800V + SiC/GaN + photonics foundry
- “gaming hardware company” → memory shortage spillover beneficiary
- “chemical company” → MLCC upstream material proxy

Key question:

> Is the market still valuing the company based on its old business label while a new architecture-driven label is emerging?

---

# Part II — Serenity Scoring Model

## A. Industrial Bottleneck Score — 100 points

| Factor | Weight | Question |
|---|---:|---|
| Why Now / architecture shift | 20 | Why does this matter now? |
| Failure-cost jump | 20 | Does failure now create much larger downstream cost? |
| Mandatory adoption | 15 | Does the new architecture require this component? |
| Supplier scarcity | 15 | Is supply hard to expand or replace? |
| Financial validation | 15 | Are orders, pricing, margins, or capex confirming it? |
| Recurring / repeat revenue | 10 | Does demand compound with installed base or volume? |
| Mispricing / old label mismatch | 5 | Is the market still using the wrong label? |

Interpretation:
- 85–100: Core bottleneck candidate
- 75–85: High-priority research / alpha candidate
- 65–75: Interesting but needs more evidence
- 50–65: Thematic exposure, not a true bottleneck
- <50: Weak or generic AI concept

---

## B. Serenity Entry Score — 100 points
This adjusts for timing, crowding, and current risk-reward.

| Factor | Weight | Question |
|---|---:|---|
| Evidence-before-revenue window | 20 | Is the thesis before consensus revenue recognition? |
| Market under-recognition | 20 | Is the market still skeptical or unaware? |
| Price/rerating room | 20 | Run the Move-Already-Happened check (below) |
| Catalyst visibility | 15 | Are there near-term events that can validate it? |
| Balance sheet / dilution risk | 10 | Is dilution manageable? |
| Positioning/crowding | 10 | Is the trade not yet overly crowded? |
| Downside/falsifiability | 5 | Is the thesis falsifiable with clear stop conditions? |

Interpretation:
- 85–100: Prime Serenity-style entry
- 75–85: Good alpha entry, size gradually
- 65–75: Watchlist or small starter only
- 50–65: Winner tracking / wait for pullback
- <50: Too crowded, too late, or too weak

### Move-Already-Happened Check
Score "Price/rerating room" with three concrete instruments, not a loose "has it gone 5–10x?" glance:

1. **Own-history valuation**: current multiple (P/B for cyclicals, P/E or EV/S otherwise) vs the company's **own prior-cycle PEAK**. Above prior peak = the move already happened, regardless of how the chart looks.
2. **Sell-side gap**: consensus price target vs market price. PT meaningfully **below** price = the market has out-run underwritable fundamentals (crowding tell). PT far above price = either opportunity or stale coverage — determine which before crediting it.
3. **Blow-off pattern**: expanding daily ranges + volume climax + price extending far above the 5/21-day MA. Buying into this pattern = providing exit liquidity to earlier entrants.

> Reference case (2026-06): Taiyo Yuden +506%/12m at 6.0x book (~2.6x its 2017-18 cycle-peak P/B) with consensus PT -65% — all three instruments flashed simultaneously while the narrative was still "the MLCC cycle is just starting." Samsung Electro-Mechanics' May 27-29 2026 parabola (2x in 10 sessions, +15% climax day) is the blow-off template.

**A-share adaptation (instrument 2 substitute)**: sell-side coverage on A-shares is often sparse and stale, making the PT-gap instrument unreliable. Substitute a crowding dashboard:
- Turnover-rate percentile vs the stock's own history (sustained >15-20% daily turnover = blow-off grade).
- 龙虎榜 flow direction: institutions net-SELLING into a limit-up while hot-money desks buy = distribution in plain sight.
- Company abnormal-fluctuation announcements and self-issued "非理性炒作" risk warnings — companies rarely talk down their own stock without reason.
- Turnover/strength comparison vs the theme leader (laggards limit-up after leaders stall = late-cycle rotation).

> Reference case (2026-06): Fenghua (000636) limit-up June 9 with institutions net-selling ¥280M against ¥810M hot-money buying, 22% turnover, and the company's own May 31 "irrational speculation" warning (self-flagged P/E ~200x vs industry 78x) — the PT instrument was silent (stale coverage), the A-share dashboard was screaming.

---

## C. Classification

| Type | Description | Positioning |
|---|---|---|
| Core | High certainty, lower beta, long-term infrastructure winner | Larger, slower accumulation |
| Alpha | High bottleneck score + good entry score | Main active position |
| Lottery | High optionality, weak validation | Small position only |
| Winner tracking | Great company but already fully recognized | Wait for pullback or new catalyst |
| Avoid | Weak evidence or fake linkage | No position |

---

## D. Hard Gates — run BEFORE scoring; any failure caps or vetoes the idea

Scores rank ideas. Gates disqualify them. A high score never overrides a failed gate.

### Gate 1 — Financing Dependence (the cash-flow filter)
Classify every candidate:
- **LOW**: net cash or trivial debt, FCF positive, no dilution history.
- **MED**: manageable leverage or project-level debt against contracted revenue; occasional, purposeful raises.
- **HIGH**: serial ATM/convertible issuer; negative FCF with no dated inflection; must keep raising capital to execute; sells equity into every price spike.

**Rule: financing dependence = HIGH → classification is capped at Lottery, regardless of Industrial Bottleneck Score.** A perfect bottleneck owned by a serial diluter is the market's trade, not yours.

> Reference cases (2026-06): NVTS scored high on 800VDC mandatory adoption yet was a serial ATM issuer (raised $122M into the NVIDIA-news spike) with consensus PT 29% below price. ORCL posted record RPO yet fell 14% in two sessions because the funding line (-$23.7B FCF, $40B raise incl. $20B ATM) overrode the demand line.

### Gate 2 — Counterparty / Backlog Quality
A contract is only as good as the entity guaranteeing it. For any backlog/RPO/LTA-based thesis:
1. **Who exactly guarantees payment** — an investment-grade parent, or a thinly capitalized intermediary?
2. **Circularity check**: can the payer fund its own commitments without raising money? If your customer must finance to pay you, you inherit its credit risk.
3. **Contract hardness**: take-or-pay / guaranteed rent vs capacity reservation vs non-binding MOU/LOI — never let the market cap of the story exceed the hardness of the paper.

> Reference cases (2026-06): CIFR's Amazon-parent rent guarantee priced very differently from a thin-intermediary lease with a partial backstop; Oracle's $638B RPO traded at a discount because >50% depended on a customer (OpenAI) that itself must raise to pay.

### Gate 3 — Execution / Accessibility
Confirm the trade is executable for THIS investor before scoring:
- Listing access (e.g., a Europe-based account cannot buy KRX or Taiwan-local listings).
- ADR/GDR liquidity: average daily dollar volume vs intended position size — if the position would be a large multiple of daily ADR volume, it is untradeable in practice.
- A-share board permissions (ChiNext/STAR access restrictions via Connect channels).

**Rule: the purest proxy you cannot execute is worth zero. Score the best accessible expression instead.**

> Reference case (2026-06): Taiyo Yuden was the purest high-end MLCC leverage, but its ADR traded ~30 shares/day; the executable expressions were TDK/Murata ADRs and the A-share supply chain.

---

## E. Valuation Method Rule — cyclical / commodity-adjacent names

For passives (MLCC), memory, silicon wafers, and other spec-commodity-adjacent assets:

1. **Value on P/B vs the company's own prior-cycle peak P/B first.** The market prices these cycles on book value until it believes the cycle is durable; only then does it switch to P/E.
2. **The P/B→P/E switch is itself the re-rating event.** If current P/B already exceeds the prior cycle peak, the switch has been pre-paid — fresh money is buying late-wave prices.
3. Track current P/B's percentile within the company's own 10-year history; >95th percentile = the P/B phase is complete, and the thesis must stand on delivered EPS from here.

> Reference case (2026-06): Murata and Taiyo Yuden at ~6.0x book vs ~2.2–2.5x at their 2017-18 cycle peaks — the entire P/B re-rating happened in 10 weeks, sell-side targets sat 14–65% below market, and the EPS-delivery wave was still ahead. The framework-correct fresh-money expressions were the names still below their own prior P/B extremes (e.g., the powder supplier billing the oligopoly), not the leaders.

---

# Part III — FrankTrading / Regime-Switching Risk Framework

## Core Philosophy
Even the right stock can be a bad buy if market structure is hostile.

Serenity answers:

> What is structurally mispriced?

Frank answers:

> Is the market regime supportive or fragile right now?

---

## 1. Regime Classification

### Regime 1 — Trend Continuation / Supportive Flows
Characteristics:
- High implied volatility but low realized volatility
- Smooth one-way trend
- Dealers buy dips through vanna/charm effects
- Leveraged ETFs rebalance in direction of trend
- Momentum and crowded longs keep working
- Short gamma may suppress volatility during one-way moves

Behavior:
- Buy dips in leaders
- Add to confirmed winners
- Let winners run
- Avoid over-hedging too early

### Regime 2 — Reversal / Crash / Liquidity Cascade
Characteristics:
- Realized volatility spikes
- VIXEQ or equity vol rises sharply
- Correlation jumps
- Dealers flip from supportive to forced selling
- Leveraged ETF rebalancing creates end-of-day pressure
- Crowded pair trades unwind
- Liquidity gaps appear

Behavior:
- Reduce gross exposure
- Avoid catching falling knives
- Favor cash, hedges, or only strongest assets
- Wait for volatility compression and flow stabilization

---

## 2. Key Market Structure Indicators

### VIXEQ vs VIX Dispersion
Question:
- Is index volatility hiding single-stock stress?
- Are individual equities much more volatile than the index suggests?

Interpretation:
- High dispersion with low index vol can hide fragility.
- Broad correlation spike is more dangerous than isolated volatility.

### COR1M / Implied Correlation
Question:
- Are correlations rising across the market?

Interpretation:
- Low correlation supports stock picking.
- Rising correlation means macro/liquidity dominates fundamentals.

### Gamma / HVL / Dealer Positioning
Question:
- Is the market above or below key gamma levels?
- Are dealers likely stabilizing or amplifying moves?

Interpretation:
- Above high gamma zones: dips may be absorbed.
- Below key gamma/HVL levels: moves can accelerate.

### Vanna / Charm / IV Crush
Question:
- Are option flows likely to create dealer buying or selling?

Interpretation:
- In calm uptrends, declining IV can force dealer buying.
- In reversal regimes, IV spikes can create forced selling.

### LETF Reflexivity
Question:
- Are leveraged ETFs forced to buy or sell into the close?

Interpretation:
- Uptrends create end-of-day buying.
- Downtrends create forced selling and left-tail pressure.

### Crowded Trades
Watch for:
- AI semis crowded longs
- Memory crowded longs
- Optical/CPO crowded longs
- Long/short factor books
- Levered retail baskets
- Single-country or single-stock leveraged ETFs

---

## 3. Risk Radar Checklist

Before buying a candidate, answer:

1. Is the stock/theme in a crowded momentum phase?
2. Is the index regime supportive or fragile?
3. Is realized volatility rising faster than implied?
4. Are correlations rising?
5. Is the stock near key support or after a parabolic move?
6. Are leveraged ETF or options flows likely to amplify downside?
7. Is the catalyst ahead or already priced?
8. Is this a first entry, add, hold, or reduce decision?

---

## 4. Data Contract (anti-hallucination rule)

Every Part III indicator must come from a real source or be marked **unknown**. Never fabricate regime readings.

| Indicator | Primary source | Fallback |
|---|---|---|
| Gamma levels / HVL / dealer positioning | Your own gamma/dealer-positioning data source (local levels database or radar) | Published dealer-positioning levels (SpotGamma/Menthor-style); else mark unknown |
| VIX / VIXEQ / realized vol | CBOE / public quote sources | mark unknown |
| COR1M / implied correlation | CBOE published indices | mark unknown |
| Crowding | 13F changes, short interest, sell-side PT-vs-price gap, turnover & 龙虎榜 (A-shares), leverage anecdotes | qualitative, labeled as such |
| LETF reflexivity | issuer AUM + daily rebalance estimates | mark unknown |

If an indicator is unknown, report the Market Structure Score as a **range** with the unknowns listed. A fabricated precise score is worse than no score.

**Confidence ceiling rule**: if any CORE data block for the thesis (price/valuation history, the load-bearing evidence item, or the counterparty facts) is stale, fallback, estimated, or missing, then overall confidence and every score component that depends on it are **capped at MEDIUM**. A thesis built on degraded data may be acted on small — never with high conviction. (Pattern adopted from daily_stock_analysis's analysis-context-pack guardrail: degraded core data → `confidence_level` must not be high.)

---

# Part IV — Combined Investment OS Workflow

## Step 1 — Identify Theme
Define the demand/cost shock and architecture shift.

Output:
- Theme name
- Why now
- Architecture change
- Time horizon

## Step 2 — Map Bottleneck Stack
Map at least three layers upstream.

Output:
- End demand
- System layer
- Component layer
- Material/equipment layer
- Public proxies

## Step 3 — Score Candidates
For each ticker:
- Industrial Bottleneck Score
- Serenity Entry Score
- Key evidence
- Key risks
- Classification

## Step 4 — Market Structure Overlay
Determine regime:
- Regime 1 supportive trend
- Regime 2 reversal/crash
- Transition / uncertain

Score market structure:

| Score | Meaning |
|---:|---|
| 80–100 | Supportive; add risk |
| 60–80 | Selective; buy high-conviction dips |
| 40–60 | Neutral; size small |
| 20–40 | Fragile; wait or hedge |
| <20 | Crash/liquidity risk; avoid new risk |

## Step 5 — Position Decision
Combine:

```text
Final Action = Industrial Quality × Entry Score × Market Regime × Positioning Risk
```

Examples:
- High industrial score + high entry score + supportive market → Buy / add
- High industrial score + low entry score + supportive market → Track / wait for pullback
- High industrial score + high entry score + hostile market → Starter only / staged entry
- Low industrial score + high momentum → Avoid unless tactical trade

---

# Part V — Output Template

When using this skill, produce the following structure:

## 1. Executive View
- One-sentence thesis
- Classification: Core / Alpha / Lottery / Winner Tracking / Avoid
- Final action: Buy / small starter / wait / avoid / reduce

## 2. Reality Observation
- What non-consensus real-world signal triggered the idea?

## 3. Hypothesis
- What is the unstructured inference?

## 4. Architecture Shift
- What system change makes this matter?

## 5. Bottleneck Map
```text
End demand
→ system layer
→ component layer
→ material/equipment layer
→ public proxy
```

## 6. Evidence Bridge
Grade every item: **[confirmed/确凿]** primary source or filing · **[strong/较强]** credible dated secondary source · **[rumor/传闻]** unverified — may inform curiosity, never load-bearing.
- Confirmed evidence
- Weak evidence
- Missing evidence
- Rumors explicitly excluded from the thesis

## 7. Scarcity Economics
- Who controls allocation?
- What happens if supply is short?
- Is TAM understated by scarcity pricing?

## 8. Scores

| Score Type | Score |
|---|---:|
| Industrial Bottleneck Score | /100 |
| Serenity Entry Score | /100 |
| Market Structure Score | /100 |
| Overall Attractiveness | /100 |

## 9. Market Structure / Timing
- Regime classification
- Key risk indicators
- Whether to buy now or wait

## 10. Positioning
- Suggested position type
- Starter size
- Add conditions
- Reduce / stop conditions

## 11. Falsification
List what would prove the thesis wrong — as **dated, binary, checkable triggers** (a scoreboard), not vague conditions. Each trigger needs: the date or event, the threshold, and the action it forces.

## 12. Gates & Data Reliability
- Gate results: financing dependence (LOW/MED/HIGH), counterparty/backlog quality, execution/accessibility
- Data reliability statement: which numbers were verified against primary sources, which are estimates/secondary, which market-structure indicators were unknown

---

# Part VI — Example Prompt for Other Agents

Use this prompt to invoke the skill:

```text
Analyze [ticker/theme] using the Investment OS v1.1 framework, combining Serenity / AI Botanic Picker and FrankTrading / Regime-Switching risk analysis. Apply the Hard Gates (financing dependence, counterparty quality, execution access) before scoring, use the cyclical valuation rule (P/B vs prior-cycle peak) where applicable, and honor the Part III data contract (mark unknown indicators as unknown).

Start from reality observations, form the unstructured hypothesis, identify the architecture shift, map at least three supply-chain layers upstream, determine bottleneck/chokepoint status, find public proxies, evaluate evidence, apply scarcity economics, and score the candidate using Industrial Bottleneck Score and Serenity Entry Score.

Then overlay market structure: volatility regime, correlation, gamma/vanna/charm, crowded positioning, LETF reflexivity, and left-tail liquidity risk. Classify the setup as Core, Alpha, Lottery, Winner Tracking, or Avoid. Conclude with buy/wait/avoid, position sizing, add conditions, and falsification triggers.
```

---

# Part VII — Quick Rules

1. Do not start with tickers; start with architecture.
2. Treat real-world usage signals as valid early evidence.
3. Distinguish proof from probability updates.
4. Scarcity can make TAM models wrong.
5. Always separate industrial quality from entry quality.
6. A great company after a 10x move may be a bad new entry.
7. Do not ignore dilution, ATM, or financing risk.
8. If the market regime is hostile, reduce sizing even for high-conviction names.
9. Serenity finds what to buy; Frank determines when to buy.
10. The best setup is: strong architecture shift, real bottleneck, weak consensus recognition, improving evidence, supportive market structure, and clear falsification.
11. Financing dependence HIGH caps any idea at Lottery, no matter how good the bottleneck score is.
12. A backlog is only as good as the entity guaranteeing it; if your customer must raise money to pay you, you own its credit risk.
13. For cyclical/commodity-adjacent names, P/B vs the company's own prior-cycle peak is the cycle clock; above prior peak, you are buying a wave that already broke.
14. Never fabricate market-structure readings; an honest "unknown" beats a confident hallucination.
15. The purest proxy you cannot execute is worth zero; always score the best accessible expression.
16. Degraded core data caps confidence at medium — act small on imperfect data, never act big on it.

---

# Part VIII — Related Implementations & Changelog

## Related implementations
- **Automated companion (example)**: a simple four-factor scorer over a KOL post corpus (`serenity-bottom-picks/v1`: bottom-language calls 40% / recency 25% / price proximity 20% / mention depth 15%). Such tools are corpus-limited and cover only the Evidence-Accumulation and Recognition-Gap layers — they do NOT implement hard gates, bottleneck scoring, or market structure. Treat their output as a **candidate feed into this skill**, never a substitute for it.
- **GitHub origin**: `youmadefox-spec/ai-botanic-picker-serenity-skill` (v0, Serenity-only public release).

## Changelog
- **v1.1.1 (2026-06-12)** — two field-tested refinements:
  - **A-share adaptation** of the Move-Already-Happened check: when sell-side PT coverage is sparse/stale (typical for A-shares), substitute a crowding dashboard — turnover percentile, 龙虎榜 institutional-vs-hot-money direction, company self-issued speculation warnings, theme-leader strength comparison (case: Fenghua 000636, June 9 2026 — found during the v1.1 smoke test on Sinocera 300285).
  - **Confidence ceiling rule** in the Part III data contract: degraded core data (stale/fallback/estimated/missing) caps overall confidence and dependent score components at MEDIUM (pattern adopted from the MIT-licensed daily_stock_analysis project's context-pack guardrail). Quick Rule 16 added.
- **v1.1 (2026-06-12)** — maintained by Claude (Fable), changes derived from live cases in the 2026-06 research week:
  - Added Part II-D **Hard Gates** (financing dependence / counterparty & backlog quality / execution accessibility) — gates run before scores and cap classifications (cases: NVTS, ORCL, CIFR vs thin-intermediary leases, TYOYY ADR illiquidity).
  - Added Part II-E **Valuation Method Rule** for cyclicals: P/B vs own prior-cycle peak first; the P/B→P/E switch is the re-rating event (case: Murata/Taiyo Yuden at ~2.5x their 2017-18 peak P/B).
  - Replaced the loose "has it gone 5–10x?" entry test with the three-instrument **Move-Already-Happened Check** (own-history valuation / sell-side gap / blow-off pattern; SEMCO May 2026 template).
  - Added Part III-4 **Data Contract**: every market-structure indicator needs a real source or an explicit "unknown"; specify a real gamma/dealer-positioning source or mark unknown.
  - Output template: evidence grading (confirmed/strong/rumor), falsification as dated binary scoreboard triggers, new section 12 (Gates & Data Reliability).
  - Quick Rules 11–15.
- **v1.0** — Added FrankTrading regime framework (Part III), Reality Observation + Hypothesis Formation layers, Cost Shock alongside Demand Shock, formalized 7-factor Entry Score, classification incl. Avoid.
- **v0** — Initial Serenity-only release (GitHub, 7-step chain, single scoring model + entry adjustment).
