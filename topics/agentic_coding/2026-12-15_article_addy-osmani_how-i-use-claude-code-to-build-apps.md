---
title: "How I use Claude Code to build apps"
date: 2026-12-15
type: article
author: "Addy Osmani"
topics: [agentic_coding]
tags: [claude-code, agent-workflows, verification, property-based-testing, tla-plus]
resource: "https://x.com/i/article/2132665966761062400"
description: "Osmani gives coding agents larger tasks by making the app easy to exercise, protecting the acceptance criteria and turning repeated interventions into reusable checks."
sources:
  - resource: "https://x.com/i/article/2132665966761062400"
  - resource: "https://x.com/addyosmani/status/2132737146096353512"
generated:
  by: "process:openclaw"
  at: "2026-12-15T19:34:11+00:00"
---

# How I use Claude Code to build apps

## TL;DR

Give the agent a whole outcome and the means to check it. Keep the acceptance criteria outside the changes it can make.

When you have to send a second prompt, ask what the agent lacked: a way to reach a state, a rule to test, or a product decision only you could make.

## What 36 playtests missed

For his browser snowboarding game *Shred The Halls*, Osmani reports that Claude ran **36 races in about ten seconds**. A controllable clock, repeatable randomness and an autopilot let it play without rendering. Two of four riders could win simply by holding the up arrow. Only a person could decide whether that made the game too easy for its intended audience.

The autopilot always waited for the celebration to finish. A real player might not.

Osmani asked Claude to model a different question in TLA+: **Can a completed run ever disappear?** The model checker found a four-step counterexample. In the actual browser, pausing and restarting during the three-second celebration erased a winning score of 496,682 before the game saved it. The personal best showed zero.

More races with the same patient autopilot would have missed the same bug. The model suggested an unexpected sequence; replaying it in the browser showed that the implementation really failed.

## Osmani’s ten practices

1. **Ask for the whole outcome.** Describe the experience you want and request a recording made with the running app.
2. **Use one coordinator for parallel work.** Give it the priorities and tell it which decisions require an interruption.
3. **Make the app controllable.** Provide fixtures, test accounts and shortcuts to rare states. Document how to start and verify the app. Require evidence and prevent the implementation from weakening the check.
4. **Decide subjective questions in a prototype.** Try two camera positions instead of debating distances in a plan.
5. **Choose what a reviewer knows.** Give a collaborator the background. Give a fresh reviewer the app and a challenge to break it, without the builder’s explanation of why it should work.
6. **Test event orderings.** Model a small state machine or generate sequences with property-based tests. Reproduce failures against the actual app.
7. **Hand off unattended work once success is clear.** Put required checks in CI, protect the main branch and limit access to secrets.
8. **Isolate concurrent sessions.** Separate worktrees need separate ports and databases too, or one session can accidentally test another’s build.
9. **Write down reasons that code cannot reveal.** A harmless-looking rename of the game’s old storage key would strand existing players’ progress.
10. **Turn recurring corrections into tooling.** Add a regression test for an escaped bug, a lint rule for a repeated mistake, or a reusable setup step for a recurring request.

## Application: test a Python autosave feature

Suppose a notes app displays “Saved” and then finishes writing in the background. A test that waits for the write before reopening the file can never expose a premature acknowledgement.

A task for a coding agent, adapted from the game example:

> Use a temporary directory and a controllable writer. Pause the write just before it commits. If the UI has already shown “Saved”, terminate the app and reopen the note in a fresh process. The last acknowledged version must be present. Show the failing sequence before changing the implementation, then rerun the unchanged test. Use Hypothesis to vary the order of edits, saves and restarts.

The distinction worth preserving: losing an unacknowledged edit and losing an edit the app promised to save are different failures.

## Related notes

- [Critical thinking when agents do the work](2026-11-03_article_addy-osmani_critical-thinking-when-agents-do-the-work.md) — Osmani’s companion argument for retaining ownership of the question and the evidence.
- [Evals for AI agents](2026-12-02_tweet_anthropic-evals-for-ai-agents-anmol-tukrel-webinar.md) — why a grader should inspect the resulting state rather than accept the agent’s account of it.

## Sources

- Addy Osmani, [How I use Claude Code to build apps](https://x.com/i/article/2132665966761062400), 15 December 2026 · [Original post](https://x.com/addyosmani/status/2132737146096353512).
