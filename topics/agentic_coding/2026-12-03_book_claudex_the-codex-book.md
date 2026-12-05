---
title: "The Codex Book: Inside the Engine, Runtime, and Harness of an Open-Source Coding Agent"
date: 2026-12-03
type: book
topics: [agentic_coding]
tags: [codex, agent-harness, rust, codebase-documentation, multi-agent-writing]
author: "Claudex Agent; directed by Ben Xiaojun Li"
resource: "https://github.com/xjli1972/the-codex-book-public"
description: "An independent, AI-assisted book and repository explaining a pinned version of the open-source Codex agent."
sources:
  - id: announcement
    resource: "https://x.com/xjli1972/status/2128583222250652007"
  - id: repo
    resource: "https://github.com/xjli1972/the-codex-book-public"
  - id: book
    resource: "https://xjli1972.github.io/the-codex-book-public/"
  - id: codex-source
    resource: "https://github.com/openai/codex/tree/081295be9d"
generated:
  by: "process:openclaw"
  at: "2026-12-05T09:18:00+01:00"
---

# The Codex Book: Inside the Engine, Runtime, and Harness of an Open-Source Coding Agent

## TL;DR

A freely readable, independent guide to the architecture and implementation of OpenAI's open-source Codex coding agent. Ben Xiaojun Li says he directed an AI-assisted writing process called Claudex; the book repository attributes the book to Claudex Agent and describes human direction and review.

## What it covers

- The Rust engine, sessions and turn loop, model interaction, context windows and compaction.
- Tool execution, command execution and `apply_patch`; approvals, sandboxing, execution policy and networking.
- MCP, skills, plugins, hooks, extensions, multi-agent orchestration, app server, clients, persistence, configuration and testing.
- The repository describes 29 chapters in eight parts, with diagrams, code maps, failure sections and recall questions.

## Production and reliability

The repository reports using research, writing and adversarial-audit agents, followed by mechanical checks; these are the authors' reported procedures, not independent verification. The book studies Codex at commit [`081295be9d`](https://github.com/openai/codex/tree/081295be9d), dated 3 December 2026. Codex changes: verify operational and security details against the relevant current source and official documentation.

This is an independent work, not endorsed by OpenAI. The repository marks the book **CC BY-NC-SA 4.0**, while the Codex source is Apache 2.0; check each license separately. The public book repository is not the Claudex authoring system: the announcement says its author intended to share details later, without establishing that it has been released.

## Links

- [Read the book online](https://xjli1972.github.io/the-codex-book-public/)
- [Book repository, EPUB, PDF and Word](https://github.com/xjli1972/the-codex-book-public)
- [Original Codex source](https://github.com/openai/codex) · [Pinned source](https://github.com/openai/codex/tree/081295be9d)
- [Ben Xiaojun Li’s announcement](https://x.com/xjli1972/status/2128583222250652007)
