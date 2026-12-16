# Game Studio for Paperclip

**Run [Claude Code Game Studios](https://github.com/Donchitos/Claude-Code-Game-Studios)
as a company in [Paperclip](https://github.com/paperclipai/paperclip).** This repo
is a Paperclip company package: the 49 roles of Claude Code Game Studios (CCGS)
as Paperclip agents, in a studio org chart, each working inside your game
repository.

[Português](README.pt-BR.md)

## How the pieces fit

Nothing is forked. Each project stays what it is and updates on its own:

| Piece | What it is | Where it lives |
|---|---|---|
| Paperclip | The app that runs the company: org chart, tasks, budgets, approvals | Installed with `npx paperclipai` |
| CCGS | The game project template: 49 agents, skills, hooks, deny rules | Your game repository, made from the template |
| This repo | The company package that connects them | `company/`, imported into Paperclip |

Paperclip wakes an agent for a task and runs Claude Code in your game
repository. Claude Code loads CCGS from that folder, so the agent gets its role
file, the CCGS subagents and skills, and the CCGS hooks and deny rules.

```
Paperclip task ──▶ agent "lead-programmer" (claude_local adapter)
                     └─ claude, cwd = your game repo
                          ├─ .claude/agents/lead-programmer.md  (its role)
                          ├─ 49 CCGS subagents, CCGS skills
                          └─ CCGS hooks and deny rules
```

## Quick start

Needs Node.js 24.11+, Python 3.9+, Git and Claude Code signed in.

1. **Make a game repository from the CCGS template:**

   ```bash
   gh repo create my-game --template Donchitos/Claude-Code-Game-Studios --private --clone
   ```

2. **Start Paperclip** ([quickstart](https://docs.paperclip.ing/guides/getting-started/five-minute-path/)):

   ```bash
   npx paperclipai@latest onboard --yes
   ```

3. **Build the package for your machine.** Paperclip does not carry a working
   directory inside a shared package, so this writes `local/company` with your
   game's absolute path in every agent:

   ```bash
   git clone https://github.com/JaimeJunr/game-studio-paperclip.git
   cd game-studio-paperclip
   python3 scripts/sync.py --local --cwd "$HOME/path/to/my-game"
   ```

4. **Import it.** Start with the six-role starter team and add roles later:

   ```bash
   npx paperclipai company import ./local/company --target new \
     --agents producer,creative-director,technical-director,game-designer,lead-programmer,qa-lead \
     --dry-run
   ```

   Run it again without `--dry-run` to apply. Imported agents land paused:
   resume them in Paperclip, then give the Producer its first task.

You can also import straight from GitHub with
`npx paperclipai company import JaimeJunr/game-studio-paperclip/company`, and
then set each agent's working directory in the Paperclip UI.

## Rules this package adds

CCGS is built for one person in one Claude Code session. Paperclip runs agents
with nobody watching. Every agent's instructions add four rules:

- **No live user.** Where a CCGS role asks the user, the agent posts the
  question on its task with options and a recommendation, sets the task to
  `blocked` and stops.
- **Tasks vs documents.** Paperclip tasks decide who does what and when. The
  game's design documents, ADRs and stories stay the source of truth for what
  the game is.
- **Delegation.** Work owned by another role goes to that role as a Paperclip
  task. CCGS subagents are for quick consults inside one task.
- **Safety rules stay on.** CCGS hooks and deny rules are the studio's rules;
  an agent reports a refusal and never routes around it.

## Cost

Paperclip's Claude adapter defaults to Opus, and CCGS pins Opus or Sonnet on 19
of its subagents. This package sets models explicitly (`stack.json` →
`models`):

- Producer, Creative Director and Technical Director: `claude-sonnet-5-5`.
- Every other agent: `claude-haiku-5-5`.
- Every subagent an agent calls: `claude-haiku-5-5`, through
  `CLAUDE_CODE_SUBAGENT_MODEL` with `CLAUDE_CODE_SUBAGENT_MODEL_FORCE=1`
  (Claude Code 2.1.257+), which overrides the CCGS frontmatter.

Set budgets per agent in Paperclip before you resume the agents.

## What has been tested

On 2026-12-02, with Paperclip 2026.1117.0 and Claude Code 2.1.332, a
hand-made package with three agents was imported and one agent ran a
diagnostic task on Haiku in a fresh CCGS checkout (53 s):

- It ran in the game folder and found its CCGS role file.
- It saw the 49 CCGS agents as subagents and the CCGS `prototype` and `start` skills.
- The CCGS deny rules held: `git reset --hard` was refused even though the
  adapter skips permission prompts by default.

On 2026-12-03, with Paperclip 2026.1202.0, the package this repo generates was
imported (dry run of all 49 agents with no warnings, then the six-role starter
team) and the Lead Programmer ran a task on Haiku (26 s):

- The org chart, models, working directory and environment came through as
  generated: directors on Sonnet, the rest on Haiku.
- The CCGS `creative-director` subagent, which CCGS pins to Opus, ran on
  `claude-haiku-5-5`: the forced subagent model works under Paperclip.
- CCGS hooks ran: they wrote `production/session-logs/agent-audit.log` and
  `session-cost.md` in the game repository.

On 2026-12-16, with Paperclip 2026.1202.0, the six-role starter team planned
an original open-world game in a fresh CCGS repository. One task went to the
Producer; it split the work into five Paperclip tasks, one per role, and each
role wrote its one-page document (brief, core loop, tech plan, prototype scope,
QA plan) before the Producer wrote the summary. Nine runs, about four minutes
of work, no human input. That run also found that Paperclip's default ACP
engine bundles Claude Code 2.1.257, which refuses `claude-sonnet-5-5`, so every
agent now uses `engine: cli` (your installed Claude Code).

**Not yet shown:** a real game built this way.

Known issue: Paperclip's embedded PostgreSQL needs `libicuuc.so.60`, which
some current Linux distributions lack. Run PostgreSQL yourself and set
`DATABASE_URL` if `onboard` reports that the cluster failed to start.

## Keeping up with upstream

`stack.json` is the source of truth. `scripts/sync.py` reads the CCGS agent
list at `upstream.ref`, fails if an agent is missing from `org` (so a new CCGS
role gets a place in the org chart on purpose) and regenerates `company/` and
`UPSTREAM.lock`. A weekly workflow opens a pull request with the result.

```bash
python3 scripts/sync.py            # rebuild from upstream
python3 scripts/sync.py --check    # validate company/, change nothing
python3 -m unittest discover -s tests
git config core.hooksPath .githooks
```

## License

MIT. CCGS and Paperclip are MIT too; see [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).
This package copies no CCGS or Paperclip files: it names CCGS roles and reads
their one-line descriptions.
