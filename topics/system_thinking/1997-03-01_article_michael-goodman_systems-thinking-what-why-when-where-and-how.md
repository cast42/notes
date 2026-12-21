---
title: "Systems Thinking: What, Why, When, Where, and How?"
author: "Michael Goodman"
date: 1997-03-01
x-date-precision: month
type: article
topics: [system_thinking]
tags: [iceberg-model, feedback-loops, mental-models, problem-framing]
description: "How to investigate a recurring problem with the people who experience it, moving from an event to a pattern and then to the structure that might reproduce it."
resource: "https://thesystemsthinker.com/systems-thinking-what-why-when-where-and-how/"
sources:
  - id: article
    resource: "https://thesystemsthinker.com/systems-thinking-what-why-when-where-and-how/"
  - id: print
    resource: "https://thesystemsthinker.com/wp-content/uploads/pdfs/080202pk.pdf"
generated:
  by: "process:openclaw"
  at: "2026-12-21T07:45:23Z"
---

# Systems Thinking: What, Why, When, Where, and How?

Michael Goodman, [The Systems Thinker](https://thesystemsthinker.com/systems-thinking-what-why-when-where-and-how/), vol. 8, no. 2, March 1997, pp. 6–7. [Original two-page PDF](https://thesystemsthinker.com/wp-content/uploads/pdfs/080202pk.pdf).

When the same problem keeps returning despite sincere attempts to fix it, Goodman suggests starting a meeting with a question:

> What is it about this problem that we don’t understand?

## From an incident to an explanation

**When to use it.** Choose a consequential problem with a history people can reconstruct and previous fixes that failed to last. An isolated mistake with a clear remedy may need no diagram.

**Who to involve.** Ask people from different parts of the work to tell the story before settling on a shared account. Someone who sees a quick resolution and someone who sees another interruption may be reporting the same event.

**How to use the [iceberg](https://thesystemsthinker.com/wp-content/uploads/pdfs/080202pk.pdf#page=2).** Goodman distinguishes three levels:

1. **Events:** Describe a specific incident without assigning blame.
2. **Patterns:** Reconstruct how often it happens, what has changed and what happened after each attempted fix.
3. **Structure:** Ask which rules, relationships and assumptions keep producing the pattern. Include the team’s own beliefs about what counts as success.

Sketch the smallest feedback loop that captures a disputed or overlooked connection. Let people recognise a familiar pattern before introducing a name for it. A useful diagram can show what a group believes without establishing that its explanation is true.

**How to recognise progress.** Listen for a change in the questions people ask. When someone says “we need more staff,” can the team explain what generates the workload, where extra capacity would help and what might happen elsewhere?

## Worked example: who gets to diagnose the next bug?

An application of [Identify feedback loops](../cognitive_patterns/identify_feedback_loops.md), not a finding from Goodman’s article.

- **Event:** Under deadline pressure, a senior gives a junior the fix. The ticket closes.
- **Pattern to check:** Over several releases, are similar tickets closing faster while the same junior still needs help with the first diagnostic step?
- **Possible structure:** The team rewards fast closure. Giving the answer relieves pressure today. If it repeatedly displaces practice forming and testing a hypothesis, more cases may require senior help later. That demand puts seniors under renewed pressure to give the answer.

A rival explanation is that the junior now handles harder bugs. Compare cases of similar difficulty before concluding that learning has stalled. On a low-risk case, try giving a hint instead of the fix. On the next comparable bug, see whether the junior can independently choose a test that distinguishes two possible causes.

The decision changes from *Should we give more help?* to *Which part of the diagnosis should the learner still do?* See [Staying Sharp](../learning/2026-12-09_video_cynthia-bailey_stanford-thinking-with-ai.md) and [Thinking in Systems](2008-12-05_book_donella-meadows_thinking-in-systems.md).
