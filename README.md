# Investment OS — AI Botanic Picker / Serenity × FrankTrading Skill

[中文介绍与安装说明](README_CN.md)

A Codex/Claude skill for Serenity-style public equity discovery in AI infrastructure. It starts from AI system architecture, identifies physical bottlenecks, maps upstream supply-chain chokepoints, and scores public-market proxies before the market fully prices the exposure. Since v1.0 it also includes a FrankTrading regime-switching overlay (when and how aggressively to buy), making it a complete what+when investment operating system.

## What's New

- **v1.1 (2026-06)** — Hard Gates that run before scoring (financing-dependence cap, counterparty/backlog quality, execution accessibility); a P/B-vs-prior-cycle-peak valuation rule for cyclical names; the three-instrument Move-Already-Happened check (own-history valuation / sell-side gap / blow-off pattern); a Part III data contract (every market-structure indicator needs a real source or an explicit "unknown"); evidence grading (confirmed/strong/rumor) and dated falsification scoreboards in the output template; Quick Rules 11–15. All changes are derived from live trading-week case studies.
- **v1.0** — Added the FrankTrading regime-switching risk framework, Reality Observation + Hypothesis Formation layers, Cost Shock alongside Demand Shock, and a formalized 7-factor Entry Score.
- **v0** — Initial Serenity-only release.

## What It Does

- Finds AI infrastructure bottleneck candidates without starting from popular AI tickers.
- Maps demand shocks into architecture shifts and physical constraints.
- Separates real bottlenecks from vague "AI supplier" narratives.
- Scores candidates using an Industrial Bottleneck Score and a Current Entry Score.
- Forces an evidence bridge: qualification, shipments, capex, backlog, calls, teardown, pricing, or channel confirmation.
- Helps decide whether a name is Core, Alpha, Lottery, Tracking Only, or Avoid.

## Install

For Codex:

```bash
git clone https://github.com/youmadefox-spec/ai-botanic-picker-serenity-skill.git \
  ~/.codex/skills/investment-os
```

For Claude Code-style local skills:

```bash
git clone https://github.com/youmadefox-spec/ai-botanic-picker-serenity-skill.git \
  ~/.claude/skills/investment-os
```

Restart the client after installing.

## Example Prompts

```text
Use $investment-os to analyze whether a TLVR inductor supplier is a real AI power bottleneck candidate.
```

```text
Use $investment-os to map the CPO supply chain three layers upstream and identify public equity proxies.
```

```text
Use $investment-os to score this stock. Separate Industrial Bottleneck Score from Current Entry Score.
```

## Repository Structure

```text
SKILL.md                         Core skill instructions
agents/openai.yaml               UI metadata for Codex skill lists
references/evidence-checklist.md Stricter evidence audit guide
scripts/score_candidate.py       Deterministic scoring helper
examples/                        Example analyses and inputs
```

## Scoring Helper

The helper accepts a JSON scorecard:

```bash
python scripts/score_candidate.py examples/sample-scorecard.json
```

It validates dimension weights, calculates the Industrial Bottleneck Score, classifies the candidate, and applies a simple re-rating penalty to estimate Current Entry Score.

## Notes

This skill is a research framework, not financial advice. It is designed to improve thesis quality, evidence discipline, and timing awareness. Always verify public filings, earnings calls, valuation, liquidity, and risk before making investment decisions.
