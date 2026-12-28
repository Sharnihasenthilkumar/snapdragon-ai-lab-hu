"""Automated unit tests for assessments/baseline_assessment.py.

Uses temporary directories so zero fake/test quiz result files are left in the repo.
"""

from __future__ import annotations

from datetime import datetime, timezone
import io
import json
from pathlib import Path
import tempfile
import unittest

from assessments import baseline_assessment as ba


class BaselineAssessmentTests(unittest.TestCase):
    def test_question_bank_structure(self) -> None:
        ba.validate_question_bank(ba.QUESTIONS)
        self.assertEqual(len(ba.QUESTIONS), 15)
        counts = {section: 0 for section in ba.SECTION_ORDER}
        for q in ba.QUESTIONS:
            counts[q.section] += 1
        for section, count in counts.items():
            self.assertEqual(count, 3, f"Section {section} should have 3 questions")

    def test_normalize_choice_valid_and_invalid(self) -> None:
        self.assertEqual(ba.normalize_choice("a"), "A")
        self.assertEqual(ba.normalize_choice("  c "), "C")
        for invalid in ("", "   ", "E", "1", "AB", "A.", "yes", "?"):
            self.assertIsNone(ba.normalize_choice(invalid))

    def test_prompt_for_answer_reprompts_on_invalid_input(self) -> None:
        answers = iter(["", "Z", "12", "  b "])
        output: list[str] = []
        choice = ba.prompt_for_answer(
            question=ba.QUESTIONS[0],
            index=1,
            total=15,
            input_fn=lambda _: next(answers),
            output_fn=output.append,
        )
        self.assertEqual(choice, "B")
        invalid_msgs = [line for line in output if "Invalid input" in line]
        self.assertEqual(len(invalid_msgs), 3)

    def test_evaluate_responses_all_correct(self) -> None:
        correct_answers = [q.correct for q in ba.QUESTIONS]
        fixed_time = datetime(2026, 12, 28, 12, 0, 0, tzinfo=timezone.utc)
        result = ba.evaluate_responses(
            responses=correct_answers,
            student_label="Test Runner",
            completed_at=fixed_time,
        )
        self.assertEqual(result["total_score"], 15)
        self.assertEqual(result["total_questions"], 15)
        self.assertEqual(result["percentage"], 100.0)
        self.assertEqual(result["completed_at"], "2026-12-28T12:00:00+00:00")
        for section in ba.SECTION_ORDER:
            self.assertEqual(result["sections"][section]["score"], 3)
            self.assertEqual(result["sections"][section]["percentage"], 100.0)

    def test_evaluate_responses_mixed_scores(self) -> None:
        # First question wrong in each 3-question section -> 2/3 per section, 10/15 total
        responses = []
        for idx, q in enumerate(ba.QUESTIONS):
            if idx % 3 == 0:
                wrong = "D" if q.correct != "D" else "A"
                responses.append(wrong)
            else:
                responses.append(q.correct)
        result = ba.evaluate_responses(responses=responses)
        self.assertEqual(result["total_score"], 10)
        self.assertEqual(result["percentage"], 66.67)
        for section in ba.SECTION_ORDER:
            self.assertEqual(result["sections"][section]["score"], 2)
            self.assertEqual(result["sections"][section]["percentage"], 66.67)

    def test_evaluate_responses_rejects_bad_length_or_choice(self) -> None:
        with self.assertRaises(ValueError):
            ba.evaluate_responses(["A"] * 14)
        bad = [q.correct for q in ba.QUESTIONS]
        bad[0] = "X"
        with self.assertRaises(ValueError):
            ba.evaluate_responses(bad)

    def test_save_results_creates_json_and_txt_without_overwriting(self) -> None:
        correct_answers = [q.correct for q in ba.QUESTIONS]
        result = ba.evaluate_responses(correct_answers, student_label="Temp Test")

        with tempfile.TemporaryDirectory() as tmp:
            out_dir = Path(tmp)
            # Same prefix twice -> second run must NOT overwrite first
            j1, t1 = ba.save_results(result, output_dir=out_dir, prefix="attempt")
            j2, t2 = ba.save_results(
                result, output_dir=out_dir, prefix="attempt", output_fn=lambda _: None
            )
            self.assertNotEqual(j1, j2)
            self.assertNotEqual(t1, t2)
            self.assertTrue(j1.exists() and t1.exists())
            self.assertTrue(j2.exists() and t2.exists())

            loaded = json.loads(j1.read_text(encoding="utf-8"))
            self.assertEqual(loaded["total_score"], 15)
            self.assertEqual(loaded["total_questions"], 15)
            txt = t1.read_text(encoding="utf-8")
            self.assertIn("Total Score   : 15 / 15 (100.00%)", txt)
            self.assertIn("No Snapdragon NPU hardware execution", txt)

            # Timestamped reruns produce unique files too
            t_a = datetime(2026, 12, 28, 10, 0, 0, 100000, tzinfo=timezone.utc)
            t_b = datetime(2026, 12, 28, 10, 0, 0, 200000, tzinfo=timezone.utc)
            j_ts1, _ = ba.save_results(result, output_dir=out_dir, now=t_a)
            j_ts2, _ = ba.save_results(result, output_dir=out_dir, now=t_b)
            self.assertNotEqual(j_ts1, j_ts2)

    def test_full_run_with_invalid_inputs_and_temp_output(self) -> None:
        inputs = ["", "invalid", "Q"]
        for q in ba.QUESTIONS:
            inputs.append(q.correct.lower())
        it = iter(inputs)
        buf = io.StringIO()

        with tempfile.TemporaryDirectory() as tmp:
            result = ba.run_assessment(
                output_dir=Path(tmp),
                input_fn=lambda _: next(it),
                output_fn=lambda msg: buf.write(msg + "\n"),
            )
            self.assertEqual(result["total_score"], 15)
            created_json = list(Path(tmp).glob("*.json"))
            created_txt = list(Path(tmp).glob("*.txt"))
            self.assertEqual(len(created_json), 1)
            self.assertEqual(len(created_txt), 1)
            self.assertIn("Invalid input", buf.getvalue())


if __name__ == "__main__":
    unittest.main()
