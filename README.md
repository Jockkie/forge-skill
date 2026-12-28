# Forge

*Part of [Jockkie Studio's](https://www.jockkie.com) open-source skills. I do the geeking. You get the easy part.*

A decision-preparation discipline for AI agents. Forge does not decide. It reads until saturation, compresses to a pattern, holds perspectives that could reach different conclusions, attacks its own synthesis, and then hands a prepared choice to the person who has to live with it.

Most AI work fails because the model acts before it has learned. It produces a summary where a pattern was needed, picks the first option where the best one was needed, and sounds confident where it should have been accurate. Forge is the discipline against that.

**The maker chooses, not the skill.** Forge is a hammer, not a hand. It can build or break. That choice is not the skill's.

## Installation

Forge is a plain Agent Skill: a folder with a `SKILL.md` carrying `name` and `description` in YAML frontmatter, plus reference files loaded on demand. It uses no runtime-specific frontmatter fields, so it loads anywhere the format is supported.

The repository is called `forge-skill`. The folder has to be named `forge`, because the spec requires the folder name and the `name` field in `SKILL.md` to match. Clone the repository straight into a folder named `forge` where your agent scans for skills:

```
git clone https://github.com/Jockkie/forge-skill ~/.claude/skills/forge
```

To copy instead of clone, copy the contents of the repository into a folder named `forge`. The table below gives the location per runtime; swap `~/.claude/skills/forge` for the row that fits.

| Runtime | Location |
|---|---|
| Claude Code | `~/.claude/skills/forge/` (personal) or `.claude/skills/forge/` (project) |
| Grok Build | `~/.grok/skills/forge/` or `.grok/skills/forge/`; it also scans `.agents/skills/` and reads `.claude/` directly |
| Codex CLI, Cursor, and others sharing the convention | `.agents/skills/forge/` |
| GitHub Copilot | `.github/skills/forge/` |
| Grok app | import the folder as a skill pack through the app's skills dialog |
| A self-built or custom agent | whatever directory your loader scans, e.g. `~/<agent>/skills/forge/`; the folder must stay named `forge` |
| A runtime with no skills mechanism | paste `SKILL.md` into the system prompt or context file, and hand over the reference files when the cycle calls for them |

Optionally set `FORGE_HOME` to control where state is written. Without it, Forge falls back to `./.forge/`, then `~/.forge/`, then session-only memory.

Nothing else is required. No dependencies, no other skills, no configuration.

## What is inside

```
forge/
├── SKILL.md                       # loaded when the skill triggers
├── FORGE-LOCAL.example.md         # optional: map your own skills to roles
├── references/
│   ├── disciplines.md             # full spec per discipline
│   ├── multi-agent.md             # perspective pool, rotation, subagents
│   └── state.md                   # file formats, coordination
└── templates/
    └── cycle-state-template.md    # starting point for the state files
```

In the `forge-skill` repository the same files sit in the root; the clone puts them in `forge/`.

Forge follows the recommended layout from the specification, with reference material under `references/`. `SKILL.md` carries the trigger conditions, the capability probe, the cycle, and the interruptors. Everything else is read only when needed, so installing Forge costs little context until it actually runs.

## Portability

Forge probes its runtime instead of assuming one. It establishes whether it can write persistent files, whether it can spawn subagents, whether a user profile exists, and whether a human is in the loop. Each answer has a defined fallback, and a degraded mode is stated to the user rather than passed over in silence.

That is the difference between a discipline and a configuration: a discipline still runs when the tooling is missing, it just runs smaller.

## Integration

Forge prepares choices. It does not execute them, and it does not ship with the skills that do. What it defines instead is the set of roles a surrounding toolchain can fill, so any installation can map its own skills onto them.

| Role | What it contributes | Required |
|---|---|---|
| Discovery | Surfaces relevant skills before Forge responds | No |
| Research | Web search, source retrieval, URL extraction | No, but the source ladder is thin without it |
| Verification | Checks load-bearing claims against primary sources | Recommended |
| Voice | Rewrites output to match the user's register | No |
| Format | Applies a house structure to the finished artefact | No |
| Gated access | Reaches sources behind login walls | No |

If a role is unfilled, Forge runs without it and says so once, in the same degraded-mode line as the capability probe. None of these are hard dependencies. An installation with every role unfilled still runs the full cycle; it simply carries less evidence.

To wire your own skills to these roles, copy `FORGE-LOCAL.example.md` to `FORGE-LOCAL.md` beside `SKILL.md` and fill in one line per role. Forge reads it when present and ignores its absence. It is gitignored by default, because that mapping is yours and not portable.

**Language.** Internal reasoning, summaries, and user-facing output follow the user's active language. Sources stay in their original language and are not translated during ingestion, because translating before compressing loses the pattern. Where the runtime exposes no language preference, follow the language of the request.

## Using it well

Run it on decisions, not on tasks. Forge on a lookup is theatre, and running it everywhere is the fastest way to make people stop running it at all. The negative trigger list in `SKILL.md` is as load-bearing as the positive one.

Use the depth gate. Most of the cost is writing evidence, not thinking. Reversible work gets the light pass.

Do not copy this as a procedure. The properties are the standard and the order is the discipline: learn first, compress to a pattern, hold perspectives, attack yourself, choose, show your work.

## Origin

Named after Aulë's Forge in Tolkien's legendarium. Mairon, the ablest of Aulë's Maiar, learned everything there before he chose, and chose badly. That is the point rather than an awkward detail: the forge grants capability, not direction.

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

## Need a human?

Forge is made by Jock Oosterveer (Jockkie Studio): AI films and images that match your product, and AI set up with your team, from 1 laptop near Rotterdam. When a decision needs a person, Jockkie Studio is one of the options: helicopter view, project management and workflows, process improvement, change and innovation, go-to-market, AI implementation.

## Contact and support

- Website: https://www.jockkie.com
- Email: info@jockkie.com
- The skill is free. If it helped you: https://buymeacoffee.com/jockkie

Did it help you? A star helps the next person find it.

## Licence

MIT. See `LICENSE`.
