---
title: "Google ATLAS 2.0: how much of a job does AI use cover?"
date: 2026-12-15
author: "Rossi Abi-Rafeh et al."
type: paper
topics: [ai_adoption]
tags: [gemini, occupational-tasks, labour-market, ai-diffusion, onet]
description: "The 250 activities accounting for 73.2% of observed work use appear in 78.2% of occupations but make up half the listed activities in only 10.8%."
resource: "https://arxiv.org/abs/2612.24667"
generated:
  by: "process:openclaw"
  at: '2026-12-24T13:01:42Z'
sources:
  - resource: "https://arxiv.org/abs/2612.24667"
  - resource: "https://ai.google/static/documents/GoogleATLAS2.0.pdf"
  - resource: "https://x.com/rohanpaul_ai/status/2135944806098694199"
---

# Google ATLAS 2.0: how much of a job does AI use cover?

Writing documents and analysing data are common to many occupations. AI use concentrated on activities like these can therefore extend across much of the labour market while covering only a small part of what most occupations involve.

[Rohan Paul’s post](https://x.com/rohanpaul_ai/status/2135944806098694199) highlights this distinction in [*Useful, Ubiquitous, Uneven*](https://arxiv.org/abs/2612.24667), a December 2026 preprint by Rossi Abi-Rafeh and colleagues. The study analysed about 60 million de-identified interactions from 151 countries in September 2026, across the Gemini app, AI Mode in Google Search and the Gemini API.

## Three percentages, three different questions

The researchers mapped work interactions to the US O*NET taxonomy. They ranked 2,083 detailed work activities by observed use and selected the top 250. They then asked:

- **How much use?** Those 250 activities accounted for **73.2%** of work-related AI use in the pooled sample.
- **How widespread?** **722 of 923 occupations (78.2%)** included at least one of those 250 activities in their descriptions.
- **How much of each occupation?** In **10.8% of occupations**, those activities made up at least half the listed activities.

Sources: [work activity analysis, p. 15](https://ai.google/static/documents/GoogleATLAS2.0.pdf#page=15) and [Figure 2.4, p. 17](https://ai.google/static/documents/GoogleATLAS2.0.pdf#page=17).

The 250-activity cutoff matters. Across the full sample, the authors observed use in 1,858 activities. Together these appear in **all 923 occupations**. An activity shared by several occupations can link to all of them even if the conversations came from people in just one. The study does not establish that 78.2% of workers use AI.

## Consumer use and geography

The [consumer analysis, p. 20](https://ai.google/static/documents/GoogleATLAS2.0.pdf#page=20) classifies **9.7%** of conversations globally as work-related. It excludes API logs, unlike the occupational analysis. Applying 9.7% to all 60 million interactions would give a misleading count.

The authors separate reach (weekly users per capita) from intensity (conversations per user). Differences in reach accounted for over 90% of the cross-country variation in conversations per capita. Within the US and Europe, urban areas averaged 1.3–1.7 times as many weekly users per capita as rural areas. See [the report, sections 3 and 4](https://ai.google/static/documents/GoogleATLAS2.0.pdf).

## What activity counts cannot tell us

An activity that takes five minutes counts as one, just like an activity that occupies most of a shift. A conversation may help someone perform an activity without replacing it. The figures therefore measure neither hours saved nor jobs automated. The sample covers selected Google products, and the US occupational taxonomy may not describe how work is organised in every country.

Related: [Google’s AI economists on measuring productivity](2026-12-03_video_diane-coyle-fabien-curto-millet_measuring-ai-productivity.md) · [Microsoft 365 Copilot paid seats](2026-12-23_tweet_tanay-jaipuria_microsoft-365-copilot-paid-seats.md) measures licences rather than observed use.
