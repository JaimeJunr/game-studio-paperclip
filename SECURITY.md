# Security policy

## Reporting a vulnerability

Do not report a vulnerability in a public issue. Use GitHub's private
reporting:
**[Report a vulnerability](https://github.com/JaimeJunr/game-studio-paperclip/security/advisories/new)**.

Include what it affects, how to reproduce it and what an attacker could do.
Expect an answer within a week. Fixes go to `main` only.

## What is in scope

This package decides what agents run on your machine with nobody watching.
Paperclip's Claude adapter skips Claude Code's permission prompts, so the CCGS
hooks and deny rules in your game repository are the main guard. In scope:

- Generated instructions (`company/*/agents/*/AGENTS.md`, the kickoff task)
  that would lead an agent to bypass the CCGS hooks or deny rules, leak
  secrets, or act outside the game repository.
- Settings in `.paperclip.yaml` that widen what an agent can do beyond what
  the README describes.
- `scripts/sync.py` writing outside `company/`, `local/`, `UPSTREAM.lock` or
  the game's `project.yaml` (plus a temporary CCGS clone), or running any command
  other than `git clone` of CCGS and `git rev-parse HEAD` in that checkout.
- A secret committed to this repository.

## Out of scope, reported upstream

- CCGS hooks, skills, agents and deny rules:
  [Claude Code Game Studios security policy](https://github.com/Donchitos/Claude-Code-Game-Studios/security).
- The Paperclip app, its API, UI and adapters:
  [Paperclip security policy](https://github.com/paperclipai/paperclip/security).
- Claude and Claude Code themselves: [Anthropic](https://www.anthropic.com/security).
