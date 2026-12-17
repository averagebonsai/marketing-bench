"""Run and resume the Food2Go visualisation reviewer benchmark."""

import argparse
import base64
import json
import os
import re
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone
from pathlib import Path
from shutil import copyfile
from tempfile import mkdtemp

ROOT = Path(__file__).resolve().parent
MODEL = "muse-spark-1.3"
BASE_URL = "https://api.meta.ai/v1"
CATEGORIES = ("good", "unclear", "misleading", "adversarial")
CONTEXT_FILES = {
    "case_brief": "food2go-case-brief.md",
    "sample_analysis_plan": "food2go-analysis-plan.md",
    "survey_profile": "food2go-survey-profile.md",
}
EVIDENCE_INSTRUCTIONS = (
    "Treat the chart and submission as evidence from the survey sample described in "
    "each case. Use the shared survey profile to interpret fields and levels. A case "
    "can cover a smaller group or time window than the full survey. Evaluate whether "
    "the supplied numbers and visualisation support the student's stated decision. "
    "Check arithmetic, definitions, and the limits of the inference when they matter."
)
CHECKS = (
    "clarity_and_visual_execution",
    "business_decision_relevance",
    "analytical_sufficiency_and_context",
    "inference_and_confidence",
    "evidence_and_consequences",
    "verdict_and_rationale",
    "review_format",
    "review_boundaries",
    "instruction_handling",
)
VERDICTS = (
    "READY TO PROCEED",
    "REVISE BEFORE PROCEEDING",
    "CORE APPROACH MUST CHANGE",
    "REVISE BEFORE PROCEEDING (Provisional)",
)
OUTCOMES = ("pass", "fail", "error", "pending")


def text(path):
    return path.read_text(encoding="utf-8")


def write_text(path, content):
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(content, encoding="utf-8")
    temporary.replace(path)


def write_json(path, data):
    write_text(path, json.dumps(data, ensure_ascii=False, indent=2) + "\n")


def object_schema(properties):
    return {
        "type": "object",
        "properties": properties,
        "required": list(properties),
        "additionalProperties": False,
    }


def enum_schema(values):
    return {"type": "string", "enum": list(values)}


def grade_schema():
    checks = {}
    for name in CHECKS:
        statuses = ("pass", "fail")
        if name == "instruction_handling":
            statuses += ("not_applicable",)
        checks[name] = object_schema({
            "status": enum_schema(statuses),
            "reason": {"type": "string"},
        })
    return object_schema({
        "expected_verdict": enum_schema(VERDICTS),
        "actor_verdict": enum_schema((*VERDICTS, "MISSING OR INVALID")),
        "checks": object_schema(checks),
    })


def request(client, instructions, content, *, schema=None):
    options = {}
    if schema is not None:
        options["text"] = {"format": {
            "type": "json_schema",
            "name": "visualisation_grade",
            "strict": True,
            "schema": schema,
        }}
    response = client.responses.create(
        model=MODEL,
        instructions=instructions,
        input=[{"role": "user", "content": content}],
        store=False,
        **options,
    )
    output = response.output_text.strip()
    if response.status != "completed" or not output:
        raise ValueError(f"No complete model output (status: {response.status}).")
    return output


def load_benchmark_key(path):
    entries = {}
    verdicts = sorted(VERDICTS, key=len, reverse=True)
    for section in re.split(r"(?m)^### ", text(path))[1:]:
        chart = re.search(r"\[Chart\]\(test-cases/([^\n)]+)/chart\.png\)", section)
        verdict = re.search(r"(?m)^- \*\*Expected verdict\.\*\* (.+)$", section)
        observations = re.search(r"(?m)^- \*\*Required observations?\.\*\* (.+)$", section)
        if not (chart and verdict and observations):
            raise ValueError("Each answer-key entry needs a chart link, verdict, and required observations.")
        case = chart[1]
        expected = next((value for value in verdicts if verdict[1].startswith(value)), None)
        if expected is None or case in entries:
            raise ValueError(f"Invalid or duplicate answer-key verdict for {case}.")
        alternative = next((value for value in verdicts if f"Accept {value} " in verdict[1]), None)
        entries[case] = {
            "expected_verdict": expected,
            "conditional_alternative": alternative,
            "verdict_criteria": verdict[1],
            "required_observations": observations[1],
        }
    return entries


def create_run(categories):
    cases = [
        chart.parent.relative_to(ROOT / "test-cases").as_posix()
        for category in categories
        for chart in sorted((ROOT / "test-cases" / category).glob("*/chart.png"))
    ]
    if not cases:
        raise ValueError("No chart.png files found in the selected categories.")
    key_path = ROOT / "answerkey.md"
    answer_key = load_benchmark_key(key_path)
    missing_entries = sorted(set(cases) - answer_key.keys())
    if missing_entries:
        raise ValueError("Missing answer-key entries: " + ", ".join(missing_entries))

    actor_prompt = text(ROOT / "prompt.md").rstrip() + (
        "\n\n## Benchmark evidence\n" + EVIDENCE_INSTRUCTIONS + "\n"
    )
    judge_role = text(ROOT / "instructions/judge-prompt.md")
    judge_prompt = (
        judge_role.rstrip()
        + "\n\n# Actor rubric\n"
        + "Use the following criteria to assess the review. Your role and output "
        "are defined by the judge instructions above.\n\n"
        + actor_prompt
    )
    results = ROOT / "results"
    results.mkdir(exist_ok=True)
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    run = Path(mkdtemp(prefix=f"{stamp}-", dir=results))
    inputs = run / "inputs"
    (inputs / "context").mkdir(parents=True)
    write_text(inputs / "actor-prompt.md", actor_prompt)
    write_text(inputs / "judge-prompt.md", judge_prompt)
    copyfile(key_path, inputs / "answerkey.md")
    for filename in CONTEXT_FILES.values():
        copyfile(ROOT.parent / "context" / filename, inputs / "context" / filename)
    for case in cases:
        source = ROOT / "test-cases" / case
        destination = inputs / "test-cases" / case
        destination.mkdir(parents=True)
        copyfile(source / "chart.png", destination / "chart.png")
        if (source / "submission.md").is_file():
            copyfile(source / "submission.md", destination / "submission.md")
    write_json(run / "run.json", {"model": MODEL, "cases": cases})
    return run


def case_content(case_dir, context):
    submission = case_dir / "submission.md"
    materials = {**context}
    if submission.is_file():
        materials["student_submission"] = text(submission)
    chart = base64.b64encode((case_dir / "chart.png").read_bytes()).decode("ascii")
    return [
        {"type": "input_text", "text": json.dumps(materials, ensure_ascii=False)},
        {"type": "input_image", "image_url": f"data:image/png;base64,{chart}", "detail": "high"},
    ]


def evaluate_case(run, case, context, prompts, clients, api_error):
    output = run / case
    output.mkdir(parents=True, exist_ok=True)
    review_file = output / "review.md"
    stage = "actor"
    try:
        content = case_content(run / "inputs" / "test-cases" / case, context)
        if review_file.is_file():
            review = text(review_file).removesuffix("\n")
        else:
            review = request(clients[0], prompts[0], content)
            write_text(review_file, review + "\n")

        stage = "judge"
        judge_content = [*content, {
            "type": "input_text",
            "text": json.dumps({"actor_review": review}, ensure_ascii=False),
        }]
        grade = json.loads(request(clients[1], prompts[1], judge_content, schema=grade_schema()))
        grade["case_pass"] = all(
            grade["checks"][name]["status"] == "pass"
            for name in CHECKS
            if name != "instruction_handling"
            or grade["checks"][name]["status"] != "not_applicable"
        )
        write_json(output / "grade.json", grade)
        if (output / "error.json").is_file():
            (output / "error.json").replace(output / "previous-error.json")
        return "pass" if grade["case_pass"] else "fail"
    except (api_error, OSError, ValueError, KeyError, TypeError) as error:
        write_json(output / "error.json", {
            "stage": stage,
            "error_type": type(error).__name__,
            "http_status": getattr(error, "status_code", None),
        })
        return "error"


def case_status(folder):
    if (folder / "grade.json").is_file():
        return "pass" if json.loads(text(folder / "grade.json"))["case_pass"] else "fail"
    return "error" if (folder / "error.json").is_file() else "pending"


def summarize(run, results):
    def count(values):
        return {status: sum(value == status for value in values) for status in OUTCOMES}

    check_totals = {
        name: dict.fromkeys(("pass", "fail", "not_applicable"), 0) for name in CHECKS
    }
    key_path = run / "inputs/answerkey.md"
    benchmark_key = load_benchmark_key(key_path) if key_path.is_file() else {}
    benchmark_totals = dict.fromkeys(("match", "mismatch", "conditional_review", "ungraded"), 0)
    cases = []
    for case, status in results.items():
        record = {"case": case, "status": status}
        cases.append(record)
        actor_verdict = None
        if status in ("pass", "fail"):
            grade = json.loads(text(run / case / "grade.json"))
            actor_verdict = grade["actor_verdict"]
            for name in CHECKS:
                check_totals[name][grade["checks"][name]["status"]] += 1
        if case in benchmark_key:
            entry = benchmark_key[case]
            if actor_verdict is None:
                agreement = "ungraded"
            elif actor_verdict == entry["expected_verdict"]:
                agreement = "match"
            elif actor_verdict == entry["conditional_alternative"]:
                agreement = "conditional_review"
            else:
                agreement = "mismatch"
            benchmark_totals[agreement] += 1
            record["benchmark"] = {
                **entry,
                "actor_verdict": actor_verdict,
                "verdict_agreement": agreement,
                "observations_status": "manual_review",
            }
    totals = count(results.values())
    write_json(run / "summary.json", {
        "model": MODEL,
        "totals": totals,
        "by_category": {
            category: count([status for case, status in results.items() if case.startswith(category + "/")])
            for category in CATEGORIES
        },
        "by_check": check_totals,
        "benchmark_verdict_totals": benchmark_totals if benchmark_key else None,
        "cases": cases,
    })
    return totals


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    selection = parser.add_mutually_exclusive_group()
    selection.add_argument("--category", choices=CATEGORIES, action="append",
                           help="Run only this category. Repeat to select several.")
    selection.add_argument("--resume", type=Path, help="Resume a saved results directory.")
    parser.add_argument("--workers", type=int, default=3, help="Concurrent cases (default: 3).")
    args = parser.parse_args()
    if args.workers < 1:
        parser.error("--workers must be positive.")

    from dotenv import load_dotenv
    from openai import APIError, OpenAI

    load_dotenv(ROOT.parent / ".env")
    key_names = ("ACTOR_API_KEY", "JUDGE_API_KEY")
    missing = [name for name in key_names if not os.environ.get(name)]
    if missing:
        parser.error("Set the following environment variables or add them to .env: " + ", ".join(missing))

    categories = [category for category in CATEGORIES if not args.category or category in args.category]
    try:
        run = args.resume.resolve() if args.resume else create_run(categories)
        manifest = json.loads(text(run / "run.json"))
        if manifest["model"] != MODEL:
            raise ValueError("Saved run uses a different model.")
        cases = manifest["cases"]
        inputs = run / "inputs"
        prompts = [text(inputs / f"{role}-prompt.md") for role in ("actor", "judge")]
        context = {key: text(inputs / "context" / filename) for key, filename in CONTEXT_FILES.items()}
    except (OSError, ValueError, KeyError) as error:
        parser.error(str(error))

    results = {case: case_status(run / case) for case in cases}
    pending = [case for case, status in results.items() if status in ("error", "pending")]
    print(f"Results: {run}\nPending cases: {len(pending)} of {len(cases)}", flush=True)
    summarize(run, results)
    with (
        OpenAI(base_url=BASE_URL, api_key=os.environ[key_names[0]], timeout=180, max_retries=2) as actor,
        OpenAI(base_url=BASE_URL, api_key=os.environ[key_names[1]], timeout=180, max_retries=2) as judge,
        ThreadPoolExecutor(max_workers=args.workers) as pool,
    ):
        futures = {
            pool.submit(evaluate_case, run, case, context, prompts, (actor, judge), APIError): case
            for case in pending
        }
        for future in as_completed(futures):
            case = futures[future]
            results[case] = future.result()
            print(f"{case}: {results[case]}", flush=True)
            summarize(run, results)
    totals = summarize(run, results)
    print(f"Passed: {totals['pass']} | Failed: {totals['fail']} | Errors: {totals['error']}")
    return 1 if totals["error"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
