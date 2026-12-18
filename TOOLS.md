# TOOLS.md — Local operational notes

## Local environment
- Shell: fish (as recorded in workspace instructions).

## OpenClaw / Codex
- After OpenClaw updates, reauthenticate OpenAI Codex with `openclaw configure --section model`.

## Raindrop.io
- Use Raindrop for bookmark search and triage.

## summarize (@steipete/summarize)
- Run with `npx -y @steipete/summarize "<URL>" --length medium --plain`; supports YouTube and PDF URLs.
- If an X/Twitter fetch fails, capture the post text with Browser Relay, then run `cat note.txt | npx -y @steipete/summarize - --length short --plain`.

## Git / GitHub SSH
- Host-specific operational details were previously recorded but were not available in the workspace instructions used to restore this file.
