---
title: "Iris: 17 AI skills for scientific figures"
date: 2026-12-19
type: tweet
author: "Jacob L. Steenwyk"
topics: [agents]
tags: [scientific-visualization, agent-skills, data-visualization, reproducibility, accessibility]
description: "A guide to Iris for Claude Code and Codex, with a worked example of how grouping changes the conclusion a figure invites."
resource: "https://github.com/JLSteenwyk/iris"
generated:
  by: "process:openclaw"
  at: "2026-12-21T06:55:41Z"
sources:
  - id: announcement
    resource: "https://x.com/jlsteenwyk/status/2134415109640622108"
  - id: project
    resource: "https://github.com/JLSteenwyk/iris"
  - id: example
    resource: "https://github.com/JLSteenwyk/iris/tree/main/examples/graphical-abstract"
  - id: data
    resource: "https://raw.githubusercontent.com/allisonhorst/palmerpenguins/main/inst/extdata/penguins.csv"
  - id: audit
    resource: "https://github.com/JLSteenwyk/iris/blob/main/skills/verify-evidence/SKILL.md"
---

# Iris: 17 AI skills for scientific figures

[Jacob Steenwyk introduced Iris](https://x.com/jlsteenwyk/status/2134415109640622108) as a collection of open-source skills for scientific graphics. The [project](https://github.com/JLSteenwyk/iris) pairs one general skill with 16 specialists for Claude Code and Codex. The most useful pairing for me is a skill that draws the figure and another that checks what a reader can infer from the exported file.

## Try this before looking at the answer

Open the [pooled scatterplot](https://github.com/JLSteenwyk/iris/blob/main/examples/graphical-abstract/pooled.pdf). Penguins with longer bills tend to have shallower bills. Would you expect the same relationship among penguins of a single species?

Now [split the birds by species](https://jlsteenwyk.com/iris/graphical-abstract.html#trace). The trend reverses in **all three species**. The axes and observations stay the same. The question changes from comparing birds across the whole sample to comparing birds within a species.

I recalculated Pearson correlations from the [Palmer Penguins CSV](https://raw.githubusercontent.com/allisonhorst/palmerpenguins/main/inst/extdata/penguins.csv), independently of the [Iris plotting code](https://github.com/JLSteenwyk/iris/tree/main/examples/graphical-abstract). Two of 344 records lacked bill measurements. Using the same complete pairs for both views gave:

- All 342 birds: **−0.24**
- Adélie (151): **+0.39**
- Chinstrap (68): **+0.65**
- Gentoo (123): **+0.64**

These are descriptive associations. A good caption names the comparison rather than implying that a longer bill causes a change in depth.

## Choose a skill by the job

The [gallery](https://jlsteenwyk.com/iris/) has worked examples. The groupings below are a reading guide.

- **Choose a comparison.** Start with `ask-viz` for advice, `iris` to build the figure or `prototype-figure` to compare layouts.
- **Keep the evidence visible.** Use `show-individuals` for repeated measurements, ties and gaps, `illustrate-science` for a specimen or apparatus, and `integrate-evidence` to show what observation would test a proposed explanation.
- **Tell the story.** Use `graphical-abstract` for a paper’s central finding or `infographic` to explain a concept to a broader audience.
- **Arrange the panels.** Use `compose-figure` for a fixed print width, `figure-series` to connect main and supplementary figures, and `learn-figure-style` to record conventions for later work.
- **Review and revise.** Use `review-figure` to diagnose problems before editing, `improve-figure` to revise the presentation, and `colorblind-friendly` to make group identity readable without colour.
- **Check the result.** Use `stress-test-figure` for difficult inputs, `verify-evidence` to compare the exported figure with source records, and `journal-ready` to inspect the files at publication size.

## A prompt for a figure review

Adapted from [verify-evidence](https://github.com/JLSteenwyk/iris/blob/main/skills/verify-evidence/SKILL.md):

> Read the caption and state its claim. Recalculate the denominator and estimates from the raw table without using the plotting code. Then inspect the exported PDF at its intended width. Trace one ordinary point, one exception and one overlapping pair back to their records. Can a reader distinguish the groups in grayscale? List what you confirmed, what disagrees and what you could not check. Do not edit the figure yet.

For [telephone automation](../ai_adoption/2024-02-26_paper_feigenbaum-gross_telephone-automation.md), I would put two panels side by side: employment among later cohorts of young women and outcomes for the women who had been operators. Unlike the penguin example, these are **different populations**. Label each denominator so that the reader cannot mistake replacement jobs for recovery by displaced workers.

[Installation instructions](https://github.com/JLSteenwyk/iris#install) · [Editable examples](https://jlsteenwyk.com/iris/atlas.html) · [Check evidence quality](../cognitive_patterns/check_evidence_quality.md)
