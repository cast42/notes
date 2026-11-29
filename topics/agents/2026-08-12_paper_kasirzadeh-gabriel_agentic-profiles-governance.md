---
title: "Agentic profiles for effective AI governance"
date: 2026-08-12
type: paper
topics:
  - agents
tags:
  - ai-governance
  - agentic-ai
  - human-agency
  - autonomy
  - risk-assessment
resource: "https://doi.org/10.1038/s41586-026-10805-z"
description: "A four-dimensional framework characterizes AI agents and connects their deployment-specific properties to proportionate governance."
authors:
  - Atoosa Kasirzadeh
  - Iason Gabriel
sources:
  - resource: "https://doi.org/10.1038/s41586-026-10805-z"
  - resource: "https://philpapers.org/archive/KASCAA-2.pdf"
  - resource: "https://x.com/Dr_Atoosa/status/2126738595662762471"
  - resource: "https://x.com/davideoks/status/2126425483013132755"
---

# Agentic profiles for effective AI governance

## TL;DR

Kasirzadeh and Gabriel propose describing AI agents through four graded dimensions—**autonomy, causal efficacy, goal complexity and generality**—instead of treating agency as a yes/no label. Their *Nature* Perspective uses combinations of these dimensions to reason about which governance controls fit a deployment. In a later post, Kasirzadeh applies the idea to the risk that cumulative delegation can erode human and institutional agency.

This is a conceptual governance framework, not a validated safety score or an empirical demonstration that a particular system causes disempowerment.

## The four dimensions

1. **Autonomy:** how far can the system select and execute action sequences without step-by-step external direction? A human prompt, an approval step and a reliable stop mechanism all affect practical autonomy.
2. **Efficacy / causal impact:** how much can its actions change the environment? Observe-only access differs from modifying records, spending money, controlling infrastructure or influencing large audiences. Impact depends on tools, permissions and deployment, not model capability alone.
3. **Goal complexity:** how complex, hierarchical or adaptive are the objectives the system pursues? More elaborate or evolving goal structures may be harder to specify, inspect and align.
4. **Generality:** how broadly can the system operate across tasks and environments? A narrow specialist and a cross-domain assistant can raise different governance challenges.

The dimensions are graded and can combine unevenly. A low-autonomy system can still have major consequences in a high-stakes domain; a broadly capable system in a restricted simulation may have limited real-world efficacy. The authors caution against assuming that more agency simply means more of the same governance.

## From profile to governance

The paper describes three functions: **classify** the agent, **map risks** that arise from its profile and context, and **choose proportionate mitigations**. Depending on the deployment, these can include limited and time-bound permissions, meaningful human authorization, audit trails, monitoring, stopping mechanisms, domain-specific evaluation and clear accountability across developers, deployers and operators.

The key is to assess a *deployed system*: the model plus tools, permissions, users, operating context and potential scale. Reassess when access, scope or capabilities change. A profile is a starting point; stakes, affected people, security, distribution and systemic interactions also matter.

## Delegation versus gradual handover

In her [later post](https://x.com/Dr_Atoosa/status/2126738595662762471), Kasirzadeh connects the framework to AI handoverism: limited assistance can support human agency, while broad, high-impact delegation could weaken the cognitive or institutional capacity to decide and act independently. This is her **later application**, not a measured outcome established by the Perspective. David Oks's [linked argument](https://x.com/davideoks/status/2126425483013132755) raises a related possibility: disempowerment could emerge incrementally through convenient individual choices, without anyone explicitly choosing to hand over society.

For governance, ask: **who sets the goal, who can act, who can contest or reverse the outcome, and does anyone retain the skills and authority to take over?** A formal approval click alone is not proof of meaningful control.

## Example: a research assistant

A research agent that searches and drafts citations may have broad topic scope but limited direct action; risks still include misleading evidence and human overreliance. Give the same agent authority to send messages, change records or spend money, and its causal reach changes. The same model therefore needs different controls in the two settings. This example is an application of the framework, not a formal paper score.

## Limitations

The authors say measurement, benchmarks, responsibility for assigning profiles and liability chains need further work. The paper's illustrative controls are proposals, not demonstrated guarantees; an independently verified assessment must also consider harms the four dimensions do not fully capture. Both authors disclose employment at Google DeepMind.

## Related

- [Critical thinking when agents do the work](../agentic_coding/2026-11-03_article_addy-osmani_critical-thinking-when-agents-do-the-work.md) — preserving understanding and accountability during delegation.
- [Ironies of Automation](../agentic_coding/1983-01-01_paper_lisanne-bainbridge_ironies-of-automation.md) — a related historical lens on monitoring and skill maintenance, not direct evidence about modern AI agents.

## Sources

- [Nature: Agentic profiles for effective AI governance](https://doi.org/10.1038/s41586-026-10805-z), 12 August 2026; [accessible paper PDF](https://philpapers.org/archive/KASCAA-2.pdf).
- [Kasirzadeh's post applying the framework](https://x.com/Dr_Atoosa/status/2126738595662762471); [Oks's quoted post](https://x.com/davideoks/status/2126425483013132755).
