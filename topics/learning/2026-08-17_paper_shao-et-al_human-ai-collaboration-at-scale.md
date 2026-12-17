---
title: "Human–AI Collaboration at Scale: Task Criticality, Agency, and Friction across 250,000 Conversations"
date: 2026-08-17
type: paper
author: "Yijia Shao, Dora Zhao, Vishakh Padmakumar, Jennifer Wang, Diyi Yang"
topics: [learning, ai_adoption]
tags: [human-ai-collaboration, agency, productive-friction, skill-development, code-review]
description: "Claude chat logs reveal how people direct, question and repair AI assistance. What would show that the person learned something they could use later?"
resource: "https://arxiv.org/abs/2611.09902"
generated:
  by: "process:openclaw"
  at: "2026-12-17T15:43:13Z"
sources:
  - id: paper
    resource: "https://arxiv.org/abs/2611.09902"
  - id: post
    resource: "https://x.com/EchoShao8899/status/2133446015420408157"
---

# Human–AI collaboration at scale

In [her 17 December post](https://x.com/EchoShao8899/status/2133446015420408157), Yijia Shao asks how to build AI that makes people more capable. Her team can see when an assistant teaches and when a user pushes back. **They cannot see what that person could do unaided a week later.** That gap matters for [our question about helping juniors learn faster](samen-leren-met-ai.md#deelvraag--17-december-2026).

## What happened in the conversations?

The Stanford team worked with Anthropic to analyse 249,834 consumer Claude.ai chats sampled from 25 April to 9 May 2026. They used automated labels and privacy-preserving aggregates, not interviews or tests of the users. Claude Code and Cowork were excluded. Different questions used different subsets of chats.

- **Stakes.** People generally spent more turns on consequential tasks. Yet at the highest stakes, the share classified as reading to understand rose from 11% to 21% compared with the preceding tier, while active revision became less common. A longer conversation need not mean more scrutiny of the advice. [Figure 1](https://arxiv.org/pdf/2611.09902#page=6)
- **Agency.** Humans led 72% of the conversations rated for agency. Even within the same kind of task, people differed in how much responsibility they kept. Leading a task and learning from it are separate questions. [Figure 2](https://arxiv.org/pdf/2611.09902#page=8)
- **Teaching.** The classifier identified teaching in 117,544 chats, or 67% of those assessed for teaching. The authors had screened out about 30% of the full sample because the user showed no apparent learning intent. Software development accounted for 18% of the teaching conversations. These are counts of instructional behaviour, not skill gains. [Figure 3 and footnote 3](https://arxiv.org/pdf/2611.09902#page=9)
- **Friction.** In 49.7% of chats something got in the way. Often the user left something implicit and the assistant misinterpreted it. Among recovery attempts, challenging the model’s reasoning and asking for a simpler answer were associated with productive outcomes in 81.5% and 80.3% of their respective cases. Clarifying the request or improving the answer could qualify. The study did not randomly assign strategies or verify that the final answer was correct. [§5.1](https://arxiv.org/pdf/2611.09902#page=11) and [§5.2](https://arxiv.org/pdf/2611.09902#page=15)

The authors suggest personalising assistance around how a person learns, including when to challenge them or step back. The labels themselves are uncertain: the researchers checked their classification prompts on a separate dataset, not the private chats. [Discussion and limitations](https://arxiv.org/pdf/2611.09902#page=16)

## A test for our four-question pull request

Our proposal, not a result of the paper: **make the description shorter without letting AI remove the disagreement.** In the [four-line handoff](../ai_adoption/2026-12-16_video_augmented-mind_human-ai-collaboration.md#a-practical-handoff-to-try), the agent can condense the decision, rejected alternative and evidence. Let the junior write the question for the reviewer before seeing the agent’s suggestion.

For example, the tests show that a score survives a restart. The junior asks whether an interrupted celebration should also unlock the next level. That exposes a product assumption the tests cannot settle.

Compare with similar PRs where AI drafts all four answers. Measure review time and which assumptions reviewers catch. Then give both groups a new change with a different hidden assumption and no AI. Can they identify it and explain why it matters? The first comparison tests the handoff. The second tests whether practice transferred.

Related: [Jo Coutuer on junior work](2026-12-02_comment_jo-coutuer_rethinking-junior-work.md) · [Jaime Teevan on human agency](../ai_adoption/2026-12-07_tweet_jaime-teevan_human-capability-and-ai.md).
