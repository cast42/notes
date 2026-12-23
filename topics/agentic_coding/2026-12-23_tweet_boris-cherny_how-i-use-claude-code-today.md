---
title: "How Boris Cherny uses Claude Code today: December 2026"
date: 2026-12-23
author: "Boris Cherny"
type: tweet
topics: [agentic_coding]
tags: [claude-code, boris-cherny, verification, code-review, delegation, developer-workflow]
description: "Cherny’s 12 practices for delegating whole projects, giving agents ways to verify outcomes and keeping humans involved in architectural decisions."
resource: "https://x.com/bcherny/status/2135821781680509089"
sources:
  - id: thread
    resource: "https://x.com/bcherny/status/2135821781680509089"
  - id: reader
    resource: "https://threadreaderapp.com/thread/2135821781680509089.html"
generated:
  by: "process:openclaw"
  at: "2026-12-23T21:05:42Z"
---

# How Boris Cherny uses Claude Code today: December 2026

[Original thread](https://x.com/bcherny/status/2135821781680509089) · [Read all 12 tips together](https://threadreaderapp.com/thread/2135821781680509089.html)

Cherny used to cycle through terminal tabs to keep parallel sessions moving. Now he gives a few projects larger goals and lets Claude coordinate the work. The shift is easiest to see in his example of an unreliable test: instead of asking for a single fix, he asks Claude to use CI history to find recurring failures, address their causes and repeat the job weekly.

## The 12 practices

### Where the work runs

1. **[Projects and Tag](https://x.com/bcherny/status/2135821783450460597).** He estimates 95% of his work happens in Projects in the Claude desktop app and 5% through Tag in Slack. A project coordinates subagents and brings decisions back to him. Some colleagues still prefer the CLI.
2. **[Cloud execution](https://x.com/bcherny/status/2135821785723757018).** Long jobs survive a closed laptop and avoid competing local builds. He still runs machine-specific tasks locally.
3. **[Auto mode](https://x.com/bcherny/status/2135821787854422273).** A second Claude evaluates proposed tool calls so he need not approve each one manually. This is his permission setup, not a recommendation to grant every project the same access.

### How he delegates

4. **[End-to-end verification](https://x.com/bcherny/status/2135821789733499201).** Give Claude a working environment: a simulator, browser or running service. Capture the steps in a local `verify` skill under `.claude/skills/` so each component can have its own checks.
5. **[Routines](https://x.com/bcherny/status/2135821792099041602).** Schedule maintenance such as removing dead code, fixing flaky tests, shrinking bundles and updating documentation.
6. **[Outcome over procedure](https://x.com/bcherny/status/2135821793848156191).** Specify the result, evidence source and cadence. Leave the search strategy and division of labour to Claude.
7. **[Access to context](https://x.com/bcherny/status/2135821795576156378).** After a poor decision, ask what information was missing. His integrations include GitHub, Datadog, Slack, BigQuery and Google Docs.
8. **[Written principles](https://x.com/bcherny/status/2135821797371326959).** He is experimenting with `docs/PRODUCT.md`, `docs/DESIGN.md` and `docs/SECURITY.md` to share product choices, design conventions and threat models with colleagues and agents.

### How he reviews and learns

9. **[Review and approval](https://x.com/bcherny/status/2135821799330050445).** Cherny runs reviews in CI. He reports that Claude handles most reviews, PR approvals and follow-up work at Anthropic, including resolving comments and repairing failed builds. His quality assessment is a practitioner’s account, not a controlled comparison.
10. **[Measurable optimisation](https://x.com/bcherny/status/2135821801209184764).** Give Claude a target it can profile and retest, such as getting the 90th percentile of CI duration below five minutes. Check again over time.
11. **[Explanations](https://x.com/bcherny/status/2135821803000156538).** He requests interactive demonstrations and videos to understand unfamiliar code, question trade-offs and discuss designs with colleagues.
12. **[Revisit the limits](https://x.com/bcherny/status/2135821804933611812).** Periodically retry work that used to be too hard. For a whole system, ask Claude to bring key architectural choices back to the human.

## What changed since February?

The [February workflow note](2026-02-23_x_boris-cherny_workflow-orchestration.md) emphasised planning, parallel work and proof before completion. In December, Cherny describes handing off more of the coordination itself. Verification remains central: the more freedom the agent has to choose the method, the more important it is that the outcome can be checked.

## A test for our own workflow

Suppose a weekly routine makes CI faster by skipping slow tests. It has met the timing target while weakening the safety net. Before delegating, specify what must stay true: the required checks still run, and any change to the test selection gets independent review.

That is where [Pamela Fox’s SDLC diagram](2026-11-04_tweet_pamela-fox_ai-in-the-sdlc.md) and [Anthropic’s review practices](2026-10-15_article_anthropic_how-claude-code-team-does-code-review.md) meet: who decides what counts as success, and who notices when the metric stops measuring it?
