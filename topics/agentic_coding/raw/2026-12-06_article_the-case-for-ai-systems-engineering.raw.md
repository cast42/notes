---
type: "article"
source_url: "https://lspace.beehiiv.com/p/aisys"
canonical_url: "https://lspace.beehiiv.com/p/aisys"
title: "The Case for AI Systems Engineering"
author: "Shawn Wang (swyx)"
created_at: "2026-12-06"
date: "2026-12-06"
topics: ["agentic_coding"]
tags: []
resource: "https://lspace.beehiiv.com/p/aisys"
generated: {"by": "process:note-ingest", "at": "2026-12-07T06:29:51+00:00"}
sources: [{"id": "original", "resource": "https://lspace.beehiiv.com/p/aisys"}]
content_hash: "1df6c9025decc07b288e3e74a08db14dd0cf8a4ee54dba6ad83c9d8543ad3837"
extracted_at: "2026-12-07T06:29:51+00:00"
extractor: "jina-reader"
---

# Raw content

Source: https://lspace.beehiiv.com/p/aisys


Title: The Case for AI Systems Engineering

URL Source: https://lspace.beehiiv.com/p/aisys

Published Time: 2026-12-06T21:52:58.577Z

Markdown Content:
*   Software engineering is [solved](https://www.youtube.com/watch?v=kspZP5BgkEU&utm_campaign=lsbeehiiv&utm_medium=ainews&utm_source=latent.space)! Or it’s [not](https://x.com/swyx/status/2125371136943022423?utm_campaign=lsbeehiiv&utm_medium=ainews&utm_source=latent.space)!

*   Try my skill! It’ll change your life!

*   Here’s our new personal agent! It’s done with taste!

*   Introducing our {NEW_MODEL}! The numbers went up!

A lot of social-media-driven hyperbole seeking adoption and validation, that nevertheless tracks real progress. At the same time, as [Satya noted in our pod](https://latent.space/p/satya-2026/?utm_campaign=lsbeehiiv&utm_medium=ainews&utm_source=latent.space), **where is the impact?**

**If you’re so much more productive, why isn’t it showing up?**

Great for them, but for the broader world, **CFOs can’t show ROI on exploding AI spend**, and Goldman Sachs and the Federal Reserve estimate [AI lifting GDP by just 0.1%](https://www.gspublishing.com/content/research/en/reports/2026/08/11/6b2c5efe-d675-4fa8-be17-f6fb52ab74d6.html?utm_campaign=lsbeehiiv&utm_medium=ainews&utm_source=latent.space) in 2026.

The common answer is some kind of hot [poteto](https://www.youtube.com/watch?v=O_zcc6Xl12g&utm_campaign=lsbeehiiv&utm_medium=ainews&utm_source=latent.space) blame game — “everyone is a [product engineer](https://www.youtube.com/watch?v=_fHTqOs5wQA&utm_campaign=lsbeehiiv&utm_medium=ainews&utm_source=latent.space) now”, or [taste](https://latent.space/p/figma/?utm_campaign=lsbeehiiv&utm_medium=ainews&utm_source=latent.space) is the bottleneck, [understanding](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=11s&utm_campaign=lsbeehiiv&utm_medium=ainews&utm_source=latent.space) is the bottleneck, or [ambition](https://www.youtube.com/watch?v=bFcob2p6u3A&utm_campaign=lsbeehiiv&utm_medium=ainews&utm_source=latent.space) is the bottleneck, or, if you’re feeling particularly spicy, “[LLMs and RLHF were a mistake](https://latent.space/p/jev/?utm_campaign=lsbeehiiv&utm_medium=ainews&utm_source=latent.space)”. It’s vibes based, which is authentic and truthful, but anecdotal, unscientific, and unserious. I would consider our field a failure if the only thing we do at AIEs is point fingers at {strawman of the day}.

## The Four Bounds

Real “engineers” and “architects” think that what we do is sloppy by comparison. You need only look at [some awesome engineering stories](https://github.com/swyxio/swyxdotio/issues/651?utm_campaign=lsbeehiiv&utm_medium=ainews&utm_source=latent.space) to remind yourself what the best engineering does: identify and break through constraints.

Per [Amdahl’s Law](https://en.wikipedia.org/wiki/Amdahl%27s_law?utm_campaign=lsbeehiiv&utm_medium=ainews&utm_source=latent.space), whatever you are currently bottlenecked by is the thing that actually limits how well you can scale and grow. In classic software engineering, you typically pendulum between two “bounds” - at any given point in time you are either [CPU bound](https://en.wikipedia.org/wiki/CPU-bound?utm_campaign=lsbeehiiv&utm_medium=ainews&utm_source=latent.space) (processing within your system) or [I/O bound](https://en.wikipedia.org/wiki/I/O_bound?utm_campaign=lsbeehiiv&utm_medium=ainews&utm_source=latent.space) (waiting for data transfer in/out of your system). I find a system of “**bounds**” a useful simple mental model for quickly identifying what is holding you back.

![Image 1](https://media.beehiiv.com/cdn-cgi/image/fit=scale-down,quality=80,format=auto,onerror=redirect/uploads/asset/file/d371f672-a7d9-45f1-995c-b893322d8e52/image.png?t=1796589015)

For AI Engineering, I focused on the question “when I feel that I can’t use AI to do something today, what is the reason?” I sketched out four bounds:

*   **Intelligence-bound**: Models not smart enough to do a task, regardless of budget. “_Even if I gave it everything it needed, could it figure it out_?”

    *   A subset of this is open-model-intelligence, which is important for the many customers for whom this is non-negotiable or very very strategic, like [agent labs](https://latent.space/p/agent-labs/?utm_campaign=lsbeehiiv&utm_medium=ainews&utm_source=latent.space)

*   **Efficiency-bound**: It is too expensive to do a task within a realistic budget

    *   Cost can be time OR money (single agent: task cost, multi agent: tokens)

    *   **Model routing** and **posttraining** open models are a very

    *   I considered introducing a “**reliability-bound**” - aka “I don’t use AI because it is not reliable enough” - but this also reduces to an efficiency problem - often you can throw more agents at a problem to increase reliability, which increases cost, and then you can eval/posttrain to make more efficient.

*   **Context-bound**: agent isn’t given what it needs to do a task under any budget

    *   Org-wide: RAG, knowledge graph, context layer

    *   Personal: Memory, Continual Learning

*   **Throughput-bound**: agent isn’t given enough compute/infra to do ALL tasks within a realistic budget

    *   If running owned models, this is often a GPU-bound, if using closed models, then you are rate-limit-bound

    *   But also [memory](https://latent.space/p/valuemule/?utm_campaign=lsbeehiiv&utm_medium=ainews&utm_source=latent.space) and CPU sandboxing are infra bounds

    *   Usually a multitenant issue, but also burstiness is useful

In theory if your agent isn’t doing what you want, AI Engineers should be able to track it down to one of these, and use the standard toolkit of solutions to problem solve; or make new solutions.

These are four constraints, so I originally called this my “AI Theory of Constraints”… until I researched the real Theory of Constraints.

## Theory of Constraints applied to AI

1.   _**Identify**_ the system's constraint(s).

2.   Decide how to _**exploit**_ the system's constraint(s).

3.   _**Subordinate**_ everything else to the above decision.

4.   _**Elevate**_ the system's constraint(s).

He illustrates his concepts through a fictional factory robot automation story, but his [Drum-Buffer-Rope](https://www.allaboutlean.com/drum-buffer-rope/?utm_campaign=lsbeehiiv&utm_medium=ainews&utm_source=latent.space) story echoes a lot of things that we have heard from larger software factories like [Uber’s merge queue problem](https://www.youtube.com/watch?v=hX140a5klW0&t=11s&pp=0gcJCagIAYcqIYzv&utm_campaign=lsbeehiiv&utm_medium=ainews&utm_source=latent.space) and our popular Code Review piece:

The other useful thing that**Goldratt**points out is that most constraints in real life aren't physical “[speed of light](https://latent.space/p/nvidia-brev-dynamo/?utm_campaign=lsbeehiiv&utm_medium=ainews&utm_source=latent.space)” type constraints — they're _policy_ (org charts, batching rules, rituals, role handoffs) constraints, which is often why our engineering advice often veers nontechnical/sociotechnical.

Most people think about underutilization problems when it comes to Theory of Constraints, and bottleneck theory does apply there, but there are subtle OVER-utilization problems that create underutilization problems:

*   **[Little’s Law](https://en.wikipedia.org/wiki/Little%27s_law?utm_campaign=lsbeehiiv&utm_medium=ainews&utm_source=latent.space)****:** If throughput is capped at the bottleneck and AI floods WIP (PRs, prototypes, branches), cycle time doesn’t shrink — it explodes.

*   **[Kingman’s Formula](https://en.wikipedia.org/wiki/Kingman%27s_formula?utm_campaign=lsbeehiiv&utm_medium=ainews&utm_source=latent.space)**shows that cycle time grows **non-linearly** as utilization approaches 100%, _multiplied by variance_… the exact thing that LLMs give us, particularly on longer and longer horizon tasks.

*   **[Russell Ackoff](https://systemsthinkingalliance.org/challenge-assumptions-ackoffs-dissolve-problems/?utm_campaign=lsbeehiiv&utm_medium=ainews&utm_source=latent.space)** distinguished _solving_ a problem inside the existing system from **dissolving** it by redesigning the system so the constraint ceases to exist. (_"The righter we do the wrong thing, the wronger we become."_)

Elon applies ToC’s out of order, but roughly in the 5 steps:

and a humans-management version of this is Andy Grove’s High Output Management:

## Systems Thinking applied to AI Engineering

While Theory of Constraints introduced basic examples of [Buffers](https://en.wikipedia.org/wiki/Theory_of_constraints?utm_campaign=lsbeehiiv&utm_medium=ainews&utm_source=latent.space#Buffers) and [Feedback](https://en.wikipedia.org/wiki/Theory_of_constraints?utm_campaign=lsbeehiiv&utm_medium=ainews&utm_source=latent.space#Operations), the more modern, “world model” version of Theory of Constraints is called [Systems Thinking](https://en.wikipedia.org/wiki/Systems_thinking?utm_campaign=lsbeehiiv&utm_medium=ainews&utm_source=latent.space), a field often credited to **Donella Meadows**, who first wrote [Thinking in Systems](https://en.wikipedia.org/wiki/Thinking_In_Systems%3A_A_Primer?utm_campaign=lsbeehiiv&utm_medium=ainews&utm_source=latent.space), the most famous of which are her [Twelve Leverage Points](https://donellameadows.org/archives/leverage-points-places-to-intervene-in-a-system/?utm_campaign=lsbeehiiv&utm_medium=ainews&utm_source=latent.space):

![Image 2](https://media.beehiiv.com/cdn-cgi/image/fit=scale-down,quality=80,format=auto,onerror=redirect/uploads/asset/file/3ddf8204-32a2-449d-ac98-18f26f681622/image.png?t=1796592015)

### PLACES TO INTERVENE IN A SYSTEM

(in increasing order of effectiveness)

12. Constants, parameters, numbers (such as subsidies, taxes, standards).  
11. The sizes of buffers and other stabilizing stocks, relative to their flows.  
10. The structure of material stocks and flows (such as transport networks, population age structures).  
9. The lengths of delays, relative to the rate of system change.  
8. The strength of negative feedback loops, relative to the impacts they are trying to correct against.  
7. The gain around driving positive feedback loops.  
6. The structure of information flows (who does and does not have access to information).  
5. The rules of the system (such as incentives, punishments, constraints).  
4. The power to add, change, evolve, or self-organize system structure.  
3. The goals of the system.  
2. The mindset or paradigm out of which the system — its goals, structure, rules, delays, parameters — arises.  
1. The power to transcend paradigms.

With basic concepts of **parameters, stocks, delays, flows, feedback,**and so forth laid out:

![Image 3](https://media.beehiiv.com/cdn-cgi/image/fit=scale-down,quality=80,format=auto,onerror=redirect/uploads/asset/file/0257b42a-87a2-46aa-80f8-8f9583cf7db2/State-of-the-System-Diagram_Leverage-Points-300x167.png?t=1796592287)

Which have been later grouped by four main groups:

![Image 4](https://media.beehiiv.com/cdn-cgi/image/fit=scale-down,quality=80,format=auto,onerror=redirect/uploads/asset/file/a18e0233-7fb5-4a30-8cc4-5d3c52859041/image.png?t=1796592214)

These points bear a closer reading than we can afford in this post, but the basic idea is that spending your time at a lower point of leverage (eg, tweaking reasoning efforts, or skills, or harnesses) can be far lower ROI than tweaking higher steps like:

*   **Missing Information Flows and Feedback Loops**(items 6-8): Meadows’ most famous anecdote: identical Dutch homes used 30% less electricity simply because the electric meter was mounted in the front hallway instead of the dark basement. No rules changed, no prices changed — just putting feedback right where the decision happens.

    *   In other words, **giving agents, or humans, access to their own performance/production/build/token efficiency logs** is often effective enough to have them improve themselves

In the way that AI Engineer was first conceived as a complement to the ML Engineer in 2023, I am now also pitching **AI Systems Engineering** in contrast to ML Systems Engineering. If [MLSys](https://mlsys.org/?utm_campaign=lsbeehiiv&utm_medium=ainews&utm_source=latent.space) is successful as the name for a conference and [community](https://mlsys.stanford.edu/?utm_campaign=lsbeehiiv&utm_medium=ainews&utm_source=latent.space) for very technical model-level engineering concepts — then perhaps AI Systems Engineering applies systems thinking and process engineering concepts to the design and management of AI Engineering systems itself. My hope is that this kicks off discussions in a positive direction toward more useful frameworks for objective engineering, and away from "just vibes”.
