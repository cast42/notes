---
title: "lplan: proposal-led planning with less required reading"
type: article
topics:
  - agentic_coding
tags:
  - planning
  - agent-skills
  - decision-making
  - cognitive-load
  - human-ai-collaboration
resource: "https://lucasmeijer.com/skills/lplan/"
description: "Lucas Meijer's lplan skill proposes decisions up front and hides rationale and alternatives until the user needs them."
sources:
  - resource: "https://lucasmeijer.com/skills/lplan/"
  - resource: "https://github.com/lucasmeijer/lucas-skills/blob/main/skills/lplan/SKILL.md"
  - resource: "https://github.com/mattpocock/skills/tree/main/skills/grill-me"
---
# lplan: proposal-led planning with less required reading

## TL;DR

[lplan](https://lucasmeijer.com/skills/lplan/) is Lucas Meijer's agent skill for aligning on a software plan through **numbered recommendations**, with explanations and alternatives available on demand. It is an alternative to an interview-heavy `grill-me` workflow: the person can scan proposed decisions and examine the details where they disagree. Its ergonomic advantage is the author's design claim, not a measured result.

## How it works

1. The agent researches the task and codebase before proposing an approach; it should look up facts rather than ask the user for them.
2. It presents 4–10 numbered proposals, ordered by how much a disagreement would change the rest of the plan. Each has a collapsed background section with rationale and labelled alternatives.
3. The user can respond tersely. For example, `3b` accepts proposals 1 and 2, selects alternative B for proposal 3, and indicates that later proposals were not read.
4. The agent states its interpretation and tracks open decisions before another round. `implement` accepts the current proposals and asks the agent to start building.

The skill specifies a supported inline visualization when available, or a temporary linked HTML file as a fallback. Whether either presentation works depends on the agent's environment; the skill does not guarantee that collapsed sections render in every chat.

## Compared with grill-me

[Matt Pocock's grill-me](https://github.com/mattpocock/skills/tree/main/skills/grill-me) is designed to interrogate a plan and surface decisions; lplan leads with a recommended answer and allows the user to drill down selectively. Both can help identify assumptions before implementation, but emphasize different interaction styles. Which is better depends on whether the user needs to **discover and challenge** choices or efficiently **review** an informed proposal.

A trade-off: leading with a recommendation can anchor the human and hide important alternatives behind a foldout. For consequential or uncertain choices, ask for the person's independent view first where useful, make disagreement and uncertainty visible, and do not infer consent for decisions they have not reviewed. A concise interface does not by itself establish shared understanding.

## Installation

The author's suggested command:

```bash
npx skills add lucasmeijer/lucas-skills --skill lplan
```

Installation and compatibility with this environment were not tested. See the [skill instructions](https://github.com/lucasmeijer/lucas-skills/blob/main/skills/lplan/SKILL.md) for the full protocol.

## Related

- [Matt Pocock's skills workflow](raw/2026-07-16_video_matt-pocock-s-skills-repo-end-to-end-workflow.raw.md) — source material on agent skills including grill-me.
- [Nano Banana Parallax](2026-12-08_tweet_genevieveh_nano-banana-parallax.md) — another example of a reusable agent workflow, for visual design.

## Sources

[Author's interactive explanation](https://lucasmeijer.com/skills/lplan/) · [lplan SKILL.md](https://github.com/lucasmeijer/lucas-skills/blob/main/skills/lplan/SKILL.md).
