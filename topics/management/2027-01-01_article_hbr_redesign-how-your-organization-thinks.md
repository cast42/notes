---
title: "Redesign How Your Organization Thinks"
date: 2027-01-01
type: article
author: [Nitin Mittal, Mike Walsh]
topics: [management]
tags: [decision-rights, organizational-design, human-ai-collaboration, intelligence-signature, accountability]
resource: "https://hbr.org/2027/01/redesign-how-your-organization-thinks"
description: "Mittal and Walsh propose assigning decision authority to people and AI according to how an organization creates value, with explicit oversight and accountability."
sources:
  - resource: "https://hbr.org/2027/01/redesign-how-your-organization-thinks"
  - resource: "https://store.hbr.org/product/redesign-how-your-organization-thinks/R2701F"
generated:
  by: "process:openclaw"
  at: "2026-12-15T19:32:20+00:00"
---

# Redesign How Your Organization Thinks

## TL;DR

Start with a decision that matters to customers. Who can act, who can stop the action, and who answers for a bad outcome?

An AI agent might be good enough to recommend a release without having the authority to deploy it. Those are two separate decisions.

## What stuck: the gap between HR and IT

In HBR’s opening example, Moderna grew rapidly during the pandemic. HR planned staffing and IT planned infrastructure. Tracey Franklin, then head of HR, saw an unanswered question between those responsibilities: who designs how people, robots, software and AI agents work together?

A staffing plan and a technology plan can both be complete while nobody knows who has the final say when a person and a system disagree.

## The Intelligence Signature

Mittal and Walsh propose six dimensions for deciding where to rely on people, AI or both. Their premise is that the right balance depends on the company’s strategy. The questions below are an application of their framework, not the authors’ definitions.

- **Security:** What could go wrong if an agent acted on its own, and which permissions does it actually need?
- **Service:** When does a customer need someone who can make an exception?
- **Speed:** What does waiting for approval cost?
- **Scale:** Could one mistaken decision affect every customer at once?
- **Scope:** Which cases fall outside the agent’s mandate?
- **Sustainability:** Can the team maintain the system and retain enough expertise to challenge it?

## Worked example: who can release software?

Suppose a team lets an agent prepare patches, run tests and recommend deployment. Two changes pass every check.

1. **A typo in a help page.** The agent can publish within a restricted directory, record the change and revert it if a link check fails.
2. **A change to the refund calculation.** The agent can show examples of who would receive more or less money. The person responsible for refund policy must confirm that the change matches the promise made to customers before deployment.

The difference is what the tests establish. They can show that the code implements a rule. They cannot decide whether the company should adopt that rule.

Track time to release alongside reversals and customer complaints. If reviewers approve every recommendation, periodically give them a plausible but incorrect proposal in a test environment. Can they spot the problem and stop it?

## Related notes

- [Organizing Intelligence](2026-10-29_paper_imas-koh-legg_organizing-intelligence.md) — a capable agent can still be hard to coordinate with the rest of the firm.
- [The doorman fallacy](2026-12-13_tweet_rory-sutherland_doorman-fallacy.md) — identify the less visible parts of a role before assigning its most obvious task to a machine.
- [The Octopus Organization](../system_thinking/2025-12-16_book_phil-le-brun_jana-werner_the-octopus-organization.md) — a parallel question for human teams: which decisions belong close to the work?

## Sources and scope

Nitin Mittal and Mike Walsh, [Redesign How Your Organization Thinks](https://hbr.org/2027/01/redesign-how-your-organization-thinks), *Harvard Business Review*, January–February 2027. Based on the public opening and [publisher’s summary](https://store.hbr.org/product/redesign-how-your-organization-thinks/R2701F), not the full subscriber article. HBR lists 1 January 2027 as the publication date; the preview was available on 15 December 2026.
