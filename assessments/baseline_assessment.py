#!/usr/bin/env python3
"""Week 1 Baseline Assessment CLI Quiz for Snapdragon AI Lab Challenge #81.

Uses Python standard library only.
Execution mode: CPU CLI demo (no Snapdragon NPU hardware execution claimed).
Saves timestamped JSON and TXT reports without overwriting prior attempts.
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass
from datetime import datetime
import json
from pathlib import Path
import sys
from typing import Callable, Dict, List, Optional, Sequence, Tuple


VALID_CHOICES = ("A", "B", "C", "D")
DEFAULT_OUTPUT_DIR = Path(__file__).resolve().parent / "results"
EXECUTION_MODE = "CPU CLI demo (Python standard library only; no NPU execution)"

SECTION_ORDER: Tuple[str, ...] = (
    "Hardware & Compute Basics",
    "OS & File Management",
    "Command-Line Basics",
    "Digital Safety Awareness",
    "AI Computing & Problem-Solving",
)


@dataclass(frozen=True)
class Question:
    """Represents a single multiple-choice assessment question."""

    qid: str
    section: str
    prompt: str
    options: Dict[str, str]
    correct: str
    explanation: str


QUESTIONS: Tuple[Question, ...] = (
    # --- Hardware & Compute Basics (3) ---
    Question(
        qid="HC-1",
        section="Hardware & Compute Basics",
        prompt="Which component provides fast, volatile memory for active programs and data that clears when power is turned off?",
        options={
            "A": "RAM (Random Access Memory)",
            "B": "SSD (Solid-State Drive)",
            "C": "BIOS/UEFI firmware chip",
            "D": "Power Supply Unit (PSU)",
        },
        correct="A",
        explanation="RAM holds active instructions and data temporarily for fast CPU access and is cleared on shutdown.",
    ),
    Question(
        qid="HC-2",
        section="Hardware & Compute Basics",
        prompt="Which processor block is specifically designed to accelerate parallel matrix and tensor operations for supported on-device AI inference?",
        options={
            "A": "Network Interface Card (NIC)",
            "B": "Neural Processing Unit (NPU)",
            "C": "CMOS battery controller",
            "D": "Optical disc drive",
        },
        correct="B",
        explanation="An NPU is tailored for energy-efficient AI inference workloads when compatible hardware and runtime providers are present.",
    ),
    Question(
        qid="HC-3",
        section="Hardware & Compute Basics",
        prompt="What is the primary role of an SSD compared to a CPU?",
        options={
            "A": "Executing arithmetic and logic instructions",
            "B": "Regulating display refresh rates",
            "C": "Providing persistent, non-volatile storage for the OS and files",
            "D": "Assigning IP addresses on a local network",
        },
        correct="C",
        explanation="An SSD keeps files and the operating system stored persistently without power, while the CPU executes instructions.",
    ),
    # --- OS & File Management (3) ---
    Question(
        qid="OS-1",
        section="OS & File Management",
        prompt="What is the core responsibility of an operating system (OS)?",
        options={
            "A": "Compiling every script automatically before execution",
            "B": "Managing hardware resources and providing services for users and applications",
            "C": "Replacing the need for backups and version control",
            "D": "Guaranteeing zero software bugs in user scripts",
        },
        correct="B",
        explanation="The OS coordinates CPU, memory, storage, devices, permissions, and processes so applications can run safely.",
    ),
    Question(
        qid="OS-2",
        section="OS & File Management",
        prompt="How does a relative file path differ from an absolute file path?",
        options={
            "A": "A relative path is always encrypted; an absolute path is plain text",
            "B": "A relative path starts from the current working directory; an absolute path starts from the root or drive",
            "C": "An absolute path only works for Python files",
            "D": "A relative path cannot reference folders",
        },
        correct="B",
        explanation="Relative paths resolve from your current working directory, making repository links portable across machines.",
    ),
    Question(
        qid="OS-3",
        section="OS & File Management",
        prompt="Which habit best keeps a technical project repository clean and maintainable?",
        options={
            "A": "Putting all code, notes, temporary logs, and screenshots loosely in one folder",
            "B": "Organizing code, docs, assessments, and evidence into clear folders alongside a .gitignore",
            "C": "Saving multiple copies named final_v1, final_v2_really_final in the root",
            "D": "Checking cache folders and virtual environments into Git so nothing is ignored",
        },
        correct="B",
        explanation="Structured folders and a .gitignore keep source files organized and prevent noisy or sensitive files from entering Git history.",
    ),
    # --- Command-Line Basics (3) ---
    Question(
        qid="CL-1",
        section="Command-Line Basics",
        prompt="What does the command `cd ..` do in PowerShell, Command Prompt, and Linux/macOS shells?",
        options={
            "A": "Deletes the current directory",
            "B": "Moves up one level to the parent directory",
            "C": "Lists hidden files inside the current directory",
            "D": "Creates a new empty folder named ..",
        },
        correct="B",
        explanation="The `..` reference points to the parent directory of your current working location.",
    ),
    Question(
        qid="CL-2",
        section="Command-Line Basics",
        prompt="Why should you run `git status` and `git diff` before creating a Git commit?",
        options={
            "A": "To automatically push changes to GitHub without review",
            "B": "To inspect modified/untracked files and avoid committing errors or secrets",
            "C": "To format Python docstrings automatically",
            "D": "To permanently delete previous commits",
        },
        correct="B",
        explanation="Reviewing status and diff catches accidental edits, generated caches, and leaked credentials before they enter Git history.",
    ),
    Question(
        qid="CL-3",
        section="Command-Line Basics",
        prompt="Which command safely checks which Python interpreter version is available in your terminal?",
        options={
            "A": "python --version (or python3 --version)",
            "B": "python --delete-cache",
            "C": "pip install version",
            "D": "git check-python",
        },
        correct="A",
        explanation="Running `python --version` (or `python3 --version`) prints the active interpreter version without modifying anything.",
    ),
    # --- Digital Safety Awareness (3) ---
    Question(
        qid="DS-1",
        section="Digital Safety Awareness",
        prompt="Why must `.env` files, API keys, tokens, and passwords never be committed to a Git repository?",
        options={
            "A": "Git cannot store plain-text files",
            "B": "Committed secrets remain in Git history and can be exposed to anyone with repository access",
            "C": "They slow down Python syntax checking",
            "D": "They automatically corrupt Markdown documentation",
        },
        correct="B",
        explanation="Even if deleted in a later commit, secrets remain visible in Git history until rotated and purged.",
    ),
    Question(
        qid="DS-2",
        section="Digital Safety Awareness",
        prompt="Which message is a strong indicator of a phishing attempt?",
        options={
            "A": "An offline lab worksheet stored in your local repository",
            "B": "An urgent email demanding you enter your password on an unfamiliar look-alike URL",
            "C": "An official documentation page explaining Python standard library modules",
            "D": "A version check message printed by `git --version`",
        },
        correct="B",
        explanation="Urgency paired with unfamiliar or misspelled links asking for credentials is a classic phishing red flag.",
    ),
    Question(
        qid="DS-3",
        section="Digital Safety Awareness",
        prompt="How does Multi-Factor Authentication (MFA) improve account security?",
        options={
            "A": "It allows reusing the same password across every site safely",
            "B": "It replaces the need for HTTPS connections",
            "C": "It requires an additional verification factor beyond a password",
            "D": "It disables all software updates on the device",
        },
        correct="C",
        explanation="MFA adds an extra factor (such as an authenticator code or security key) so a leaked password alone is not enough.",
    ),
    # --- AI Computing & Problem-Solving (3) ---
    Question(
        qid="AI-1",
        section="AI Computing & Problem-Solving",
        prompt="Before claiming that an AI demo ran on a Snapdragon NPU, what must be verified first?",
        options={
            "A": "Only that the project README mentions Snapdragon",
            "B": "The actual hardware platform and active execution provider/runtime used during execution",
            "C": "That the laptop has a dark-mode terminal theme",
            "D": "That the script used random synthetic numbers",
        },
        correct="B",
        explanation="Hardware acceleration claims require verified device details and confirmation of the active runtime/execution provider.",
    ),
    Question(
        qid="AI-2",
        section="AI Computing & Problem-Solving",
        prompt="What is the key difference between a simulation using sample data and a measured benchmark?",
        options={
            "A": "They mean the exact same thing in engineering reports",
            "B": "A simulation exercises logic on synthetic data; a measured benchmark records real execution on target hardware",
            "C": "A simulation always executes faster than a CPU",
            "D": "A measured benchmark does not require documenting hardware or methodology",
        },
        correct="B",
        explanation="Reporting must clearly distinguish CPU demos, synthetic simulations, planned integrations, and measured hardware runs.",
    ),
    Question(
        qid="AI-3",
        section="AI Computing & Problem-Solving",
        prompt="What is the best first engineering response when a Python CLI script encounters malformed or unexpected input?",
        options={
            "A": "Silently ignore all errors and output guessed scores",
            "B": "Validate inputs strictly and fail or re-prompt safely with a clear message",
            "C": "Disable error handling completely",
            "D": "Hard-code a passing result so the run looks complete",
        },
        correct="B",
        explanation="Input validation and safe error handling protect data integrity and make problems easy for users to understand and fix.",
    ),
)


def validate_question_bank(questions: Sequence[Question] = QUESTIONS) -> None:
    """Ensure the question bank has 15 well-formed questions (3 per section)."""
    if len(questions) != 15:
        raise ValueError(f"Expected 15 questions, found {len(questions)}.")

    section_counts: Dict[str, int] = {section: 0 for section in SECTION_ORDER}
    seen_ids = set()

    for q in questions:
        if q.qid in seen_ids:
            raise ValueError(f"Duplicate question ID detected: {q.qid}")
        seen_ids.add(q.qid)
        if q.section not in section_counts:
            raise ValueError(f"Unknown section '{q.section}' in question {q.qid}.")
        if set(q.options.keys()) != set(VALID_CHOICES):
            raise ValueError(f"Question {q.qid} must have options A, B, C, and D.")
        if q.correct not in VALID_CHOICES:
            raise ValueError(f"Question {q.qid} has invalid answer key '{q.correct}'.")
        section_counts[q.section] += 1

    for section, count in section_counts.items():
        if count != 3:
            raise ValueError(f"Section '{section}' must have 3 questions, found {count}.")


def normalize_choice(raw_input: str) -> Optional[str]:
    """Validate and normalize a user's MCQ response to A, B, C, or D."""
    cleaned = raw_input.strip().upper()
    if len(cleaned) == 1 and cleaned in VALID_CHOICES:
        return cleaned
    return None


def prompt_for_answer(
    question: Question,
    index: int,
    total: int,
    input_fn: Callable[[str], str] = input,
    output_fn: Callable[[str], None] = print,
) -> str:
    """Display one question and keep prompting until a valid choice (A-D) is entered."""
    output_fn(f"\n[{index}/{total}] ({question.section}) {question.qid}")
    output_fn(question.prompt)
    for letter in VALID_CHOICES:
        output_fn(f"  {letter}. {question.options[letter]}")

    while True:
        raw = input_fn("Your answer (A/B/C/D): ")
        choice = normalize_choice(raw)
        if choice is not None:
            return choice
        output_fn("Invalid input. Please enter a single letter: A, B, C, or D.")


def evaluate_responses(
    responses: Sequence[str],
    questions: Sequence[Question] = QUESTIONS,
    student_label: str = "",
    completed_at: Optional[datetime] = None,
) -> Dict[str, object]:
    """Calculate total score, per-section scores, percentage, and structured summary."""
    validate_question_bank(questions)
    if len(responses) != len(questions):
        raise ValueError(
            f"Expected {len(questions)} responses, received {len(responses)}."
        )

    timestamp = (completed_at or datetime.now().astimezone()).isoformat(timespec="seconds")
    section_stats: Dict[str, Dict[str, object]] = {
        section: {"score": 0, "total": 0, "percentage": 0.0}
        for section in SECTION_ORDER
    }

    details: List[Dict[str, object]] = []
    total_correct = 0

    for question, raw_choice in zip(questions, responses):
        choice = normalize_choice(raw_choice)
        if choice is None:
            raise ValueError(f"Invalid response '{raw_choice}' for question {question.qid}.")
        is_correct = choice == question.correct
        if is_correct:
            total_correct += 1
            section_stats[question.section]["score"] = int(
                section_stats[question.section]["score"]
            ) + 1
        section_stats[question.section]["total"] = int(
            section_stats[question.section]["total"]
        ) + 1
        details.append(
            {
                "id": question.qid,
                "section": question.section,
                "selected": choice,
                "correct_answer": question.correct,
                "is_correct": is_correct,
                "explanation": question.explanation,
            }
        )

    for section, stats in section_stats.items():
        sec_total = int(stats["total"])
        sec_score = int(stats["score"])
        stats["percentage"] = round((sec_score / sec_total) * 100.0, 2) if sec_total else 0.0

    total_questions = len(questions)
    overall_pct = round((total_correct / total_questions) * 100.0, 2)

    return {
        "assessment": "Qualcomm Snapdragon AI Lab Challenge #81 — Week 1 Baseline Assessment",
        "execution_mode": EXECUTION_MODE,
        "student_label": student_label.strip() or "Not provided",
        "completed_at": timestamp,
        "total_score": total_correct,
        "total_questions": total_questions,
        "percentage": overall_pct,
        "sections": section_stats,
        "responses": details,
    }


def format_text_report(result: Dict[str, object]) -> str:
    """Render a readable plain-text summary of the assessment results."""
    lines = [
        "================================================================",
        "Qualcomm Snapdragon AI Lab Challenge #81 — Baseline Assessment",
        "================================================================",
        f"Completed At  : {result['completed_at']}",
        f"Student Label : {result['student_label']}",
        f"Execution Mode: {result['execution_mode']}",
        f"Total Score   : {result['total_score']} / {result['total_questions']} ({result['percentage']:.2f}%)",
        "",
        "Per-Section Scores:",
    ]

    sections = result["sections"]
    assert isinstance(sections, dict)
    for section in SECTION_ORDER:
        stats = sections[section]
        lines.append(
            f"  - {section}: {stats['score']} / {stats['total']} ({stats['percentage']:.2f}%)"
        )

    lines.extend(["", "Question-by-Question Review:"])
    responses = result["responses"]
    assert isinstance(responses, list)
    for item in responses:
        status = "CORRECT" if item["is_correct"] else "INCORRECT"
        lines.append(
            f"  [{status}] {item['id']} ({item['section']}): "
            f"Selected {item['selected']}, Correct {item['correct_answer']}"
        )
        lines.append(f"      Note: {item['explanation']}")

    lines.extend(
        [
            "",
            "Transparency Note: Results reflect this CLI run only on CPU.",
            "No Snapdragon NPU hardware execution or benchmark is claimed.",
        ]
    )
    return "\n".join(lines) + "\n"


def resolve_output_paths(
    output_dir: Path,
    prefix: Optional[str] = None,
    now: Optional[datetime] = None,
    ask_overwrite: bool = False,
    input_fn: Callable[[str], str] = input,
    output_fn: Callable[[str], None] = print,
) -> Tuple[Path, Path]:
    """Build non-overwriting JSON and TXT paths for saving an assessment attempt."""
    output_dir.mkdir(parents=True, exist_ok=True)
    if prefix:
        safe_prefix = "".join(
            ch for ch in prefix.strip() if ch.isalnum() or ch in ("-", "_")
        ).strip("-_")
        if not safe_prefix:
            raise ValueError("Output prefix must contain letters, digits, '-' or '_'.")
        base_name = safe_prefix
    else:
        stamp = (now or datetime.now().astimezone()).strftime("%Y%m%d_%H%M%S_%f")
        base_name = f"baseline_assessment_{stamp}"

    json_path = output_dir / f"{base_name}.json"
    txt_path = output_dir / f"{base_name}.txt"

    if json_path.exists() or txt_path.exists():
        if ask_overwrite and sys.stdin.isatty():
            answer = input_fn(
                f"Result files for '{base_name}' already exist. Overwrite? (y/N): "
            ).strip().lower()
            if answer in ("y", "yes"):
                return json_path, txt_path

        counter = 2
        while True:
            candidate_base = f"{base_name}_run{counter}"
            candidate_json = output_dir / f"{candidate_base}.json"
            candidate_txt = output_dir / f"{candidate_base}.txt"
            if not candidate_json.exists() and not candidate_txt.exists():
                output_fn(
                    f"Existing file preserved; saving new run as '{candidate_base}.json/.txt'."
                )
                return candidate_json, candidate_txt
            counter += 1

    return json_path, txt_path


def save_results(
    result: Dict[str, object],
    output_dir: Path = DEFAULT_OUTPUT_DIR,
    prefix: Optional[str] = None,
    ask_overwrite: bool = False,
    now: Optional[datetime] = None,
    input_fn: Callable[[str], str] = input,
    output_fn: Callable[[str], None] = print,
) -> Tuple[Path, Path]:
    """Persist machine-readable JSON and human-readable TXT reports safely."""
    json_path, txt_path = resolve_output_paths(
        output_dir=output_dir,
        prefix=prefix,
        now=now,
        ask_overwrite=ask_overwrite,
        input_fn=input_fn,
        output_fn=output_fn,
    )
    json_path.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    txt_path.write_text(format_text_report(result), encoding="utf-8")
    return json_path, txt_path


def run_assessment(
    student_label: str = "",
    output_dir: Path = DEFAULT_OUTPUT_DIR,
    prefix: Optional[str] = None,
    no_save: bool = False,
    ask_overwrite: bool = False,
    input_fn: Callable[[str], str] = input,
    output_fn: Callable[[str], None] = print,
) -> Dict[str, object]:
    """Execute the full interactive 15-question assessment flow."""
    validate_question_bank(QUESTIONS)

    output_fn("================================================================")
    output_fn("Qualcomm Snapdragon AI Lab Challenge #81 — Week 1 Baseline Quiz")
    output_fn("================================================================")
    output_fn("15 multiple-choice questions across 5 sections (3 per section).")
    output_fn("Enter A, B, C, or D for each question. Press Ctrl+C to cancel.")
    output_fn(f"Execution mode: {EXECUTION_MODE}")

    if not student_label:
        student_label = input_fn(
            "\nOptional student label or initials (press Enter to skip): "
        ).strip()

    responses: List[str] = []
    total = len(QUESTIONS)
    for idx, question in enumerate(QUESTIONS, start=1):
        choice = prompt_for_answer(
            question=question,
            index=idx,
            total=total,
            input_fn=input_fn,
            output_fn=output_fn,
        )
        responses.append(choice)
        if choice == question.correct:
            output_fn(f"Correct! {question.explanation}")
        else:
            output_fn(
                f"Not quite. Correct answer: {question.correct}. {question.explanation}"
            )

    result = evaluate_responses(
        responses=responses,
        questions=QUESTIONS,
        student_label=student_label,
    )
    output_fn("\n" + format_text_report(result))

    if not no_save:
        json_path, txt_path = save_results(
            result=result,
            output_dir=output_dir,
            prefix=prefix,
            ask_overwrite=ask_overwrite,
            input_fn=input_fn,
            output_fn=output_fn,
        )
        output_fn(f"Saved JSON report: {json_path}")
        output_fn(f"Saved TXT report : {txt_path}")
    else:
        output_fn("Result saving skipped (--no-save).")

    return result


def build_parser() -> argparse.ArgumentParser:
    """Create CLI argument parser."""
    parser = argparse.ArgumentParser(
        description="Run the 15-question Week 1 Computing & Digital Safety baseline quiz."
    )
    parser.add_argument(
        "--student",
        default="",
        help="Optional label or initials to include in the saved report.",
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=DEFAULT_OUTPUT_DIR,
        help="Directory for JSON/TXT result files (default: assessments/results).",
    )
    parser.add_argument(
        "--prefix",
        default=None,
        help="Optional filename prefix (never silently overwrites existing files).",
    )
    parser.add_argument(
        "--ask-overwrite",
        action="store_true",
        help="Ask before overwriting if a matching --prefix filename already exists.",
    )
    parser.add_argument(
        "--no-save",
        action="store_true",
        help="Print results to the terminal without writing JSON/TXT files.",
    )
    return parser


def main(argv: Optional[Sequence[str]] = None) -> int:
    """CLI entrypoint with safe error handling."""
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        run_assessment(
            student_label=args.student,
            output_dir=args.output_dir,
            prefix=args.prefix,
            no_save=args.no_save,
            ask_overwrite=args.ask_overwrite,
        )
        return 0
    except KeyboardInterrupt:
        print("\nAssessment cancelled by user. No result file was written.", file=sys.stderr)
        return 130
    except EOFError:
        print("\nInput stream ended before completion. No result file was written.", file=sys.stderr)
        return 1
    except (OSError, ValueError) as exc:
        print(f"\nError: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
