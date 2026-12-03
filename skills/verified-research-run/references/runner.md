# Verified research execution

Requires Python 3.9 or later and a configured local Codex CLI. Resolve the bundled runner path from the installed skill directory.

Run the bundled regression suite from the skill directory with
`python3 -B -m unittest discover -s tests`. It uses temporary workspaces and
stand-in Codex processes.

For a research task with runnable acceptance checks, use [executable verification](#require-executable-evidence). The controller checks the work after each turn and resumes the same Codex session when a required result is missing or fails. For QCA-Weave evidence cases, use the [QCA-Weave adapter](#qca-weave-evidence-adapter) to bind required cases to each approved brief.

## Optional model review

Use this mode when you want a fresh read-only Codex reviewer to assess the worker's response and supporting evidence against the original request.

Write the full request and any important amendments in one or more UTF-8 text files. Select the actual working directory, and choose a new run directory that does not already exist:

```sh
python3 /path/to/verified-research-run/scripts/research_runner.py \
  --workspace /path/to/your/working-directory \
  --source /path/to/request.md \
  --source /path/to/additional-brief.md \
  --run-dir /path/to/new-research-run
```

Repeat `--source` for each brief, in chronological order. The controller saves the sources, each complete worker response, each review and a final `result.json` in the run directory. It continues on a revision decision even when the worker repeats its message. It stops on acceptance, a blocker, or the round cap. Model review defaults to five rounds. Set `--max-rounds N` to change the cap or pass `--max-rounds 0` for an uncapped run. A revision at the cap is reported as incomplete. Interrupt the process to stop it. A nonzero exit, invalid review, or inaccessible Codex runtime is not completion.

The worker runs in the specified workspace with Codex's workspace-write sandbox. Each reviewer starts a fresh, read-only Codex session and is given the entire saved sources and candidate response. The reviewer can inspect the workspace for relevant evidence. The controller records its session ID and checks that it differs from the worker's. The actual reviewer, not the worker, supplies the decision, reason, interpretation of the active objective, supporting source passages and next action. The controller checks that the reviewer's quoted passages actually occur in the supplied sources. Required fields and matching quotations help expose omissions; they do not prove that the interpretation is correct.

On a revision, the reviewer uses the bundled [draft-with-intent skill](../../draft-with-intent/SKILL.md) to write the handoff in the same review turn. The worker receives the handoff alongside the full original sources in its existing session.

## Limits

This is a local, opt-in controller for tasks started through the command above. It does not automatically attach to an existing Codex Cloud conversation or enforce review for ordinary Codex sessions. It is not an operating-system security boundary: the controller and worker run as the same user, and their shared files are not protected from a malicious worker. Session IDs identify the CLI sessions but do not establish scientific correctness. Reviewers can miss scope drift or misunderstand evidence. A crash stops the controller; saved files and the worker session remain, but automatic controller recovery is not implemented.

## Require executable evidence

For work with a runnable completion check, use the same runner with
`--verify`. The controller runs the check itself after every worker turn.
A worker's final message cannot satisfy it. If a check fails, the controller
resumes the same Codex session with the current brief and the check output.

Add `--review` to either `--verify` or `--qca-contract` when the result also
needs independent judgment. A fresh read-only model reviewer receives the
passing check output, the current brief, and the worker's full response.
The QCA adapter includes the paths to its case reports in that output. The
reviewer assesses what the checked evidence supports and can request further
work. The same worker receives the revision handoff, and the next submission
goes through both checks again. Only a passing check and an accepting review
against the current brief record completion. Keep `--review` on a resumed run.

```sh
python3 /path/to/verified-research-run/scripts/research_runner.py \
  --workspace /path/to/project \
  --source /path/to/request.md \
  --amendment /path/to/later-instructions.md \
  --verify /path/to/trusted-verifier \
  --max-rounds 3 \
  --run-dir /path/to/new-run
```

The executable receives an absolute path to the exact brief snapshot as its
first argument and runs in the workspace. Use exit 0 for passing evidence,
1 for a failed requirement the worker can address, 3 for a concrete external
blocker such as required human signoff, and other codes for an unusable check.
Print concrete failures, such as the missing input case,
incorrect numeric value, or required check that failed. Keep the verifier
and amendment under your control and outside the worker's project. Configure
the verifier to inspect actual results or run independent checks, rather
than trusting status fields written by the worker.

The original sources are snapshotted once. The optional amendment file may
start absent. Replace it atomically with the cumulative later instructions.
An amendment seen during a turn or verification requires another turn with
that brief even if the check passed. Amendments arriving after the final
boundary belong to a new run. The run directory preserves each worker brief,
candidate, checked brief, verifier exit and output, and the final status.
A failed check at the round limit stays incomplete. A verifier error also
ends the run without completion. The per-check timeout defaults to 120 seconds.

For QCA-Weave, use the project's existing evidence and package checks where
they cover the required inputs and outcomes. For example, a case-specific
verifier can require results for both sizes, rerun schedule-validity checks,
and reject a missing baseline. QCA-Weave's evidence verifier can also return
exit 1 for pending human interpretation. Distinguish that condition in any
adapter so the controller does not keep asking Codex to supply human signoff.
The gate establishes the checks the verifier actually covers. Mathematical
claims and decisions that require research judgment still need their own
evidence and review. This local runner does not attach to an existing Cloud
conversation or change the global Herdr launcher.


### QCA-Weave evidence adapter

`scripts/qca_evidence_gate.py` runs the existing QCA-Weave verifier for each
required evidence directory. Give it the expected task JSON kept outside the
worker workspace for each case. It requires a byte-for-byte match with the
captured task, then reads the newly generated toolkit report. Missing evidence
or a failed required check requests a worker revision. A required human
interpretation that is the only remaining condition records a blocker.

Pass `--qca-contract /path/to/contract.json` instead of `--verify`. The
contract maps each approved brief SHA-256 to its complete set of cases:

```json
{
  "toolkit": "/path/to/QCA-Weave/toolkit",
  "revisions": {
    "ORIGINAL_BRIEF_SHA256": [
      ["three-site-task.json", "/workspace/evidence/three-site"]
    ],
    "AMENDED_BRIEF_SHA256": [
      ["three-site-task.json", "/workspace/evidence/three-site"],
      ["five-site-task.json", "/workspace/evidence/five-site"]
    ]
  }
}
```

Paths can be absolute or relative to the contract file. Keep the contract and
expected task files under your control outside the worker workspace. An
already approved amendment selects its cases automatically. When an unplanned
amendment arrives during a turn, the worker receives it on its next turn if
the round cap allows. The controller still requires approved checks before it
can record completion. The blocker identifies the digest to approve after
reviewing the new scope. Then resume with the same contract path.

The runner renders each source as `## <basename>`, two newlines, and the
file contents. It joins those chunks with two newlines, and appends any
amendment under `## Later user instructions` with the same spacing. The
runner writes that exact text in its brief snapshots and records the digest
in each verification receipt. A different digest blocks the QCA adapter
until the required cases are reconciled with the amended instructions.
The toolkit appends verification reports to each supplied evidence directory.
Use fresh run directories or disposable copies when testing. The verifier checks
captured files against their manifest and evaluates the declared conditions.
When exact input or source revisions matter, require those identities in a
trusted check as well. A manifest alone records the bytes that were captured.

### Choose worker and reviewer models

When launched from a local Codex thread, the Python runner reads the latest
model and reasoning effort recorded for that thread. It passes those settings
to the worker and reviewer, including worker turns started with `codex exec
resume`. If the parent metadata is unavailable, the applicable Codex
configuration supplies any unset values.

Set `--worker-model` and `--worker-effort` to override the worker settings.
Set `--reviewer-model` and `--reviewer-effort` for the reviewer. Each setting
is independent. These flags affect this invocation only. `status.json`
records the overrides passed to Codex, with `null` for values left to Codex
configuration.

### Check progress

For a new delegated run, pass e.g. `--status-dir experiments/hardware-memory/.run`.
Relative paths use `--workspace` as their base. Choose a fresh directory for each
run. It contains its own Git ignore rule, a live `status.json` snapshot,
numbered verification and review receipts as they become available, and
`result.json` from the most recent stop. A resume updates `status.json` in the
same directory. The external `--run-dir`
holds the authoritative inputs, checks and receipts. The controller reads all
resume and review decisions there. The local display files are copies.

Read `status.json` in the run directory for the current round and stage, the
latest observed tool activity, the last brief worker update, and the time of
the latest event or stage change. The runner reads Codex events as they arrive
and updates this snapshot without sending anything to the worker. A quiet
stream can mean a command is still running. If a snapshot looks stale after
an interruption, check the runner PID and the saved receipts.

The terminal stays quiet by default while the run works. Add
`--turn-updates` for short verification and review verdicts as each round
finishes. Full candidate and review receipts stay in the run directory.

### Pause and continue a verified run

To pause a running `--verify` or `--qca-contract` run, create
`pause.request` inside its run directory. The runner finishes the current
worker turn, verification and any scheduled review. If more work remains,
it records `paused` in `result.json` and exits without starting another
round. Wait for that receipt or another terminal result before closing your
laptop. This is a checkpoint between rounds. An in-progress command or
model turn may take time to finish before the pause takes effect.

To continue a paused run, remove `pause.request` and use `--resume`.

For a stopped verified run, resolve any blocker or update the cumulative
amendment as needed, then repeat the launch command with `--resume` and the same
workspace, original source files, verifier or QCA contract path, amendment path, and run
directory. `--max-rounds` is a total cap, including prior turns. The original
worker session receives the current brief and last verifier output. Existing
receipts and the earlier result remain available. You can revise a trusted
verifier in place when the approved evidence requirements change.

This handles cleanly recorded stops from the verified runner. If the process
crashed after dispatch but before recording its result, inspect that turn
before attempting recovery. The runner refuses to dispatch a round whose
brief was already written.
