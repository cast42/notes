---
title: "Nano Banana Parallax: visual storytelling for websites"
date: 2026-12-08
type: tweet
topics:
  - agentic_coding
tags:
  - nano-banana
  - parallax
  - frontend-design
  - visual-storytelling
resource: "https://x.com/genevieve__h/status/2130348423043801115"
description: "A Gemini DemoLab skill guides an agent through image-led, scroll-driven parallax websites with Nano Banana 3."
sources:
  - resource: "https://x.com/genevieve__h/status/2130348423043801115"
  - resource: "https://github.com/google-gemini/demolab/tree/main/skills/nano-banana-parallax"
---
# Nano Banana Parallax: visual storytelling for websites

## TL;DR

Google Gemini's `nano-banana-parallax` skill guides a coding agent in creating photography-driven, scroll-based 2.5D visual stories using Nano Banana 3. It plans image layers, scenes and transitions, then checks the result; it is best suited to immersive microsites rather than a complete transactional website.

## Key takeaways

- Plan the story, composition, text placement and visual continuity before generating images.
- Build depth from separate background, midground and foreground planes, including transparent layers, with scroll-driven motion.
- Inspect the site and use Playwright for contrast and visual QA; mobile usability and readable text matter alongside the imagery.
- For additional pages or flows, explicitly ask the agent to build them. The author suggests combining this with Gemini Frontend Design.
- This is a prescribed creative direction, not proof of better usability or a good fit for every site. Check performance, accessibility and reduced-motion behavior in the finished site.

## Installation

The author's suggested command for Antigravity:

```bash
npx skills add google-gemini/demolab --skill nano-banana-parallax
```

Installation and access to image-generation capabilities were not tested. See the [DemoLab repository](https://github.com/google-gemini/demolab) for other installation methods and the [skill instructions](https://github.com/google-gemini/demolab/blob/main/skills/nano-banana-parallax/SKILL.md) for its full workflow.

## Related concepts

- [Gemini Frontend Design](2026-11-24_tweet_philipp-schmid_gemini-frontend-design-skill.md) — broader visual design guidance.
- [Nano Banana prompting guide](../designing_things_people_love/2026-03-05_article_the-ultimate-nano-banana-3-prompting-guide.md) — image prompting and targeted edits.

## Sources

- [Genevieve's post](https://x.com/genevieve__h/status/2130348423043801115) and [installation post](https://x.com/genevieve__h/status/2130348419982254579).
- [Raw post capture](raw/2026-12-08_genevieveh_nano-banana-parallax.md).
