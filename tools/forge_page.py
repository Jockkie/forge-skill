#!/usr/bin/env python3
"""Forge page check: gates and the trust ladder, as plain standard-library Python.

Usage:
  python3 tools/forge_page.py check <project-page.md> [--ladder <ladder.md>]
                                    [--climb-after N] [--drop-on-reject N]

Exit codes: 0 = no gate blocks or refusals, 2 = a gate blocks or a rule is refused.
The tool only reads. It never writes or edits a page or a ladder.
"""

from __future__ import annotations

import argparse
import re
import sys

EMPTY_MARKERS = {"(leeg)", "(empty)", "", "-", "leeg", "empty"}
EMPTY_START = re.compile(r"^\(\s*(leeg|empty)", re.IGNORECASE)
NO_OUTSIDE = re.compile(r"\(\s*(nog niemand|niemand|no one yet|no one|no outside reader)", re.IGNORECASE)
# A value that starts by saying nobody saw it ("niemand heeft het gezien", "no one has seen it")
# is the absence of a reader, not a reaction. The marked state needs the marker (no one yet).
NO_ONE_START = re.compile(
    r"^(er\s+)?((is|was|zijn|waren)\s+)?((nog|still|yet)\s+)?(niemand|no one|nobody)\b",
    re.IGNORECASE,
)
# A negation anywhere in the sentence ("ik heb het aan niemand laten zien", "no one has seen it")
# is still the absence of a reader, not a reaction.
NOBODY = re.compile(r"\b(niemand|no one|nobody)\b", re.IGNORECASE)
MODE_SHORT = ("short", "kort")
MODE_THINK = ("think", "denk")
MODE_MAKE = ("make", "maak")
LIST_NOT_LABEL = re.compile(r"(?i)(not on (this |the )?list|niet op (deze |de )?lijst|wat staat er niet op)")
LIST_SHOWN_LABEL = re.compile(r"(?i)\b(shown|getoond)\b")
APPROVED = ("goedgekeurd", "approved", "akkoord", "approved by")
REJECTED = ("afgekeurd", "rejected")
NEVER_CLIMB = ("openbaar", "public", "publish", "publiceer", "geld", "money", "betaal", "payment",
               "verwijder", "delete")

IF_THEN = re.compile(r"\b(als|if)\b.*\b(dan|then)\b", re.IGNORECASE)
SCORE_LINE = re.compile(r"(?i)\bscore\b")
SCORE_EXCUSE = re.compile(r"(?i)(assigned by|toegekend door|maker assigns|kent de maker toe|no score|geen score)")

GATE_FIELDS = ("Words", "Example", "Done")
PATTERN_KEYS = (
    ("tasks", r"\b(tasks|opdrachten)\b"),
    ("control", r"\b(control|controle)\b"),
    ("lessons", r"\b(lessons?|lessen)\b"),
)

# A value that is only a negation, a bare affirmation or a placeholder carries no answer.
# It counts as absent, so a label plus "geen" or "niemand" never opens a gate.
NO_SUBSTANCE = {
    "geen", "niets", "niks", "nee", "niemand", "niet", "nooit", "nvt", "leeg",
    "empty", "none", "no", "nothing", "nobody", "never", "not", "n/a", "na",
    "ja", "yes", "ok", "okay", "goed", "fine", "true", "waar", "klopt", "prima",
    "gelukt", "werkt", "works", "mooi", "leuk", "top", "nice", "great", "cool",
    "gaaf", "er", "is", "was", "waren", "zijn", "het", "de", "een", "van", "toe",
    "toepassing", "nog", "yet", "one", "there", "it", "this", "that", "the",
    "a", "an", "of", "to", "at", "applicable",
}
WORKS_LABEL = re.compile(r"(?i)\b(werkt|works|test|tests|command|commando|ran|uitvoer|output)\b")
OUTSIDE_LABEL = re.compile(r"(?i)\b(vond|vinden|heard|said|another|ander|outside|buiten|reactie|reaction|reader|lezer)\b")


def is_empty_value(value: str) -> bool:
    """A value is empty when it is a marker or starts with one: (leeg), (empty), (leeg: ...)."""
    low = value.strip().lower()
    if low in EMPTY_MARKERS:
        return True
    return bool(EMPTY_START.match(low))


def is_absent_value(value: str) -> bool:
    """Empty, or nothing but negations, bare affirmations and filler words: no answer."""
    if is_empty_value(value):
        return True
    low = value.strip().lower().strip(".,;:!?()[]\"'`*")
    if not low:
        return True
    if NO_ONE_START.match(low):
        return True
    tokens = [t for t in re.split(r"[^a-z0-9]+", low) if t]
    if not tokens:
        return True
    return all(t in NO_SUBSTANCE for t in tokens)


def pattern_values(pattern: str) -> dict[str, str]:
    """Split a Pattern cell into {key: value} for tasks, control and lessons.
    Accepts `key=value` and `key: value` separated by ; or ,, with an optional leading label."""
    text = re.sub(r"(?i)^\s*(pattern|patroon)\s*[:=]\s*", "", pattern.strip())
    found: dict[str, str] = {}
    for frag in re.split(r"[;,]", text):
        frag = frag.strip()
        if not frag:
            continue
        parts = re.split(r"[:=]", frag, maxsplit=1)
        key_part = parts[0]
        value = parts[1] if len(parts) > 1 else ""
        for name, rx in PATTERN_KEYS:
            if name in found:
                continue
            if re.search(rx, key_part, re.IGNORECASE):
                found[name] = value.strip()
                break
    return found


def proof_values(proof: list[str]) -> tuple[list[str], list[str]]:
    """Split Proof entries into (what works, what someone outside said).
    Only the value after the label counts: `- works: niks` is absent, not a test."""
    works, outside = [], []
    for entry in proof:
        if ":" in entry:
            label, value = entry.split(":", 1)
        elif "=" in entry:
            label, value = entry.split("=", 1)
        else:
            label, value = "", entry
        label, value = label.strip(), value.strip()
        if is_absent_value(value):
            continue
        if WORKS_LABEL.search(label):
            works.append(value)
        elif OUTSIDE_LABEL.search(label):
            if not NO_OUTSIDE.search(value) and not NOBODY.search(value):
                outside.append(value)
        elif not label:
            low = value.lower()
            if any(w in low for w in ("werkt", "works", "test", "ran", "command")):
                works.append(value)
            if any(w in low for w in ("vond", "ander", "another", "said", "heard", "outside")):
                outside.append(value)
    return works, outside


def sections(text: str) -> dict:
    """Split markdown into {heading_lower: [lines]} for H2 headings."""
    out: dict[str, list[str]] = {}
    current = None
    for raw in text.splitlines():
        line = raw.rstrip()
        if line.startswith("## "):
            current = line[3:].strip().lower()
            out[current] = []
        elif current is not None:
            out[current].append(line)
    return out


def real_entries(lines: list[str]) -> list[str]:
    """Lines that carry an answer: not blank, not an empty marker (also behind a label),
    not a label-only bullet, not a template placeholder."""
    entries = []
    for raw in lines:
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        body = line[1:].strip() if line.startswith("- ") else line
        if re.search(r"<[^>]+>", body):
            continue
        if is_empty_value(body):
            continue
        if body.endswith(":"):
            continue
        if ":" in body:
            value = body.split(":", 1)[1]
            if is_empty_value(value):
                continue
        entries.append(body)
    return entries


def field(sections_map: dict, name: str) -> list[str]:
    return real_entries(sections_map.get(name.lower(), []))


def header_value(text: str, label: str) -> str:
    for raw in text.splitlines():
        for part in (p.strip() for p in raw.strip().split("|")):
            if part.lower().startswith(label.lower() + ":"):
                return part.split(":", 1)[1].strip()
    return ""


def parse_size(text: str) -> tuple[str, str]:
    size = header_value(text, "Size").lower()
    rev = header_value(text, "Reversible").lower()
    if "<" in size:
        size = ""
    if "<" in rev:
        rev = ""
    is_small = "small" in size or size.startswith("klein")
    is_rev = rev in ("yes", "ja", "true", "reversibel", "omkeerbaar")
    return ("small" if is_small else "full", "yes" if is_rev else "no")


def parse_mode(text: str) -> str:
    """short, think or make. A page without a mode counts as make;
    the older header Size: small | Reversible: yes still counts as short."""
    raw = header_value(text, "Mode").lower()
    if "<" not in raw:
        for mode, words in (("short", MODE_SHORT), ("think", MODE_THINK), ("make", MODE_MAKE)):
            if any(raw.startswith(w) for w in words):
                return mode
    size, rev = parse_size(text)
    if size == "small" and rev == "yes":
        return "short"
    return "make"


def parse_list(lines: list[str]) -> tuple[list[str], list[str]]:
    """Split ## List into (lists shown to the maker, the maker's answer to
    "what is not on this list?"). An empty answer is absent, never filled in."""
    shown, answer = [], []
    for entry in real_entries(lines):
        if ":" in entry:
            label, value = entry.split(":", 1)
        elif "=" in entry:
            label, value = entry.split("=", 1)
        else:
            label, value = "", entry
        label, value = label.strip(), value.strip()
        if is_absent_value(value):
            continue
        if LIST_NOT_LABEL.search(label):
            answer.append(value)
        elif LIST_SHOWN_LABEL.search(label):
            shown.append(value)
        elif not label:
            answer.append(value)
    return shown, answer


def parse_rounds(lines: list[str]) -> tuple[list[dict], list[str]]:
    rounds, malformed = [], []
    for raw in lines:
        line = raw.strip()
        if not line.startswith("- "):
            continue
        body = line[2:].strip()
        if body.lower() in EMPTY_MARKERS:
            continue
        parts = [p.strip() for p in body.split("|")]
        if len(parts) < 2:
            malformed.append(body)
            continue
        verdict_raw = parts[1].lower()
        tail = "|".join(parts[2:]).strip()
        if any(w in verdict_raw for w in APPROVED):
            rounds.append({"id": parts[0], "verdict": "approved", "reason": tail})
        elif any(w in verdict_raw for w in REJECTED):
            rounds.append({"id": parts[0], "verdict": "rejected", "reason": tail})
        else:
            malformed.append(body)
            continue
        if "uitkomst" not in body.lower() and "outcome" not in body.lower():
            malformed.append(body)
    return rounds, malformed


def trailing_rejected(rounds: list[dict]) -> int:
    count = 0
    for r in reversed(rounds):
        if r["verdict"] == "rejected":
            count += 1
        else:
            break
    return count


def check_page(
    text: str,
    ladder_text: str | None = None,
    climb_after: int | None = None,
    drop_on_reject: int | None = None,
) -> dict:
    sec = sections(text)
    mode = parse_mode(text)
    skipped = mode in ("short", "think")
    skip_label = "skipped (short)" if mode == "short" else "skipped (think: no project page)"
    size, rev = parse_size(text)
    small_reversible = mode == "short"
    blocks: list[str] = []
    notes: list[str] = []

    words = field(sec, "Words")
    example = field(sec, "Example")
    done = field(sec, "Done")
    decisions = field(sec, "Decisions")
    proof = field(sec, "Proof")
    control = field(sec, "Control")
    list_shown, list_answer = parse_list(sec.get("list", []))

    # Gate 1: step 4 waits for Words, Example, Done.
    missing = []
    if not words:
        missing.append("Words")
    if not example:
        missing.append("Example")
    if not done:
        missing.append("Done")
    if skipped:
        gate4 = skip_label
    elif missing:
        gate4 = "BLOCKED: step 4 waits for " + ", ".join(missing)
        blocks.append(gate4)
    else:
        gate4 = "open"

    # Gate 1b: the list shown to the maker, and their answer to "what is not on this list?".
    if skipped:
        list_gate = skip_label
    else:
        list_gaps = []
        if not list_shown:
            list_gaps.append("the list shown to the maker")
        if not list_answer:
            list_gaps.append('the maker\'s answer to "what is not on this list?"')
        if list_gaps:
            list_gate = "BLOCKED: step 4 waits for " + ", ".join(list_gaps) + " (## List)"
            blocks.append(list_gate)
        else:
            list_gate = "open"

    # Gate 2: after three rejected rounds the brake holds.
    rounds, malformed = parse_rounds(sec.get("rondes", sec.get("rounds", [])))
    rejected_run = trailing_rejected(rounds)
    if skipped:
        brake = skip_label
    elif rejected_run >= 3:
        brake = f"holds: {rejected_run} rejected rounds in a row, go back to step 2 and ask for a sketch or an example"
        blocks.append(brake)
    else:
        brake = "clear"
    if malformed:
        notes.append(f"round line without a verdict, a change or an outcome: {malformed[0]}")

    # Gate 3: step 7 waits for control by someone other than the author.
    control_text = " ".join(control).lower()
    if skipped:
        gate7 = skip_label
    elif not control:
        gate7 = "BLOCKED: step 7 waits for Control by someone other than the author"
        blocks.append(gate7)
    elif "faal" in control_text or "fail" in control_text:
        gate7 = "failed: control returns the work to its author, not to the maker who commissioned it"
        blocks.append(gate7)
    else:
        gate7 = "open"

    # Gate 4: after the choice, no new round without proof.
    if skipped:
        proof_state = skip_label
    elif decisions and not proof:
        proof_state = "BLOCKED: after the choice: Proof missing (a test that ran and one outside reaction)"
        blocks.append(proof_state)
    elif decisions:
        joined = " ".join(proof).lower()
        works_entries, outside_entries = proof_values(proof)
        has_works = bool(works_entries)
        has_outside = bool(outside_entries)
        if NO_OUTSIDE.search(joined):
            # The absence of an outside reader is marked on purpose, never invented.
            if not has_works:
                proof_state = "BLOCKED: Proof is missing what works (command + literal output)"
                blocks.append(proof_state)
            else:
                proof_state = ("open: no outside reader yet (marked). Keep the scope small, "
                               "or let the maker read as the outside reader; never invent a reaction")
        else:
            gaps = []
            if not has_works:
                gaps.append("what works (command + literal output)")
            if not has_outside:
                gaps.append("one outside reaction")
            if gaps:
                proof_state = "BLOCKED: Proof is missing " + ", ".join(gaps)
                blocks.append(proof_state)
            else:
                proof_state = "present"
    else:
        proof_state = "not required yet"

    # Lesson form: anything that is not a link must be an if-then plan.
    bad_lessons = []
    for entry in field(sec, "Lessons"):
        if "](" in entry or entry.startswith("http") or entry.startswith("["):
            continue
        if not IF_THEN.search(entry):
            bad_lessons.append(entry)
    if bad_lessons:
        blocks.append("REFUSED: lesson without if-then form: " + bad_lessons[0])

    # No self-assigned score.
    for raw in text.splitlines():
        line = raw.strip()
        if SCORE_LINE.search(line) and not SCORE_EXCUSE.search(line):
            if re.search(r"(?i)(\d+\s*(/|van)\s*10|\(\s*1\s*-\s*10\s*\)|:\s*\d+\b)", line):
                blocks.append("REFUSED: self-assigned score. If a score is wanted, the maker assigns it: " + line)
                break

    # Open fields, reported, never filled.
    open_fields = [name for name, value in (
        ("Feel", field(sec, "Feel")), ("Done", done), ("Words", words), ("Example", example),
        ("Platform", field(sec, "Platform")), ("Material", field(sec, "Material")),
        ("List", ["shown and answered"] if (list_shown and list_answer) or skipped else []),
        ("Pattern", field(sec, "Pattern")), ("Perspectives", field(sec, "Perspectives")),
        ("Melkor", field(sec, "Melkor")), ("Control", control), ("Proof", proof),
        ("Open question", field(sec, "Open question")),
    ) if not value]

    if ladder_text is not None:
        ladder = check_ladder(ladder_text, climb_after=climb_after, drop_on_reject=drop_on_reject)
        proposals = ladder["proposals"]
        blocks.extend(ladder["errors"])
        notes.extend(ladder["notes"])
        ladder_state = ladder["state"]
    else:
        proposals = []
        ladder_state = "not checked"

    return {
        "mode": mode,
        "size": size,
        "reversible": rev,
        "small_reversible": small_reversible,
        "round": header_value(text, "Round") or "?",
        "gate4": gate4,
        "list": list_gate,
        "brake": brake,
        "gate7": gate7,
        "proof": proof_state,
        "blocks": blocks,
        "open_fields": open_fields,
        "proposals": proposals,
        "ladder": ladder_state,
        "notes": notes,
    }


def parse_thresholds(text: str) -> dict:
    found = {"climb_after": 5, "drop_on_reject": 1}
    m = re.search(r"(?i)(?:drempels|thresholds):\s*(.*)", text)
    if m:
        for key in ("climb_after", "drop_on_reject"):
            km = re.search(rf"{key}\s*=\s*(\d+)", m.group(1))
            if km:
                found[key] = int(km.group(1))
    return found


def check_ladder(ladder_text: str, climb_after: int | None = None, drop_on_reject: int | None = None) -> dict:
    th = parse_thresholds(ladder_text)
    climb_after = th["climb_after"] if climb_after is None else climb_after
    drop_on_reject = th["drop_on_reject"] if drop_on_reject is None else drop_on_reject
    proposals, errors, notes = [], [], []
    rows = 0
    for raw in ladder_text.splitlines():
        line = raw.strip()
        if not line.startswith("|"):
            continue
        cells = [c.strip() for c in line.strip("|").split("|")]
        if len(cells) < 5:
            continue
        if cells[0].lower() in ("vak", "discipline") or set(cells[0]) <= set("-: "):
            continue
        if any("<" in c for c in cells):
            continue
        rows += 1
        row_name, step_raw, outcomes, _les, _datum = cells[:5]
        pattern = cells[5] if len(cells) > 5 else ""
        if not re.fullmatch(r"\d+", step_raw) or not (1 <= int(step_raw) <= 5):
            errors.append(f"ladder: step for {row_name!r} is not a number from 1 to 5: {step_raw!r}")
            continue
        step = int(step_raw)
        low = row_name.lower()
        if any(w in low for w in NEVER_CLIMB) and step > 1:
            errors.append(f"ladder: {row_name!r} never climbs (publishing, money and deleting stay at step 1)")
            continue
        outs = [o.strip().lower() for o in re.split(r"[,;]", outcomes) if o.strip()]
        run_same = 0
        for o in reversed(outs):
            if any(w in o for w in ("ongewijzigd", "unchanged")):
                run_same += 1
            else:
                break
        run_bad = 0
        for o in reversed(outs):
            if any(w in o for w in ("afgekeurd", "rejected")):
                run_bad += 1
            else:
                break
        if run_same >= climb_after and step < 5:
            # Five unchanged is the moment to look, not enough to climb: the pattern must be there.
            values = pattern_values(pattern)
            missing_keys = [name for name, _ in PATTERN_KEYS if is_absent_value(values.get(name, ""))]
            if missing_keys:
                notes.append(
                    f"ladder: {row_name!r}: {run_same} unchanged in a row is the moment to look, "
                    f"not enough to climb: no pattern recorded (missing: {', '.join(missing_keys)}); no proposal"
                )
            else:
                proposals.append(
                    f"ladder: proposal to move {row_name!r} from step {step} to {step + 1} "
                    f"({run_same} unchanged in a row; pattern: {pattern}). The maker says yes."
                )
        if run_bad >= drop_on_reject and step > 1:
            proposals.append(f"ladder: proposal to move {row_name!r} from step {step} to {step - 1} ({run_bad} rejected). The maker says yes.")
    return {"state": f"checked ({rows} rows, climb_after={climb_after}, drop_on_reject={drop_on_reject})",
            "proposals": proposals, "errors": errors, "notes": notes}


def format_report(result: dict, path: str = "") -> str:
    lines = []
    if path:
        lines.append(f"page: {path}")
    lines.append(f"mode: {result.get('mode', 'make')} | round: {result['round']}")
    lines.append(f"gate step 4: {result['gate4']}")
    lines.append(f"list gate: {result.get('list', 'not checked')}")
    lines.append(f"brake: {result['brake']}")
    lines.append(f"gate step 7: {result['gate7']}")
    lines.append(f"proof: {result['proof']}")
    if result.get("open_fields"):
        lines.append("empty (stays empty): " + ", ".join(result["open_fields"]))
    for n in result.get("notes", []):
        lines.append(f"note: {n}")
    if result.get("ladder") and result["ladder"] != "not checked":
        lines.append(f"ladder: {result['ladder']}")
    for p in result.get("proposals", []):
        lines.append(p)
    if result["blocks"]:
        for b in result["blocks"]:
            lines.append(b)
        lines.append("result: BLOCKED")
    else:
        lines.append("result: OPEN")
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Check a Forge project page against its gates.")
    sub = parser.add_subparsers(dest="command", required=True)
    c = sub.add_parser("check", help="check a project page")
    c.add_argument("page")
    c.add_argument("--ladder")
    c.add_argument("--climb-after", type=int)
    c.add_argument("--drop-on-reject", type=int)
    args = parser.parse_args(argv)

    try:
        with open(args.page, encoding="utf-8") as f:
            page_text = f.read()
    except OSError as exc:
        print(f"error: cannot read page: {exc}")
        return 2
    ladder_text = None
    if args.ladder:
        try:
            with open(args.ladder, encoding="utf-8") as f:
                ladder_text = f.read()
        except OSError as exc:
            print(f"error: cannot read ladder: {exc}")
            return 2

    result = check_page(page_text, ladder_text=ladder_text, climb_after=args.climb_after, drop_on_reject=args.drop_on_reject)
    print(format_report(result, path=args.page))
    return 2 if result["blocks"] else 0


if __name__ == "__main__":
    sys.exit(main())
