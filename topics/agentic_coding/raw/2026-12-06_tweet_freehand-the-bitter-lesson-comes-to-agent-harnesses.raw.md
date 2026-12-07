---
type: "tweet"
source_url: "https://x.com/rohanpaul_ai/status/2129429322507436078"
canonical_url: "https://x.com/rohanpaul_ai/status/2129429322507436078"
title: "Freehand: The Bitter Lesson Comes to Agent Harnesses"
author: "Rohan Paul"
handle: "rohanpaul_ai"
created_at: "2026-12-06"
date: "2026-12-06"
topics: ["agentic_coding"]
tags: []
resource: "https://x.com/rohanpaul_ai/status/2129429322507436078"
generated: {"by": "process:note-ingest", "at": "2026-12-07T06:56:05+00:00"}
sources: [{"id": "original", "resource": "https://x.com/rohanpaul_ai/status/2129429322507436078"}]
content_hash: "6adebad79784bd62f541ae89cbde8c41e0494a6e5ee2b659aa41edb3595508dd"
extracted_at: "2026-12-07T06:56:05+00:00"
extractor: "fxtwitter"
---

# Raw content

Source: https://x.com/rohanpaul_ai/status/2129429322507436078


New Microsoft paper finds that frontier agents score higher at lower cost when the harness gives them only a shell and stops deciding for them.

Harnesses like Codex, Claude Code, and Gemini CLI wrap models in long prompts, 20+ tools, fixed timeouts, and automatic memory compaction. These presets fix choices before the model even sees the task.

They built Freehand: 1 bash tool, a chat history the model can edit, and a meter of tokens, cost, and time. Its prompt is about 200 words and sets no workflow.

Across 11 settings in 5 domains, Freehand beat each model's own first-party harness every time, by 5.1 points on average at 49% lower cost. With lower-tier models, the first-party harnesses won by 5.1 to 6.7 points.

On frontier models, strip your agent harness down to a shell, editable memory, and cost feedback, but keep heavier presets for weaker models.
