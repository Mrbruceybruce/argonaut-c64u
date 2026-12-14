# Issue 50 hosted delivery

This qualification-branch delivery packages the frozen, independently reviewed
streamlined R1 source. It changes no production code, test assertion, case or
fixture. It is preparation, not a test result, firmware acceptance or permission
to execute a workflow. Do not merge this branch into development.

The baseline is `9c6b69a45692e3e5a4b156470042b074b4a42c66`. `delivery.json`
records the original packet/review seals and archive identity. `source.tar.gz`
contains exactly 578 source files, preserving bytes and modes. Its 577-entry
source manifest excludes only itself. The archive has normalized timestamps and
ownership, no Git metadata, symlinks, host credentials or primary untracked artifacts.
`verify_source.py` handles only data and verifies the reviewed digest, exact
file set, sizes, modes and hashes before delivery. It imports no tests or app.

## Selection and future dispatch prerequisites

The existing registered `.github/workflows/test-lab.yml` gains one manual mode:
`firmware121_only=true`, `gtk_only=false`, with `qualification_commit` set to
the full independently reviewed and subsequently published commit. The job
requires the branch `qualification/issue50-fw121-hosted-r1` and matching checkout,
event and workflow commits. Normal jobs are excluded from this selection. Existing
push/PR triggers still target development; publication of this qualification
branch is not a dispatch. Publication and workflow execution are separate gates.

Retain exactly 13 firmware cases (O01, O09–O11, O14–O16, O18–O21, O23, O36),
32 checks, and 26 unchanged existing methods in 39 top-level methods. Preserve
the prior Test Lab #240 evidence and the other 27 offline cases' approved reuse,
restrictions and deferrals. No full-suite/optimized run, fixture generation,
alternate backend or old custom launcher is selected.

The hosted job uses Ubuntu 24.04 and the original dependency-only Dockerfile,
with no repository build context. It records the base digest, built image ID,
host/runtime identity and dependency evidence. A new build is not represented
as the original #240 image. The reviewed runner resolves and runs that image
without pulling; image preparation occurs beforehand.

A newly created 96 MiB regular file is formatted and loop-mounted. Only that
file is eligible for formatting; no existing block device or workstation path
is used. The mount must be exclusive, direct, writable by the nonroot runner,
at most 96 MiB in actual filesystem capacity and at least 64 MiB available.
Its fresh run subdirectory holds the runner's source/identity scratch and
evidence; the outer console is on the same bounded filesystem.

Preserve the runner's network-none, nonroot, read-only source/root, private
account/environment, dropped capabilities, no-new-privileges, no credential/
device/socket mounts, 512 MiB memory without swap and 128-process limits.
Its 64 MiB temporary storage, 16 MiB shared memory and 64 MiB device allowance
keep selected writable capacity at most 240 MiB. Files/logs remain limited to
2 MiB after the bounded source copy, as in the frozen runner.

## Budgets, stopping and evidence

The 30-minute outer job reserves at most one minute for checkout, nine for
environment preparation, 16 for the single runner invocation, and four for
cleanup/sealing/upload. Preparation time is distinct from the runner's at most
300-second preflight, 600-second test work and 60-second cleanup allowances.
An external 955-second TERM plus five-second KILL bound caps the invocation at
960 seconds. A timeout may prevent a terminal receipt; that is incomplete.
The independent cleanup backstop has a 45-second deadline plus five seconds
for escalation. Subsequent bounded filesystem operations and upload are outside
the runner's budget and inside the declared four-minute archival allowance.

Failed prerequisites, drift, failure, unexpected skip, timeout, storage/log
exhaustion, incomplete evidence or uncertain cleanup stop qualification. Never
retry a test, repair code, enlarge limits, or switch isolation automatically.
Repeated cleanup queries reconcile possible late container creation only;
unresolved creation stays a failure even if listings later become empty.
Positive independent container absence cannot erase a runner cleanup failure.

After cleanup, sync/unmount and verify loop absence before classifying the image
as unmounted. Failure yields a bounded partial-image copy, explicitly unverified,
and a failed finalization. No forced/lazy unmount or deletion of failure evidence
is used. Hosted cancellation/VM loss may prevent finalization/upload; never infer
successful cleanup or qualification from the absence of an artifact.

Archive at most one 96 MiB image plus at most 4 MiB of administrative data before
packaging. Seal raw files with SHA-256 and upload on complete or partial failure
when sealing succeeds, with 14-day retention. Unexpected archive-bound or sealing
failure prevents a claimed archive; retain workflow logs and classify evidence
as incomplete. Download and verify a durable local copy before accepting results.
The hosted disk exists only for the job; artifact/local-copy retention is the
explicit approved environment amendment to the earlier local-volume assumption.

Manually reconcile all 32 check IDs and 26 original method IDs from the raw image
and seeded inventory. Record passed, failed, incomplete and unreached outcomes,
durations, resources and cleanup. A started event without a terminal event is
INCOMPLETE even if a runner field calls it `not_run`. Missing observations are
not successful zeros. A green job alone is not qualification PASS. Keep failed
and partial originals, hash any separate redacted copy, and stop at the results
report for independent results review.

Physical prerequisites, firmware authenticity/recovery, backups and identity
remain unresolved where previously recorded. Beige first; Founder separately.
Issue 23 and the Issue 24/49 containment obligations remain unchanged. This
delivery authorizes no C64U contact, firmware installation or release acceptance.
