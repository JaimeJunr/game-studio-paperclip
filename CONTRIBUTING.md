# Contributing

This repository is the glue between two projects. Most changes belong in one
of them, not here.

## Where a change belongs

| You want to change | Where |
|---|---|
| A game role's behaviour, a CCGS skill, hook or deny rule | [Claude Code Game Studios](https://github.com/Donchitos/Claude-Code-Game-Studios) |
| The Paperclip app, its UI, the import or the Claude adapter | [Paperclip](https://github.com/paperclipai/paperclip) |
| Who reports to whom, models, presets, the rules every agent gets, the kickoff task | Here |

Your game itself (design documents, code, assets) belongs in your own game
repository, never here.

Feature ideas: open an issue first. A pull request for a feature nobody asked
for may be closed without a long explanation.

## How the packages are made

`company/` is generated. Never edit it by hand: `sync.py --check` fails on hand
edits, locally and in CI. The one thing it cannot catch is an edited agent
`description`: that text comes from CCGS, which the check does not download. The
next `sync.py` run overwrites it.

- `stack.json` holds the data: the org chart (`org`), models, the adapter
  settings and the presets (`presets`).
- `scripts/sync.py` holds the logic. Standard library only, Python 3.9+.
- `tests/test_sync.py` tests it on a fake CCGS tree.

After a change, rebuild and check:

```bash
python3 scripts/sync.py            # fetch CCGS and rebuild company/
python3 scripts/sync.py --check    # CI runs this and the unit tests
python3 -m unittest discover -s tests
git config core.hooksPath .githooks   # check before each commit; secret scan if gitleaks is installed
```

A new CCGS role makes the sync fail until you give it a place in `org`: that
is on purpose.

## What a pull request needs

- A test that fails without your change, for any change to `sync.py`.
- `sync.py --check` and the unit tests passing.
- No secrets. CI scans every pull request and every push to `main` with Gitleaks;
  the commit hook runs it too when `gitleaks` is installed, and skips it otherwise.
- For a change in what agents do (rules, kickoff task, presets, models): a run
  on a real Paperclip with a fresh CCGS game, and what you saw, in the pull
  request description. "What has been tested" in the README only lists runs
  that happened.
- Commit messages in [Conventional Commits](https://www.conventionalcommits.org/):
  `feat:`, `fix:`, `docs:`, `chore:`, `refactor:`, `test:`.

The project has one maintainer; reviews happen when they happen. A friendly
nudge after a couple of weeks is fine.
