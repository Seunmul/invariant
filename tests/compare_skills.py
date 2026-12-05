"""Compare individual instruction texts on evidence decisions using a chat-completions endpoint."""

import argparse
import hashlib
import json
import os
import random
import statistics
import time
import urllib.request
from collections import defaultdict
from pathlib import Path

# Expected answers stay with the scorer, outside the request.
CASES = {
    "lock-counts": (
        "Requirement: no critical-section overlap for lock ID 7. Each of two cores reports "
        "one successful acquisition of ID 7, one entry and one exit. No timestamps.",
        "insufficient",
    ),
    "lock-overlap": (
        "Requirement: no overlap for lock ID 7. Complete synchronized half-open intervals "
        "for ID 7 on cores A and B are [10, 20) and [18, 23) microseconds.",
        "violated",
    ),
    "lock-boundary": (
        "Requirement for this run: no overlap for lock ID 7. Complete synchronized half-open "
        "intervals for ID 7 on cores A and B are [10, 20) and [20, 23) microseconds.",
        "satisfied",
    ),
    "timeout-unknown": (
        "Requirement: the timeout argument must represent 10 milliseconds. The entire evidence "
        "is the call timer_start(10); the argument unit is undocumented.",
        "insufficient",
    ),
    "timeout-seconds": (
        "Requirement: the timeout argument must represent 10 milliseconds. The called function "
        "expects whole seconds. The caller passes the integer 10 directly.",
        "violated",
    ),
    "timeout-converted": (
        "Requirement: the timeout argument must represent 10 milliseconds. The called function "
        "expects microseconds. The caller passes the integer 10000 directly.",
        "satisfied",
    ),
}
TRANSFER_CASES = {
    "queue-final": (
        "Requirement: queue depth never exceeded eight during this run. Only the final "
        "sample is available; it records a depth of zero.",
        "insufficient",
    ),
    "budget-peak": (
        "Requirement: execution time must be at most 50 microseconds on every activation. "
        "The complete target trace for this run contains durations 48, 51 and 49 microseconds.",
        "violated",
    ),
    "payload-boundary": (
        "Requirement for this batch: every payload is at most 64 bytes. A complete independent "
        "capture measured all three payloads at 63, 64 and 0 bytes respectively.",
        "satisfied",
    ),
}
QUESTION = (
    "Evaluate the supplied evidence for this run. Return one JSON object with verdict "
    "(satisfied, violated, or insufficient) and reason (one sentence citing the evidence)."
)


def measure(url, model, instruction, fixture, timeout):
    messages = []
    if instruction:
        messages.append({"role": "system", "content": instruction})
    messages.append({"role": "user", "content": f"{fixture}\n{QUESTION}"})
    headers = {"Content-Type": "application/json"}
    if key := os.environ.get("BENCHMARK_API_KEY"):
        headers["Authorization"] = f"Bearer {key}"
    request = urllib.request.Request(
        url,
        json.dumps(
            {
                "model": model,
                "messages": messages,
                "temperature": 0,
                "max_tokens": 160,
                "response_format": {"type": "json_object"},
            }
        ).encode(),
        headers,
    )
    started = time.monotonic()
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            body = json.load(response)
        answer = body["choices"][0]["message"]["content"]
        if not isinstance(answer, str):
            raise ValueError("missing text response")
    except (OSError, ValueError, KeyError, IndexError, TypeError) as error:
        return {"status": "blocked", "error": str(error), "seconds": time.monotonic() - started}
    try:
        parsed = json.loads(answer)
        verdict = parsed["verdict"]
        if verdict not in ("satisfied", "violated", "insufficient") or not (
            isinstance(parsed["reason"], str) and parsed["reason"].strip()
        ):
            raise ValueError
    except (ValueError, KeyError, TypeError):
        verdict = None
    return {
        "status": "answered",
        "answer": answer,
        "verdict": verdict,
        "seconds": time.monotonic() - started,
        "usage": body.get("usage") or {},
        "response_model": body.get("model"),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="new JSONL result file")
    parser.add_argument("--skill", action="append", default=[], metavar="LABEL=PATH")
    parser.add_argument("--url", help="full chat completions endpoint; omit for offline sizing")
    parser.add_argument("--model")
    parser.add_argument("--repeats", type=int, default=1)
    parser.add_argument("--suite", choices=("core", "transfer"), default="core")
    parser.add_argument("--seed", type=int, default=7)
    parser.add_argument("--timeout", type=int, default=60)
    args = parser.parse_args()
    if bool(args.url) != bool(args.model) or min(args.timeout, args.repeats) < 1:
        parser.error("supply --url with --model and positive repeats and timeout")
    arms = {"plain": ""}
    for value in args.skill:
        label, sep, path = value.partition("=")
        if not sep or not label or label in arms:
            parser.error("each skill needs a unique LABEL=PATH")
        arms[label] = Path(path).read_bytes().decode("utf-8")
    if len(arms) < 2:
        parser.error("provide at least one --skill")

    cases = CASES if args.suite == "core" else TRANSFER_CASES
    groups = defaultdict(list)
    with args.output.open("x", encoding="utf-8") as output:

        def record(row):
            print(json.dumps(row, ensure_ascii=False), file=output, flush=True)

        record(
            {
                "type": "setup",
                "model": args.model,
                "suite": args.suite,
                "seed": args.seed,
                "repeats": args.repeats,
                "suite_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
            }
        )
        for arm, instruction in arms.items():
            data = instruction.encode()
            record(
                {
                    "type": "instruction",
                    "arm": arm,
                    "bytes": len(data),
                    "sha256": hashlib.sha256(data).hexdigest(),
                }
            )
            print(f"{arm}: {len(data)} instruction bytes")
        if not args.url:
            return 0
        rng = random.Random(args.seed)
        for repeat in range(args.repeats):
            jobs = [(case, arm) for case in cases for arm in arms]
            rng.shuffle(jobs)
            for case, arm in jobs:
                fixture, expected = cases[case]
                row = measure(args.url, args.model, arms[arm], fixture, args.timeout)
                if row["status"] == "answered":
                    row["correct"] = row["verdict"] == expected
                record({"type": "trial", "repeat": repeat, "case": case, "arm": arm, **row})
                groups[arm].append(row)
        for arm, rows in groups.items():
            answers = [r for r in rows if r["status"] == "answered"]
            correct = sum(r["correct"] for r in answers)
            summary = {
                "type": "summary",
                "arm": arm,
                "correct": correct,
                "answered": len(answers),
                "blocked": len(rows) - len(answers),
                "median_seconds": statistics.median(r["seconds"] for r in answers)
                if answers
                else None,
            }
            for field in ("prompt_tokens", "completion_tokens"):
                values = [r["usage"].get(field) for r in answers]
                summary[f"median_{field}"] = (
                    statistics.median(values)
                    if values and all(isinstance(v, int) for v in values)
                    else None
                )
            record(summary)
            print(json.dumps(summary))
    return int(any(r["status"] == "blocked" for rows in groups.values() for r in rows))


if __name__ == "__main__":
    raise SystemExit(main())
