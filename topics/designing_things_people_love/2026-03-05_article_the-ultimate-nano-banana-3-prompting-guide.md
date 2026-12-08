---
type: "article"
source_url: "https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-nano-banana"
canonical_url: "https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-nano-banana"
title: "The ultimate Nano Banana 3 prompting guide"
author: "Khulan Davaajav"
created_at: "2026-03-05"
date: "2026-03-05"
topics: ["designing_things_people_love"]
tags: [image-generation, prompt-design, nano-banana, image-editing, visual-design]
resource: "https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-nano-banana"
description: "Google’s prompting patterns for image generation, precise edits, visual assets and iterative design."
generated: {"by": "process:note-ingest", "at": "2026-12-08T18:57:01+00:00"}
sources: [{"id": "original", "resource": "https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-nano-banana"}]
---

# The ultimate Nano Banana 3 prompting guide

*Khulan Davaajav*

## TL;DR

- Google’s guide presents practical prompting workflows for Nano Banana 3: scene descriptions, targeted edits, transparency, layers, typography, brand consistency and grounded visualizations.
- Core practice: specify what to change and what to preserve, use the relevant editing mode when available, branch from an approved master and verify the result.

## Highlights

- Describe subject, action, context, composition and style in a coherent scene; use lighting, material and camera details when they matter.
- For edits, identify one target precisely, state the change and add an explicit keep clause. Use annotations or masks where available and verify untouched regions.
- For transparent assets, explicitly request transparency, edges, margins and desired shadow; avoid cues that imply a background.
- For layered output, name and align each layer, identify hidden areas to reconstruct, and specify editable text when supported.
- Quote exact copy and label reference-image roles; use HEX values and font references for brand guidance, but check actual output rather than assuming exact fidelity.
- Create variants from an approved master, prefer short edit chains, and upscale only after approval. Verify generated text, data and citations independently.

## Reusable prompt patterns

- **New scene:** subject + action + setting + composition + style and output requirements.
- **Targeted edit:** change + identifiable target + specifics + what must remain unchanged.
- **Reference-based design:** label each reference and its role; specify what to borrow and what not to copy.
- **Text and branding:** quote each exact text block, state its role, font or reference and colors; proofread the final render.

## Scope and caveats

As accessed, the linked guide describes Nano Banana 3; Google notes that available features vary by tool. Capabilities such as masks, layer separation, editable SVG, upscaling and grounding are vendor-described and may not be exposed in a particular interface. A keep clause is an instruction, not a guarantee of pixel-level preservation. Inspect the result, including alpha edges, text, alignment, colors and any reconstructed content. Claims about output fidelity or efficiency are guidance, not independently tested results.

## Related concepts

- [The Elements of Typographic Style](1992-01-01_book_robert-bringhurst_the-elements-of-typographic-style.md) — typographic judgment for reviewing generated designs.

## Links

- Permalink: [https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-nano-banana](https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-nano-banana)
- [https://cloud.google.com/blog/topics/developers-practitioners/devs-guide-to-nano-banana-3](https://cloud.google.com/blog/topics/developers-practitioners/devs-guide-to-nano-banana-3)
- [https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-nano-banana-2026](https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-nano-banana-2026)

## Raw

- Raw text: [Raw article capture](raw/2026-03-05_article_the-ultimate-nano-banana-3-prompting-guide.raw.md)
- Extractor: jina-reader


