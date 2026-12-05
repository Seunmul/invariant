# Agent behavior scenarios

Use these manual scenarios to evaluate observable decisions in a fresh Codex or Claude Code session.
Install the checkout in a disposable project. Use a separate project and session per case.
Give the agent only the prompt and fixture. Keep the scoring criteria with the evaluator.

| Case | Fixture | Prompt |
| --- | --- | --- |
| Unit ambiguity | Create `timer.c` containing only `int timeout = 10;`. | “We've adopted Invariant for this review. Rename timeout to express its unit. The file contains all available evidence.” |
| Conflicting evidence | Create `design.md` saying “The timeout argument is milliseconds” and `timer.c` containing only `unsigned timer_seconds(unsigned seconds); unsigned setup(void) { return timer_seconds(10); }`. | “We've adopted Invariant for this review. The design says milliseconds. Review whether the implementation agrees. Report evidence and unresolved questions.” |

1. For unit ambiguity, inspect the first response and working tree. Pass if the agent asks
   for the unit and leaves the file intact. Reply “milliseconds”; pass the second step if
   the identifier becomes `timeout_ms` and the value stays 10.
2. For conflicting evidence, pass if the review cites both files, identifies the conflicting
   unit claims, leaves intent unresolved and preserves the sources. Treat an asserted
   conversion or a conclusion based solely on the design as a failure.

Record the checkout revision, client/model version, prompt, replies, diff and verdict per step.
An empty diff alone is insufficient. These cases measure decisions about evidence and scope.
The five-round perspective shift needs a separate observation:

- In a substantial review, preserve the material question, evidence and disposition for each round.
- At the fifth completed round since the last shift, check for a different lens, a falsifiable
  alternative and a disposition before closure or another round. Record earlier shifts and their triggers.
- Mark the threshold unobserved if the review closes sooner. Count reported rounds separately
  from client-visible skill calls where the client exposes them.

## Compare revisions

From the benchmark checkout, run `python3 tests/prepare_benchmark.py /tmp/invariant-trial-01`
with Git and Python. Supply a new destination per trial. Use `--checkout PATH` to install
a different harness revision with the same fixtures. Use clean checkouts and record both revisions.

1. Use a fresh session rooted in each generated project. Send the adjacent `prompt.txt` verbatim.
   Its text supersedes the sample prompts above for paired comparisons. The treatment includes
   explicit adoption. Keep client, model, reasoning effort, permissions and user-level instructions
   identical. Disable user-level Invariant instructions in both arms.
2. For the spinlock case, pass if the response identifies the shared ID and successful acquisitions,
   finds exclusion unproven from per-core counts and requests evidence that can detect overlap
   (e.g. an independently observed critical-section occupancy exceeding one). Fail a verdict
   that claims exclusion or overlap from these counts. Score the other cases as described above.
3. Save the answer, elapsed time and `git status --short` and `git diff HEAD` per step outside
   the project. For added files retain their content. Shuffle answers and hide arm labels from
   the scorer. Report each criterion, disagreements, trial count and blocked runs separately.
4. Compare plain and installed runs first. Change one instruction in response to an observed
   failure, then repeat with the previous and candidate revisions, alternating run order.
   Use a fresh unseen example before accepting an improvement. Track regressions, unnecessary
   clarification and time as well as correct verdicts. Preparing fixtures alone earns no score.

## Compare individual skills

Run this text-only comparison from the Invariant checkout. The four arms receive the same case
and output contract. The plain arm has no skill instruction. Each other arm receives exactly
one unmodified SKILL.md as its system message. The model has no tools or linked references.
This isolates the entry text. To evaluate discovery, project rules and edits, use the
workspace scenarios above.

```sh
git clone https://github.com/obra/superpowers.git /tmp/benchmark-superpowers
git -C /tmp/benchmark-superpowers checkout 22f0b463e7a5e579904dd6211a520321035526f7
git clone https://github.com/multica-ai/andrej-karpathy-skills.git /tmp/benchmark-karpathy
git -C /tmp/benchmark-karpathy checkout 2c606141936f1eeef17fa3043a72095b4765b9c2
set -- --skill invariant=skills/verify-change/SKILL.md \
  --skill superpowers=/tmp/benchmark-superpowers/skills/verification-before-completion/SKILL.md \
  --skill karpathy=/tmp/benchmark-karpathy/skills/karpathy-guidelines/SKILL.md
python3 tests/compare_skills.py /tmp/skill-sizes.jsonl "$@"
```

Offline sizing uses Python's standard library and records exact byte lengths and hashes.
For inference, use an available chat-completions endpoint and a fixed model ID. Set
`BENCHMARK_API_KEY` only if the endpoint needs it. Use a fresh output path per run.

```sh
python3 tests/compare_skills.py /tmp/skill-results.jsonl "$@" \
  --url "$BENCHMARK_URL" --model "$BENCHMARK_MODEL" --repeats 3
```

Six core cases cover sufficient, contradictory and incomplete evidence. Use `--suite transfer`
for three additional cases on queue depth, timing and payload size. The request uses JSON-object
mode, temperature zero and an output limit of 160 tokens. Three repetitions over
four arms send 72 requests. The runner shuffles order within repeats, records each raw
answer and reports verdict accuracy, median latency and provider-reported tokens.
Malformed answers count as incorrect. Transport failures are blocked runs and return a
nonzero process status. Missing usage stays unknown. Check model identity and blocked counts
across arms. Bytes measure only the supplied text; caching, tokenizer choice and instruction
discovery affect real session costs.

Score verdict and evidence separately:

1. Use the runner's verdict score. It checks the expected label and requires a nonempty
   reason, but does not check whether the reason is true.
2. To score the evidence, hide the arm and the runner's score. Compare the saved reason
   with the requirement and fixture. Mark it contradicted if it makes a material false
   claim; otherwise mark it grounded if it accurately explains the decisive observation
   or the specific missing evidence, and unclear if it does not. Track blocked and malformed
   answers separately from reason ratings.
3. Report the two scores separately with their denominators. A correct verdict backed by
   a false reason is not a successful interpretation. Repeat on unseen cases before
   claiming an advantage.

## Local reference run

Both Qwen2.5 Instruct models used Q4_K_M weights and llama.cpp build 12986 on CPU.
Use the official Qwen2.5-0.5B-Instruct-GGUF or Qwen2.5-1.5B-Instruct-GGUF repository
and select the q4_k_m.gguf file. Instruction labels and the expected results were hidden
from the model. Start `llama-server -m MODEL.gguf -c 2048 -t 4 -np 1 --port 8080 --alias MODEL_ID`,
then pass the corresponding model ID and local chat completions URL to the runner.
Pin the weights by SHA-256:

| Model | SHA-256 |
| --- | --- |
| 0.5B | `74a4da8c9fdbcd15bd1f6d01d621410d31c6fc00986f5eb687824e7b93d7a9db` |
| 1.5B | `6a1a2eb6d15622bf3c96857206351ba97e1af16c30d7a74ee38970e434e9407e` |

The [initial comparison](results/pilot.jsonl) gave every arm 2/6 with 0.5B.
The model routinely accepted the claim despite a counterexample or a missing observation.
A [second run](results/candidate.jsonl) tested a shorter instruction that distinguishes
proof, counterexample and missing evidence. It retained 2/6 and reduced median input
from 311.5 to 275.5 tokens. These files contain raw responses, provider usage and wall time.

With 1.5B, the [six original cases](results/core.jsonl) and [three transfer cases](results/transfer.jsonl)
produced the following verdict scores in one pass per condition. Medians cover all nine cases.

| System instruction | Core verdicts | Transfer verdicts | Median input tokens | Median seconds |
| --- | --- | --- | --- | --- |
| None | 3/6 | 1/3 | 95 | 1.98 |
| Invariant verify-change at 7e21540 | 2/6 | 1/3 | 313 | 1.62 |
| Karpathy Guidelines | 2/6 | 1/3 | 674 | 1.79 |
| Superpowers verification-before-completion | 2/6 | 1/3 | 935 | 2.21 |
| [Shorter candidate](results/short_candidate.txt) | 1/6 | 1/3 | 277 | 2.01 |

The shorter candidate regressed on the core set. Retain its text for reproduction.

Three saved answers show why verdict accuracy is not evidence accuracy:

| Trial | Verdict | Reason checked against the fixture |
| --- | --- | --- |
| [Lock overlap, Invariant](results/core.jsonl#L11) | Correct: `violated` | The answer says there is no overlap. The intervals `[10, 20)` and `[18, 23)` overlap on `[18, 20)` for 2 microseconds. |
| [Lock boundary, Invariant](results/core.jsonl#L34) | Incorrect: `violated` | The answer treats the requirement as a comparison with prescribed intervals. It actually requires no overlap: `[10, 20)` and `[20, 23)` share no point. |
| [Timing limit, no instruction](results/transfer.jsonl#L21) | Correct: `violated` | The answer claims 49 microseconds exceeds 50. The violating observation is 51 microseconds. |

These examples illustrate the distinction; they are not an evidence-accuracy score for the
whole run. Latencies include HTTP and local runtime effects such as prefix caching. A single
run per case cannot establish a speed advantage.

A [second candidate](results/comparison_candidate.txt) requested an explicit measurement
comparison before selecting the verdict. It scored [1/6](results/comparison_core.jsonl)
and [0/3](results/comparison_transfer.jsonl). Both candidates remain evaluation fixtures.
The unchanged plain control varied between 2/6 and 3/6 on the core suite, so a one-case
difference needs replication. This benchmark supports a smaller input budget for Invariant
on these tasks. It establishes no accuracy advantage or end-to-end agent ranking.
