"""Tests for the Forge page check: gates, brake, lessons, score, control, proof, trust ladder."""

from __future__ import annotations

import hashlib
import pathlib
import subprocess
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
SKILL_DIR = ROOT / "skill" if (ROOT / "skill").is_dir() else ROOT
sys.path.insert(0, str(ROOT / "tools"))


def skill_files() -> list[pathlib.Path]:
    """The files that make up the installed skill (not CHANGES, tools or tests)."""
    paths = [SKILL_DIR / "SKILL.md", SKILL_DIR / "README.md"]
    for name in ("references", "templates"):
        paths.extend(sorted((SKILL_DIR / name).rglob("*")))
    return [p for p in paths if p.is_file()]


import forge_page as fp  # noqa: E402

SECTIONS = ["Feel", "Done", "Change", "Words", "Example", "Platform", "Material", "Lessons", "List",
            "Rounds", "Pattern", "Perspectives", "Melkor", "Control", "Decisions", "Proof", "Open question"]


def make_page(values: dict | None = None, mode: str = "make", header: str | None = None) -> str:
    values = values or {}
    head = header or f"Mandate: test | Mode: {mode} | Round: 4"
    out = ["# Project page: test", "", head, ""]
    for name in SECTIONS:
        out.append(f"## {name}")
        val = values.get(name)
        if val:
            if isinstance(val, (list, tuple)):
                out.extend(val)
            else:
                out.append(val)
        else:
            out.append("(empty)")
        out.append("")
    return "\n".join(out)


FULL = {
    "Feel": "De koper ziet in een oogopslag wat er terugkwam.",
    "Done": "De pagina werkt op een telefoon in minder dan een seconde.",
    "Words": ["- twee kanten | uitleg van de maker: zender en ontvanger met ruis ertussen"],
    "Example": ["- Buffer | wat daar goed aan is: een teken dat naast de naam blijft staan"],
    "List": ["- shown to the maker: de onderdelen uit het gesprek", "- not on the list: de maker noemde er nog een, toegevoegd"],
    "Control": ["- controle: @reviewer (niet de maker) | tegen: Feel, Done, Words, Example | uitslag: holds | bewijs: 94 klikstappen groen"],
    "Decisions": ["- versie A | reden: korter | verworpen: B want traag, C want te druk"],
    "Proof": ["- werkt: python3 -m unittest -> Ran 12 tests OK", "- wat een ander ervan vond: @reviewer zei dat de kern klopt"],
}


class GateTests(unittest.TestCase):
    def test_template_blocks_step_4_and_names_the_missing_fields(self):
        text = (SKILL_DIR / "templates" / "project-page.md").read_text(encoding="utf-8")
        r = fp.check_page(text)
        self.assertIn("BLOCKED: step 4 waits for Words, Example, Done", r["gate4"])
        self.assertTrue(any("step 4 waits for" in b for b in r["blocks"]))

    def test_complete_page_is_open(self):
        r = fp.check_page(make_page(FULL))
        self.assertEqual(r["gate4"], "open")
        self.assertEqual(r["gate7"], "open")
        self.assertEqual(r["proof"], "present")
        self.assertEqual(r["blocks"], [])

    def test_three_rejected_rounds_trigger_the_brake(self):
        page = make_page({**FULL, "Rounds": [
            "- r1 | afgekeurd | reden: geen eindteken",
            "- r2 | afgekeurd | reden: geen eindteken",
            "- r3 | afgekeurd | reden: geen eindteken",
        ]})
        r = fp.check_page(page)
        self.assertIn("holds: 3 rejected rounds in a row", r["brake"])
        self.assertIn("step 2", r["brake"])

    def test_approved_round_resets_the_count(self):
        page = make_page({**FULL, "Rounds": [
            "- r1 | afgekeurd | reden: x",
            "- r2 | goedgekeurd | reden: gekozen",
            "- r3 | afgekeurd | reden: x",
            "- r4 | afgekeurd | reden: x",
        ]})
        r = fp.check_page(page)
        self.assertEqual(r["brake"], "clear")

    def test_short_mode_skips_all_gates(self):
        r = fp.check_page(make_page({"Rounds": ["- r1 | afgekeurd | reden: x", "- r2 | afgekeurd | reden: x", "- r3 | afgekeurd | reden: x"]},
                                    mode="short"))
        self.assertEqual(r["mode"], "short")
        self.assertTrue(r["small_reversible"])
        self.assertEqual(r["gate4"], "skipped (short)")
        self.assertEqual(r["list"], "skipped (short)")
        self.assertEqual(r["brake"], "skipped (short)")
        self.assertEqual(r["gate7"], "skipped (short)")
        self.assertEqual(r["proof"], "skipped (short)")
        self.assertEqual(r["blocks"], [])

    def test_think_mode_has_no_project_page_gates(self):
        r = fp.check_page(make_page({"Rounds": ["- r1 | afgekeurd | reden: x", "- r2 | afgekeurd | reden: x", "- r3 | afgekeurd | reden: x"]},
                                    mode="think"))
        self.assertEqual(r["mode"], "think")
        self.assertEqual(r["gate4"], "skipped (think: no project page)")
        self.assertEqual(r["list"], "skipped (think: no project page)")
        self.assertEqual(r["brake"], "skipped (think: no project page)")
        self.assertEqual(r["blocks"], [])

    def test_old_size_header_still_counts_as_short(self):
        r = fp.check_page(make_page(FULL, header="Mandate: test | Size: small | Reversible: yes | Round: 4"))
        self.assertEqual(r["mode"], "short")
        self.assertEqual(r["gate4"], "skipped (short)")
        self.assertEqual(r["blocks"], [])

    def test_mode_header_reads_dutch_and_english(self):
        self.assertEqual(fp.parse_mode("Mode: kort | Round: 1"), "short")
        self.assertEqual(fp.parse_mode("Mode: denken | Round: 1"), "think")
        self.assertEqual(fp.parse_mode("Mode: maken | Round: 1"), "make")
        self.assertEqual(fp.parse_mode("Mode: make | Round: 1"), "make")
        self.assertEqual(fp.parse_mode("Mode: <short, think or make> | Round: <n>"), "make")
        self.assertEqual(fp.parse_mode("Mandate: x | Round: 1"), "make")

    def test_control_must_exist_before_the_maker_sees_it(self):
        values = dict(FULL)
        values.pop("Control")
        r = fp.check_page(make_page(values))
        self.assertTrue(r["gate7"].startswith("BLOCKED: step 7 waits for Control"))

    def test_control_with_empty_note_is_blocked(self):
        values = dict(FULL)
        values["Control"] = ["(leeg: geen van de vijf ontwerpronden is gekeurd)"]
        r = fp.check_page(make_page(values))
        self.assertTrue(r["gate7"].startswith("BLOCKED: step 7 waits for Control"))
        self.assertTrue(any("step 7 waits for Control" in b for b in r["blocks"]))

    def test_control_with_label_and_empty_is_blocked(self):
        values = dict(FULL)
        values["Control"] = ["- controle: (leeg)", "- tegen: (leeg: nog niemand gekeken)"]
        r = fp.check_page(make_page(values))
        self.assertTrue(r["gate7"].startswith("BLOCKED: step 7 waits for Control"))

    def test_failed_control_returns_to_the_author(self):
        values = dict(FULL)
        values["Control"] = ["- controle: @reviewer (niet de maker) | tegen: Done | uitslag: faalt op Done | bewijs: 3 seconden"]
        r = fp.check_page(make_page(values))
        self.assertIn("returns the work to its author", r["gate7"])
        self.assertIn("gate step 7", fp.format_report(r))

    def test_proof_needs_a_test_and_an_outside_reaction(self):
        values = dict(FULL)
        values["Proof"] = ["- werkt: python3 -m unittest -> OK"]
        r = fp.check_page(make_page(values))
        self.assertIn("BLOCKED: Proof is missing one outside reaction", r["proof"])

    def test_proof_with_template_labels_and_empty_is_blocked(self):
        values = dict(FULL)
        values["Proof"] = ["- werkt: (leeg)", "- wat een ander ervan vond: (leeg)"]
        r = fp.check_page(make_page(values))
        self.assertTrue(r["proof"].startswith("BLOCKED: after the choice: Proof missing"))
        self.assertTrue(any("Proof missing" in b for b in r["blocks"]))

    def test_proof_with_empty_note_is_blocked(self):
        values = dict(FULL)
        values["Proof"] = ["- werkt: (leeg: nog niet getest)", "- wat een ander ervan vond: (leeg: niemand gevraagd)"]
        r = fp.check_page(make_page(values))
        self.assertTrue(r["proof"].startswith("BLOCKED: after the choice: Proof missing"))

    def test_proof_marked_no_outside_is_open_with_its_own_message(self):
        values = dict(FULL)
        values["Proof"] = ["- werkt: python3 -m unittest -> Ran 12 tests OK",
                           "- wat een ander ervan vond: (nog niemand)"]
        r = fp.check_page(make_page(values))
        self.assertTrue(r["proof"].startswith("open: no outside reader yet (marked)"))
        self.assertIn("never invent a reaction", r["proof"])
        self.assertEqual(r["blocks"], [])

    def test_proof_marked_no_outside_english(self):
        values = dict(FULL)
        values["Proof"] = ["- works: python3 -m unittest -> Ran 12 tests OK",
                           "- heard: (no one yet)"]
        r = fp.check_page(make_page(values))
        self.assertTrue(r["proof"].startswith("open: no outside reader yet (marked)"))
        self.assertEqual(r["blocks"], [])

    def test_proof_values_with_negation_do_not_count(self):
        values = dict(FULL)
        values["Proof"] = ["- werkt: niks", "- wat een ander ervan vond: mooi"]
        r = fp.check_page(make_page(values))
        self.assertTrue(r["proof"].startswith("BLOCKED: Proof is missing what works"))
        self.assertTrue(any("Proof is missing" in b for b in r["blocks"]))

    def test_proof_bare_yes_and_nobody_do_not_count(self):
        values = dict(FULL)
        values["Proof"] = ["- werkt: ja", "- wat een ander ervan vond: niemand"]
        r = fp.check_page(make_page(values))
        self.assertTrue(r["proof"].startswith("BLOCKED: Proof is missing what works"))
        self.assertIn("one outside reaction", r["proof"])

    def test_proof_real_test_with_nobody_as_outside_is_blocked(self):
        values = dict(FULL)
        values["Proof"] = ["- werkt: python3 -m unittest -> Ran 12 tests OK",
                           "- wat een ander ervan vond: niemand"]
        r = fp.check_page(make_page(values))
        self.assertEqual(r["proof"], "BLOCKED: Proof is missing one outside reaction")

    def test_proof_negated_test_with_real_outside_is_blocked(self):
        values = dict(FULL)
        values["Proof"] = ["- werkt: niets",
                           "- wat een ander ervan vond: @reviewer zei dat de kern klopt"]
        r = fp.check_page(make_page(values))
        self.assertTrue(r["proof"].startswith("BLOCKED: Proof is missing what works"))

    def test_proof_nobody_has_seen_it_is_not_a_reaction(self):
        values = dict(FULL)
        values["Proof"] = ["- werkt: python3 -m unittest -> Ran 12 tests OK",
                           "- wat een ander ervan vond: niemand heeft het gezien"]
        r = fp.check_page(make_page(values))
        self.assertEqual(r["proof"], "BLOCKED: Proof is missing one outside reaction")
        self.assertIn(r["proof"], r["blocks"])

    def test_proof_no_one_has_seen_it_english_is_not_a_reaction(self):
        values = dict(FULL)
        values["Proof"] = ["- works: python3 -m unittest -> Ran 12 tests OK",
                           "- heard: no one has seen it"]
        r = fp.check_page(make_page(values))
        self.assertEqual(r["proof"], "BLOCKED: Proof is missing one outside reaction")

    def test_proof_nog_niemand_sentence_is_not_a_reaction(self):
        values = dict(FULL)
        values["Proof"] = ["- werkt: python3 -m unittest -> Ran 12 tests OK",
                           "- vond: er is nog niemand"]
        r = fp.check_page(make_page(values))
        self.assertEqual(r["proof"], "BLOCKED: Proof is missing one outside reaction")

    def test_proof_negation_in_the_middle_is_not_a_reaction(self):
        values = dict(FULL)
        values["Proof"] = ["- werkt: python3 -m unittest -> Ran 12 tests OK",
                           "- vond: ik heb het aan niemand laten zien"]
        r = fp.check_page(make_page(values))
        self.assertEqual(r["proof"], "BLOCKED: Proof is missing one outside reaction")
        self.assertIn(r["proof"], r["blocks"])

    def test_proof_negation_in_the_middle_english_is_not_a_reaction(self):
        values = dict(FULL)
        values["Proof"] = ["- works: python3 -m unittest -> Ran 12 tests OK",
                           "- heard: I showed it to no one"]
        r = fp.check_page(make_page(values))
        self.assertEqual(r["proof"], "BLOCKED: Proof is missing one outside reaction")

    def test_proof_marked_no_outside_still_needs_the_test(self):
        values = dict(FULL)
        values["Proof"] = ["- wat een ander ervan vond: (nog niemand)"]
        r = fp.check_page(make_page(values))
        self.assertEqual(r["proof"], "BLOCKED: Proof is missing what works (command + literal output)")
        self.assertIn(r["proof"], r["blocks"])


class ListGateTests(unittest.TestCase):
    def test_complete_page_list_gate_is_open(self):
        r = fp.check_page(make_page(FULL))
        self.assertEqual(r["list"], "open")
        self.assertEqual(r["blocks"], [])

    def test_template_blocks_on_the_list_shown(self):
        text = (SKILL_DIR / "templates" / "project-page.md").read_text(encoding="utf-8")
        r = fp.check_page(text)
        self.assertTrue(r["list"].startswith("BLOCKED: step 4 waits for the list shown to the maker"))
        self.assertIn("what is not on this list?", r["list"])
        self.assertIn("List", r["open_fields"])

    def test_list_without_the_makers_answer_blocks_step_4(self):
        values = dict(FULL)
        values["List"] = ["- shown to the maker: de onderdelen uit het gesprek"]
        r = fp.check_page(make_page(values))
        self.assertEqual(r["list"], 'BLOCKED: step 4 waits for the maker\'s answer to "what is not on this list?" (## List)')
        self.assertIn(r["list"], r["blocks"])
        self.assertIn("List", r["open_fields"])

    def test_answer_marked_empty_blocks_step_4(self):
        values = dict(FULL)
        values["List"] = ["- shown to the maker: de onderdelen uit het gesprek",
                          "- not on the list: (empty: nog niet aan de maker gevraagd)"]
        r = fp.check_page(make_page(values))
        self.assertTrue(r["list"].startswith('BLOCKED: step 4 waits for the maker\'s answer'))
        self.assertIn(r["list"], r["blocks"])

    def test_answer_without_the_list_shown_blocks_step_4(self):
        values = dict(FULL)
        values["List"] = ["- not on the list: niets ontbreekt volgens de maker"]
        r = fp.check_page(make_page(values))
        self.assertTrue(r["list"].startswith("BLOCKED: step 4 waits for the list shown to the maker"))
        self.assertIn(r["list"], r["blocks"])


class SkillContentTests(unittest.TestCase):
    def test_skill_md_names_three_modes_and_the_list_question(self):
        text = (SKILL_DIR / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn("Three modes", text)
        self.assertIn("| short |", text)
        self.assertIn("| think |", text)
        self.assertIn("| make |", text)
        self.assertIn('"What is not on this list?"', text)
        self.assertIn("maker's file", text)

    def test_skill_md_names_its_own_growth_rule(self):
        text = (SKILL_DIR / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn("## Growth", text)
        self.assertIn("postmortem", text)
        self.assertIn("maker approves", text)
        self.assertIn("CHANGES", text)
        self.assertIn("never changes itself unasked", text)

    def test_skill_md_stays_within_its_word_budget(self):
        text = (SKILL_DIR / "SKILL.md").read_text(encoding="utf-8")
        self.assertLessEqual(len(text.split()), 1775)

    def test_skill_folder_carries_no_version_names(self):
        import re
        bad = re.compile(r"\bv[0-9]+\b|\bV[0-9]+\b|Forge [0-9]")
        for path in skill_files():
            hits = bad.findall(path.read_text(encoding="utf-8", errors="ignore"))
            self.assertEqual(hits, [], f"{path} still names a version: {hits[:3]}")

    def test_skill_folder_holds_no_maker_data(self):
        import re
        bad = re.compile(r"(?i)/Users|~/code|~/.hermes|dubedge|hermes|affinity|€|184 tests|120 per uur|prettigst om te lezen")
        for path in skill_files():
            text = path.read_text(encoding="utf-8", errors="ignore")
            if path == SKILL_DIR / "README.md":  # the install table names the runtime and its folder
                text = text.replace("| Hermes Agent | `~/.hermes/skills/forge/` |", "")
            hits = bad.findall(text)
            self.assertEqual(hits, [], f"{path} holds maker data: {hits[:3]}")

    def test_maker_file_template_holds_only_choices_and_words(self):
        text = (SKILL_DIR / "templates" / "maker.md").read_text(encoding="utf-8")
        self.assertIn("## Choices", text)
        self.assertIn("maker's words", text)
        self.assertIn("Never a profile", text)
        self.assertIn("can open, read and change", text)
        self.assertNotIn("score", text.lower().replace("no scores", ""))


class LessonAndScoreTests(unittest.TestCase):
    def test_tip_without_if_then_is_refused(self):
        r = fp.check_page(make_page({**FULL, "Lessons": ["- Tip: kijk eerst naar het knelpunt"]}))
        self.assertTrue(any("lesson without if-then form" in b for b in r["blocks"]))

    def test_if_then_lesson_and_link_are_accepted(self):
        r = fp.check_page(make_page({**FULL, "Lessons": [
            "- Als drie rondes zijn afgekeurd, dan vraag ik om een schets. (bron: postmortem-this L-027)",
            "- [L-027](../../lessons.md#L-027)",
        ]}))
        self.assertEqual(r["blocks"], [])
        r_en = fp.check_page(make_page({**FULL, "Lessons": [
            "- If three rounds are rejected, then I ask for a sketch. (source: lessons)",
        ]}))
        self.assertEqual(r_en["blocks"], [])

    def test_self_assigned_score_is_refused(self):
        r = fp.check_page(make_page(FULL) + "\n\nScore (1-10): 8\n")
        self.assertTrue(any("self-assigned score" in b for b in r["blocks"]))

    def test_score_assigned_by_the_maker_is_allowed(self):
        r = fp.check_page(make_page(FULL) + "\n\nScore (1-10): 8, toegekend door de maker\n")
        self.assertEqual(r["blocks"], [])


class LadderTests(unittest.TestCase):
    LADDER = (
        "# Trust ladder\n\nThresholds: climb_after=5, drop_on_reject=1\n\n"
        "| Discipline | Step | Last outcomes | Lesson | Date | Pattern |\n|---|---|---|---|---|---|\n"
        "| Design and image | {step} | {outcomes} | If three rounds are rejected, then I ask for a sketch | 2026-12-28 | {pattern} |\n"
    )
    PATTERN = "pattern: tasks=3 different briefs; control missed=the 16 px check; lessons=L-027 applied"

    def _ladder(self, outcomes, step=1, pattern="", thresholds="climb_after=5, drop_on_reject=1"):
        text = self.LADDER.format(step=step, outcomes=outcomes, pattern=pattern)
        return text.replace("climb_after=5, drop_on_reject=1", thresholds)

    def test_five_unchanged_with_a_pattern_propose_a_climb(self):
        res = fp.check_ladder(self._ladder("unchanged, unchanged, unchanged, unchanged, unchanged", pattern=self.PATTERN))
        props = [p for p in res["proposals"] if "proposal to move 'Design and image' from step 1 to 2" in p]
        self.assertEqual(len(props), 1)
        self.assertIn("pattern: tasks=3 different briefs", props[0])
        self.assertIn("maker says yes", props[0])
        self.assertEqual(res["errors"], [])

    def test_five_unchanged_without_a_pattern_is_only_the_moment_to_look(self):
        res = fp.check_ladder(self._ladder("unchanged, unchanged, unchanged, unchanged, unchanged"))
        self.assertEqual(res["proposals"], [])
        self.assertTrue(any("moment to look" in n and "no pattern recorded" in n for n in res["notes"]))

    def test_five_unchanged_with_half_a_pattern_does_not_propose(self):
        res = fp.check_ladder(self._ladder("unchanged, unchanged, unchanged, unchanged, unchanged",
                                           pattern="pattern: tasks=3 different briefs; control missed=nothing"))
        self.assertEqual(res["proposals"], [])
        self.assertTrue(any("no pattern recorded (missing: control, lessons)" in n for n in res["notes"]))

    def test_dutch_pattern_words_are_read(self):
        res = fp.check_ladder(self._ladder("ongewijzigd, ongewijzigd, ongewijzigd, ongewijzigd, ongewijzigd",
                                           pattern="patroon: opdrachten=vier verschillende; controle miste=de 16 px-check; lessen=L-027 toegepast"))
        self.assertTrue(any("proposal to move" in p for p in res["proposals"]))

    def test_pattern_words_with_negated_values_do_not_propose(self):
        res = fp.check_ladder(self._ladder("ongewijzigd, ongewijzigd, ongewijzigd, ongewijzigd, ongewijzigd",
                                           pattern="opdrachten: geen; controle: niets; lessen: nee"))
        self.assertEqual(res["proposals"], [])
        self.assertTrue(any("missing: tasks, control, lessons" in n for n in res["notes"]))

    def test_pattern_with_half_negated_values_does_not_propose(self):
        res = fp.check_ladder(self._ladder("unchanged, unchanged, unchanged, unchanged, unchanged",
                                           pattern="pattern: tasks=4 different briefs; control missed=none; lessons=yes"))
        self.assertEqual(res["proposals"], [])
        self.assertTrue(any("missing: control, lessons" in n for n in res["notes"]))

    def test_a_rejection_proposes_a_step_down(self):
        text = self._ladder("unchanged, unchanged, unchanged, unchanged, unchanged, rejected", step=3, pattern=self.PATTERN)
        res = fp.check_ladder(text)
        self.assertTrue(any("from step 3 to 2" in p for p in res["proposals"]))

    def test_thresholds_are_configurable(self):
        text = self._ladder("unchanged, unchanged, unchanged", pattern=self.PATTERN)
        self.assertEqual(fp.check_ladder(text)["proposals"], [])
        res = fp.check_ladder(text, climb_after=3)
        self.assertTrue(any("from step 1 to 2" in p for p in res["proposals"]))

    def test_thresholds_read_from_english_and_dutch_lines(self):
        self.assertEqual(fp.parse_thresholds("Thresholds: climb_after=3, drop_on_reject=2"),
                         {"climb_after": 3, "drop_on_reject": 2})
        self.assertEqual(fp.parse_thresholds("Drempels: climb_after=4, drop_on_reject=3"),
                         {"climb_after": 4, "drop_on_reject": 3})
        text = self._ladder("unchanged, unchanged, unchanged", pattern=self.PATTERN, thresholds="climb_after=3, drop_on_reject=2")
        res = fp.check_ladder(text)
        self.assertIn("climb_after=3, drop_on_reject=2", res["state"])
        self.assertTrue(any("from step 1 to 2" in p for p in res["proposals"]))

    def test_template_has_no_ladder_errors(self):
        text = (SKILL_DIR / "templates" / "ladder.md").read_text(encoding="utf-8")
        res = fp.check_ladder(text)
        self.assertEqual(res["errors"], [])
        self.assertEqual(res["proposals"], [])
        self.assertEqual(res["notes"], [])

    def test_publishing_money_and_deleting_never_climb(self):
        text = self._ladder("unchanged, unchanged, unchanged, unchanged, unchanged", step=2, pattern=self.PATTERN)
        text = text.replace("Design and image", "Publishing")
        res = fp.check_ladder(text)
        self.assertTrue(any("never climbs" in e for e in res["errors"]))

    def test_ladder_is_never_rewritten(self):
        text = self._ladder("unchanged, unchanged, unchanged, unchanged, unchanged", pattern=self.PATTERN)
        with tempfile.TemporaryDirectory() as tmp:
            path = pathlib.Path(tmp) / "ladder.md"
            path.write_text(text, encoding="utf-8")
            before = hashlib.sha256(path.read_bytes()).hexdigest()
            res = fp.check_ladder(path.read_text(encoding="utf-8"))
            after = hashlib.sha256(path.read_bytes()).hexdigest()
            self.assertEqual(before, after)
            self.assertTrue(any("maker says yes" in p for p in res["proposals"]))


class ExampleTests(unittest.TestCase):
    def setUp(self):
        if not (ROOT / "examples").is_dir():
            self.skipTest("examples/ is not part of the published skill repository")

    def test_dubedge_page_after_round_3_fires_the_brake(self):
        text = (ROOT / "examples" / "dubedge" / "project-page-na-ronde-3.md").read_text(encoding="utf-8")
        r = fp.check_page(text)
        self.assertIn("holds:", r["brake"])
        self.assertIn("step 2", r["brake"])

    def test_dubedge_full_page_blocks_on_done_control_and_proof(self):
        text = (ROOT / "examples" / "dubedge" / "project-page.md").read_text(encoding="utf-8")
        r = fp.check_page(text, ladder_text=(ROOT / "examples" / "dubedge" / "ladder.md").read_text(encoding="utf-8"))
        self.assertEqual(r["gate4"], "BLOCKED: step 4 waits for Done")
        self.assertTrue(r["gate7"].startswith("BLOCKED: step 7 waits for Control"))
        self.assertIn("BLOCKED: after the choice: Proof missing", r["proof"])
        self.assertIn("Done", r["open_fields"])
        self.assertIn("Control", r["open_fields"])


class CliTests(unittest.TestCase):
    def test_cli_exit_codes(self):
        if not (ROOT / "examples").is_dir():
            self.skipTest("examples/ is not part of the published skill repository")
        script = str(ROOT / "tools" / "forge_page.py")
        p_open = subprocess.run([sys.executable, script, "check", str(ROOT / "examples" / "dubedge" / "project-page-na-ronde-3.md")],
                                capture_output=True, text=True, cwd=str(ROOT))
        self.assertEqual(p_open.returncode, 2)
        self.assertIn("brake: holds", p_open.stdout)
        with tempfile.TemporaryDirectory() as tmp:
            page = pathlib.Path(tmp) / "page.md"
            page.write_text(make_page(FULL), encoding="utf-8")
            p_ok = subprocess.run([sys.executable, script, "check", str(page)], capture_output=True, text=True, cwd=str(ROOT))
            self.assertEqual(p_ok.returncode, 0, p_ok.stdout)
            self.assertIn("result: OPEN", p_ok.stdout)


class LogbookTests(unittest.TestCase):
    def test_round_without_outcome_is_noted(self):
        page = make_page({**FULL, "Rounds": ["- r1 | afgekeurd | reden: x"]})
        r = fp.check_page(page)
        self.assertTrue(any("outcome" in n for n in r["notes"]))

    def test_round_with_change_and_outcome_is_clean(self):
        page = make_page({**FULL, "Rounds": ["- r1 | afgekeurd | wijziging: andere snede | uitkomst: niet gebruiken | reden: x"]})
        r = fp.check_page(page)
        self.assertEqual(r["notes"], [])

    def test_english_round_line_is_clean(self):
        page = make_page({**FULL, "Rounds": ["- r1 | rejected | change: other cut | outcome: discarded | reason: x"]})
        r = fp.check_page(page)
        self.assertEqual(r["notes"], [])
        self.assertEqual(r["brake"], "clear")


if __name__ == "__main__":
    unittest.main()
