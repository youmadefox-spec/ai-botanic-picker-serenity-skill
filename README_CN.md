# AI Botanic Picker / Serenity Skill 中文介绍

这是一个给 Codex / Claude 使用的投资研究 Skill。它的用途是：帮你从 AI 基础设施的真实物理瓶颈出发，寻找可能还没有被市场充分定价的上市公司。

它不是让 AI 随便喊「这个是 AI 股」，而是强迫研究过程按一条更严谨的链条走：

```text
需求冲击
→ 架构变化
→ 物理瓶颈 / 关键卡点
→ 上游供应链
→ 上市公司代理标的
→ 证据验证
→ 时间差和重估空间
```

## 版本更新

- **v1.1（2026-06）**：新增评分前置的硬门槛（融资依赖度封顶 / 交易对手与 backlog 质量 / 可达性与流动性）；周期股估值规则（先 PB 对自身前周期峰值，PB→PE 切换本身就是重估事件）；三件套"行情是否已走完"检查（自身历史估值 / 卖方目标价缺口 / blow-off 形态）；Part III 数据契约（每个市场结构指标必须有真实来源，否则标 unknown，禁止编造）；证据三级分类（确凿/较强/传闻）与带日期的可证伪记分牌；Quick Rules 11–15。全部修订源自真实交易周的实战案例。
- **v1.0**：加入 FrankTrading 市场结构择时框架（何时买、买多大）、现实观察层与假设形成层、成本冲击（与需求冲击并列）、正式化的 7 因子 Entry Score。
- **v0**：纯 Serenity 单框架初版。

## 它适合做什么

- 分析一个股票是不是真的受益于 AI 基础设施。
- 从 CPO、HBM、AI 电源、液冷、先进封装、光互连等主题里找上游标的。
- 判断一家公司是「真瓶颈」还是只是在蹭 AI 概念。
- 给候选公司打分，区分「产业逻辑好」和「现在还能不能买」。
- 检查证据是否足够，比如订单、客户认证、小批量出货、扩产、财报确认等。
- 帮你把一个模糊主题拆成供应链地图和研究清单。

## 它不适合做什么

- 不直接给买卖建议。
- 不保证收益。
- 不替你核实财报、估值、流动性和风险。
- 不应该只靠它的一次回答就做投资决策。

可以把它理解成一个「AI 基础设施股票研究框架」，不是荐股工具。

## 安装方法

下面分两种情况。你用哪个客户端，就看对应那一段。

### 方法一：安装到 Codex

打开终端，复制下面这条命令：

```bash
git clone https://github.com/youmadefox-spec/investment-os-skill.git ~/.codex/skills/investment-os
```

然后重启 Codex。

重启后，你可以这样用：

```text
Use $investment-os to analyze this stock as an AI infrastructure bottleneck candidate.
```

也可以直接说中文：

```text
使用 $investment-os 帮我分析这家公司是不是 AI 基础设施瓶颈标的。
```

### 方法二：安装到 Claude Code

打开终端，复制下面这条命令：

```bash
git clone https://github.com/youmadefox-spec/investment-os-skill.git ~/.claude/skills/investment-os
```

然后重启 Claude Code。

## 如果提示目录已存在

如果你之前已经安装过，终端可能提示目录已存在。可以进入目录更新：

```bash
cd ~/.codex/skills/investment-os
git pull
```

如果你装在 Claude Code 目录，就用：

```bash
cd ~/.claude/skills/investment-os
git pull
```

## 常用问法

### 分析单个公司

```text
使用 $investment-os 分析某某公司。重点判断它是不是 AI 电源架构变化里的真实瓶颈供应商。
```

### 分析一个主题

```text
使用 $investment-os 拆解 CPO / 光互连产业链，往上游找三层，列出可能的上市公司代理标的。
```

### 做证据审计

```text
使用 $investment-os 检查这个 AI 概念股有没有真实证据。请区分概念、认证、小批量出货和收入已经体现。
```

### 打分

```text
使用 $investment-os 给这个候选公司打分，分别输出 Industrial Bottleneck Score 和 Current Entry Score。
```

## 输出通常会包含什么

它会尽量按这个结构输出：

- 一句话 thesis
- 需求冲击是什么
- 架构变化是什么
- 公司在供应链哪一层
- 它是不是瓶颈或卡点
- 证据到了什么阶段
- 市场现在给它的旧标签是什么
- 产业瓶颈分数
- 当前入场分数
- 催化剂
- 风险和 kill switch
- 最终判断：Core / Watchlist / Tactical / Avoid

## 仓库里有什么

```text
SKILL.md                         Skill 主体，AI 会读取的核心说明
README.md                        英文说明
README_CN.md                     中文说明，也就是本文
references/evidence-checklist.md 证据审计清单
scripts/score_candidate.py       简单评分脚本
examples/                        示例分析和评分输入
agents/openai.yaml               Codex UI 元数据
```

## 小提醒

这个 Skill 的重点不是「找热门 AI 股票」，而是逼自己问更底层的问题：

```text
系统架构哪里变了？
哪个物理环节变稀缺了？
谁控制这个稀缺节点？
有没有上市公司能表达这个暴露？
证据是不是已经足够？
市场是不是已经完全定价？
```

如果这些问题答不清楚，就不要急着把它叫作 AI bottleneck stock。
