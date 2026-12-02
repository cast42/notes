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
tags: [agent-evaluation, regression-testing, llm-as-judge, model-selection, production-testing]
resource: "https://x.com/Tao100086/status/2128029929543807285"
description: "Practical agent evaluation using real failures, end-state checks, calibrated graders, and separate capability and regression suites."
generated: {"by": "process:note-ingest", "at": "2026-12-02T13:08:16+00:00"}
sources: [{"id": "original", "resource": "https://x.com/Tao100086/status/2128029929543807285"}, {"id": "webinar", "resource": "https://anthropic.ondemand.goldcast.io/on-demand/097d2ea4-05cc-4e8b-b41d-5041a744307f"}, {"id": "guide", "resource": "https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents"}]
---

# Anthropic Evals for AI Agents — Anmol Tukrel webinar

*Tao Wang — @Tao100086*

## TL;DR

- Anmol Tukrel’s Anthropic webinar explains how to build practical agent evals, evaluate model upgrades, and manage trade-offs between quality, cost, and latency.
- Test real agent behavior and the resulting system state—not merely a plausible final response—and use production failures to seed the eval set.

## Highlights

- Start with roughly 20–50 real tasks or failures; group examples by failure mode, and expand with synthetic cases to fill gaps.
- Use the production agent harness, repeat cases to measure variation, and reset fixtures and state to prevent contamination between runs.
- Prefer deterministic checks when practical; use rubric-based model judges for subjective criteria, separate judge context and calibrate against human review.
- Maintain regression evals for established behavior and harder capability evals; promote solved cases into regression and add new challenges.
- Compare models by failure category and quality, latency and cost, not one aggregate score; audit prompts after upgrades rather than assuming old scaffolding still helps.
- For vague tasks, evaluate whether the agent identifies missing information and asks for clarification where appropriate.

## Video and scope

[Watch the 43-minute Anthropic webinar](https://anthropic.ondemand.goldcast.io/on-demand/097d2ea4-05cc-4e8b-b41d-5041a744307f). The recording page provides a machine-generated transcript and chapter markers: agent evaluation framework 6:19, test cases 8:36, methods 15:19, model selection 18:31, common pitfalls 22:12, upgrade playbook 28:59, Q&A 34:57. Times are approximate.

The video URL matches the webinar described in the post; the specific reply could not be independently accessed because the X API returned a quota error. Summary draws on the post and the recording page’s automated transcript; transcription may contain errors. The approach is practical guidance, not a guarantee of production reliability. Balance outcome checks with necessary intermediate behavior, security and unintended side effects, and keep held-out cases to reduce overfitting.

## Related concepts

- [Critical thinking when agents do the work](2026-11-03_article_addy-osmani_critical-thinking-when-agents-do-the-work.md) — human accountability and verification.

## Links

- Permalink: [https://x.com/Tao100086/status/2128029929543807285](https://x.com/Tao100086/status/2128029929543807285)
- [https://anthropic.ondemand.goldcast.io/on-demand/097d2ea4-05cc-4e8b-b41d-5041a744307f](https://anthropic.ondemand.goldcast.io/on-demand/097d2ea4-05cc-4e8b-b41d-5041a744307f)
- [https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents)

## Raw

- Raw text: [Original post capture](raw/2026-12-02_tweet_anthropic-evals-for-ai-agents-anmol-tukrel-webinar.raw.md)
- Extractor: fxtwitter


