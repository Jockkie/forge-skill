# Forge

*Part of [Jockkie Studio's](https://www.jockkie.com) open-source skills. I do the geeking. You get the easy part.*

A working method for non-trivial work, for any agent runtime, in three modes: **short** (a direct answer, no ceremony), **think** (the cycle and how Forge writes) and **make** (eight steps on one project page, with control and a trust ladder). Forge does not decide. It reads until saturation, compresses to a pattern, holds perspectives that could reach different conclusions, attacks its own synthesis, and then hands a prepared choice to the person who has to live with it. The maker picks the mode and can switch. Gates block the next step instead of advising against it.

Most AI work fails because the model acts before it has learned. It produces a summary where a pattern was needed, picks the first option where the best one was needed, and sounds confident where it should have been accurate. Forge is the discipline against that.

**The maker chooses, not the skill.** Forge is a hammer, not a hand. It can build or break. That choice is not the skill's.

## The three modes

| Mode | For | What runs |
|---|---|---|
| short | a small or technical question | a direct answer: no ceremony, no page, no gates |
| think | a big open question | the cycle of step 4 and the writing of `references/writing.md`; no page, no control |
| make | a project | the eight steps: feel, show, gather, forge, versions, control, the maker chooses, learn, with the project page, control and the ladder |

Pick one at the start and say it in one sentence. When unsure, ask one question or take short and say so.

## Installation

Forge is a plain Agent Skill: a folder with a `SKILL.md` carrying `name` and `description` in YAML frontmatter, plus reference files loaded on demand. It uses no runtime-specific frontmatter fields, so it loads anywhere the format is supported.

The repository is called `forge-skill`. The folder has to be named `forge`, because the spec requires the folder name and the `name` field in `SKILL.md` to match. Clone the repository straight into a folder named `forge` where your agent scans for skills:

```
git clone https://github.com/Jockkie/forge-skill ~/.claude/skills/forge
```

Or give the link to this repository to the AI you work with and ask it to install Forge. Then say: `forge this decision`.

To copy instead of clone, copy the contents of the repository into a folder named `forge`. The table below gives the location per runtime; swap `~/.claude/skills/forge` for the row that fits.

| Runtime | Location |
|---|---|
| Claude Code | `~/.claude/skills/forge/` (personal) or `.claude/skills/forge/` (project) |
| Hermes Agent | `~/.hermes/skills/forge/` |
| Grok Build | `~/.grok/skills/forge/` or `.grok/skills/forge/`; it also scans `.agents/skills/` and reads `.claude/` directly |
| Codex CLI, Cursor, and others sharing the convention | `.agents/skills/forge/` |
| GitHub Copilot | `.github/skills/forge/` |
| Grok app | import the folder as a skill pack through the app's skills dialog |
| A self-built or custom agent | whatever directory your loader scans, e.g. `~/<agent>/skills/forge/`; the folder must stay named `forge` |
| A runtime with no skills mechanism | paste `SKILL.md` into the system prompt or context file, and hand over the reference files when the cycle calls for them |

Nothing else is required. No dependencies, no other skills, no configuration. The project page lives beside the work, the ladder beside the page, and the maker's file at a path the maker picks (default `~/.forge/maker.md`).

## What is inside

```
forge/
├── SKILL.md                       # three modes, eight steps, gates, route, interruptors, growth
├── references/
│   ├── writing.md                 # how Forge writes: answer first, a verdict per item
│   ├── practices.md               # process, innovation, change, people: questions, sources, reservations
│   ├── cycle.md                   # the cycle: spine, gates and output filters
│   ├── multi-agent.md             # six perspectives, selection rule, subagent protocol
│   └── state.md                   # project page, mode, list, maker file, round log, control, ladder, lessons
└── templates/
    ├── project-page.md            # copy beside the work
    ├── maker.md                   # the maker's own choices and words, outside the skill
    └── ladder.md                  # one row per discipline or team
```

In the `forge-skill` repository the same files sit in the root; the clone puts them in `forge/`. `CHANGES.md`, `tools/forge_page.py` and `tests/` live in the repository beside the skill folder. They are not needed to run Forge.

## How it works, in one breath

In **make**: feel, show, gather, forge, versions, control, the maker chooses, learn. At step 3 the list is shown to the maker and they are asked "What is not on this list?". Before Forge starts, the page must hold the maker's words, one real example, one sentence for "when is it done" and the answer to that list question. After three rejected rounds the brake holds the next round and returns to step 2 to ask for a sketch. Before the maker sees it, someone other than the author checks it against the page. Every round is one line in the log: what changed, the outcome, the reason. After the choice: proof that it works and what someone outside the room said, or `(no one yet)` with a smaller scope; a phrase that says nobody saw it is not a reaction. The maker's choice and the maker's own words go in the maker file, outside the skill; it is read first next time. Lessons are if-then plans, read at step 3 of the next project, and the trust ladder moves by rule with the maker's yes. **Short** and **think** skip the page and the gates; think runs the cycle and writes as `references/writing.md` says. Forge grows by one path only: a lesson through the postmortem, the maker's approval, and one line in CHANGES.

## The page checker (optional)

The gates and the trust ladder are also plain standard-library Python (3.9+), in `tools/forge_page.py` in the repository. It reads a project page and prints the gate state; it never writes:

```
python3 tools/forge_page.py check path/to/project-page.md --ladder path/to/ladder.md
```

Without the tool the skill works: the gates stand as text in `SKILL.md`.

## Portability

Forge probes its runtime instead of assuming one. It establishes whether it can write files, whether it can spawn subagents, whether postmortem-this is available, and whether the maker is present. Each answer has a defined fallback, and a degraded mode is stated in one line rather than passed over in silence.

That is the difference between a discipline and a configuration: a discipline still runs when the tooling is missing, it just runs smaller.

## Using it well

Run it on decisions, not on tasks. Forge on a lookup is theatre, and running it everywhere is the fastest way to make people stop running it at all. The mode decides the depth: short for a small or technical question, think for a big open question, make for a project.

Do not copy this as a procedure. The properties are the standard and the order is the discipline: learn first, compress to a pattern, hold perspectives, attack yourself, choose, show your work.

## Origin

Named after Aulë's Forge in Tolkien's legendarium. Mairon, the ablest of Aulë's Maiar, learned everything there before he chose, and chose badly. That is the point rather than an awkward detail: the forge grants capability, not direction.

The way of working is also inspired by how [Lauren Tan](https://github.com/poteto), [Matt Pocock](https://github.com/mattpocock), [Andrej Karpathy](https://github.com/karpathy) and others work with AI.

The forge is not the work. The work is what the maker makes with what the forge produced.

## The other skills

| Skill | For |
|-------|-----|
| [Edit Anything](https://github.com/Jockkie/edit-anything) | Anyone who needs a video finished |
| [Copywrite Me](https://github.com/Jockkie/copywrite-me) | Anyone who needs a text that sells |
| [Market This](https://github.com/Jockkie/market-this) | Owners and makers who need more customers |
| [Consult Anything](https://github.com/Jockkie/consult-anything) | Owners and managers whose business is stuck |
| [Find My Ikigai](https://github.com/Jockkie/find-my-ikigai) | Anyone looking for what makes life worth living |
| [Align My Astro](https://github.com/Jockkie/align-my-astro) | Anyone who likes a daily reflection |
| [Postmortem This](https://github.com/Jockkie/postmortem-this) | Anyone who wants an agent to learn from finished work |

## Need a human?

Forge is made by Jock Oosterveer (Jockkie Studio): AI films and images that match your product, and AI set up with your team, from 1 laptop near Rotterdam. When a decision needs a person, Jockkie Studio is one of the options: helicopter view, project management and workflows, process improvement, change and innovation, go-to-market, AI implementation.

## Contact and support

- Website: https://www.jockkie.com
- Email: info@jockkie.com
- The skill is free. If it helped you: https://buymeacoffee.com/jockkie

Did it help you? A star helps the next person find it.

## Licence

MIT. See `LICENSE`.
