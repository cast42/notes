---
title: "Justin Skycak: working memory and learning"
date: 2026-12-23
author: "Justin Skycak"
type: tweet
topics: [learning]
tags: [working-memory, long-term-memory, retrieval-practice, transfer]
description: "What practice makes easier, what recall tests measure and why transfer needs a separate test."
resource: "https://x.com/justinskycak/status/2135844142622335308"
generated:
  by: "process:openclaw"
  at: '2026-12-24T10:42:28Z'
sources:
  - resource: "https://x.com/justinskycak/status/2135844142622335308"
  - resource: "https://pbs.twimg.com/media/HaCbPwUWEAA8djE.png?name=orig"
  - resource: "https://www.justinmath.com/cognitive-science-of-learning-how-the-brain-works/"
  - resource: "https://pubmed.ncbi.nlm.nih.gov/11515286/"
  - resource: "https://doi.org/10.1111/j.1467-9280.2006.01693.x"
  - resource: "https://www.sciencedirect.com/science/article/pii/0010028583900026"
  - resource: "https://x.com/fchollet/status/2135808649994129821"
---

# Justin Skycak: working memory and learning

[Skycak’s post](https://x.com/justinskycak/status/2135844142622335308) argues that practice makes familiar operations less demanding, leaving more working memory for the next step. His teaching advice is to order prerequisites carefully, break difficult tasks into manageable parts and have learners retrieve what they learned.

The [image transcript](#image-transcript) contains no references. Skycak’s longer chapter, [Cognitive Science of Learning: How the Brain Works](https://www.justinmath.com/cognitive-science-of-learning-how-the-brain-works/), includes a bibliography and discusses how prior knowledge changes what counts as a chunk.

## What the evidence supports

These are checks on the claims, not a bibliography supplied with the post.

- **Capacity.** [Nelson Cowan (2001)](https://pubmed.ncbi.nlm.nih.gov/11515286/) reviewed experiments that limited rehearsal and regrouping. Roughly four chunks is a useful estimate under those conditions. It does not establish a universal 20-second expiry time or imply that retrieving familiar material costs no attention.
- **Retention.** [Henry Roediger and Jeffrey Karpicke (2006)](https://doi.org/10.1111/j.1467-9280.2006.01693.x) had students study prose passages. Repeated study beat recall practice on a test five minutes later. Recall practice won after two days and a week. That supports practising retrieval for lasting recall, but contradicts the suggestion that rereading does nothing. The experiment measured recall, not physical changes to neurons after each attempt.
- **Transfer.** [Mary Gick and Keith Holyoak (1983)](https://www.sciencedirect.com/science/article/pii/0010028583900026) asked participants to describe similarities between two stories. Participants often extracted a general principle. How well they expressed it predicted whether they could apply it to a new problem. This is a different test from recalling either story.

Skycak includes generalisability among the goals of learning. His three teaching steps leave a practical question open: **when do learners practise deciding which rule applies?** After practising the parts, compare two cases that look different but share a solution. Then introduce a lookalike where that solution fails.

See [François Chollet on abstraction](2026-12-23_tweet_francois-chollet_why-abstractions-matter.md) for a worked example and a test for AI systems, and [How to learn faster](2026-12-14_tweet_sauryalogs_how-to-learn-faster.md) for the delayed-recall experiment.

## Image transcript

[Original image](https://pbs.twimg.com/media/HaCbPwUWEAA8djE.png?name=orig) by Justin Skycak. Paragraphs and wording preserved; line wrapping normalised.

> The greatest breakthrough in the science of learning over the last century was characterizing the mechanics of learning in the brain. Learning is all about the interplay between working memory (WM) and long-term memory (LTM). If you understand that, then you can actually derive – from first principles – the methods of effective learning.
>
> The goal of learning is to increase the quantity, depth, retrievability, and generalizability of concepts and skills in your long-term memory (LTM). At a physical level, that amounts to creating strategic connections between neurons so that the brain can more easily, quickly, accurately, and reliably activate more intricate patterns of neurons. This process is known as consolidation.
>
> Now, here’s the catch: before information can be consolidated into LTM, it has to pass through working memory (WM), which has severely limited capacity. The brain’s working memory capacity (WMC) represents the degree to which it can focus activation on relevant neural patterns and persistently maintain their simultaneous activation, a process known as rehearsal.
>
> Most people can only hold about 4 chunks of coherently grouped items simultaneously in WM, and only for about 20 seconds. And that assumes they aren’t needing to perform any mental manipulation of those items – if they do, then fewer items can be held due to competition for limited processing resources. (Note: this is an emergent behavior of a more complicated underlying mechanism – the actual WM limitation is not a fixed number of storage units, but rather, the ability to sustain activity in relevant neural networks while suppressing interference from irrelevant activity.)
>
> Limited capacity makes WMC a bottleneck in the transfer of information into LTM. When the cognitive load of a learning task exceeds your WMC, you experience cognitive overload and are not able to complete the task. Even if you do not experience full overload, a heavy load will decrease your performance and slow down your learning in a way that is NOT a desirable difficulty.
>
> However, once you learn a task to a sufficient level of performance, the impact of WMC on your task performance is diminished because the information processing that’s required to perform the task has been transferred into long-term memory, where it can be recalled by WM without increasing the actual load placed on WM.
>
> So, for each concept or skill that you want to learn:
>
> 1. it needs to be introduced after the prerequisites have been learned (so that the prerequisite knowledge can be pulled from long-term memory without taxing WM),
> 2. it needs to be broken down into bite-sized pieces small enough that no piece overloads your WM, and
> 3. you need to get enough practice to achieve mastery on each piece (and that amount of practice may vary depending on the particular learning task).
>
> Of course, even if you do all of the above perfectly, you still have to deal with forgetting. The representations in LTM gradually, over time, decay and become harder to retrieve if they are not used. This results in forgetting.
>
> The solution to forgetting is review – and not just passively re-ingesting information, but actively retrieving it, unassisted, from LTM. Each time you successfully actively retrieve fuzzy information from LTM, you physically refresh and deepen the corresponding neural representation in your brain. But that doesn’t happen if you just passively re-ingest the information through your senses instead of actively retrieving it from LTM.
>
> Justin Skycak
