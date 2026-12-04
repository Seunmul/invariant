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
