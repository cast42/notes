---
title: "AI in the SDLC: who leads each stage of software development?"
author: "Pamela Fox"
date: 2026-11-04
type: tweet
topics: [agentic_coding]
tags: [sdlc, software-development, coding-agents, testing, human-judgment]
description: "Pamela Fox’s ten-stage software development cycle, the different roles for agents in two versions of her diagram, and a testing exercise for junior developers."
resource: "https://x.com/pamelafox/status/2118124151479378030"
sources:
  - id: post
    resource: "https://x.com/pamelafox/status/2118124151479378030"
  - id: diagram
    resource: "https://pbs.twimg.com/media/HWUWqtib0AAKMEK.png?name=orig"
  - id: slides
    resource: "https://pamelafox.github.io/my-py-talks/impact-of-ai-on-cs-ed/#/13"
generated:
  by: "process:openclaw"
  at: "2026-12-23T09:55:19Z"
---

# AI in the SDLC: who leads each stage of software development?

Pamela Fox’s [post on X](https://x.com/pamelafox/status/2118124151479378030) asks readers whether they agree with her division of work. Her diagram puts writing code halfway around the software development life cycle (SDLC). Humans lead both the initial definition of the problem and the conversation with users that can change that definition.

[![Pamela Fox’s diagram, Skills you still need: building software. Ten steps form a loop, with human and robot icons indicating who leads.](https://pbs.twimg.com/media/HWUWqtib0AAKMEK.png?name=orig)](https://x.com/pamelafox/status/2118124151479378030)

## Two versions of the same cycle

| Stage | X diagram | [Slide 14 of Fox’s talk](https://pamelafox.github.io/my-py-talks/impact-of-ai-on-cs-ed/#/13) |
| --- | --- | --- |
| 1. Understand the problem | Humans lead | Humans lead |
| 2. Write the specification | Humans lead | Humans lead |
| 3. Design the system | Humans lead | Humans lead |
| 4. Manage the agents | Humans lead | Humans lead |
| 5. Write code | Mostly agents | Mostly agents |
| 6. Write tests | Mostly agents | Mostly agents |
| 7. Review the work | Shared | Shared |
| 8. Ship the software | Mostly agents | Shared |
| 9. Scale and operate it | Mostly agents | Shared |
| 10. Test with users | Humans lead | Humans lead |

The talk also draws a short loop from review back to coding. That loop asks whether the implementation works. The longer loop through users asks whether the team understood the problem. A team can repeat the first loop many times without learning that it built the wrong thing.

Fox’s diagram proposes a division of labour, not a measurement of current practice. It leaves a separate decision open: an agent might execute a deployment, but who decides whether the risk is acceptable and when to roll back?

## A junior exercise: choose the test before seeing the code

An application of the diagram, not a prescription from Fox.

Suppose a booking system must let users cancel up to 24 hours before departure. A developer implements “before the day of departure.” Tests for a cancellation three days ahead and one an hour ahead both pass.

Ask the junior to choose a case that distinguishes the two rules before looking at the agent’s implementation. **A Monday 18:00 cancellation for a Tuesday 09:00 departure** is on the previous day but only 15 hours ahead. The system should reject it.

Let the agent automate the test. The junior still practises deciding what evidence would expose a misunderstanding. If the same agent chooses the examples and writes the code, both can reflect the same mistaken assumption.

## Related notes

- [Matt Pocock’s workflow](2026-07-16_video_matt-pocock-s-skills-repo-end-to-end-workflow.md) — from requirements to independent review.
- [Addy Osmani on critical thinking](2026-11-03_article_addy-osmani_critical-thinking-when-agents-do-the-work.md) — how to retain judgment when delegating implementation.
- [Claude Code team review practices](2026-10-15_article_anthropic_how-claude-code-team-does-code-review.md) — risk-based approval and rollback.
- [AI and the jobs that never open](../ai_adoption/2026-12-22_tweet_erik-brynjolfsson_ai-entry-level-hiring.md) — where will beginners practise the skills that still require human judgment?
