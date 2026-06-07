# AI Botanic Picker / Serenity Skill

[中文介绍与安装说明](README_CN.md)

A Codex/Claude skill for Serenity-style public equity discovery in AI infrastructure. It starts from AI system architecture, identifies physical bottlenecks, maps upstream supply-chain chokepoints, and scores public-market proxies before the market fully prices the exposure.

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
  ~/.codex/skills/ai-botanic-picker-serenity
```

For Claude Code-style local skills:

```bash
git clone https://github.com/youmadefox-spec/ai-botanic-picker-serenity-skill.git \
  ~/.claude/skills/ai-botanic-picker-serenity
```

Restart the client after installing.

## Example Prompts

```text
Use $ai-botanic-picker-serenity to analyze whether a TLVR inductor supplier is a real AI power bottleneck candidate.
```

```text
Use $ai-botanic-picker-serenity to map the CPO supply chain three layers upstream and identify public equity proxies.
```

```text
Use $ai-botanic-picker-serenity to score this stock. Separate Industrial Bottleneck Score from Current Entry Score.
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
