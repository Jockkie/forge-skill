# The project page, lessons and state files

## The project page

One file, `project-page.md`, beside the work, in the maker's language. Copy `templates/project-page.md`. Headings and field labels stay in English so tools can read them; the content is in whatever language the maker speaks.

**Mode.** The header carries `Mode: short | think | make`. The mode is picked at the start and said in one sentence; the maker can switch at any time. *Short* (a small or technical question) gets a direct answer: no page, no gates. *Think* (a big open question) runs the cycle of step 4 and the writing of `references/writing.md`: no page, no control. *Make* (a project) runs the eight steps, and this page belongs to it. A page with `Mode: short` or `Mode: think` skips the gates. The older header `Size: small | Reversible: yes` still counts as short; a page without a mode counts as make.

Every step reads the page and fills what it learned. A step that learned nothing writes nothing. **Empty is a state, not a gap to fill:** `(empty)` under a heading, or after a field label, means the maker has not answered it yet. The check tool accepts `(empty)` and `(leeg)`, and anything that starts with that marker counts as empty, also behind a label such as `- heard: (empty)`. A value that is empty or holds only a negation, a bare affirmation or filler (`geen`, `niets`, `nee`, `niemand`, `none`, `no`, `n/a`, `ja`, `ok`, `mooi`) also counts as absent, in every field and in the Pattern cell, so a label plus `niemand` never opens a gate. The assistant never supplies a word meaning, a reaction, a reason or a "when is it done" on the maker's behalf.

People is a question, not a field: check both the maker and the person who has to use the work at steps 1, 6 and 7 (`references/practices.md`).

**Show the list before advice.** At step 3 the assistant shows the maker the list it gathered (products, terms, options, sources) and asks: "What is not on this list?" The list shown and the answer go under `## List`, and step 4 does not start until the answer is there. An item the maker names is added before anything is advised. An item that never reaches the page is an omission, not a detail: a product list that missed two of the maker's products made every advice built on it wrong, and no approach noticed.

| Heading | Filled at | What belongs there |
|---|---|---|
| `## Feel` | step 1 | What someone must experience. The maker's sentences where possible. |
| `## Done` | step 1 | One sentence: when is it finished. The maker writes it; the assistant never derives it. |
| `## Change` | step 1, 6 and 7 | Who must do something differently, what they lose, where it stalls; later: did they? |
| `## Words` | step 3 | Term, then the maker's own explanation. Never your paraphrase of their explanation. |
| `## Example` | step 2 and 3 | Real software or real work that already does it well, and what exactly is good in it. |
| `## Platform` | step 3 and 4 | Where it runs and what that cannot do. Chosen at step 4: the goal before the tool. |
| `## Material` | step 3 | What already exists: fonts, images, code, earlier versions. |
| `## Lessons` | step 3 and 8 | Links to the lessons read (postmortem-this) and to any older lesson files that apply. |
| `## List` | step 3 | The list shown to the maker, and the maker's answer to "What is not on this list?". Step 4 does not start before that answer is there. |
| `## Rounds` | after each round | One line per round, machine-readable (below). The round number lives here. |
| `## Pattern` | step 4 | The one-sentence pattern. |
| `## Perspectives` | step 4 | One line per perspective, named. |
| `## Melkor` | step 4 | What the strongest attack revealed, or "held". |
| `## Control` | step 6 | Who controlled (not the author), against which page fields, result, evidence. |
| `## Decisions` | step 4 and 7 | Choice, reason, rejected options. |
| `## Proof` | step 5 and 7 | Works: a command + its literal output. Heard: who outside the room said what, or `(no one yet)`. |
| `## Open question` | always | One question at a time. |

Line formats the gate reads:

```
- r3 | rejected | change: the handle on the centre line | outcome: discarded | reason: end mark not chosen
- shown to the maker: <the list that was shown>
- not on the list: <the maker's answer; (empty) until answered>
- r6 | approved | change: the maker's own sketch | outcome: kept | reason: the maker chose variant 1
- <choice> | reason: <why> | rejected: <what and why not>
- If three rounds are rejected, then I ask for a sketch. (source: ...)
```

Dutch or English both work: the verdict may be written `afgekeurd` / `rejected` or `goedgekeurd` / `approved`, the outcome `houden` / `kept`, `niet gebruiken` / `discarded`, `mislukt` / `failed`. A round line without a verdict is counted as not approved and reported as malformed.

Every round is one line in the log: **what changed**, the **outcome** (kept / discarded / failed), and the **reason**. One key change per round, so the log shows what helped.

**The referee is fixed.** *Done* and *Example* are the measuring stick for the maker of the work: that person reads them and may not edit them. Only the maker who wrote them changes them. This is the autoresearch pattern in plain words: the agent may change the work, not the test.

**Proof without an outside reader.** After the choice the page needs proof: a test that ran, and one reaction from outside the room. If no one outside has read the work yet, the maker writes `(no one yet)` on the heard line. The next step is then either a smaller scope (a test that needs no outside reader) or the maker reading the work as the outside reader. Never invent a reaction. The check tool prints a separate line for this state and does not treat it as a filled reaction.

A phrase that says nobody saw it ("niemand heeft het gezien", "ik heb het aan niemand laten zien", "no one has seen it", "er is nog niemand", "I showed it to no one") counts as absent, not as a reaction, wherever the negation stands in the sentence: the check blocks on the missing outside reaction. The marked state needs the marker `(no one yet)` or `(nog niemand)`. So a line like `- heard: niemand heeft het gezien` is honest, and it is not proof of an outside reader.

## The maker file

`maker.md` (copy `templates/maker.md`) holds the maker's own choices and words across projects. It lives outside the skill, at a path the maker picks; default `~/.forge/maker.md`.

- **Read it first.** At the start, before choosing the mode, and again at step 3. A choice recorded there is where the maker's own preferences come from, in their own words.
- **Write after a choice.** At step 4 and step 7, one line: date, project or question, what was chosen, the maker's own words for the reason, and what was rejected. Quote, never paraphrase. No reason given: `(empty)`.
- **Only statements and choices.** No traits, no scores, no inferred motives, no psychological profile, no pattern of behaviour. This is not the dropped `user-pattern-cache.md` under another name.
- **The maker owns it.** The maker can read and change the file at any time. When it contradicts the maker's current words, the current words win and the line is corrected.
- **No file access?** Quote the file in the conversation and hand the new line over as text, as with the page.

## Return paths and stop rules

The eight steps are a route, not a line. Each way back has a stop rule:

| Loop | When | Stop rule |
|---|---|---|
| 4 -> 2 | three rejected rounds in a row | a sketch, screenshot or example from the maker; the count resets on an approved round |
| 6 -> 5 | control fails against the page | back to the author's versions; after three failed controls on the same point, back to step 2 |
| 4 -> 3 | words, example, done or a list answer missing | back to gathering and ask the maker; no loop without an answer |
| 8 -> next step 3 | lesson written | read at step 3 of the next project; no automatic retry |

A loop may rerun by itself only where a number exists (speed, broken links, test results, counts) and only within a budget set before the loop starts. Where taste decides, the maker's eye is the measurement and no automatic loop runs.

Control line format:

```
- control: <who> (not the author) | against: Feel, Done, Words, Example | result: fails on Done | evidence: <test command + literal output>
```

The controller is someone other than the author of the work. The controller does not score taste: it reports where the work differs from what the maker wrote on the page, with evidence. A failed control goes back to the author, not to the maker who commissioned the work. A miss of the control itself is recorded as a lesson for the control.

## The trust ladder

`ladder.md` beside the page holds one table per person or team. Five steps, from most supervision to least:

| Step | Meaning | Evidence that holds it |
|---|---|---|
| 1 | Proposal: the agent proposes, the maker decides | advice names its assumptions and its own best objection |
| 2 | Draft: the agent finishes, the maker publishes or sends | the draft is complete in one pass; the agent names what it could not check |
| 3 | Executes with a report: the agent acts and reports facts | every claim in the report comes from a command the maker can repeat |
| 4 | Works within agreed bounds: stops at the edge | the edge was set in advance; deviations are reported, not silently fixed |
| 5 | Delegates: the agent runs a crew and the maker sees only exceptions | every task has an owner, every expense a trace, every deviation reaches the maker |

Table format:

```
Thresholds: climb_after=5, drop_on_reject=1

| Discipline | Step | Last outcomes | Lesson | Date | Pattern |
|---|---|---|---|---|---|
| Design and image | 1 | unchanged, adjusted, unchanged | If three rounds are rejected, then I ask for a sketch | 2026-12-28 | pattern: tasks=3 different briefs; control missed=the 16 px check; lessons=L-027 applied |
```

- **Outcomes** are what the maker did with each delivery: `unchanged`, `adjusted`, `rejected` (the tool also reads `ongewijzigd`, `bijgestuurd`, `afgekeurd`). Also record what the control missed.
- **Thresholds are the maker's settings**, written on the `Thresholds:` line (the tool also reads `Drempels:`; defaults: climb after 5 unchanged in a row, drop after 1 rejection on work that was already settled).
- **Five unchanged is the moment to look, not enough to climb.** A climb is only proposed when the row records a pattern of trust in the Pattern cell: different tasks within the discipline, what the control missed, and whether earlier lessons were applied (the tool reads `tasks`/`opdrachten`, `control`/`controle` and `lessons`/`lessen`, written `key=value` or `key: value`). A value that is only a negation or a placeholder (`geen`, `niets`, `nee`, `none`, `yes`) counts as absent: no pattern, no proposal. Is there no pattern, then no proposal: the tool prints a note that this is the moment to look. The maker says yes to a proposal.
- **A climb or a drop is a proposal, never a write by the agent.** The maker says yes. An agent never raises itself.
- **The higher the step, the less the maker sees in advance.** Publishing, money and deleting never climb: those stay with the maker at every step.
- One table per person or team is enough: discipline, step, last outcomes, lesson, date, pattern. No psychological traits, no scores.

The check tool prints proposals and never rewrites `ladder.md`.

## Lessons: one entrance, nothing deleted

The entrance for learning is the postmortem-this skill, when present (it reads a wiki index from its own config and writes rules with its scripts). Without it, use a plain `lessons.md` beside the page with the same if-then form.

- **Read at step 3.** The index only; open individual lessons that match. Name in one line which apply and what you do differently.
- **Write at step 8.** Each lesson is an if-then plan: "If <situation>, then <action>". No secrets, no names, no personal data, no psychological profile.
- **Existing lesson files stay and are linked.** A failure could once land in a failure catalog, a postmortem wiki, a QA log, a backlog, a "learned" note or a QA journal. Now the page's `## Lessons` section links the entry that applies. Nothing is moved, merged or deleted without asking the maker. The older stores keep working as archives; the new lesson is written once, at the one entrance, and linked from the page.
- **No score, no streak, no ranking.** Lessons are advice; the maker and the project's rules win.

## What happens to older state files

- `failure-catalog.md` and `cycle-log.md` are not required by Forge. The project page's *Rounds* and *Decisions* lines are the log. If an old catalog exists, link it under `## Lessons`; do not delete it and do not keep appending to it as the primary record.
- `user-pattern-cache.md` is dropped. A cached profile goes stale and is then trusted; the fit check now reads the maker's own *Words* and *Decisions* on the page and the maker file. Never build a profile of a person as an artefact.
- No separate per-cycle log is required. A light cycle leaves no file. A full cycle leaves the page.

## Portability

The page and the lessons are plain markdown. Nothing in Forge requires a particular runtime: the capability probe in `SKILL.md` §0 covers missing file access, missing subagents and missing postmortem-this, and each fallback is stated in one line rather than skipped. Without file access the maker file is quoted in the conversation. The optional gate checker (`tools/forge_page.py` in the Forge repository) is plain standard-library Python and reads the page only.
