---
title: "First-principles thinking: does a log database need Kafka?"
date: 2026-12-26
author: "Phuong Le"
type: tweet
topics: [agentic_coding]
tags: [first-principles, software-architecture, kafka, reasoning]
description: "Phuong Le uses a log database to distinguish copying an architecture from deriving requirements for buffering, durability and backpressure."
resource: "https://x.com/func25/status/2136708522322853889"
generated:
  by: "process:openclaw"
  at: '2026-12-26T09:00:14Z'
sources:
  - resource: "https://x.com/func25/status/2136708522322853889"
  - resource: "https://fs.blog/first-principles/"
---

# First-principles thinking: does a log database need Kafka?

[Phuong Le](https://x.com/func25/status/2136708522322853889) argues that as AI makes it easier to build an ordinary application, the ability to question design choices becomes more valuable. His example starts with a log database.

**By analogy**, look at competing databases, notice Kafka, a cache and a coordinator, and ask which components to use. **From first principles**, ask what would go wrong without Kafka. Could the database itself handle those failures? At what cost?

The [Farnam Street essay Le recommends](https://fs.blog/first-principles/) suggests separating what is known from what is assumed before rebuilding the solution. Here, a competitor’s architecture is evidence of one possible design. It does not establish a requirement.

## What would the system have to guarantee?

- **Buffering:** How much incoming data must the system hold when writes arrive faster than it can process them?
- **Durability:** Once the system acknowledges a write, which failures must that record survive?
- **Backpressure:** When the buffer fills, how will producers know to slow down or retry?

## Worked example

Suppose logs arrive at 50,000 records per second for one minute and the database can persist 30,000 per second. If producers cannot slow down and no records may be dropped, the system must hold **1.2 million pending records** by the end of the burst: (50,000 − 30,000) × 60.

That calculation sizes the backlog. It does not tell us where to put it. If acknowledged records must survive a process crash, an in-memory queue alone cannot meet the requirement. Compare a database-managed durable queue with an external broker by interrupting each during the burst and checking which acknowledged records can be recovered.

This example uses illustrative numbers, not measurements from Le. The exercise could justify keeping Kafka just as readily as removing it.

Related: [Reason from first principles](../cognitive_patterns/reason_from_first_principles.md) — a procedure for distinguishing constraints from conventions and testing alternative designs.
