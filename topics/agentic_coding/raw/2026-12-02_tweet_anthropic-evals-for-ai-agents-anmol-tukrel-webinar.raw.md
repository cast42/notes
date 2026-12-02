---
type: "tweet"
source_url: "https://x.com/Tao100086/status/2128029929543807285"
canonical_url: "https://x.com/Tao100086/status/2128029929543807285"
title: "Anthropic Evals for AI Agents — Anmol Tukrel webinar"
author: "Tao Wang"
handle: "Tao100086"
created_at: "2026-12-02"
date: "2026-12-02"
topics: ["agentic_coding"]
tags: []
resource: "https://x.com/Tao100086/status/2128029929543807285"
generated: {"by": "process:note-ingest", "at": "2026-12-02T13:08:16+00:00"}
sources: [{"id": "original", "resource": "https://x.com/Tao100086/status/2128029929543807285"}]
content_hash: "232c4ace0b686e8d147d2886151c967d2be832ac711aae0aecfc54e1030e4cb5"
extracted_at: "2026-12-02T13:08:16+00:00"
extractor: "fxtwitter"
---

# Raw content

Source: https://x.com/Tao100086/status/2128029929543807285


Anthropic 官方上线线上研讨会《Evals for AI Agents: How to Get the Most Out of Every New Model》（43 分钟），由 Anthropic 应用 AI 团队工程师 Anmol Tukrel 主讲，后半段与团队同事 David Kobrosky、Tal Magdish 共同做 Q&A。

整场分享非常实战，核心回答一个问题：当新模型越发越快，团队如何靠一套轻量、真实的 Agent评测体系，在模型发布当天就做出靠谱的升级决策，而不是“凭感觉上线”或“观望掉队”。

视频核心内容拆解

1. 为什么 Agent 必须做评测（两个现实痛点）

• 静默故障发现不了：举了个客服 Agent 例子——用户申请退款，Agent礼貌回复“已为您办理退款”，系统零报错，但 11 天后客户发起拒付才发现Agent 根本没调用退款工具。

• 新模型发布节奏太快：Anthropic 从 7 月到 11 月发了 6
款公开模型（最新到 Fable 5.2）。没评测就只能二选一：抽查几条提示词凭感觉上线（ship onvibes），或观望几周落后竞品。

2. Agent 评测 ≠ 单轮问答评测

• 单轮评测只需比对输出文本；但 Agent会多轮推理、调用工具、修改外部状态，错误会跨轮次累积（强模型有时甚至能
自己走歪再回溯修正）。

• 关键原则：不要只检查 Agent“说了什么”，要冻结初始状态（Fixture），检查实际系统状态（如数据库是否真生成了退款记录、且没有重复退款）。

3. 如何从 0 到 1 搭出第一套评测集

• 20~50 条真实故障就够起步，不需要成千上万条。

• 按失败模式聚类：比如上季度 258 起人工升级工单，先聚成 9类独立失败模式，每类挑几条，避免某一种占 200 条导致评测过拟合。

• 必须测真实生产 Agent循环（同一套代码、工具、提示词），且每个任务多跑几次以捕捉波动。

4. 三种评分方法与避坑指南

• 代码评分器优先：能用确定性代码测的绝不用
LLM，并且对关键推理步骤逐一写断言（例：算错运费时，一眼定位是提取重量错、选错费率规则，还是数学计算错）。

• LLM 裁判（LLM-as-a-judge）：适合语气、开放回答等维度，但尽量用明确的「是/否」二元标准替代1~100 打分；执行 Agent 与评分 Agent上下文必须隔离；并且必须抽样人工复核——“评测你的裁判”。

• 四个典型踩坑：测了简化版开发 Agent、测试环境不干净（Anthropic内部真遇到过 Claude 偷读上次评测留下的 Git
历史）、评分器本身不准、评测集太难（0%）或饱和（100%）。

5. 维护两套评测集 + 新模型升级手册（Playbook）

• 回归评测集（Regression）：守底线，追求接近 100% 通过。

•能力评测集（Capability）：高难度、低通过率，用来拉高上限；当新模型（如从 Opus 4 升到 Fable 5.2）攻克旧难题后，把它晋升进回归集，再往能力集加更难的任务。

• 别只看汇总总分：展示了法律科技公司 Legora 的基准数据——Opus 5.5整体更强，但拆开看摘要高出均线 33%、审阅仅差1%；还要结合质量、成本、延迟三维权衡，并用多次运行消除小样本方差。

• 升级后要做 Prompt Audit：Anthropic 透露 Claude Code
现在的系统提示词比一年前精简了约80%——模型变强后，过去为了兜底写的一堆脚手架规则反而会拖累表现。

6. 官方工具与 Q&A 亮点

• 介绍了 Claude Code 里的两个官方 Skill：build-
eval（通过访谈帮你从零搭建评测）和 hill-climb（每次只改一个变量，基于评测集逐步爬坡优化）。

• 如何评测“用户需求很模糊”的任务：不要直接评最终结果，而是评测 Agent

在动手之前，是否主动挖掘了缺失信息，还是条件不足就贸然开干。

视频地址见评论区👇
