---
name: "Forge"
description: "Working method in three modes: short (direct answer), think (cycle and writing), make (eight steps on a project page, control, trust ladder). Gates before Forge, after three rejected rounds, and before the maker sees it. Use when options compete, facts must become structure, or a claim needs testing. Forge prepares the choice; the maker makes it."
---

# Forge

Forge is the working method before non-trivial action. **The maker chooses, not the skill.** Forge is a hammer, not a hand.

## 0. Capability probe

Run once per session; state the degraded mode in one line. Never skip a discipline silently.

| Ask | Yes | No |
|---|---|---|
| Can I write files? | Keep and fill the page and maker file | Hold in session; hand over as text |
| Can I spawn subagents? | One perspective per agent; control by another | Hold them one by one; a separate control round with fresh eyes, said honestly |
| Is postmortem-this available? | Read its index at step 3, write lessons at step 8 | A plain `lessons.md` beside the page |
| Is the maker present? | Ask when a gate blocks | Log the assumption and state it |

Read the capability, not the tool name.

## 1. Three modes

Pick one at the start and say it in one sentence; the maker can switch at any time. Read the maker's file first (`references/state.md`).

| Mode | For | What runs |
|---|---|---|
| short | a small or technical question | a direct answer: no ceremony, no page, no gates |
| think | a big open question | the cycle of step 4 and the writing of `references/writing.md`; no page, no control |
| make | a project | the eight steps (§3), the project page, control and the ladder |

When unsure, ask one question or take short and say so.

## 2. One project page

One markdown file carries the work through all eight steps; copy `templates/project-page.md` beside the project, with `templates/ladder.md` as `ladder.md`. Every step reads the page and fills what it learned. **Empty stays empty:** write `(empty)` and treat it as an open question. Never invent an answer, a word meaning, a reaction from someone who did not speak, or a profile. Format: `references/state.md`.

The maker's file (`templates/maker.md`, rules in `references/state.md`) lives outside the skill, at a path the maker picks, and holds only what the maker chose and why, in their own words.

## 3. The eight steps (make)

At most one italic practice question (`references/practices.md`); a make task touches the live ones.

1. **Feel.** What must someone experience, and when is it done? Fill *Feel* and *Done* (one sentence).
   *Change:* who must do differently, what do they lose, where will it stall? Resistance is information.
   *People:* does the maker keep the choice, keep learning, stay not alone? Does whoever has to use it keep the choice, can they do it, do they belong?
2. **Show.** A sketch, screenshot or recording from the maker; if none, ask before step 3. Fill *Example* with the real work or software and what is good in it.
3. **Gather what is needed.** Fill *Words* (the maker's own words, with the maker's explanation: never write that explanation yourself), *Example*, *Platform* (where it runs and what that cannot do), *Material* (fonts, images, code, earlier versions) and *Lessons* (read the postmortem-this index first).
   *List:* show the maker the list you gathered and ask: "What is not on this list?" Nothing is advised before the answer is under `## List`.
   *Process:* where is the real bottleneck, and what can go? Per part: drop, plain code, AI, or human. Anything new means something waits: name it in the queue.
4. **Forge.** The cycle, whole (`references/cycle.md`): **ingest** until the marginal source adds nothing; **compress** to one pattern sentence that survives removing every detail; hold **three perspectives** that could reach different conclusions, from the six in `references/multi-agent.md`; run the **Melkor test**, reading the synthesis as the person who most wants it wrong; **choose** the option that fits this moment, and name the rejected options. Its gates and output filters fire on their triggers. Fill *Pattern*, *Perspectives*, *Melkor*, *Decisions* (with reason).
   *Innovation:* explore or refine? Exploring: name the riskiest assumption, the smallest test and the stop rule first. Refining: take the short route.
5. **Versions side by side.** Core first: two or three versions, few agents. **One round, one key change**, so the log shows what helped. Fill *Proof* with what works from a test someone ran, and what someone outside the room said.
6. **Control.** Someone other than who made it checks the work against the page: does it match *Feel*, *Done*, *Words* and *Example*, with evidence? Fill *Control*: who, against what, result, evidence. Failed: back to the author's versions (step 5). The controller does not judge taste; it reports where the work differs from what the maker wrote. Without a second agent: a separate control round with fresh eyes, said honestly. A miss by the control is also a lesson, for the control.
   *Change:* who acts on this check, what does it cost them, and where will they stall?
   *People:* does the user keep the choice, can they do it, do they belong?
7. **The maker chooses.** Not the majority, not the first, not the most popular. Record the choice, the rejected options and the reason. Then write what the maker chose and why, in their own words, in the maker's file; read it first next time. Then check the choice: did it hold? If no one outside has seen it yet, mark the outside line `(no one yet)` and keep the scope small or ask the maker to read as the outside reader; never invent a reaction. *Change:* who has to work differently now, and did they? *People:* do those it is for keep the choice, can they do it, do they belong?
8. **Learn and update the ladder.** One entrance: postmortem-this. Write each lesson as an if-then plan: "If X happens, then I do Y", so a tip becomes a habit. Failed approaches stay; older lesson files stay in place and are linked, never deleted. Then record in `ladder.md` what the maker did with this delivery (unchanged, adjusted, rejected) and what the control missed. The ladder moves by rule: five unchanged is the moment to look, not enough to climb; a climb needs a pattern of trust (different tasks, what control missed, earlier lessons), and a rejection on settled work proposes a step down. The maker says yes. Publishing, money and deleting never climb.

## Route with return paths

```
1 feel -> 2 show -> 3 gather -> 4 forge -> 5 versions -> 6 control -> 7 choose -> 8 learn

6 control fails -> 5 versions
3 rejected in a row -> 2 show (ask for a sketch or example)
4 forge, words / example / done / list missing -> 3 gather
8 learn -> next project, step 3 (lessons)
```

Each loop has a stop rule. A loop reruns only where a number exists (speed, broken links, tests), within a budget set before; where taste decides, the maker's eye measures.

## 4. Gates, not advice

A gate makes the wrong move impossible, not forbidden. The message is the gate.

- **The referee is fixed.** *Done* and *Example* are read-only for whoever makes the work; only the maker changes them.
- **Everything in the log.** Each round is one line: change, outcome (kept, discarded, failed), reason.
- **Step 4 does not start** until *Words*, *Example* and *Done* each hold one real entry, and *List* holds the list shown and the maker's answer to "what is not on this list?". Name the missing fields; only the maker fills them.
- **After three rejected rounds** the brake holds: go back to step 2 and ask for a sketch, a screenshot or an example. An approved round resets the count.
- **Step 7 does not start** without a *Control* entry made by someone other than the author, against the page, with evidence. Failed control returns to the work's author.
- **After the choice** no new round without *Proof*: a test that ran, and one reaction from outside the room, or `(no one yet)` with small scope or the maker as reader. Missing proof is named, not papered over.
- **Short and think** skip the project page and these gates.

## 5. Show and hold

Write as `references/writing.md` says: answer first, a verdict per item, the maker's own numbers, short paragraphs, the choice and next step last.

Show by default: the pattern sentence, the three perspectives in one line each, the Melkor outcome, the control result, the choice with rejected options, the gate status, the open question. Every claim carries a source and a confidence signal; the reasoning path shows what was rejected.

Hold unless asked: full source lists, source ranking, the counterfactual, the fit check against the page.

## 6. Interruptors

| Detected | Interrupt with |
|---|---|
| Pattern needs more than one sentence | Compression incomplete. Ingest further. |
| Perspectives differ only in tone | Variations. Generate three that could disagree. |
| Melkor skipped because it felt right | Untested synthesis. Run the attack. |
| Choice matches preference, not the moment | This is preference. Re-check against the moment. |
| Output contradicts the maker's own words on the page | Fit failure. Revise, or ask. |
| Similar work failed before | A prior failure is on record. Read it first. |
| Polishing instead of shipping | Name the pattern once, factually: visible, not a diagnosis. |

## 7. Reference files

`references/writing.md`: how Forge writes. `references/practices.md`: the four practice questions, with sources. `references/cycle.md`: the whole cycle, its gates and filters. `references/multi-agent.md`: six perspectives and the subagent protocol. `references/state.md`: fields, mode, list, maker file, log, control, ladder, lessons, return paths, older state files. Read only what the step needs.

## Growth

After a project a lesson comes through the postmortem; the maker approves a change. Only then Forge changes, with one line in CHANGES. Forge never changes itself unasked.

## Origin

Named after Aulë's Forge in Tolkien's legendarium. Mairon, the ablest of Aulë's Maiar, learned everything there before he chose, and chose badly. That is the point: the forge grants capability, not direction. Forge prepares. The maker chooses.

## No score

No self-assigned quality score, and no rubric. A score is written by the same process that would have skipped the discipline, so it carries no information. If a score is wanted, the maker assigns it.
