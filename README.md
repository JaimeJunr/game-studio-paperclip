<h1 align="center">Game Studio for Paperclip</h1>

<p align="center">
  Run <a href="https://github.com/Donchitos/Claude-Code-Game-Studios">Claude Code Game Studios</a>
  as a company in <a href="https://github.com/paperclipai/paperclip">Paperclip</a>,
  and watch it work from a web dashboard.
</p>

<p align="center">
  <a href="#quick-start"><strong>Quick start</strong></a> &middot;
  <a href="#two-installs-light-and-studio"><strong>Light and Studio</strong></a> &middot;
  <a href="#what-has-been-tested"><strong>What has been tested</strong></a> &middot;
  <a href="README.pt-BR.md"><strong>Português</strong></a>
</p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-blue.svg" alt="MIT License"></a>
  <a href="https://github.com/JaimeJunr/game-studio-paperclip/actions/workflows/validate.yml"><img src="https://github.com/JaimeJunr/game-studio-paperclip/actions/workflows/validate.yml/badge.svg" alt="validate"></a>
  <a href="https://github.com/paperclipai/paperclip"><img src="https://img.shields.io/badge/tested%20on-Paperclip%202026.1202-555" alt="Tested on Paperclip 2026.1202"></a>
  <a href="https://code.claude.com/docs"><img src="https://img.shields.io/badge/built%20for-Claude%20Code-f5f5f5?logo=anthropic" alt="Built for Claude Code"></a>
</p>

The roles of Claude Code Game Studios (CCGS) become Paperclip agents in a studio
org chart. Each agent runs Claude Code inside your game repository; you follow
and steer the work in the Paperclip UI.

![Paperclip dashboard of a test studio after the agents planned a game](docs/img/ui-dashboard.png)

## What you see in the Paperclip UI

CCGS alone runs in one Claude Code session, and you read the terminal. Under
Paperclip the studio runs on its own and the UI is where you work with it. The
screenshots come from a test run on 2026-12-16, where the six-role studio
planned an original open-world game from one task.

| Screen | What it shows |
|---|---|
| **Dashboard** (above) | Which agent is on which task, tasks in progress or blocked, spend, approvals waiting for you |
| **Tasks** | The work as a tree: here the Producer split one task into five, one per role |
| **Task page** | Each agent's report, the subtasks it created, and questions it asks you, answered in a form |
| **Agents** | Every role with its model and status; pause, resume or retest one |
| **Costs** | Tokens and runs per agent, model and project, plus monthly budgets |

<table>
<tr>
<td><img src="docs/img/ui-tasks.png" alt="Task tree: one planning task split into five subtasks, all done"></td>
<td><img src="docs/img/ui-task.png" alt="Task page with the Producer's reports and the subtasks it created"></td>
</tr>
<tr>
<td><img src="docs/img/ui-kickoff-question.png" alt="The Producer asks the board for the game idea in a question form"></td>
<td><img src="docs/img/ui-costs.png" alt="Costs screen with tokens per agent"></td>
</tr>
</table>

You talk to the studio through tasks: create one with **New task**, assign it to
a role, and read the result on the task page. When an agent needs a decision, it
asks on the task and stops; you answer in the UI and it continues.

## This is for you if

- You like CCGS but don't want to sit in one terminal answering every question.
- You want several roles working at once, handing work to each other, while you
  check in from a browser.
- You want to see what each role costs, and cap it.
- You are fine with agents deciding small things on their own and logging why.

If you want to approve every step yourself, use CCGS on its own: its default
workflow asks you before every decision and every file it writes.

## What each project brings

**Paperclip** runs the company: tasks, the org chart, budgets, approvals,
routines and the UI. Its four pillars, from the Paperclip README:

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/paperclipai/paperclip/1ec33ffd8b597f7e36aac3e2fbb4665b8c42dc3c/doc/assets/four-pillars-dark.png">
  <img src="https://raw.githubusercontent.com/paperclipai/paperclip/1ec33ffd8b597f7e36aac3e2fbb4665b8c42dc3c/doc/assets/four-pillars-light.png" alt="The four pillars of Paperclip: task manager, org chart, agent training, agentic OS (diagram from the Paperclip project, MIT)">
</picture>

**CCGS** knows how a game gets made: 49 studio roles, 78 skills that cover each
phase (brief, design documents, architecture, stories, sprints, QA, release),
engine specialists for Godot, Unity and Unreal, and hooks and deny rules that
keep agents from destructive commands.

**This package** turns the CCGS roles into Paperclip agents, sets their models
and working folder, and adds the rules an agent needs when nobody is watching.

## Two installs: Light and Studio

| | Light | Studio |
|---|---|---|
| Agents | 6: Producer, Creative Director, Technical Director, Game Designer, Lead Programmer, QA Lead | All 49 CCGS roles |
| CCGS workflow (`modes.rigor`) | `minimal`: one-page brief, stories, build | `full`: design documents, architecture, epics, sprints |
| Use it to | Try a game idea cheaply | Make a real game |

Both packages live in `company/light/` and `company/studio/`, and both:

- set CCGS `modes.automation: autonomous` in your game's `project.yaml`, so most
  CCGS skills decide and log to `production/session-logs/decision-log.md` instead
  of stopping to ask a human nobody is watching. Some questions still wait for
  you on the task: scope changes, file deletions and schema changes, and every
  decision in `/setup-engine`, `/gate-check`, `/hotfix` and `/day-one-patch`,
  which CCGS always keeps collaborative;
- start with one task, **Kick off the studio**, assigned to the Producer.

Start with Light. To move to Studio later, import the Studio package as a new
company on the same game repository and set `modes.rigor: full` in its
`project.yaml` (sync.py never overwrites an existing `modes:` block).

## Quick start

Needs Node.js 24.11+, Python 3.9+, Git and Claude Code signed in.

1. **Make a game repository from the CCGS template:**

   ```bash
   gh repo create my-game --template Donchitos/Claude-Code-Game-Studios --private --clone
   ```

2. **Start Paperclip** ([quickstart](https://docs.paperclip.ing/guides/getting-started/five-minute-path/)).
   It opens the UI at http://127.0.0.1:3100:

   ```bash
   npx paperclipai@latest onboard --yes
   ```

3. **Build the package for your machine.** A shared package cannot carry your
   game's path, so this writes `local/light` with it in every agent, and sets the
   CCGS modes in your game's `project.yaml` (left alone if it already has a
   `modes:` block):

   ```bash
   git clone https://github.com/JaimeJunr/game-studio-paperclip.git
   cd game-studio-paperclip
   python3 scripts/sync.py --local --preset light --cwd "$HOME/path/to/my-game"
   ```

4. **Import it:**

   ```bash
   npx paperclipai company import ./local/light --target new --dry-run
   npx paperclipai company import ./local/light --target new --yes
   ```

5. **Start the studio in the UI.** Imported agents land paused and the kickoff
   task lands in the backlog, so nothing runs until you say so:
   - On **Agents**, resume each agent. Paperclip first tests that each one can
     run; if a test fails, open the agent and choose **Retry now**.
   - On **Tasks**, open **Kick off the studio** and set its status to **Todo**.
     The Producer reads the repository, writes `production/studio-status.md`
     and, on a fresh game, asks you for the game idea on the task.

## How the pieces fit

Nothing is forked. Each project stays what it is and updates on its own:

| Piece | What it is | Where it lives |
|---|---|---|
| Paperclip | The app that runs the company: UI, org chart, tasks, budgets, approvals | Installed with `npx paperclipai` |
| CCGS | The game project template: 49 agents, skills, hooks, deny rules | Your game repository, made from the template |
| This repo | The company packages that connect them | `company/light/`, `company/studio/` |

Paperclip wakes an agent for a task and runs Claude Code in your game
repository. Claude Code loads CCGS from that folder, so the agent gets its role
file, the CCGS subagents and skills, and the CCGS hooks and deny rules.

```
Paperclip task ──▶ agent "lead-programmer" (claude_local adapter, engine cli)
                     └─ claude, cwd = your game repo
                          ├─ .claude/agents/lead-programmer.md  (its role)
                          ├─ CCGS subagents and skills
                          └─ CCGS hooks and deny rules
```

## Rules this package adds

CCGS is built for one person in one Claude Code session. Paperclip runs agents
with nobody watching. Every agent's instructions add four rules:

- **No live user.** Where a CCGS role asks the user, the agent asks on its task
  with options and a recommendation, and stops until the board answers.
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

Every agent uses `engine: cli`, your installed Claude Code. Paperclip's default
engine bundles Claude Code 2.1.257, which refuses `claude-sonnet-5-5`.

Set budgets per agent on the **Costs** screen before you resume the agents.

## What has been tested

All runs used Claude Code 2.1.332.

- **2026-12-02, Paperclip 2026.1117.0.** A hand-made three-agent package: one
  agent ran in a fresh CCGS checkout, found its role file, saw the CCGS
  subagents and skills, and the CCGS deny rules refused `git reset --hard`
  even though the adapter skips permission prompts.
- **2026-12-03, Paperclip 2026.1202.0.** The generated package imported with no
  warnings. The org chart, models, working directory and environment came
  through; a CCGS subagent pinned to Opus ran on `claude-haiku-5-5`; CCGS hooks
  wrote `production/session-logs/`.
- **2026-12-16, Paperclip 2026.1202.0.** The six-role team got one task: plan an
  original open-world game. The Producer split it into five Paperclip tasks,
  one per role; each role wrote its one-page document (brief, core loop, tech
  plan, prototype scope, QA plan) and the Producer wrote the summary. Nine runs,
  about four minutes, no human input.
- **2026-12-16, Light preset.** Installed on a fresh CCGS game: `project.yaml`
  got `rigor: minimal` and `automation: autonomous`, the kickoff task arrived
  in the backlog, and once set to Todo the Producer wrote
  `production/studio-status.md` and asked three questions about the game idea
  in the task's question form.

**Not yet shown:** a real game built this way, and the Studio preset at work.

## Troubleshooting

- **An agent fails its test with "did not return the expected response".**
  Paperclip asks Claude to answer `hello`. If your global `~/.claude/CLAUDE.md`
  tells Claude to reply in another language, it may answer in that language.
  Choose **Retry now** until it passes.
- **`onboard` says the database cluster failed to start.** Paperclip's embedded
  PostgreSQL needs `libicuuc.so.60`, which some current Linux distributions
  lack. Run PostgreSQL yourself and set `DATABASE_URL`.

## Keeping up with upstream

`stack.json` is the source of truth: the org chart, models and the two presets.
`scripts/sync.py` reads the CCGS agent list at `upstream.ref`, fails if an agent
is missing from `org` (so a new CCGS role gets a place in the org chart on
purpose) and regenerates `company/` and `UPSTREAM.lock`. A weekly workflow opens
a pull request with the result.

```bash
python3 scripts/sync.py            # rebuild company/light and company/studio
python3 scripts/sync.py --check    # validate company/, change nothing
python3 -m unittest discover -s tests
git config core.hooksPath .githooks
```

## Contributing and security

- [CONTRIBUTING.md](CONTRIBUTING.md): what belongs here and what belongs
  upstream, how to change the packages, and the checks a pull request must pass.
- [SECURITY.md](SECURITY.md): how to report a vulnerability privately, and what
  is in scope.

## License

MIT. CCGS and Paperclip are MIT too; see [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).
This package copies no CCGS or Paperclip files: it names CCGS roles and reads
their one-line descriptions.
