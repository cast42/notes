---
title: "Generative AI and Unemployment: evidence from Switzerland"
date: 2026-12-11
type: paper
topics: [ai_adoption]
tags: [switzerland, registered-unemployment, worker-displacement, job-finding, occupational-exposure]
author: [David Dorn, Giulian Etingin-Frati, Jeremias Klaeui, Andreas I. Mueller, Michael Siegenthaler]
resource: "https://www.urpp-equality.uzh.ch/dam/jcr%3Ac3eb31e1-95cf-40d9-91d2-8b696fcb51a9/105_DEKMS-Unemployment.pdf"
description: "In Switzerland, registered unemployment rose more in occupations exposed to generative AI, mainly because more workers lost jobs rather than because job searches lasted longer."
sources:
  - resource: "https://www.dropbox.com/scl/fi/6su25x64imhe4xu9pup0a/DEKMS_AI_U.pdf?rlkey=lb4l0wth8tpw9uqlqjm7df15c&dl=0"
  - resource: "https://www.urpp-equality.uzh.ch/dam/jcr%3Ac3eb31e1-95cf-40d9-91d2-8b696fcb51a9/105_DEKMS-Unemployment.pdf"
  - resource: "https://x.com/AndreasIMueller/status/2132830332403716100"
  - resource: "https://pbs.twimg.com/media/HZlV3ssaAAAhZ04.jpg?name=orig"
generated:
  by: "process:openclaw"
  at: "2026-12-16T08:03:08+00:00"
---

# Generative AI and Unemployment: evidence from Switzerland

## TL;DR

Between late 2022 and autumn 2026, the number of registered unemployed people rose about **44% more** in highly exposed occupations than in low-exposure occupations within the same Swiss industries. This is a relative change in counts, not a 44% unemployment rate.

Roughly **two-thirds of the gap came from more people losing work**. The rest came mainly from people finding their next job more slowly. The pattern extends well beyond new graduates.

## How to read Mueller’s chart

![Swiss registered unemployment indexed to October 2022, with a larger rise in high-exposure occupations.](https://pbs.twimg.com/media/HZlV3ssaAAAhZ04.jpg?name=orig)

[Andreas I. Mueller’s summary chart](https://x.com/AndreasIMueller/status/2132830332403716100) presents three different comparisons:

- **72% versus 18% — raw increases.** The lines track registered unemployment in occupations with exposure scores of at least 0.50 and below 0.25, respectively. Both start from an index of 100 in October 2022.
- **44% — adjusted comparison.** The authors compare occupations roughly at the 90th and 10th percentiles of exposure within an industry. They account for pre-existing trends and shocks shared by that industry in each period. This is not the subtraction of the two lines.
- **0.8 percentage points — estimated contribution to the Swiss private-sector unemployment rate.** The authors attribute more than half of the observed rise to GenAI under the assumption that industries that did not adopt AI experienced no effect from it. This estimate needs stronger assumptions than the within-industry result.

## Why the distinction matters

Imagine that firms using AI take business from firms that do not. Employment could change at both sets of firms. Even a reliable estimate of the difference between occupations would not tell us what unemployment would have been across Switzerland without AI.

The authors use unemployment insurance records from November 2017 through October 2026. They classify people by their last occupation and industry and estimate exposure from the tasks associated with an occupation, not from proof that a particular employer replaced a worker with AI. The gap widens from 2024 and is larger in industries reporting greater AI adoption. Both patterns support the authors’ interpretation without ruling out every concurrent change.

## Who is affected?

The estimated high-versus-low exposure gap was **52% for ages 18–34 and 53% for ages 35–49**, compared with 28% for ages 50–65. The gap among university graduates was 86%. A degree is not a measure of career stage: the results do not describe only people leaving university.

## Three questions for a labour-market transition

[When the switchboard job disappeared](2024-02-26_paper_feigenbaum-gross_telephone-automation.md) distinguishes women who already operated switchboards from younger cohorts who could enter other occupations. The Swiss study helps separate the first two stages of that transition. The historical study adds a third:

1. **Who loses a job?** Follow movements from employment into registered unemployment. This is where most of the Swiss gap appears.
2. **How long until the next job?** Distinguish finding work from simply leaving the register.
3. **What kind of work comes next?** Follow the same people’s earnings, hours and occupational changes years later. A quick return to work can still mean a lasting loss.

[Anthropic’s US report, Undercurrents](2026-12-15_report_anthropic_economic-index-undercurrents.md), finds no comparable break in relative unemployment rates. The Swiss study tracks registered counts within industries; Anthropic compares US survey rates using a different exposure measure. The contrast is worth investigating, but neither result directly measures the chance of securing a first job without a prior occupation.

## Sources

- Dorn, Etingin-Frati, Klaeui, Mueller and Siegenthaler, [Generative AI and Unemployment](https://www.urpp-equality.uzh.ch/dam/jcr%3Ac3eb31e1-95cf-40d9-91d2-8b696fcb51a9/105_DEKMS-Unemployment.pdf), 11 December 2026. See sections 2, 4 and 5 for data, flows and aggregation.
- [DEKMS_AI_U.pdf](https://www.dropbox.com/scl/fi/6su25x64imhe4xu9pup0a/DEKMS_AI_U.pdf?rlkey=lb4l0wth8tpw9uqlqjm7df15c&dl=0) — version shared in [Mueller’s post of 15 December](https://x.com/AndreasIMueller/status/2132830332403716100).
