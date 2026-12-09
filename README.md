# tasko

> **Archived.** tasko is no longer maintained. Use [plankit](https://github.com/pybass/plankit) instead.

A personal task manager: a fast Textual TUI over local SQLite.

## Usage

`tasko` launches the TUI, where all task and project management lives.
`tasko -p PROJECT` opens it with the filter set to that project.

Commands give scripts and AI agents access to the same tasks:

```
tasko list [-p PROJECT] [--all]      # open tasks; --all adds closed ones
tasko show ID
tasko add TITLE [-p PROJECT] [--body TEXT] [--priority low|medium|high]
tasko edit ID [--title T] [--body TEXT] [--priority P] [-p PROJECT]
tasko close ID [NOTE]                # NOTE, the outcome, goes in front of the body above a --- line
tasko reopen ID
tasko projects
tasko projects add NAME
```

Every command takes `--json`. Projects are given by name; `add` without
`-p` uses the default project. `projects --json` includes `is_default` for
each project.

A task is open or closed, nothing else. Closed means nobody works on it
anymore; the first lines of the body say what happened: done, dropped, or
half done.

## Agent skill

tasko ships a skill that teaches Claude Code and Codex to read, add, and
update tasks through these commands:

```
tasko skill install --claude         # ~/.claude/skills/tasko
tasko skill install --codex          # ~/.agents/skills/tasko
tasko skill install --dir PATH       # PATH/tasko, e.g. a project's .claude/skills
tasko skill show                     # print the skill text
```

The flags combine. The skill describes the commands of the installed
version, so run `install` again after upgrading tasko.

Data is a single SQLite file under `$XDG_DATA_HOME/tasko` (default
`~/.local/share/tasko`); override the directory with `--data-dir`.

## Design

- [docs/architecture.md](docs/architecture.md) — layering (`core/` + adapters),
  the TUI and CLI roles, tool choices.
- [docs/data-model.md](docs/data-model.md) — entities, invariants, and the
  reasoning behind them.
- [docs/non-goals.md](docs/non-goals.md) — features deliberately not built,
  and why.

## License

[MIT](LICENSE)
