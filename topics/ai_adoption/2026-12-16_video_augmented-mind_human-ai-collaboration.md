---
title: "Human–AI collaboration: what does the next person need?"
date: 2026-12-16
type: video
author: "Augmented Mind Podcast"
topics: [ai_adoption]
tags: [human-ai-collaboration, workslop, shared-context, code-review, creativity, knowledge-work]
resource: "https://x.com/augmind_fm/status/2133245392707899619"
description: "Teevan, Manning and Nilforoshan discuss why an assistant can save its user time while making it harder for colleagues to understand, challenge and build on the work."
sources:
  - resource: "https://x.com/augmind_fm/status/2133245392707899619"
  - resource: "https://video.twimg.com/subtitles/amplify_video/2133224725522370560/0/O44b0Jdyu-V7FTaf.vtt"
generated:
  by: "process:openclaw"
  at: "2026-12-17T06:42:50+00:00"
---

# Human–AI collaboration: what does the next person need?

## TL;DR

An assistant can save the writer an hour and cost five readers twenty minutes each. The writer sees a productivity gain. The team loses forty minutes.

The most useful question from this roundtable is what a colleague needs to **understand, challenge or continue** the work. Often that means a short account of a decision, with the evidence available if they want to check it.

## The disagreement worth replaying (05:46–12:14)

**Jaime Teevan: the AI is missing context.** When two colleagues talk, each has some sense of what the other knows, what they care about and how they will interpret a suggestion. Much of that knowledge never appears in the document an assistant sees. A polished draft can also hide whether its author has checked it. The recipient inherits that uncertainty. This is one way AI produces *workslop*.

**Christopher Manning: people are already overloaded.** Shared understanding lets humans communicate a lot in a few words. Sending more material can make collaboration worse. In software teams, code review used to be a place where developers learned how the system worked and debated design choices. When agents produce more code than anyone can read, the team risks losing that conversation along with the review.

Teevan clarifies that the **kind** of information matters. The practical distinction is between what a system should remember and what it should put in front of a colleague. Those need not be the same.

## What changes when the whole team counts?

- **Immediate satisfaction can hide downstream costs (11:30).** If the person asking for a draft is the only one rating the assistant, the colleague who has to verify it gets no vote.
- **A faster team can lose training opportunities (05:00, 13:00).** Hamed Nilforoshan describes a project timeline shrinking from about a year to three months at his startup, alongside layoffs on the junior engineering team. He expects new kinds of jobs to emerge. The first is one company’s experience; the second is a forecast.
- **The discarded ideas can be more useful than the document (37:00–40:00).** Teevan describes revisiting earlier attempts to see what failed and why. A colleague might rerun the investigation with a different starting assumption. Sharing the entire conversation, though, can expose unrelated or private remarks. Let the author choose what travels with the work.
- **Leave room for play (1:00:00).** Teevan argues that discovery depends partly on encounters nobody would have put on a task list. If AI saves an hour, filling it with more of the same work may crowd out the unexpected conversation that changes the question.

## A practical handoff to try

Instead of sending a generated report or a chat log, ask the agent to draft four lines. Have the author check them. For example, on a pull request:

- **Decision:** Save the score when the player crosses the finish line.
- **Rejected alternative:** Saving after the celebration loses the score if the player restarts early.
- **Evidence:** The regression test finishes a race, immediately restarts and checks the stored score.
- **Open question for the reviewer:** Should an interrupted celebration also count towards unlocking the next level?

That example adapts [Addy Osmani’s snowboarding game](../agentic_coding/2026-12-15_article_addy-osmani_how-i-use-claude-code-to-build-apps.md). The unlock question is illustrative. The reviewer can now challenge a product decision without reconstructing the entire debugging session.

**Test the handoff:** Track author time, reviewer time and rework together. Then ask a teammate who was not involved to explain why the change was made and name one condition that would make it wrong. Faster approval alone could mean people stopped reading.

## Related notes

- [Critical thinking when agents do the work](../agentic_coding/2026-11-03_article_addy-osmani_critical-thinking-when-agents-do-the-work.md) — what the author should still be able to defend.
- [Redesign How Your Organization Thinks](../management/2027-01-01_article_hbr_redesign-how-your-organization-thinks.md) — who can act, who reviews and who can intervene.
- [Brynjolfsson on jobs we haven’t invented yet](2026-12-14_tweet_marvin-x1_brynjolfsson-jobs-not-yet-invented.md) — how beginners acquire judgment when agents take over practice tasks.

## Source

[Augmented Mind Podcast, episode 10: 2026 Special Roundtable](https://x.com/augmind_fm/status/2133245392707899619), 16 December 2026. Jaime Teevan (Microsoft), Christopher Manning (Stanford HAI and AIX Ventures) and Hamed Nilforoshan (HiringCafe). Times refer to the attached video and are approximate, based on its [automatic English captions](https://video.twimg.com/subtitles/amplify_video/2133224725522370560/0/O44b0Jdyu-V7FTaf.vtt). The time calculation and handoff exercise are applications, not study results.
