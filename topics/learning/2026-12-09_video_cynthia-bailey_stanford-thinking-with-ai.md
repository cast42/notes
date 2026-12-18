---
title: "Stanford CS193T: Thinking with AI — Staying Sharp"
date: 2026-12-09
type: video
author: "Cynthia Bailey"
topics: [learning]
tags: [human-ai-collaboration, productive-struggle, transfer, feedback, code-review]
description: "A guide to Stanford’s Thinking with AI course, focusing on lecture 8: how to use AI to uncover a gap in understanding without doing the learner’s work."
resource: "https://www.youtube.com/watch?v=RMt6D0oxBDg"
generated:
  by: "process:openclaw"
  at: "2026-12-18T07:39:01Z"
sources:
  - id: lecture
    resource: "https://www.youtube.com/watch?v=RMt6D0oxBDg"
  - id: course
    resource: "https://web.stanford.edu/class/archive/cs/cs193t/cs193t.1272/"
  - id: slides
    resource: "https://docs.google.com/presentation/d/1VGAIOcNZ8UhfjL181nmdVQQEyCTwzvg7EDiWRlTekhs/edit"
  - id: post
    resource: "https://x.com/ecommartinez/status/2133607312644309106"
---

# Stanford CS193T: Thinking with AI

[Video playlist](https://www.youtube.com/playlist?list=PLDrJO3v_iAZY) · [Course, slides and assignments](https://web.stanford.edu/class/archive/cs/cs193t/cs193t.1272/) · [Lecture 8: Staying Sharp](https://www.youtube.com/watch?v=RMt6D0oxBDg) · [Lecture slides](https://docs.google.com/presentation/d/1VGAIOcNZ8UhfjL181nmdVQQEyCTwzvg7EDiWRlTekhs/edit)

**Which part of this task am I trying to get better at?** If the skill is evaluating an argument, asking AI to locate a weak inference leaves me the work of repairing it. If the skill is *spotting* weak inferences, the very same hint gives away the exercise.

## Where to start

Cynthia Bailey’s [free Stanford course](https://engineering.stanford.edu/news/learn-think-ai-stanford-opens-lectures-its-new-ai-course-everyone-free) is open to nonprogrammers. The autumn 2026 syllabus moves from AI basics, prompting and managing sources (1–3) through a guest panel, agents, control and costs (4–7) to learning and copyright (8–9). Three entry points for this research:

- **Building a second memory:** [Managing Sources](https://web.stanford.edu/class/archive/cs/cs193t/cs193t.1272/lectures/03-context/) and the [sources assignment](https://web.stanford.edu/class/archive/cs/cs193t/cs193t.1272/assignments/3-managing-sources/).
- **Testing an assistant:** [Control Your AI](https://web.stanford.edu/class/archive/cs/cs193t/cs193t.1272/lectures/06-control-ai/) and the [evals assignment](https://web.stanford.edu/class/archive/cs/cs193t/cs193t.1272/assignments/7-evals/).
- **Testing what I learned:** [Staying Sharp](https://web.stanford.edu/class/archive/cs/cs193t/cs193t.1272/lectures/08-learning/), recorded 17 November and published 9 December 2026. [Alejo’s post](https://x.com/ecommartinez/status/2133607312644309106) highlighted this session.

## Lecture 8: what the trainer leaves to you

Bailey compares AI to a personal trainer. A trainer can choose the exercise, watch technique and encourage another repetition. The trainee still has to lift the weight. Her advice to work harder applies when **learning is the goal**. Time spent struggling is not by itself evidence of progress.

Consider a practice exam. Reading a worked answer exercises comprehension. Solving an unfamiliar problem requires application. Designing a question that distinguishes two easily confused ideas requires deciding what matters. Asking AI for a complete practice exam may remove exactly that last opportunity. **Transfer** is what happens when you can use the idea in a different setting.

### Four practices to try

Approximate times follow the recording in the X post. The YouTube links start slightly early. Prompts are adaptations.

1. [33:50 — Surprise yourself](https://www.youtube.com/watch?v=RMt6D0oxBDg&t=2015s). Ask for a question you’re likely to answer confidently but incorrectly. Commit to an answer before seeing feedback. Which assumption failed?
2. [34:35 — Get a critique, not a rewrite](https://www.youtube.com/watch?v=RMt6D0oxBDg&t=2060s). Ask the model to point out the weakest part of your draft and stop. Revise it yourself.
3. [35:30 — Find the edge of your knowledge](https://www.youtube.com/watch?v=RMt6D0oxBDg&t=2115s). Have AI interview you one question at a time until you can no longer explain your reasoning. Start your next study session there.
4. [42:30 — Track dependence](https://www.youtube.com/watch?v=RMt6D0oxBDg&t=2535s). Log what you delegate. Periodically ask which skills you are losing and which you never started building. Pick one activity to keep doing yourself. An expert and a beginner may reasonably choose different boundaries.

## A change to our four-question PR experiment

Our [current proposal](samen-leren-met-ai.md#deelvraag--17-december-2026) lets AI draft the decision, rejected alternative and evidence. The junior supplies the question for the reviewer. **What if naming the rejected alternative is itself the skill we want to teach?**

Try this before showing the AI draft: *What other implementation would also pass these tests? When would a user notice the difference?* Let the junior answer. Then ask AI for a case that challenges their answer. Keep the final PR short.

On a later change, see whether the junior can find a plausible alternative and a distinguishing case unaided. This tests something [Shao et al.’s conversation study](2026-08-17_paper_shao-et-al_human-ai-collaboration-at-scale.md) could not observe: whether a teaching interaction changed what the person could do next.
