---
title: "François Chollet: why abstractions matter"
date: 2026-12-23
author: "François Chollet"
type: tweet
topics: [learning]
tags: [abstraction, transfer, compression, artificial-intelligence, dreamcoder]
description: "Even perfect recall leaves the problem of deciding which parts of an old solution apply to a new case."
resource: "https://x.com/fchollet/status/2135808649994129821"
generated:
  by: "process:openclaw"
  at: '2026-12-24T12:57:50Z'
sources:
  - resource: "https://x.com/fchollet/status/2135808649994129821"
  - resource: "https://x.com/aymannadeem/status/2135823925368299559"
  - resource: "https://www.cs.utexas.edu/~EWD/transcriptions/EWD03xx/%21SV-EWD340.html"
  - resource: "https://x.com/justinskycak/status/2135844142622335308"
  - resource: "https://www.justinmath.com/cognitive-science-of-learning-how-the-brain-works/"
  - resource: "https://www.sciencedirect.com/science/article/pii/0010028583900026"
  - resource: "https://courses.cs.washington.edu/courses/cse599j1/22sp/papers/dreamcoder.pdf"
---

# François Chollet: why abstractions matter

[Chollet’s post](https://x.com/fchollet/status/2135808649994129821) argues that a useful abstraction compresses detail so we can reason at a higher level. The examples and research below explore that claim; they are not part of his post.

## Dijkstra on precision

> The purpose of abstracting is not to be vague, but to create a new semantic level in which one can be absolutely precise.

— Edsger W. Dijkstra, [*The Humble Programmer*](https://www.cs.utexas.edu/~EWD/transcriptions/EWD03xx/%21SV-EWD340.html), quoted by [Ayman Nadeem](https://x.com/aymannadeem/status/2135823925368299559).

Chollet explains what abstraction frees us to do. Dijkstra adds a test: once we leave out the details, can we state precisely what still holds?

## What changes when you learn?

[Justin Skycak](2026-12-23_tweet_justin-skycak_working-memory-and-learning.md) explains how practice can make a familiar operation less demanding. His [longer chapter on memory](https://www.justinmath.com/cognitive-science-of-learning-how-the-brain-works/) gives the background. Chollet adds a question: **what can you now treat as one idea and use somewhere else?**

Consider the [junior controller example](2026-12-02_comment_jo-coutuer_rethinking-junior-work.md). Faster invoice reconciliation is fluency. Recognising that two records can disagree because they describe the same event at different cut-off times is an abstraction.

A shipment leaves on Friday and the receiving warehouse logs it on Monday. The controller checks the reporting dates before treating the goods as missing. If the records still disagree after she aligns the dates, she needs another explanation. The abstraction gives her a useful first check and a reason to stop using it.

[Mary Gick and Keith Holyoak (1983)](https://www.sciencedirect.com/science/article/pii/0010028583900026) found that comparing two stories often helped people extract a shared principle. The quality of that principle predicted success on a new problem. Remembering the stories and recognising where their structure applies are distinct achievements.

## Why abstract if an AI could remember everything?

Even granting unlimited storage, a system still has to choose what to retrieve, what to ignore and how to combine familiar parts into a solution it has never seen. A useful abstraction can reduce the number of possibilities it must search.

[Ellis and colleagues’ DreamCoder study](https://courses.cs.washington.edu/courses/cse599j1/22sp/papers/dreamcoder.pdf#page=13) tested this in program synthesis. Two comparison systems added entire successful programs to a library for reuse, with or without a neural model to guide search. The full system instead identified recurring pieces, turned them into reusable functions and learned which functions to try. It solved more previously unseen tasks across the domains tested (Figure 6A and supplementary Figure S13).

The researchers built in a preference for compact libraries of reusable routines. That demonstrates one way to encourage abstraction. It does not show that a language model trained to predict text will discover the same routines or that memory scarcity is necessary.

## A test for useful abstraction

If memorising the examples already earns full marks, what rewards the system for finding a better rule? Test it on two new cases:

1. **Change the setting, keep the rule.** Move from invoice reconciliation to warehouse records. Does the system check cut-off dates without a hint?
2. **Keep the setting, change the rule.** Give it a duplicate invoice with matching dates. Does it reject the timing explanation and look for the duplicate?

Success on the first alone could reflect a habit of suggesting timing differences for every discrepancy. The second tests whether the system knows when the idea stops working.
