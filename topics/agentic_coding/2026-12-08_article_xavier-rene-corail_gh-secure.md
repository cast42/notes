---
title: "gh secure: preview security settings for a public GitHub repository"
date: 2026-12-08
type: article
author: "Xavier René-Corail"
topics: [agentic_coding]
tags: [github, security, branch-protection, dependabot, codeql]
description: "How to preview the GitHub Security Lab extension’s proposed changes and check their impact on direct pushes and automation."
resource: "https://blog.github.com/security/secure-your-repository-in-two-minutes-gh-secure/"
generated:
  by: "process:openclaw"
  at: '2026-12-24T13:34:22Z'
sources:
  - resource: "https://blog.github.com/security/secure-your-repository-in-two-minutes-gh-secure/"
  - resource: "https://github.com/GitHubSecurityLab/gh-secure"
---

# gh secure: preview security settings for a public GitHub repository

[Xavier René-Corail’s GitHub Blog article](https://blog.github.com/security/secure-your-repository-in-two-minutes-gh-secure/) introduces a GitHub CLI extension that checks repository settings and offers to enable missing protections. The two-minute claim concerns configuration. Reviewing findings and fixing vulnerabilities remain separate work.

## Preview before applying

With the GitHub CLI authenticated, install the extension once. From the intended repository, inspect what it would change:

```sh
gh extension install GitHubSecurityLab/gh-secure
gh secure --yes --dry-run
```

The first command installs software locally. The second previews repository changes. **Removing `--dry-run` leaves `--yes` in effect**, so selected changes can be applied without confirmation. Use `gh secure` for interactive configuration. The [extension documentation](https://github.com/GitHubSecurityLab/gh-secure) describes permissions, organisation policies and the explicit `--repo OWNER/REPO` option.

## Five protections in the article

- **Branch protection** can require reviewed pull requests. Check existing rulesets and identify any automation that pushes directly to the default branch before imposing that requirement.
- **Private vulnerability reporting** lets researchers contact maintainers confidentially rather than publish an issue.
- **Secret scanning and push protection** can detect exposed credentials in history and block supported secrets in new pushes. Revoke or rotate exposed credentials even if the commit is removed.
- **Dependabot** flags known vulnerable dependencies and can propose fixes through pull requests. Someone still needs to test, merge and deploy them.
- **CodeQL** analyses supported code for potential vulnerabilities. Maintainers must assess the alerts.

For an automated contributor, decide who will review and merge its pull requests before switching from direct pushes. See [AI in the software development lifecycle](2026-11-04_tweet_pamela-fox_ai-in-the-sdlc.md).
