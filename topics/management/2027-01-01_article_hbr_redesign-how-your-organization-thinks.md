---
title: "Redesign How Your Organization Thinks"
date: 2027-01-01
type: article
author: [Nitin Mittal, Mike Walsh]
topics: [management]
tags: [decision-rights, organizational-design, human-ai-collaboration, intelligence-signature, accountability]
resource: "https://hbr.org/2027/01/redesign-how-your-organization-thinks"
description: "The Intelligence Signature maps who decides across six domains so teams can test where to delegate routine decisions and where to retain human approval."
sources:
  - resource: "https://hbr.org/2027/01/redesign-how-your-organization-thinks"
  - resource: "https://store.hbr.org/product/redesign-how-your-organization-thinks/R2701F"
generated:
  by: "process:openclaw"
  at: "2026-12-15T20:16:04+00:00"
---

# Redesign How Your Organization Thinks

## TL;DR

Map one consequential decision from the first signal to the final action. Find the points where someone can change what happens next. For each, ask who may act, who can intervene and who answers for the outcome.

The most consequential shift in Mittal and Walsh’s **Intelligence Signature** is often from **3 to 4**. At 3, a person must approve the recommendation. At 4, the system acts on routine cases unless an exception calls for a person. The same model can sit on either side of that line.

## What stuck: someone has to design the handoffs

At Moderna, HR planned staffing and IT planned systems. Neither owned the design of their combined work. Moderna brought both functions under Tracey Franklin, who calls the alternative **work planning**: start with an outcome and assign responsibilities around it.

For personalised treatments, the article describes robots doing precision work, agents coordinating schedules, information and checks, and people retaining responsibility for safety and unusual cases. The important organisational choice is who can change course when a case stops being routine.

## How to read an Intelligence Signature

A **decision event** is a judgment that changes the next action. Several linked judgments form a **decision flow**. For an insurer, that might run from receiving an application through interpreting documents, checking eligibility and resolving exceptions to offering or declining coverage.

Choose the domains that matter to that flow. Rate each separately according to who holds decision authority. The numbers describe autonomy, **not maturity**. There is no reason to maximise them or average them into a company score.

### Six positions on the autonomy scale

1. **Fully human-led:** people make every decision.
2. **Mostly human-led:** people decide with limited machine assistance.
3. **Human in the loop:** a system performs defined work; a person reviews and decides before action.
4. **Human on the loop:** the system handles routine decisions; people monitor and take exceptions.
5. **Mostly machine-led:** the system decides and keeps people informed.
6. **Fully machine-led:** the system acts independently within a defined mandate.

### Six domains, illustrated by Bradesco

The authors drew on executive interviews to rate **different activities** at the Brazilian bank. These examples do not describe one end-to-end process or the bank as a whole.

- **Security (4) — how trust and controls shape decisions.** Agents monitor other agents. Business leaders set risk boundaries and remain accountable for exceptions.
- **Service (4) — where efficiency must give way to empathy.** The virtual assistant handles routine requests. Customers can reach people for sensitive cases. The bank reported about 88% resolution across 74.5 million interactions in the first half of 2026.
- **Speed (5) — time from information to action.** The authors report that three agents completed one risk assessment in three hours rather than the customary three weeks. This is a case example, not an average speedup.
- **Scale (3) — how much more work existing resources can support.** The shared Bridge platform lets teams reuse models and controls. People still design and review new services.
- **Scope (4) — how readily a capability transfers to new situations.** The Smart Pix pilot combines existing payment functions to handle multiple recipients in one request. Employees choose new uses and decide when they require different controls.
- **Sustainability (2) — whether the arrangement remains affordable and reliable.** Software tracks token costs and allows model substitution. Leaders decide budgets, acceptable dependencies and trade-offs.

The contrast between **speed 5** and **sustainability 2** is deliberate. A bank can delegate a time-sensitive assessment while keeping the long-term cost and supplier decisions in human hands.

## Three contrasting ways to assign authority

- **Delhi Metro:** conventional control software governs train movement. AI agents answer routine passenger queries. People oversee operations and handle sensitive situations. Distinguish predictable rules from tasks that require interpretation.
- **Petrobras:** a supervisor must approve maintenance recommendations before they become work orders. Reviewers do not know whether a person or the PetroNeMo agent wrote the recommendation. This separates judging the proposal from judging its author.
- **Hankook Tire:** employees choose where AI could help. A quality-control employee built a tool to trace a defective tyre through production and shipment. The employee knew which question was worth answering.

## How to test a redesign

1. **Trace actual cases.** Walk through an ordinary application, a refusal and an override. Mark who interprets the evidence, where work waits and who can reverse a decision.
2. **Describe the current and proposed arrangements.** For example, move routine document checks from 3 to 4 while keeping ambiguous cases with a human reviewer. Ask what faster processing might cost in errors or customer trust.
3. **Write the boundaries first.** Name the business owner, prohibited actions, escalation recipient, and conditions for pausing or reversing the trial. The authors cite MAPFRE’s explicit limits on agent authority as an example.
4. **Replay past cases, then run a limited trial.** Compare decision time, errors, rework and customer experience against the existing process. Record overrides and reasons. Use those records to change permissions, rules or review points.
5. **Check the next team’s queue.** Compare related flows across the function. Faster onboarding may simply move the delay to appeals or customer support.

## Application: who can release software?

This is an application of the framework, not an HBR case. The same agent prepares two patches. Both pass every automated check.

- **Help-page typo — position 4.** Let the agent publish routine corrections in a restricted directory. Route changes to contractual language to a person and revert broken links automatically.
- **Refund calculation — position 3.** Have the agent show which customers would receive different amounts. Require the policy owner to confirm that the new rule honours the promise made to customers before deployment.

Tests can show that code implements a rule. They cannot decide whether the company should adopt it. To test whether human review is meaningful, give reviewers a plausible but incorrect proposal in a test environment and see whether they catch it.

## Related notes

- [Organizing Intelligence](2026-10-29_paper_imas-koh-legg_organizing-intelligence.md) — a capable agent can still be hard to coordinate with the rest of the firm.
- [The doorman fallacy](2026-12-13_tweet_rory-sutherland_doorman-fallacy.md) — identify the less visible parts of a role before assigning its most obvious task to a machine.
- [The Octopus Organization](../system_thinking/2025-12-16_book_phil-le-brun_jana-werner_the-octopus-organization.md) — a parallel question for human teams: which decisions belong close to the work?

## Sources and scope

Nitin Mittal and Mike Walsh, [Redesign How Your Organization Thinks](https://hbr.org/2027/01/redesign-how-your-organization-thinks), *Harvard Business Review*, January–February 2027 · [Publisher’s summary](https://store.hbr.org/product/redesign-how-your-organization-thinks/R2701F).

The available text ends during the BMW example in “Rebalancing Knowledge Work.” The cases and ratings reflect the authors’ interviews and interpretations, not a controlled comparison of which arrangements perform best.
