# Current development state

## Session handoff — 6 December 2026 UTC

Closeout for **5 December 2026 (America/Chicago)**. Primary and live GitHub
`development` were verified at `ff9081197e3f02e4ecf1c4e385dca15a2c800cd2`;
fetch/push `origin` is `https://github.com/Mrbruceybruce/argonaut-c64u.git`.
The primary tracked tree and index were clean, with no unpublished development
commits. This new handoff was prepared as a host patch because the Work mount
is read-only: **not applied, staged, committed or published at preparation**.
Application and any later publication must be verified separately; full
synchronization is not claimed.

The day's three-document reconciliation was published at
[`ff908119`](https://github.com/Mrbruceybruce/argonaut-c64u/commit/ff9081197e3f02e4ecf1c4e385dca15a2c800cd2):
CURRENT-STATE +84, ARGONAUT-ROADMAP +14 and CONFIGURATION-DEPENDENCIES +9,
**107 additions, zero deletions**. [Test Lab #239](https://github.com/Mrbruceybruce/argonaut-c64u/actions/runs/47590175465)
passed **8/8 jobs for that exact commit**. The
[#24 publication record](https://github.com/Mrbruceybruce/argonaut-c64u/issues/24#issuecomment-7448863368)
and [#49 cross-reference](https://github.com/Mrbruceybruce/argonaut-c64u/issues/49#issuecomment-7448868245)
are present. Earlier preparation/application wording in all three documents is
historical and does not leave that reconciliation unpublished. This closeout
reran no application tests or hosted workflows and made no tracking changes.

Live [Argonaut Development](https://github.com/users/Mrbruceybruce/projects/1)
retains #23 **Open / Backlog / P0**, #18 **Open / In Progress / P0**, #24
**Open / Backlog / P1**, and #49 **Closed / Not planned / Done / P0**.
Issue [#18](https://github.com/Mrbruceybruce/argonaut-c64u/issues/18) now explicitly
preserves the old GTK deferral as historical and records the bounded geometry
follow-up as complete. Its existing completion record reports 27/27 GTK tests
and 480 px; unavailable historical per-test artifacts were not reverified.
The parent remains open for #23 and its unchanged acceptance requirements.

**Next recommended development step, still unapproved:** agree a bounded #23
offline incident-capture preparation and independent-review slice. No bundle
was prepared or executed under this proposal; no application correction was
selected. The hang's trigger, mechanism and root cause remain unknown. Existing
[mainloop diagnostics](MAINLOOP-DIAGNOSTICS.md) have 20 deterministic tests, but
their Python watchdog cannot run during an indefinite native-code hold of the
GIL. Previous physical sessions provide bounded non-reproduction only; the
[15 November record](https://github.com/Mrbruceybruce/argonaut-c64u/issues/23#issuecomment-6897381452)
includes no native capture or independent process-termination check.

Before preparation, reverify the baseline and authorize an exact isolated
workspace, source/tooling inventory, evidence destinations and resource limits.
Neither `gdb` nor `py-spy` was on PATH at closeout; tool provisioning and actual
attachment require separate authorization. The proposed bundle would cover
Python reports, bounded native-thread capture, process identity, preservation,
an operator runbook and independently verified process termination. Freeze
synthetic case identities/counts, deadlines and success criteria: healthy control,
Python/native-GIL stalls, wrong/reused identity, process exit, permission denial,
capture timeout/detach, evidence size/privacy and child cleanup. Preparation
would stop at independent review; execution, correction, physical C64U acceptance
and publication remain separate gates under [DEVELOPMENT.md](DEVELOPMENT.md).

All seven existing untracked artifacts match the preceding session's hashes,
sizes and modes. Four available auxiliary worktrees remain clean and preserved;
the absent `/tmp/argonaut-p44-registration` remains registered and unpruned.
Historical branches, OBS work outside development and the pre-migration stash
remain separate; their global publication status is not certified. No hardware,
cleanup or Git publication operation occurred in this closeout.

The [5 December evidence reconciliation](#documentation-reconciliation--5-december-2026)
and [preservation audit](ISSUE24-PRESERVATION-AUDIT.md) retain their limits:
R4 88/88 and topology 22/22 are bounded synthetic passes; gateway static review
is FAIL with 0/119 executed. Missing candidate/run evidence and archive recovery
remain unresolved; the workspace policy remains proposed. Production mediation,
native Flash lifecycle/save-path integration and applicable physical acceptance
remain incomplete. LED Apply containment, unknown lockup/indirect Auto SID risks,
Bruce's residual-risk ownership, #49 criteria 2/3/5/6/7/8 unmet under #24,
incomplete C1, #48 tooling-only scope, #26/RM-026/028/029 gates, Beige B 1581
NOT TESTED and the historical 114/115 qualification remain unchanged.

## Documentation application status — 6 December 2026 UTC

The 95-line, three-document reconciliation is **applied locally, uncommitted and unpublished**.
Its 5 December entries retain historical preparation wording; the temporary-workspace
policy remains proposed. Manual publication and documentation/tracking synchronization remain pending.

## Documentation reconciliation — 5 December 2026

Preparation verified primary and live GitHub `development` at
`c4ece70dfad6e750c89b139a2e82cb6d75d0dd7c`. The primary checkout is read-only;
this reconciliation is a **proposed patch, not applied or published**. Earlier
dated checkpoints below remain historical, including pre-R4 pending-test wording.

Retained 25 November evidence was inspected without rerunning application tests.
Under `/home/bruce/Documents/Argonaut-Evidence/Issue24/NativeFlash/`, the respective
`consolidated-record.txt` and `cumulative-review.txt` records establish:

- **R4 offline containment model: 88/88 PASS**, with bounded independent static
  and runtime review PASS (`reviews/model-r4-20261125`, run `offline-r000004`).
  This qualifies the fixed in-memory message model only; synthetic receipts are
  not wire captures. Intentional journal faults and the corrected cleanup collector
  retain their recorded limits, including restricted process visibility.
- **Renewed socket topology: 22/22 PASS**, with cumulative independent review PASS
  (`reviews/socket-runtime-renewal-20261125`, run `socket-bootstrap-r000004`).
  This qualifies the fixed synthetic PING/PONG topology, denial/receipt checks and
  bounded successful cleanup. Earlier 0/22, 0/22 and 1/22 attempts remain failures.
  HTTP/FTP semantics, inherited-socket fault injection, host-launcher timeout and
  external TERM/INT qualification are not established by these results.
- **Synthetic HTTP/FTP gateway: independent static review FAIL; 0/119 tests
  executed** (`reviews/synthetic-gateway-20261125`). The preserved R1 draft remains
  unqualified and further work deferred pending a separately authorized correction.
  FTP passive-grant expiry is checked before accept but not again before dispatch
  after accept, client half-close or durable-acknowledgment waits. Missing cases
  include expiry across those waits, concurrent data connections, consumed-grant
  reuse, successful reconnect/new epoch with old-lease denial, and command-budget
  exhaustion. The runner also fails to check terminal notifications, worker exit
  status and stderr, so unexpected gateway crashes could be counted as refusals.
  These are static findings; no gateway preflight or runtime qualification ran.

These passes establish neither production integration nor physical C64U acceptance.
Production Core observation, complete wire mediation, GUI/portal and native Flash
chooser lifecycle qualification, actual save-path integration and applicable
physical acceptance remain incomplete. The [missing-candidate preservation audit](ISSUE24-PRESERVATION-AUDIT.md)
and its historical evidence gaps remain unresolved; later results do not restore
missing original runs or prove complete checkout/cache equivalence.

Bruce reports deleting `/Raid1_Drive/argonaut` and `/Raid1_Drive/Argonaut`.
Inspection on 5 December found both absent on the accessible mounted RAID filesystem;
the deletion itself and its timing were not independently observed. The Issue #49
archive and phone-video paths in [the dated provenance record](CONFIGURATION-DEPENDENCIES.md#raid1-archive-and-provenance)
are historical locations, unavailable there at inspection. Earlier “remains” and
“preserved” wording describes those checkpoints. Historical hashes, findings,
repository records and issue history remain recorded; they establish neither
recoverability nor another surviving copy. No recovery copy was verified.

**Proposed temporary-workspace policy only:** use `~/.local/state/argonaut` for
retained work/evidence and `~/.cache/argonaut` for reproducible disposable scratch;
avoid large workloads or long-term retention in RAM-backed `/tmp`. At inspection
neither proposed directory exists. No migration or policy deployment is claimed.
Closeout would classify and preserve unpublished work and unique evidence, verify
any required retained copy and remaining dependencies, then identify cleanup-eligible
scratch. Cleanup eligibility is not deletion approval; deleting an exact inventory
still requires explicit owner authorization. Existing workspaces remain untouched.

Live [Argonaut Development](https://github.com/users/Mrbruceybruce/projects/1) still
lists #24 **Open / Backlog / P1 — High / Ultimate Menu** and #49
**Closed / Done / P0 — Critical / Ultimate Menu**; #49's issue disposition is
**Not planned**, not fixed. Its [handoff to #24](https://github.com/Mrbruceybruce/argonaut-c64u/issues/24#issuecomment-6675856802)
retains criteria 1/4 only within their bounded completion; **2/3/5/6/7/8 remain
unmet and unwaived**. Preserve category-wide LED Apply refusal and explicit-mode
containment, unknown lockup trigger/state/sequence/root cause and indirect/Auto SID
risks, Bruce's residual-risk ownership, incomplete C1, #48 tooling/evidence-only
scope, #26 dependencies and RM-026/028/029 gates. Beige B 1581 remains NOT TESTED;
the historical 114/115 result and bounded presentation-owner acceptance are unchanged.

P0 stabilization remains the live priority (#18 In Progress; #23 Backlog).
The existing [Linux-first development and release gates](DEVELOPMENT.md) for 1.10
remain: deterministic regression, independent review, applicable physical acceptance
and later cross-platform/public-release qualification under [RELEASING.md](RELEASING.md).
This preparation changes no Project field, issue status, acceptance or release gate.
Applying the reviewed patch in a writable primary checkout and any later manual
Git publication remain separate steps; documentation/tracking synchronization is
not complete.

## Verified publication record — 25 November 2026 UTC

The six-document workflow/publication and preservation reconciliation was published
on `development` as
[`5a635d8d77a0bb790cde857bd917316f39185747`](https://github.com/Mrbruceybruce/argonaut-c64u/commit/5a635d8d77a0bb790cde857bd917316f39185747),
parent `22bb4ba6c35f42db7fb2de38b96f609216fdd30c`: **177 additions, 2 deletions**.
Primary and direct live GitHub `development` HEADs were verified equal to that
commit on this date. [Argonaut Test Lab #237](https://github.com/Mrbruceybruce/argonaut-c64u/actions/runs/45524870792)
completed successfully: **8/8 jobs for that exact commit**. This is hosted CI
evidence, not a new local test run or native/physical acceptance.

This fixed record establishes publication of `5a635d8` only. The reconciliation,
workflow-candidate and older publication sections below retain their original
checkpoint wording. Their references to unpublished edits, next review/publication,
HEAD equality and candidate preservation describe those checkpoints, not current
Git state or restored evidence. In particular, the reconciliation at `5a635d8`
is no longer awaiting publication. The same applies to its preservation
qualification and audit notes. No rewrite of this record is required merely
because a later documentation commit publishes it: publication of later edits is
verified separately against their exact reviewed diff and hashes in the session
publication/closeout evidence.

## Pending work and unchanged acceptance limits

As verified on 25 November 2026 UTC, Issue #24 remains **Open / Backlog /
P1 — High / Ultimate Menu** in Argonaut Development. Its
[prior progress comment](https://github.com/Mrbruceybruce/argonaut-c64u/issues/24#issuecomment-7149365290)
is a dated pre-publication checkpoint; it has not been updated for `5a635d8`.
No issue or Project change is included, and full tracking synchronization is not
claimed. Publication and passing CI do not establish issue completion.

The R2 88-test offline model-validation slice remains proposed, unapproved and
unexecuted in this reconciliation. Full physical containment tooling, complete
native Flash window/chooser lifecycle qualification and physical C64U acceptance
remain incomplete. LED Apply containment, unresolved intermittent lockup and
indirect/Auto SID risks, transferred #49 criteria 2/3/5/6/7/8 (unmet and unwaived),
incomplete C1, #48 tooling-only scope, #26 dependencies and RM-026/028/029 gates,
Beige B 1581 NOT TESTED and the historical 114/115 result remain unchanged.

The historical `/tmp/argonaut-issue24-flash-20261122` candidate remains absent.
Retained file-level matches do not prove complete checkout preservation or
equivalence. Disappearance timing/cause, final complete inventory, missing original
run evidence and exact historical 19-cache equivalence remain unresolved; see
[the preservation audit](ISSUE24-PRESERVATION-AUDIT.md). Future work depending on
that candidate requires a separately agreed verified baseline and explicit gaps.
Any offline execution, hardware operation or Git publication requires its own
applicable authorization; this record grants none.

## Workflow publication and preservation reconciliation — 25 November 2026 UTC

The bounded offline workflow is published on `development` at
[`22bb4ba6c35f42db7fb2de38b96f609216fdd30c`](https://github.com/Mrbruceybruce/argonaut-c64u/commit/22bb4ba6c35f42db7fb2de38b96f609216fdd30c),
parent `4609c85dce14b5b6832be3af679466f06866149a`: four documents,
191 additions and no deletions. Primary and direct live GitHub `development`
match this commit. [Test Lab #236](https://github.com/Mrbruceybruce/argonaut-c64u/actions/runs/45523190846)
completed successfully, **8/8 jobs for that exact commit**. The earlier workflow
candidate and publication-next-step wording below is a historical checkpoint.
The four-document Flash publication-status reconciliation was already published
at `4609c85`; its older pending-publication wording is also historical.

This new documentation reconciliation remains **unstaged, uncommitted and
unpublished**. No staging, commit, push, package operation or hardware contact is
authorized. The proposed R2 88-test model-validation slice remains unapproved and
unexecuted here. Issue #24 remains **Open / Backlog / P1 — High / Ultimate Menu**;
the authorized factual progress comment changes no issue state or Project field.
LED Apply containment, unresolved lockup/Auto SID risks, transferred #49 criteria
2/3/5/6/7/8, incomplete C1, #48 tooling-only scope, #26/RM-026/028/029 gates,
Beige B 1581 NOT TESTED and the historical 114/115 result remain unchanged.
Full physical containment tooling and physical acceptance remain incomplete.

The historical `/tmp/argonaut-issue24-flash-20261122` checkout is absent; its
preservation and disappearance timing cannot be verified. Ten retained historical
candidate backups match their recorded hashes; eight match the published Flash
correction, while two contain documented earlier test versions. All ten corresponding
files in the persistent S1 R2 source bundle match the published correction.
These file-level findings do not establish complete missing-checkout equivalence.
See [the provenance audit and remaining gaps](ISSUE24-PRESERVATION-AUDIT.md).

Next: cumulative independent review of this bounded reconciliation, then separate
owner authorization for any Git publication. Synchronization remains incomplete
while these edits are unpublished and the preservation uncertainty is unresolved.

## Standard offline workflow — documentation candidate, 24 November 2026

The owner approved adoption of the [bounded offline development procedure](DEVELOPMENT.md#standard-bounded-offline-development-procedure)
as the standard. Its repository documentation is drafted, unstaged, uncommitted
and unpublished. Adoption approval is distinct from publication and from approval
to execute a particular slice. This session changes procedural documentation only;
no tests or hardware operations are authorized. The proposed Issue #24 88-test R2
model-validation slice remains separately unapproved and unexecuted in this session.

Primary and live GitHub `development` were verified at `4609c85dce14b5b6832be3af679466f06866149a`,
which published the prior four-document reconciliation described below. That older
entry's unpublished/next-publication wording is a historical checkpoint. The current
procedural candidate is separate. Issue #24 remains Open / Backlog / P1 — High;
LED containment, lockup/Auto SID risks, transferred #49 obligations, incomplete C1,
#48 tooling-only scope and #26/RM-026/028/029 gates remain unchanged. R2 static
review supports offline model validation only; full physical containment tooling
and physical acceptance remain incomplete. No tracking change or acceptance waiver
is included. Next: review the exact procedural diff; publication and the proposed
offline execution slice each require separate authorization.

## Issue #24 — Flash correction published, 22 November 2026 UTC

The Flash stale-session correction is **implemented, independently reviewed and
published** on `development` at
[`86f84ca866b6a87574ccfb24d385996c9271bdde`](https://github.com/Mrbruceybruce/argonaut-c64u/commit/86f84ca866b6a87574ccfb24d385996c9271bdde),
parent `489fae08c8a8e73d77047370e5fade55401a1541`. Publication contained exactly
15 reviewed files: 14 modifications and one new test. Primary
`/home/bruce/Documents/ChatGPT/Local Projects/argonaut-repository` and direct live
GitHub `development` HEADs were verified synchronized at this commit before this
reconciliation. Primary fetch/push origin is `Mrbruceybruce/argonaut-c64u` on GitHub;
the stale cached `origin/development` was not used as live authority.

Independent Class C, integration and documentation reviews passed. Retained local
automated validation passed, including the separately audited focused suites.
[Argonaut Test Lab #234](https://github.com/Mrbruceybruce/argonaut-c64u/actions/runs/44976580896)
completed **8/8 jobs successfully for this exact commit**: offline checks, normal
and optimized units, normal and optimized regressions, media, GTK and Markdown.
This hosted result is separate from the retained local counts below; it does not
claim that the deferred foreground, CFG GTK or R6 focused suites ran in standard CI.
No application tests or physical operations were rerun for this reconciliation.

The [publication progress record](https://github.com/Mrbruceybruce/argonaut-c64u/issues/24#issuecomment-7072996601)
records the completed publication. Read-only tracking verification confirms
**Issue #24 Open / Argonaut Development Backlog**. Complete native Flash
window/chooser lifecycle qualification and physical C64U acceptance remain pending.
Mandatory LED Apply containment, intermittent lockup and indirect/Auto SID risks,
transferred #49 criteria 2, 3, 5, 6, 7 and 8 (unmet and unwaived), C1, #48 tooling-only
scope, #26 dependencies and RM-026/028/029 gates remain unchanged. The bounded Beige
B 1581 NOT TESTED exception and historical 114/115 adjacent-suite result remain.
Publication and passing automation do not establish acceptance or issue completion.

The seven existing artifacts, exact 19 authorized ignored-cache paths/hashes,
existing worktrees and detached source candidate remain preserved. This subsequent
four-document reconciliation is **unstaged, uncommitted and unpublished**; staging
remains empty and publication is unauthorized. No Issue or Project changes are
included. Next: review this documentation reconciliation and obtain separate
publication authorization if desired; agree the remaining native/physical acceptance
scope separately. No package, installation, release or hardware operation is authorized.

The unpublished-candidate and earlier records below are **historical checkpoints**.
This publication record supersedes their pending-publication status and former
next-publication steps for the Flash correction only. Their implementation evidence,
coverage limits, safety obligations and acceptance exceptions remain intact.

See the [Flash evidence and acceptance limits](ISSUE24-IDENTITY-EVIDENCE.md#issue-24--flash-correction-published-22-november-2026-utc) and
[Flash architecture](R6-MANAGED-FLASH-PUBLICATION.md#issue-24--flash-correction-published-22-november-2026-utc).

## Issue #24 — Flash session correction, unpublished candidate, 22 November 2026 UTC

The reviewed Flash stale-session correction is integrated into the primary
`argonaut-repository` working tree on `development`, whose HEAD remains
`489fae08c8a8e73d77047370e5fade55401a1541`. The complete publication candidate
contains 15 files. Changes remain **unstaged, uncommitted and unpublished**;
the detached source candidate is preserved. Independent integration review passed.
Publication stopped first at cache preservation and then at documentation
synchronization. The owner authorized only the 19 audited ignored cache paths at
their exact recorded hashes as preservation exceptions; caches remain untouched.
This documentation correction records the integrated state. Publication
authorization remains expired; no staging, commit, push or tracking change is
included in this documentation pass.

Flash now binds to the immutable opening session, uses Core admission for listings
and configuration reads, retires stale dialogs and rejects delayed callbacks or
stale configuration staging. Existing prepared-upload safeguards remain intact.
See the [implementation, evidence and acceptance limits](ISSUE24-IDENTITY-EVIDENCE.md#flash-session-correction--unpublished-candidate)
and [Flash architecture update](R6-MANAGED-FLASH-PUBLICATION.md#issue-24-flash-session-binding--unpublished-candidate).

Retained passing results: **280/280 units** and **356/356 broader regressions** in
each normal/optimized Python mode; **27/27 standard GTK**, **11/11 CFG GTK**,
**28/28 foreground admission** and **30/30 R6** in each supported Python mode
(the GTK suites run normal only). The corrected session inventory contains
**20 tests**, included in the unit totals. All final runs have zero failures,
errors, skips and timeouts. Independent **Class C PASS** covers this reviewed
implementation slice and focused automated validation; the earlier P2 omitted-test
gap is closed. All required automated suites also passed in the primary checkout
after integration, with the counts above. These are inspected retained results,
not tests rerun for this documentation reconciliation and not hosted CI results
for a published candidate.

Complete native Flash window/chooser lifecycle qualification and physical C64U
acceptance remain outstanding. Broader disconnected presentation, mandatory LED
Apply containment, intermittent lockup and indirect/Auto SID risks remain outside
this correction. Transferred #49 criteria 2, 3, 5, 6, 7 and 8 remain unmet and
unwaived; C1, #48 tooling-only scope, #26 dependencies and RM-026/028/029 gates
remain unchanged. Issue #24 remains open. No closure or acceptance waiver is implied.
The older records below retain their historical scope; their Flash follow-up
wording is superseded only for this candidate's implementation/automated-review
status, not for acceptance or publication. The bounded Beige B 1581 exception and
known historical 114/115 adjacent-suite result remain as recorded.

## Issue #24 — bounded Beige Drive A/B acceptance, 15 November 2026

The Drive A/B confirmation safety implementation is published on `development`
at `152e3885590e9fe62e19e68eb30e83f1f3025c4f`. The bounded acceptance record
is published at `033658dc9b0b60111cb73869f30ed01309e605f7`, confirmed by the
[final Issue #24 tracking comment](https://github.com/Mrbruceybruce/argonaut-c64u/issues/24#issuecomment-6903355263).
Primary and live GitHub `development` HEADs were verified equal at the acceptance
record commit before this documentation correction, with clean tracked files,
empty staging and seven preserved untracked artifacts. Current artifact hashes
were recorded; equality with historical hashes was not independently reverified.
This supersedes the earlier unpublished checkpoint below for this slice only.
Original local Drive-confirmation reports are currently unavailable; see the
[evidence availability note](ISSUE24-IDENTITY-EVIDENCE.md#beige-drive-ab--bounded-operator-reported-acceptance).

On Beige, all 12 cancellation checks and the bounded A/B commands are
operator-reported PASS: A off/on, 1541 → 1571 → 1581 → 1541 and empty Eject;
B on/off, 1541 → 1571 → 1541 and empty Eject. The initial accidental A Turn on
confirmation is a separate normal-result incident, not a cancellation pass;
the later A Turn on cancellation passed. **B 1581 is NOT TESTED**, accepted
as an exception because its configured ROM was `1541.rom`; no retesting is
planned this acceptance cycle. Final baseline, no media, idleness and normal
operation are operator-reported. See [evidence and limits](ISSUE24-IDENTITY-EVIDENCE.md#beige-drive-ab--bounded-operator-reported-acceptance).

This does not establish network dispatch counts, mounted-media eject,
physical stale-session race qualification, Founders acceptance or broader
release acceptance. Retained synthetic results remain separate, including the
known 114/115 adjacent-suite result. Flash-file stale-session safeguards,
broader disconnected presentation, mandatory LED Apply containment, unresolved
lockup and indirect/Auto SID risks remain outstanding. Transferred #49 criteria
2, 3, 5, 6, 7 and 8 remain unmet and unwaived; C1, #48 tooling-only scope,
#26 dependencies and RM-026/028/029 gates remain unchanged.
Issue #24 remains Open / Backlog / P1 — High / Ultimate Menu.

## Issue #24 — historical Drive A/B integration checkpoint, 15 November 2026

The pending statuses and evidence-inspection statements below describe the original
integration checkpoint; the published acceptance record above supersedes its
publication and bounded physical-acceptance status.

The reviewed four-file correction is integrated in primary `development` above
published HEAD `5312370990e10d437bddb2e301098334da2cb5c6`; local and live GitHub
HEADs were verified equal for this documentation reconciliation. The correction
and this reconciliation remain **unstaged, uncommitted and unpublished**.
Drive A/B on/off/eject and type (1541/1571/1581) confirmations capture their
originating session and exact intent, consume one response, and use Core session
revalidation under admission and the device lane before dispatch/readback.
A valid operation sends one command and one readback; uncertain outcomes do not
retry. Reset and mount behavior remain preserved.

Retained integration results: **260/260 unit**, **356/356 broader regression** and
**93/93 focused** tests pass in both normal and optimized Python; **17/17 offline
checks** pass. Independent Class C integrated-diff review passed with no actionable
findings. The extended adjacent suite remains **114/115 in both modes**, with the
independently reproduced pre-existing machine submission-error wording assertion.
These are inspected retained results, not application tests rerun for this
reconciliation. See [scope, evidence and limits](ISSUE24-IDENTITY-EVIDENCE.md#drive-ab-command-confirmation-safety--integrated-unpublished).

Physical acceptance of these Drive A/B commands remains pending; the earlier
bounded Beige Drive A Reset observation does not qualify them. Manual publication
is a separate owner gate. Flash-file stale-session guards, broader disconnected
presentation, category-wide LED Apply containment, unresolved intermittent lockup
and indirect/Auto SID risks remain outstanding. Transferred #49 criteria 2, 3, 5,
6, 7 and 8 remain unmet and unwaived; C1, #26 dependencies and RM-026/028/029 gates
remain unchanged. Live #24 remains Open / Backlog / P1 — High / Ultimate Menu.
No GitHub tracking change or broader acceptance/closure is included.

## Issue #24 — operator-reported Beige Drive A Reset, 15 November 2026

The operator reports successful cancellation with Argonaut responsive, followed by
one separately authorized physical Drive A Reset on Beige (`192.168.68.70`) and
“works normally”. This is bounded operator-reported acceptance, not independently
verified post-reset status or broader device qualification. See the
[acceptance evidence and limits](ISSUE24-IDENTITY-EVIDENCE.md#beige-drive-a-reset--operator-reported-acceptance).
Earlier stopped/no-physical-Reset statements below describe prior checkpoints.
Issue #24 remains Open / Backlog / P1 — High / Ultimate Menu; remaining Drive/Flash
safeguards, LED containment and lockup, indirect/Auto SID risks, transferred #49
obligations and #26 dependencies remain outstanding. This earlier acceptance record
is published at `5312370990e10d437bddb2e301098334da2cb5c6`, confirmed by the
[published acceptance comment](https://github.com/Mrbruceybruce/argonaut-c64u/issues/24#issuecomment-6901618581).
That publication does not include the later Drive A/B command correction above.

## Issue #24 — ordinary worker status correction, 15 November 2026

The correction is published on `development` at
`48dc290a0ea6923e2b477553a4e6af474815c3e1`. It clears an ordinary worker's untouched “Working…”
placeholder on completion. Explicit success/error messages and newer ordinary or
managed-operation messages retain ownership, including reentrant completion
callbacks. Reset commands, REST routes and session-safety protections are unchanged.

Deterministic validation passed: 239/239 unit tests and 74/74 affected regressions
in both normal and optimized Python, including 16 new status contracts and the
existing synthetic Reset contracts. Execution used separate network namespaces;
no application launch or hardware contact occurred. Independent implementation
review passed with no blocking findings; no review waiver applies (Class C).
See [the UI status record](UI.md#issue-24--ordinary-worker-status-completion)
for evidence, scope and remaining acceptance limits. Primary and live GitHub HEADs
were verified equal at that commit, with clean tracked files, empty staging and
seven unchanged legacy artifacts. [Argonaut Test Lab #228](https://github.com/Mrbruceybruce/argonaut-c64u/actions/runs/43757934767)
passed all eight hosted jobs at the same commit. These inspected CI results are
separate from the retained local regressions above. Publication supersedes this
slice's former unpublished wording. Physical Reset acceptance remains stopped;
a cleared status message does not establish physical drive idleness or safe media.

## Issue #24 — acceptance and Drive Reset safety, 15 November 2026

The API admission change, About relocation and Drive Reset session correction are
published on `development` in `ba8d1a56db7eb9ca231e91ec875ef58a229f5bd3`.
The separate GTK test correction is published in
`765032f420e63c040393be86f388f0c981df17f0`; primary and live GitHub HEADs were
verified equal on 15 November 2026, with clean tracked files, empty staging and
seven preserved untracked artifacts. API admission accepts exactly `0.1`,
rejects malformed/unsupported versions before operational admission, and retains
identity, session, credential and category-wide LED Apply safeguards. Settings
order is **General → Device details → Game Library → About**. API admission and About relocation passed
independent implementation and integration review. Prior validation: 208 normal
and 208 optimized tests, 17 offline checks for API admission; 18 normal and 18
optimized focused tests for About. Full Markdown validation passed.

Founders and Beige read-only REST/connection/configuration checks passed. Both
Export workflows have operator-controlled PASS outcomes; Beige's saved export
was verified as 22 categories/206 settings matching the retained sanitized
baseline. Work-launched GTK chooser failures remain an environment-dependent
acceptance limitation with precise cause unconfirmed. The successful operator
launch does not erase failed attempts or prove their cause. The integrated-source
build identity and final Settings order were visually accepted. Sensitive fields,
non-atomic snapshots and untested physical operations limit these observations.

The separately reviewed API, About and Drive Reset slices were published together
in the 15-file implementation commit. Their isolated sources and patches remain
separate review evidence. Reset captures the originating session
at confirmation opening. UI rejects stale responses; Core rechecks under its
session admission guard and device lane before dispatch/readback. Cancellation,
refusal and uncertain outcomes consume the dialog response without retry. A valid
confirmation retains one Reset and status readback. No other Drive action or
Ultimate Menu control is changed.

See [the acceptance and safety evidence](ISSUE24-IDENTITY-EVIDENCE.md#drive-reset-confirmation-safety-candidate)
for validation, review disposition and limits. Combined integration evidence is
retained in `/tmp/argonaut-issue24-drive-reset-integration-20261115`.
[Argonaut Test Lab #226](https://github.com/Mrbruceybruce/argonaut-c64u/actions/runs/43751767750)
passed all eight hosted jobs at `765032f420e63c040393be86f388f0c981df17f0`.
GTK passed 27/27, including Settings close/reopen and geometry, with zero
failures/errors/skips/timeouts and successful isolation, preflight and cleanup.
The preceding run #225 failed on the stale tab-order expectation; the correction
changes only that expectation, preserving lifecycle and geometry assertions.
No physical Drive Reset was performed; this is deterministic
synthetic qualification, not hardware operation acceptance. Other stale action
confirmations/Flash-file dialogs and broader disconnected-button presentation
remain separate follow-ups. Original intermittent LED lockup, indirect/Auto SID
risks, transferred #49 obligations and #26 dependencies remain unresolved.
No Issue #23 diagnostic work, installation or GitHub tracking change is included.

## Issue #24 — Publication reconciliation and bounded owner disposition

Record status — verified 8 November 2026: the owner-approved acceptance disposition
and publication reconciliation are published on `development` at
`033bab95467bac6e012963bb898e8e8d94b17e3b`. Primary and live GitHub HEADs were
verified equal at that commit before this publication-status correction, with clean
tracked files and empty staging. The
[Issue #24 acceptance record](https://github.com/Mrbruceybruce/argonaut-c64u/issues/24#issuecomment-6717635688)
confirms the bounded disposition below. Earlier preparation-stage statements about
pending confirmation, application or publication are superseded as current status;
historical implementation checkpoints and evidence limitations remain unchanged.

The published acceptance record reports independent review of the wording and resulting
documentation diff before publication; it does not claim repeated screenshot comparisons
or hardware testing. No Class A review waiver applies. The separately authorized three-document
publication-status correction was
published at `b998af66b0a846e619a976a9ee57a04ba4816cef`, following validation and
independent review (PASS, no actionable findings), as recorded in the
[8 November publication verification](https://github.com/Mrbruceybruce/argonaut-c64u/issues/24#issuecomment-6727436949).
Its former pending-publication wording is superseded; the bounded owner disposition
and historical evidence limitations below remain unchanged.

The read-only LED presentation implementation is published on development at
8391be3ea9cb2528dcc3f0b4c5185a73ea1694f9. Primary and live GitHub HEADs were verified
equal during preparation of this reconciliation.

The earlier implementation-review checkpoint remains historical evidence. Its
unpublished and physical-not-performed statements describe that checkpoint; this
published record updates publication status and records the subsequent owner
disposition.

Bruce accepts the 22/22 observed displayed-value matches—14/14 Founders Edition and 8/8
BASIC Beige—under the bounded owner risk-acceptance record in UI.md.
Additional running-build, device and firmware provenance evidence and repeat
presentation testing are waived for this milestone. Screenshot streaming and
network-service restart are accepted as documented retrospective procedural exceptions.

No further physical testing is required for this bounded presentation observation
milestone under the owner's accepted disposition. This does not waive physical
acceptance requirements for other Issue #24 development or release activities.

This is owner risk acceptance, not independent verification of provenance or complete
procedural compliance. Historical reboot attempts and continuation after errors remain
recorded without asserting retroactive authorization. All evidence limitations and
exclusions in the waiver remain applicable; untested coverage is not relabeled as
passed.

Issue #24 remains Open / Backlog / P1 — High / Ultimate Menu. LED Apply containment,
unresolved lockup and indirect/Auto SID risks, Issue #49 obligations, and broader
development, physical-acceptance and release requirements remain unchanged.

The published disposition does not authorize further implementation, containment
removal, hardware operations or issue closure. Issue #49 criteria 2, 3, 5, 6, 7 and 8
remain unmet, not waived, under #24; no broader acceptance criterion is marked complete.

## Issue #24 read-only LED presentation — implementation review gate, 7 November 2026

The owner separately authorized the single read-only presentation slice from
**Begin Investigation** (conversation `6aefb12d-c4d4-83ea-846d-3ee9a98a74c8`).
The pure snapshot mapper and Settings integration are implemented locally;
no operational admission or staging/Apply/save workflow changed. The runtime
view has no qualified controller evidence and therefore retains raw category
headings with **Native layout unknown**. Synthetic qualified evidence exercises
the Founders and BASIC Beige native layouts without inferring them from edition,
model, installed lighting or REST advertisement.

[Scope, qualification and regression evidence](UI.md#issue-24-read-only-led-presentation--7-november-2026)
record this Class C functional slice. Eleven new tests and the existing affected
regressions pass: 45 focused tests in normal and optimized Python; 106 tests in
the broader offline run. CI inventory audit and a synthetic native GTK smoke
check pass. Independent implementation review corrected two metadata-status gaps;
final seven-file inventory/documentation review passed with no remaining findings. Physical C64U acceptance was
not performed or authorized. This is not resolution of the intermittent lockup,
completion of #24, or permission to remove containment.

Primary `development` and live GitHub were verified equal at
`13a1a8b1922bd176889030dc894e7456626c03cf` before editing. This slice remains
**unstaged, uncommitted and unpublished**. The seven prior untracked artifacts
retain their baseline SHA-256 hashes. #24 remains Open / Backlog / P1 — High /
Ultimate Menu; no GitHub tracking changes were made. #49's six unmet criteria,
indirect/Auto SID risks, incomplete C1 acceptance, #48 tooling-only scope and
RM-026/028/029 gates remain unchanged. The next step is the owner review gate;
publication and any physical qualification require separate authorization.

## Issue #49 closure and #24 handoff — 5 November 2026

[Issue #49's final disposition](https://github.com/Mrbruceybruce/argonaut-c64u/issues/49#issuecomment-6675876895)
is **Closed / Not planned / Done / P0 — Critical**, with remaining responsibilities
handed off to [#24](https://github.com/Mrbruceybruce/argonaut-c64u/issues/24#issuecomment-6675856802)
(**Open / Backlog / P1 — High**); both retain the Ultimate Menu Project area.
#49 remains historical safety evidence. Administrative closure records bounded
non-reproduction, not a fix: the original trigger, prior state, sequence and root
cause remain unknown, including unresolved indirect/Auto SID transition risks.
Criteria 1 and 4 retain only their bounded completion; **2, 3, 5, 6, 7 and 8 remain
unmet, not waived**. Their relevant investigation, regression, review and physical
qualification obligations continue under #24.

Category-wide LED Apply containment, Bruce's residual-risk ownership, incomplete
C1 physical acceptance, #48 tooling/evidence-only scope and RM-026/028/029 gates
remain unchanged. #24 remains investigation-only; implementation, containment
removal and physical qualification require separate authorization and acceptance.
#26 retains native dependency links to #24, #25 and #49; only #24 is open.
Closed historical links do not release the applicable safety obligations under #24.

The November 2 findings, approved Ultimate Menu requirements and review policy
were published on `development` at `88809b271862471a606c2e96a66445114b41c4de`;
primary and live GitHub HEADs were verified equal for this reconciliation.
This supersedes earlier #49 Open / In Progress and publication-pending statements
as current status; dated checkpoints, evidence and their limitations remain
historical records. The closure reconciliation and its separate Class A waiver
were published on `development` at
`72aa9486e4f8955a946c3abd6b4299bfed0bb65e`; primary and live GitHub HEADs
were verified equal at that commit after publication.

### Closure-reconciliation Class A waiver — approved 5 November 2026

Bruce approved the new Class A independent-review waiver after the four-file
closure-reconciliation assessment in **Argonaut Development Items**
(conversation `6aed2311-c0ac-83ea-b38d-c4c76dd48a5a`, owner reply “approved”).
The continuation explicitly authorizes recording that disposition and publication
preflight only. This is separate from the earlier five-file waiver published at
`88809b271862471a606c2e96a66445114b41c4de`.

The approved inventory is `docs/CURRENT-STATE.md`, `docs/ARGONAUT-ROADMAP.md`,
`docs/CONFIGURATION-DEPENDENCIES.md` and `docs/UI.md`: **107 insertions,
14 deletions** against that commit, before this disposition record. The exact
approved `git diff --binary` SHA-256 is
`b6d4451ea404c151606d3c5638af767c0dd7e903ff8cf1e9769f1e7f0f38d223`.

Class A justification: this bounded administrative slice reconciles #49's
existing closure, the #24 handoff and prior publication status. It changes no
application behavior, external interface, safety policy, hardware,
configuration-write or persistent-data behavior. The complete inventory and
approved diff match retained evidence; Markdown validation passed for 50 documents
with zero errors, whitespace checks passed, and all seven preserved untracked
artifacts match retained hashes. There are no unexplained changes or validation
discrepancies. Conditions 1–7 are satisfied; the explicit owner approval supplies
condition 8 under [the review policy](DEVELOPMENT.md#class-a-waiver-conditions).
Independent review is waived for this documentation slice only; no independent
review pass is claimed.

Criteria 2, 3, 5, 6, 7 and 8 remain unmet, not waived. Category-wide LED Apply
containment, unresolved trigger/root cause and indirect/Auto SID risks, Bruce's
residual-risk ownership, incomplete C1 physical acceptance, #48 tooling-only scope
and RM-026/028/029 gates remain unchanged. This disposition adds no implementation
or acceptance scope. The final four-file diff, including this record, passed
Markdown validation (50 documents, zero errors), whitespace and hash verification.
The owner staged, committed and pushed it; publication was verified at `72aa948`
as recorded above. Its final diff SHA-256 was
`c1311ce952a36e381ee3a864d8a348d34e37aec66f181c01259dc26c9131f9a0`.
This waiver applies only to that published four-file reconciliation.

## Issue #49 November 2 result and Ultimate Menu requirements — 5 November 2026

The [retained November 2 experiment and RAID1 archive](CONFIGURATION-DEPENDENCIES.md#issue-49-single-attempt-non-reproduction--2-november-2026)
record a **qualified single-attempt non-reproduction**, not resolution of the
intermittent lockup or general LED-write safety. One strip Fixed Color POST
changed Royal Blue to Red while Rainbow remained selected; the recorded
observation ended 60 seconds after POST completion. Overall device/keyboard
responsiveness was not independently established. The archive contains 42 copied
files plus review/provenance records; all 44 `SHA256SUMS` entries and the separately
retained phone video were reverified on 5 November. Originals remain preserved.

The [approved Ultimate Menu LED requirements](UI.md#ultimate-menu-led-native-menu-parity--approved-5-november-2026)
record Founders/beige native-menu differences, immediate application of admitted
changes, and a Save to Flash prompt when leaving the LED section, repeated while
unsaved, with running values retained. These are future requirements, not current
implementation or permission to bypass containment. Removal requires deterministic
regressions, independent review and applicable authorized physical acceptance.

Historical pre-closure GitHub verification: **#49 Open / P0 — Critical / In Progress** and
**#24 Open / P1 — High / Backlog**, both Ultimate Menu in Argonaut Development.
#49 criteria 1 and 4 retain their bounded completion; **2, 3, 5, 6, 7 and 8 remain
unmet**. Category-wide LED Apply containment, unresolved original trigger/root
cause, incomplete C1 physical acceptance, #48 tooling-only scope, Bruce's
residual-risk ownership and RM-026/028/029 gates remain unchanged.

This documentation slice starts from primary and live GitHub `development` at
`a3a2ed3e6248ed57f61cd87bbfbbece5283ba185`, with clean tracked files/index and
seven preserved untracked artifacts. Bruce explicitly approved the Class A
independent-review waiver for this five-file documentation update in **Argonaut
Development Items** (conversation `6aed2311-c0ac-83ea-b38d-c4c76dd48a5a`):
“I approve the Class A independent-review waiver for the current five-file
Argonaut documentation update, using the stated justification.”

The approved inventory is `docs/ARGONAUT-ROADMAP.md`,
`docs/CONFIGURATION-DEPENDENCIES.md`, `docs/CURRENT-STATE.md`,
`docs/DEVELOPMENT.md` and `docs/UI.md`: **255 insertions, 8 deletions** against
`a3a2ed3e6248ed57f61cd87bbfbbece5283ba185`, before this disposition record.
The pre-record `git diff --binary` SHA-256 is
`b0fa0fa7f9dfb12991f49c8e1910b8939357635e48c74c667d6d3e207ef1c086`.

Class A justification: this bounded slice records retained experiment evidence,
previously approved future menu requirements, prior publication status and the
approved review policy. It changes no application behavior, external interface,
hardware/configuration-write or persistent-data behavior, or safety policy.
The complete inventory was verified; Markdown validation passed for 50 documents
with zero errors and whitespace checks passed, without unexplained discrepancies.
All seven untracked artifacts match retained hashes. Unresolved safety acceptance,
category-wide LED Apply containment, incomplete C1, #48 tooling-only scope and
RM-026/028/029 gates remain unchanged. Conditions 1–7 were assessed satisfied;
the explicit owner approval supplies condition 8. Independent review is waived
for this documentation slice only, not performed or represented as a review pass.

This disposition record and its roadmap pointer only reconcile the approved
waiver; they add no implementation or acceptance scope. The final slice was subsequently published at
`88809b271862471a606c2e96a66445114b41c4de`, as recorded above. The waiver
remains specific to that prior slice and does not cover later reconciliation edits.

## Issue #49 incident-evidence reconciliation — 29 October 2026

The [reconciled evidence and unknowns](CONFIGURATION-DEPENDENCIES.md#issue-49-incident-evidence-reconciliation--29-october-2026)
distinguish probable Founders Edition involvement (operator recollection), a
current screenshot, historical GUI dependency gaps, source-derived payloads,
and logs/prior-value backups from an actual incident capture. The original
request, prior state, sequence and whether Review & Apply or Save to Flash
immediately preceded the lockup remain unknown.

Live [#49](https://github.com/Mrbruceybruce/argonaut-c64u/issues/49) and Argonaut
Development were verified read-only: **Open / P0 — Critical / In Progress /
Ultimate Menu**. **2/8 criteria are complete: 1 (bounded evidence/plan documentation)
and 4 (reviewed current refusal policy); 2, 3, 5, 6, 7 and 8 remain outstanding.**
This supersedes earlier blanket statements that all criteria remain outstanding.
Chris's [upstream #1030 response](https://github.com/GideonZ/1541ultimate/issues/1030#issuecomment-6500815020)
requests a standalone reproducer with expected/actual behavior and says the
referenced code is closed source. It does not establish RTL provenance, FPGA
effects or original-lockup causation.

Category-wide LED Apply containment remains in force. Physical C64U acceptance
and the original intermittent lockup/root cause remain unresolved; C1 remains
incomplete, #48 remains tooling only, and RM-026/028/029 gates are unchanged.
The 29 October reconciliation was committed and published on `development` at
`a3a2ed3e6248ed57f61cd87bbfbbece5283ba185`; primary and live GitHub HEADs were
verified equal on 5 November 2026. This supersedes its former publication-pending
wording. Its historical pre-edit baseline was
`bc54dc43501664e4d5fc742a9b8d9b745b285f48`, with clean tracked files/index and
seven existing untracked artifacts. Publication authorizes no hardware operation.

## Issue #24 identity evidence — published, 28 October 2026

The [pinned identity evidence and regression design](ISSUE24-IDENTITY-EVIDENCE.md)
records official source revisions S1 (`1.1.0`) and S2 (`3.12`), source product
names, REST identity limits, and the distinct UC-1 inspection and operational
admission contracts. It identifies observed allowlist gaps without adopting a
runtime policy or diagnosing the community report. The regression matrix is
design only; no tests or hardware qualification were performed for this slice.

The identity-evidence documentation is published on `development` at
`7126a27528794b0030bc98b5c9277fad1ebfb651`. Primary and live GitHub HEADs were
verified equal at that commit before this publication-status correction.
Historical pre-edit baseline: `9140f3146c9c012fce391aca439e684e8932b767`, verified
equal to live GitHub before the original edit. Independent review evidence is
retained separately. The publication-status correction was committed and published
on `development` at `bc54dc43501664e4d5fc742a9b8d9b745b285f48`, verified equal
to primary and live GitHub HEADs on 29 October 2026. This supersedes its former
unstaged/uncommitted/unpublished wording. #24 remains
Open / P1 / Backlog and broader capability/dependency mapping remains outstanding.
#26 retains #24 Open, #49 Open and #25 Closed as native dependencies. Category-wide
LED Apply containment, unresolved #49 safety, #48 tooling-only scope, incomplete
C1 physical acceptance and RM-026/028/029 gates are unchanged.

## Issue #49 offline characterization — published, 27 October 2026

The reviewed seven-file offline characterization is committed and published on
`development` at `5609be0b8094aa0214ffce25143587884425d06e` (parent
`cfcc88fcfb9f383497f53ce7657d5f8162652ada`). Primary and live GitHub HEADs were
verified equal before this publication-status reconciliation, with the intended
GitHub fetch/push remotes, clean tracked files and empty staging. All seven
committed file hashes match the reviewed publication inventory. This entry
supersedes integration-, validation- and publication-pending language in the
preserved historical checkpoints below; their evidence and limits remain intact.

Retained primary results are **135/135 normal and 135/135 optimized**, each with
13 characterization methods plus 122 regressions, zero failures/errors/skips.
Verified network isolation preceded test imports. All seven exported traces match
across modes and the original candidate. Independent integration review reports
**QUALIFIED PASS** for this bounded source-derived model. These results were
inspected, not rerun for this documentation reconciliation. They do not establish
compiled-firmware behavior, installed-image equivalence, FPGA routing, physical
C64U safety, lockup reproduction or resolution, or broader release qualification.
No physical C64U acceptance is established by this characterization or publication.

Evidence is retained under project workspace
`/home/bruce/.codex/.chatgpt-projects/g-p-6ab45977554c8191ac3a40c7db115846/`:
`issue49-offline-primary-validation-evidence/validation-report.txt` and
`issue49-offline-primary-validation-evidence/independent-integration-review.txt`.
The reviewed seven-file publication inventory and prior documentation review are
in `issue49-offline-doc-reconciliation-evidence/`. Fresh pre-edit preservation
checks verified all 23 checkouts and 14,592 unaffected file hashes, including the
original candidate, seven legacy artifacts and migration stash. Evidence for this
publication-status reconciliation is retained separately in
`issue49-offline-publication-status-evidence/`. The four model/test/allowlist files
remain unchanged; original candidate and historical evidence remain preserved.

Live #49 remains Open / P0 — Critical / In Progress / Ultimate Menu in
Argonaut Development (Project 1). The original intermittent LED lockup and root
cause remain unresolved. Category-wide LED Apply refusal remains intact; #48
remains tooling only, C1 physical acceptance remains incomplete, and
RM-026/028/029 gates remain outstanding. No hardware operation, runtime containment
change or GitHub mutation is part of this reconciliation.

The three-document publication-status reconciliation was committed and published
on GitHub `development` at `1bdaf63dbdd9b00d88c07afbd8fd2795b210bb10`.
Primary and live GitHub `development` HEADs were verified equal at that commit
on 28 October 2026 before this narrowly scoped wording correction. The user
retains staging, commit and push control for subsequent changes, with separate
staged-diff, commit and live-publication verification gates. Publication of the
characterization does not close #49 or establish hosted CI, hardware, package
or release acceptance.

## Issue #49 offline characterization — integrated, validation pending, 27 October 2026

The independently reviewed seven-file offline candidate has been integrated into
primary `development` at unchanged HEAD `cfcc88fcfb9f383497f53ce7657d5f8162652ada`.
All seven files first matched the reviewed SHA-256 inventory exactly; this later
status reconciliation changes only the three documentation files in that inventory.
The original isolated candidate and its sibling evidence remain preserved.
Changes are **unstaged, uncommitted and unpublished**. Live GitHub `development`
matched the baseline at the integration gate; #49 remains Open / P0 — Critical /
In Progress / Ultimate Menu in Argonaut Development.

The isolated-candidate checkpoint below is preserved history; its integration-
pending wording is superseded by this entry. Retained **135/135 normal and
135/135 optimized** results and the implementation **QUALIFIED PASS** belong to
the isolated candidate. No tests were run during integration. Fresh integrated
validation and the subsequent independent integration review remain pending.
Next authorization gate: bounded normal/optimized characterization and containment
regressions, source inventory, and independent integration review, with verified
network isolation before test imports and new evidence retained separately.
Manual staging, commit, push and publication verification remain later gates.

See [scope, evidence locations and limitations](ISSUE49-OFFLINE-CHARACTERIZATION.md).
This model does not establish firmware safety or resolve the intermittent lockup.
Category-wide LED Apply refusal, #48's tooling-only scope, incomplete C1 physical
acceptance and RM-026/028/029 gates remain unchanged. No hardware operation or
GitHub tracking change occurred.

## Issue #49 offline characterization — isolated candidate, 27 October 2026

A bounded source-derived Python LED model and deterministic trace tests are in
an isolated candidate based on `cfcc88f`. They characterize strip Off sleep/resume,
keyboard mapping preemption, and selected callback/transition boundaries.
See [scope, evidence and deferred coverage](ISSUE49-OFFLINE-CHARACTERIZATION.md).
This is not firmware execution or physical acceptance. Published LED Apply
containment remains unchanged; the original lockup remains unresolved. The
candidate is uncommitted, unpublished and not integrated into primary. #49 and
RM-026/028/029 acceptance gates remain unchanged.


## Issue #49 temporary LED Apply containment — published, 26 October 2026

The independently reviewed 11-file containment is integrated into the primary
repository and published on `development` at
`28d123b04a56d8eb172b1be4995cc8c5cbc06245` (parent
`d0925f2130daa213bf118f24dc064e9c35736ae9`). Shared Core admission refuses every explicit
Apply write targeting `Keyboard Lighting` or `LED Strip Settings`, including
same-value and unknown fields, case variants and whole mixed batches, before
remote configuration/identity reads, history mutation or POST. All LED values
remain readable and visible; their editors are read-only. The narrower published
mode-write restriction and existing LED implementation/dependency rules are retained.
Unrelated writes retain metadata, dependency, staleness and session admission.

This published containment supersedes earlier parameter-write availability
statements. Implementation and integration independent reviews passed; retained
primary regression results are **122/122 normal**, **122/122 optimized** and
**37/37 GTK**, with zero failures/errors/skips. These results were inspected,
not rerun for this documentation reconciliation. See
[the scope, evidence and acceptance limits](ISSUE49-LED-APPLY-CONTAINMENT.md).
Primary and live GitHub HEADs matched before this edit; tracked files/index were
clean and all seven legacy untracked artifacts were preserved.

The original intermittent lockup and its root cause remain unresolved. Firmware
runtime Auto SID transitions, other clients, physical device menus and firmware
reset/load remain outside containment and unqualified by these results.
#49 remains **Open / P0 — Critical / In Progress**; #48 remains C1 tooling only.
C1 physical acceptance remains incomplete; RM-026/028/029 gates are unchanged.


GitHub Project **Argonaut Development** is authoritative for live priority,
status, ordering and scheduling. The [strategic roadmap](ARGONAUT-ROADMAP.md)
defines stable scope, technical dependencies, release gates and evidence links;
its order is not the live queue.
This document records implemented capabilities and bounded acceptance evidence.
Earlier milestone, workspace and next-step statements retain their checkpoint
scope; they are not fresh workspace observations or live planning instructions.
Design approval, implementation, acceptance and publication remain distinct.

## Qualified closure and accepted safety handoff — 26 October 2026

The [authorized #25 closure](https://github.com/Mrbruceybruce/argonaut-c64u/issues/25#issuecomment-6402539547)
and [accepted #49 handoff](https://github.com/Mrbruceybruce/argonaut-c64u/issues/49#issuecomment-6402541994)
record **#25 Closed / Done** with **QUALIFIED ACCEPT** of the bounded investigation
and explicit LED mode-write containment. **#49 Open / P0 — Critical / In Progress**
now owns the defining safety investigation: the original intermittent LED lockup,
unknown triggering payload/prior state/request sequence/root cause, and indirect
or firmware-driven transitions including Auto SID. The lockup is unexplained and
unproven resolved; #49's acceptance criteria remain outstanding. **Bruce / Argonaut
maintainer retains accepted residual-risk ownership** and investigation/qualification
coordination, without a GitHub assignee change.

Containment refuses every explicit `LedStrip Mode` write in both LED categories,
including same-value writes and whole mixed batches, before configuration reads,
history mutation or POST. Parameter-only edits retain existing dependency,
firmware, metadata, staleness and session safeguards. Indirect/Auto SID transitions
are outside this guarantee; closure establishes neither general write safety nor
completed physical qualification. No dependency rule or firmware qualification changes.

[#48](https://github.com/Mrbruceybruce/argonaut-c64u/issues/48) remains open for C1
executor correctness, premature termination, truthful outcomes, scheduled readback/
observation accounting, offline regressions, independent review and durable evidence
retention only; it does not own device-lockup safety. C1 retains bounded intensity
**6→16** functional success, but its original 14-request protocol did not pass:
requests 9–14 and both scheduled readback/observation rounds remain incomplete.
The 33-event journal, consumed authorization, `protocol_complete=false`,
`physical_acceptance=false`, `evidence_complete=false` and
`write_outcome="write outcome uncertain"` remain unchanged. Supplemental readback
cannot complete that protocol; no original final manifest exists. Do not manufacture
one or resume the consumed attempt.

RM-027 retains its G2 / LED safety identity under RM-007, with #25 as the qualified
closure history and #49 as the accepted successor safety tracker. Coordinate with
#24 / RM-026; RM-028 redesign and RM-029 enhancements retain their capability and
applicable safety gates. Closing #25 does not release those dependencies.
Physical-header mapping, other hardware variants, firmware `1.1.0s2`, prolonged
stability, device-side atomicity and broader UI/package/cross-platform/release
qualification remain unproven.

### Stage 2 closeout reconciliation — 26 October 2026 (America/Chicago)

The independently reviewed Stage 2 documentation reconciliation is committed and
published to GitHub `development` at
`c300bf4292b5bd3e4e7037650d89b3b811d29389` (parent
`f955e96ace7db4f0caa2026422a2f4dec0418e4b`). Primary and live GitHub HEADs were
verified equal before this publication-status correction, with the intended GitHub
fetch/push remotes, clean tracked files/index and seven preserved untracked artifacts.
GitHub dependencies and Project tracking are synchronized as recorded below.
Containment remains published at `40da3846e88c6efe5395928394a6850c17e92f1c`.
Historical integration results remain 120/120 normal, 120/120 optimized and
35/35 GTK, with independent engineering/integration review PASS; no tests were
rerun for this documentation-only reconciliation.

GitHub dependency/reference reconciliation is complete and was verified read-only:
[#26](https://github.com/Mrbruceybruce/argonaut-c64u/issues/26) references #49 for
applicable RM-027 safety findings; its native blockers are exactly **#24 Open,
#25 Closed and #49 Open**, with the reciprocal **#49 blocks #26** link present.
#49's accepted-handoff notice supersedes its preserved creation-time description;
#48's provenance identifies #49 as the safety successor. In
[Argonaut Development](https://github.com/users/Mrbruceybruce/projects/1), #48 is
registered **Backlog / P1 — High / Test Lab / AI**. This completes tracking only,
not #48 tooling work, #49 safety acceptance or RM-026/028/029 dependency gates.

**Stage 1: Gate B journal not recovered.** Its documented original path is
`/tmp/argonaut-gate-b-20261025-schema-local-01.jsonl`; expected SHA-256:
`6d336c460366b78276d9d95c301c8648df557f7518f18e22d4e064193c6260b1`.
The completed Stage 1 search reported no exact-hash copy or plausible renamed
journal. It excluded Git internals, dependency/cache directories, content over
10 MB and inaccessible system-private temporary directories; this is not proof
that no copy exists elsewhere. Stage 2 confirmed the documented path is absent;
it did not repeat the recovery search or recreate evidence.

[Historical Gate B acceptance](https://github.com/Mrbruceybruce/argonaut-c64u/issues/25#issuecomment-6393217684)
remains documented: five sequential validated GETs, all HTTP 200 with empty API
errors, device `25BE71`, firmware `1.1.0`, final `complete=true`, `stop=null`.
That record describes cumulative snapshots, not additional requests. Without the
original journal, its bytes, hash, row structure and captured responses cannot be
independently reverified. The `c64u_browser/led_capture_baseline.json` fixtures in
the preserved `issue25-get-capture` and `issue25-get-test` checkouts explicitly
identify themselves as transcriptions of that comment, not recovered originals.
**Historical bounded acceptance retained; original journal unavailable for
reinspection.** Earlier references to a retained journal describe historical
availability, not current possession or fresh verification.

This checkpoint supersedes older statements below that #25 is open, closure awaits
a decision, ownership is only proposed, C1 follow-up tracking is missing, or GitHub
reconciliation is pending. Earlier publication-pending and candidate statements
retain their dated historical scope. #25's qualified closure, #49's unresolved
lockup and indirect/Auto SID safety scope, #48's tooling-only boundary, incomplete
C1 physical acceptance and all dependency rules remain unchanged. Stage 2's
independent read-only review and manual publication gates are complete; its former
publication-pending statements are superseded by the verified commit above.
Stage 2 publication at `c300bf4292b5bd3e4e7037650d89b3b811d29389` and the
publication-status correction at `60a8907d9ae54c7e3038128fb62466fbb2db7d24`
were both verified on GitHub `development`. At that checkpoint, GitHub dependency
and Project reconciliation was complete, with no outstanding primary `development`
publication or administrative reconciliation. The original Gate B journal remained
unavailable, #49's lockup and indirect/Auto SID safety remained unresolved, and C1
physical acceptance remained incomplete. All evidence limitations and safety,
dependency, review and manual publication gates remain unchanged.

## Issue #25 / RM-007 — offline configuration dependency candidate

### Recorded residual-risk ownership and C1 follow-up — 25 October 2026

The [maintainer ownership record](https://github.com/Mrbruceybruce/argonaut-c64u/issues/25#issuecomment-6402085824)
confirms **Bruce / Argonaut maintainer** accepts residual intermittent-lockup and
indirect/firmware-driven LED-transition risk ownership, including Auto SID, and
coordination of investigation and qualification. This is recorded responsibility,
not a GitHub assignee change. [C1 tooling issue #48](https://github.com/Mrbruceybruce/argonaut-c64u/issues/48)
now tracks premature termination, truthful outcomes, scheduled readback/observation
accounting, deterministic offline regressions, independent review and durable
evidence retention. Its creation does not authorize implementation or hardware work.

**QUALIFIED ACCEPT** remains bounded acceptance of explicit mode-write containment,
not a lockup fix, general write safety, completed physical qualification or closure.
The original lockup/root cause and indirect transitions remain unresolved under
**#25, Open / P0 — Critical / In Progress**; no safety scope transfers to #48.
#24 capability coordination and RM-026, RM-028 and RM-029 gates remain unchanged.
See the [current evidence boundaries](ISSUE25-MODE-CONTAINMENT.md#recorded-ownership-and-linked-tooling-follow-up--25-october-2026).

The preceding four-document reconciliation is published on `development` at
`2dc8bdc09740ca1a0a2e69ff92ec2fa44be4f4c9`, verified against primary and live GitHub
HEADs before this edit. Earlier proposed-owner, missing-follow-up and publication-
pending statements below retain their historical checkpoint scope and are superseded
by this record. This new documentation-only reconciliation awaits independent review
and the user's manual publication gates. Any #25 closure still requires separate
explicit maintainer review and authorization preserving the unresolved safety scope.

### Publication and qualified-acceptance reconciliation — 25 October 2026

The reviewed explicit LED mode-write containment is integrated and published on
`development` at `40da3846e88c6efe5395928394a6850c17e92f1c` (parent `2cd5a60549e08cf734f192e0cfc38882f583c3db`).
Primary and live GitHub HEADs were verified equal before this documentation edit;
tracked files/index were clean, with seven preserved legacy untracked artifacts.
All nine published files match the reviewed integration manifest. The sixteen
other snapshotted checkouts retain their recorded file contents and unpublished work.

**QUALIFIED ACCEPT** is the bounded investigation/refusal-policy disposition being
reconciled with the user's approval. It accepts explicit mode-write containment,
not resolution of the intermittent device lockup, general write safety, completed
physical qualification or issue closure. The original triggering payload and root
cause remain unknown. The historical candidate checkpoints below are preserved;
their unintegrated/unpublished wording does not describe the published containment.
This four-document reconciliation itself remains unstaged, uncommitted and unpublished.

Retained primary integration evidence passes **120/120 normal**, **120/120 optimized**
and **35/35 GTK Gate A** (11 GTK, 22 Core, 2 LED), zero failures/errors/skips.
Engineering and integration independent reviews report PASS. These results were
inspected, not rerun for this documentation-only change.
[Hosted Test Lab run 40223973630](https://github.com/Mrbruceybruce/argonaut-c64u/actions/runs/40223973630)
completed successfully at `40da384`; it qualifies the configured hosted suites,
not the separately executed real-GTK Gate A module or physical/package/release acceptance.
See the [acceptance criteria and residual-risk record](ISSUE25-MODE-CONTAINMENT.md#qualified-acceptance-disposition--25-october-2026).

Gate A remains bounded offline UI/Core evidence; Gate B accepted five read-only
requests on operator-identified Founder hardware with firmware 1.1.0.
C1 supports bounded intensity **6→16** functional success through the validated
POST, operator observations and a separate authenticated GET. Requests 9–14 and
both timed readback/observation rounds remain incomplete; the original 14-request
protocol did not pass. Original terminal flags and evidence are unchanged.

Explicit mode refusal does not control indirect/firmware-driven transitions,
including behavior associated with Auto SID. Intermittent lockup, transition safety,
physical-header-to-category mapping, Beige/Starlight/other variant qualification,
firmware `1.1.0s2`, device-side atomicity and broader release acceptance remain open.
Proposed residual-risk owner: **Bruce / Argonaut maintainer, subject to explicit
maintainer acceptance**; no ownership assignment is made by this reconciliation.

Issue #25 remains **Open / P0 — Critical / In Progress** and the defining LED safety
issue. Its existing Project fields already match the approved disposition; no field
change is needed. Capability coordination remains with #24; RM-026, RM-028 and
RM-029 retain their gates. C1 executor premature termination and evidence retention
need separately approved follow-up tracking; no dedicated issue was identified in
the repository issue inventory. No new issue, reassignment, closure, hardware
operation or Git publication is authorized by this checkpoint. Next gates are
independent documentation review, the user's manual publication sequence, and a
separate final acceptance/closure decision with explicit residual-risk ownership.

### LED mode-write containment candidate — 25 October 2026

A new isolated candidate based on published `development` at
`2cd5a60549e08cf734f192e0cfc38882f583c3db` implements the user-approved Argonaut
restriction: refuse every explicit `LedStrip Mode` write in Keyboard Lighting
and LED Strip Settings, including same-value writes and whole mixed batches.
Active parameter-only edits retain existing dependency, firmware, metadata,
staleness and session safeguards. See the [updated contract](CONFIGURATION-DEPENDENCIES.md#led-mode-write-containment-candidate--25-october-2026)
and [offline tests/review record](ISSUE25-MODE-CONTAINMENT.md).

This candidate is uncommitted, unpublished and not integrated into primary.
Primary/live HEAD match the baseline; tracked primary files/index are clean,
seven pre-existing untracked artifacts and the historical stash remain preserved.
Prior isolated candidates remain untouched. Live tracking is **Open / P0 /
In Progress** for #25; #24 is P1 / Backlog and #26 is P2 / Backlog.
No tracking change is made. Integration requires a separate authorization decision.

Containment is not a firmware requirement, demonstrated lockup fix or physical
acceptance. The original lockup and C1 executor termination remain unresolved;
safe mode transitions, hardware mapping, firmware 1.1.0s2 and broader release
qualification remain unproven. RM-026, RM-028 and RM-029 retain their gates.
The historical checkpoints below are not fresh authorization or current candidate
publication claims.

### Gate C1 functional disposition — 25 October 2026 UTC

The user reviewed and approved documenting **bounded C1 functional success,
with protocol completion not achieved**. This disposition concerns Issue #25 /
RM-027 under parent RM-007; it does not close the issue or accept the entire Gate C.
Primary and live GitHub `development` were verified at
`873fa34ecacaba56dc04db7694a2483e3e2c922e`; Issue #25 remains **Open / P0 /
In Progress**. Before this edit, primary tracked files/index were clean and the
seven existing untracked artifacts remained. The isolated C1 executor is still
detached at that commit, uncommitted and unpublished, with its prior work preserved.

Attempt `c1-9868611d584b495698fbdec68051d806` retained seven validated GETs,
then one POST at position 8 with exact body
`{"Keyboard Lighting":{"Strip Intensity":16}}` and validated `{"errors":[]}`
response. Its baseline identified C64 Ultimate `25BE71`, firmware `1.1.0`, API
`0.1`; keyboard mode/color/intensity were Fixed Color / Red / 6, and LED Strip
Settings mode was Off. The strip Off baseline superseded the earlier Gate B
Rainbow baseline for this attempt only; C1 sent no strip-setting write.

The operator reported brighter LEDs and a responsive keyboard. A subsequent,
separately authorized authenticated GET to `/v1/configs/Keyboard%20Lighting/*`
returned HTTP 200, `errors: []`, and intensity **16**. Mode Fixed Color, color
Red, pattern Outward, tint Pure, Auto SID Enabled and SID UltiSID1-A were retained,
with expected enum choices/defaults and integer intensity metadata (0–31, default
6, format `%d`). Together these support functional success of the bounded
keyboard intensity change **6→16**, supplemented by operator observations.

The attempt stopped with **premature terminal reply** before requests 9–14.
Neither scheduled readback round nor its associated post-write observation
checkpoint completed. The later GET did not freshly verify identity or LED Strip
Settings and cannot substitute for the two timed rounds. **The original
14-request protocol did not pass.** Preserve its terminal record unchanged:
`protocol_complete=false`, `physical_acceptance=false`, `evidence_complete=false`,
and `write_outcome="write outcome uncertain"`. This supplemental disposition does
not rewrite those original facts, resume the attempt or renew its consumed claim.

Evidence inspected during reconciliation:

- Local immutable event directory:
  `/home/bruce/.local/state/argonaut-gate-c1/c1-9868611d584b495698fbdec68051d806/`.
  All 33 event files have a consistent SHA-256 chain; no final manifest exists.
  Reconciliation-time SHA-256 of `032-SUPERVISOR_STOP.json`:
  `b090a41b0d75fb6f44a78f8009e056bdcb6d8028ceb264db688b171363bbc9ab`.
  This is a terminal-file hash, not a complete-bundle manifest or authenticity proof.
- Conversation `6ade0045-cd2c-83ea-8fae-a7f052972eb0` (Finish Issue 25): operator
  observations in message `f82e317b-670a-48b5-a5e9-e4b3c456c5e0`; subsequent
  authenticated GET transcript in message `89e3c414-217f-4d10-b1a1-e15f00a3edee`.
  The latter is an operator-supplied transcript, not an executor journal event.
- The isolated `issue25-c1-strip-off-evidence/` records source-bound offline
  results of 217/217 normal and 217/217 optimized tests, zero failures/errors/skips,
  and independent review PASS without actionable findings in that revision.
  Those retained results were inspected, not rerun; they do not resolve the later
  physical attempt's premature termination.

Preserve the event directory, permanent authorization claim, reviewed source
manifest, offline reports and independent review in place. A separately identified
sanitized transcript copy and archival hash inventory remain retention work; do
not manufacture the missing original final manifest. Local evidence is not a
published attachment. The source conversation references above retain provenance.

The executor termination remains unresolved. The original intermittent device
lockup remains unexplained and unproven resolved. No Rainbow transition,
prolonged stability, physical-header mapping, other hardware/firmware (including
`1.1.0s2`), device-side atomicity, broader UI/package/cross-platform or release
qualification is established. RM-026, RM-028 and RM-029 dependencies remain.

This documentation and the approved issue evidence comment record the bounded
disposition only. Independent documentation review found no actionable findings. Repository
publication still requires the user's manual staging, staged-diff review, commit,
push and live verification. No hardware contact, recovery, integration of executor code, Git
staging/commit/push, Project-field change or issue closure is part of this step.
The Gate A/B checkpoints below retain their historical scope; their statements
that Gate C was unauthorized/unaccepted do not describe this later C1 disposition.

### Gate A publication and Gate B read-only acceptance — 25 October 2026 UTC

Primary and live GitHub `development` are verified at
`89c8eea956dc66d52124da5969fc14ede9a5a27b`. Gate A is published at that commit
([publication record](https://github.com/Mrbruceybruce/argonaut-c64u/issues/25#issuecomment-6392786752)).
Its isolated offline execution passed **33/33 methods** (11 real GTK, 20 Core,
2 existing LED), with zero failures/errors/skips, verified network isolation and
independent integration review without actionable findings.
[Hosted Test Lab run 40154324070](https://github.com/Mrbruceybruce/argonaut-c64u/actions/runs/40154324070)
passed all eight jobs at this commit. The new real-GTK Gate A module remains
explicitly deferred from hosted suites; its 33-method offline result is separate
from hosted CI evidence. [Gate A's detailed record](ISSUE25-GATE-A.md) and the
integration checkpoint below retain their historical pre-publication scope.

[Gate B READ-ONLY acceptance](https://github.com/Mrbruceybruce/argonaut-c64u/issues/25#issuecomment-6393217684)
is recorded for the operator-identified Founder's Edition: REST product
`C64 Ultimate`, ID `25BE71`, firmware `1.1.0`, API `0.1`. The completed bounded
operator run validated **5/5 sequential GETs**, all HTTP 200 with empty API errors:
version, identity, category listing and both exact LED categories. Keyboard
Lighting captured Fixed Color / intensity 6; LED Strip Settings captured Rainbow /
intensity 25. Both categories' seven fields, enum vocabularies, defaults and
integer metadata match the qualified source; see [dependency evidence](CONFIGURATION-DEPENDENCIES.md#gate-ab-evidence-checkpoint--25-october-2026-utc).

The retained sanitized journal is local evidence, not a published attachment:
`/tmp/argonaut-gate-b-20261025-schema-local-01.jsonl`, SHA-256
`6d336c460366b78276d9d95c301c8648df557f7518f18e22d4e064193c6260b1`.
Its final snapshot has `complete=true`, `stop=null`; cumulative journal rows are
not additional requests. This reconciliation inspected retained results and live
publication/tracking evidence; it did not rerun tests or contact hardware.
The isolated Gate B executor candidate remains uncommitted/unpublished; acceptance
of the operator run does not publish that candidate.

Two RGB headers beneath the main board and keyboard are operator-reported context;
**physical-header-to-REST-category mapping remains unverified**. Advertised choices
are not menu-enable or hardware-presence flags. Retained inactive values are
consistent with the dependency rules, not authorization to edit inactive fields.
The successful bounded reads do not establish prolonged stability, physical menu
rendering, safe writes or transition safety. The original intermittent lockup
remains unexplained and unproven resolved. **Gate C remains unauthorized and
unaccepted**; firmware `1.1.0s2`, other hardware, device-side atomicity, native
Restore chooser/real remote transport, exhaustive keyboard traversal/exact focus
preservation, package/cross-platform/release qualification remain outstanding.
RM-026 capabilities, RM-028 redesign and RM-029 enhancements retain their gates.

Live Argonaut Development verification: Issue #25 **Open / P0 / In Progress**.
Before this documentation edit, tracked files and index were clean and all seven
existing untracked artifacts were present. Only CURRENT-STATE, ARGONAUT-ROADMAP
and CONFIGURATION-DEPENDENCIES are reconciled here. Their publication requires
independent documentation review followed by the user's manual staging,
staged-diff review, commit, push and live publication-verification gates.
Earlier checkpoints below remain historical; their Gate A publication-pending
and Gate B outstanding statements do not describe this later checkpoint.
No GitHub change, hardware operation or issue closure is authorized here.

### Gate A integration checkpoint — 25 October 2026 UTC / 24 October America/Chicago

Primary `development` and live GitHub `development` were verified at
`6ff217c9aaaec834875e51e8cbe55d37585b998d`. The Core dependency validator is
already published: its implementation commit is
`c3a4984a1a4754830cf2b02aa202e3d75b0b37a7`, followed by the documentation
reconciliation at `6ff217c9aaaec834875e51e8cbe55d37585b998d`.

The separately reviewed five-file GTK Gate A infrastructure is now integrated
into the primary checkout, but remains **unstaged, uncommitted and unpublished**:
`tests/run_gate_a.py`, `tests/ultimate_menu_fixture.py`,
`tests/test_ultimate_menu_gate_a.py`, `tests/ci_suites.json`, and
`docs/ISSUE25-GATE-A.md`. Its exact patch is 512 additions / 1 deletion, and all
five SHA-256 hashes match the reviewed candidate. It changes no production
behavior. The inventory records the new GTK module as deferred from hosted suites;
the explicit local Gate A run does not establish hosted qualification.

Primary integration validation passed **33/33 methods**: 11 real GTK, 20 Core
and 2 existing LED dependency tests, with **zero failures, errors or skips**.
Network namespace isolation was verified, with synthetic REST, temporary
preferences/history, private Xvfb/D-Bus and socket/DNS guards. Independent final
candidate execution also passed 33/33. Independent integration review found no
actionable blocker within the bounded offline scope; that integration review
checked the retained execution evidence and did not rerun tests.

Retained local evidence is under
`/tmp/argonaut-gate-a-primary-integration-20261025/`: `summary.json`,
`integration.patch`, `preservation.json`, and `independent-integration-review.txt`.
The final isolated candidate evidence is in `/tmp/argonaut-gate-a-review-final/`.
These are local evidence paths, not published repository artifacts. This
reconciliation inspected the existing results; it did not rerun Gate A.

The seven pre-existing untracked artifacts, all 529 ignored files, the empty
index and all six worktree registrations (including the existing prunable p44
entry) were verified preserved. The five integrated files remain byte-identical;
only CURRENT-STATE and ARGONAUT-ROADMAP are changed by this reconciliation.
[Gate A's detailed evidence](ISSUE25-GATE-A.md) retains its approved
pre-integration checkpoint verbatim: its statements that integration is pending,
the primary is clean and live Project/remote verification is unavailable are
historical. This checkpoint supplies the subsequent integration state.
[The dependency contract](CONFIGURATION-DEPENDENCIES.md) likewise retains its
original fixture/qualification scope; its inert-widget limitations do not
describe the separate real-GTK Gate A fixture.

Live read-only tracking verification found Issue #25 **Open / P0 / In Progress**.
Gate A passes only its listed offline coverage. The intermittent device lockup
has not been reproduced, explained or proven resolved. Physical Gates B/C remain
unauthorized and unexecuted. Native Restore chooser and real remote transport,
exhaustive keyboard traversal/exact focus preservation, firmware `1.1.0s2`,
hardware capability coverage, device-side atomicity, and hosted/package,
cross-platform and release qualification remain outstanding. The earlier hosted
run below qualifies only its published commit, not this new Gate A candidate.
RM-026 capabilities, RM-028 redesign and RM-029 enhancements retain their gates.

Next publication gates remain user-controlled: documentation review, manual
staging, staged-diff review, commit, push and publication verification. This
reconciliation performs no staging, commit, push, GitHub update, hardware
operation or issue closure and grants no authorization for those later gates.

### Publication and hosted CI checkpoint — 24 October 2026

The reviewed dependency-validation slice was integrated into the primary checkout
and published to GitHub `development` as
`c3a4984a1a4754830cf2b02aa202e3d75b0b37a7` (parent
`c6db7da2be7bc4f65d2bdad41491712e35b9718a`). Local and live GitHub HEADs
were verified equal. The committed patch matches the approved 13-file integration:
877 insertions and 49 deletions, including all 51 preserved workflow lines and
three reviewed checkpoint corrections. The seven original untracked artifacts
retain their recorded hashes; preservation archives and isolated candidates remain
retained. This checkpoint does not authorize cleanup of those workspaces.

Primary integration validation passed 118 affected tests (15.247 seconds) and
30 optimized dependency tests (0.393 seconds), with zero failures/errors/skips.
Independent integration review found no actionable P0–P2 findings.
[Hosted Test Lab run 40150212361](https://github.com/Mrbruceybruce/argonaut-c64u/actions/runs/40150212361)
completed successfully at the published commit: all eight jobs passed, including
GTK regression, normal/optimized unit and regression jobs, media regression,
offline checks and Markdown validation. This establishes the configured hosted
workflow result for this commit; it does not upgrade historical failed runs or
establish physical C64U, package, cross-platform or release acceptance.

Issue #25 is verified as P0 / In Progress / Open in Argonaut Development.
The approved Project status update is complete. Publication
is complete for this bounded slice. Physical acceptance and the device-lockup
root-cause investigation remain pending; no lockup fix or device-side atomicity
is claimed. Firmware `1.1.0s2` remains unqualified. Issue #24 capability work,
Issue #20 menu renovation and dependent LED enhancements retain their separate
gates. The earlier candidate and operating-workflow snapshots below retain their
historical scope; the primary implementation is now committed and published.

### Original implementation checkpoint

A separate isolated checkout, `issue25-dependency-validation`, implements
Core-owned full-batch dependency validation shared with Ultimate Menu, Restore,
Undo and native-file previews. It starts at published `c6db7da2be7bc4f65d2bdad41491712e35b9718a`;
the earlier blanket-refusal candidate remains untouched.
See [contract, official 1.1.0 source qualification, and limitations](CONFIGURATION-DEPENDENCIES.md).

All known valid modes remain usable within the qualified metadata/product/firmware
scope. Invalid mixed batches and stale controlling settings are refused before
REST/history writes. Unknown firmware, including unqualified `1.1.0s2`, is not
assumed equivalent. This is menu-contract enforcement, not a hardware lockup fix.

Live Project inspection on 24 October 2026: #25 P0/Backlog, #24 P1/Backlog,
#20 P2/Backlog. No tracking changes were made. Implementation remains uncommitted
in both the isolated and primary checkouts; publication and physical acceptance
require separate approval.

Offline validation: **118 affected tests passed**, zero failures/errors/skips
(15.091 seconds), including 30 new dependency tests; those 30 also passed under
optimized Python. CI source inventory audit passed: 168 modules, 42 selected
classes and 508 selected methods. Syntax and all-file whitespace checks passed.
These are local offline results, not full hosted CI, GTK rendering, hardware,
package or release acceptance. Independent engineering review passed with no actionable P0–P2 findings; the
reviewer independently reran all 118 tests successfully (15.061 seconds).
User-approved integration preserves the primary workflow additions verbatim.

## Operating workflow and checkout verification

### Verified local snapshot — 24 October 2026, before this documentation edit

- Primary integration/publication checkout:
  `/home/bruce/Documents/ChatGPT/Local Projects/argonaut-repository`.
  Branch `development`, HEAD and local `origin/development` both
  `c6db7da2be7bc4f65d2bdad41491712e35b9718a`; index and tracked files clean.
  `origin` fetch/push URL: `https://github.com/Mrbruceybruce/argonaut-c64u.git`.
  This is local verification, not a fresh check of GitHub's branch tip.
- The older `/home/bruce/Documents/ChatGPT/Local Projects/argonaut-development`
  is a detached worktree at `40a2c98d8c6995528bf89daab35ef6156faad23a`.
- Seven existing untracked artifacts are present and must be preserved:
  `c64/d71-crossside-test.prg`, `c64/d71-edited.d71`,
  `c64/d81-crossbam-test.prg`, `c64/d81-edited.d81`, `c64/rel-removed.d64`,
  `tests/fixtures/RELFILE.rel`, and `tests/fixtures/new-disk.d64`.

These observations supersede older workspace observations for this checkpoint
only; reverify them at the next task. Historical acceptance/publication records
below retain their original scope.

### Standing workflow — changes require user approval

- GitHub `development` is the authoritative published source. Live tracking
  remains with **Argonaut Development**, as defined above and in the roadmap.
  Use the primary checkout above for integration and publication. ChatGPT Work
  issue checkouts are isolated implementation/review environments; their changes
  are not automatically integrated or published.
- At each new chat, read this document and [ARGONAUT-ROADMAP](ARGONAUT-ROADMAP.md),
  relevant linked documents (including [DEVELOPMENT](DEVELOPMENT.md),
  [RELEASING](RELEASING.md) and applicable architecture/acceptance contracts),
  and the relevant issues. Before suggesting commands or editing, verify the
  actual checkout path, worktree registration, branch, HEAD, remotes, index and
  working-tree status, including untracked files. Do not infer them from the
  chat's working directory, a directory name or an earlier checkpoint.
- Integrate reviewed changes into the primary checkout only after explicit safe
  checks of source/target identity, exact diff, review/validation evidence,
  branch ancestry/divergence and preservation of existing local files, followed
  by user approval of the integration. Stop on an unexpected state, conflict,
  failed check or uncertain file ownership; resolve it with the user first.
- Preserve existing tracked edits and untracked files. Never clean, reset or
  discard them without explicit approval; exclude unrelated artifacts from
  staging. The seven-file list above is a snapshot, not a permanent allowlist.
- Publication is manual: review the final diff and whitespace, explicitly stage
  only approved files, inspect the staged diff, commit, push, then verify the
  published branch/commit and final local status. Execute commands sequentially,
  inspect each result before proceeding, and stop at approval/validation gates
  or any failure. Implementation/review approval alone does not authorize
  integration or publication; package/release gates remain in RELEASING.
- Do not change this operating workflow without user approval.

## Issue #19 / RM-006 — Instant Replay removal, uncommitted

Inspection baseline: `development` at `be6b8f500d94559ee1bf5e1343814e550bb15f2d`.
This is the separately authorized replay-removal slice, not the rest of RM-006.
Acceptance for this slice is **complete; Git publication remains pending**.
Independent code review passed with **no P0–P2 findings**; **95 regression tests
passed**. Operator-confirmed physical acceptance on the beige C64U passed for
streaming/tab navigation, clean shutdown, audio on/off, PNG capture, playable WebM
recording, stop/restart and disconnect/reconnect.
Issue #23 / RM-015 remains **OPEN / intermittent / instrumented**. Removing replay
neither identifies the hang's root cause nor establishes a fix.

### Bounded plan and dependency findings

The pre-edit inspection covered this document, ARGONAUT-ROADMAP, the relevant
archived B1/F scope, UI-12/UI-55, SERVER-FIRST, MAINLOOP-DIAGNOSTICS,
NEXT-PASS's historical replay/media records, RELEASING, and Issues #19/#23.
`StreamsTab` was the only production consumer of `ReplayBuffer`; package self-test
and replay tests were its other importers. Replay owned its splitmux pipeline,
fragment directory, export snapshot, lock/condition and remux pipeline. Export
used Browser.run's shared worker pool, which remains for other jobs. Its GTK
feed/close calls could enter media locks/native state changes, but that observation
is not evidence of the reported hang's cause.

The bounded plan communicated before editing was to remove replay UI, preference
activation, feed/export/cleanup paths and the dedicated module; replace replay-only
tests with retained-media regressions; and reconcile current guidance/self-tests/CI.
No media-worker rewrite, stream lifecycle redesign, scaling/keyboard expansion,
device configuration change, package build or publication is included.

`Receiver`/`StreamSession` own UDP and remote start/stop cleanup. `AudioOutput` owns
preview playback. `Recorder` independently owns WebM encoding and asynchronous EOS
finalization. Their implementations remain unchanged, as do screenshot capture,
ordinary recording chooser session guards, Browser close and Core operations.
Test Lab saved-report replay is unrelated and remains. GStreamer, VP8/Vorbis,
WebM and audio packages are still required; only current splitmux runtime checks
are retired. Existing replay files and abandoned temporary directories are not
searched for or deleted.

Legacy `replay_enabled`/`replay_seconds` keys are ignored on load and omitted on
ordinary preference save, using existing unknown-key behavior. Loading alone does
not rewrite the file. Profiles, selected connection, media folders and all other
settings remain intact. Hang diagnostics retain their report fields and historical
allowlisted labels; retired replay/export state is always false.

### Safety and acceptance gates

1. Complete dependency inspection before removal; preserve shared media paths.
2. Pass focused preference, stream, diagnostics, lifecycle and packaging regressions;
   verify actual synthetic WebM encode/finalize/decode and isolated GTK behavior.
3. Independent code review passed with no P0–P2 findings. Git publication remains
   pending; no staging, commit, push, PR, issue update or package publication is
   part of this documentation reconciliation.
4. Separately scoped physical acceptance on the beige C64U passed for streaming/tab
   navigation, clean shutdown, audio on/off, PNG capture, playable WebM recording,
   stop/restart and disconnect/reconnect. These results complete this slice's
   acceptance. Repeated navigation for hang investigation and an independent
   post-removal hang retest remain Issue #23 gates; root-cause evidence and its
   deterministic regression are pending.
5. Historical release notes, checklist generator and dev2 `tools/linux/contract.json`
   remain unchanged. That pinned contract still describes a replay-containing
   artifact and cannot qualify this source revision; any new package qualification
   needs its own reviewed contract. No cross-platform or release acceptance is claimed.

### Offline validation — 24 October 2026

- Baseline before edits: 40 focused tests passed.
- Final affected suite: **95 tests passed, zero failures/errors/skips** (18.446 s).
  Modules: `test_streaming`, `test_app_preferences`, `test_mainloop_diagnostics`,
  `test_recording`, `test_app_lifecycle`, `test_debian_packaging`,
  `test_package_credential_channel`, `test_ci_runner`.
- **Seven real GTK checks passed**, zero failures/errors/skips, under Xvfb/private
  session bus and temporary HOME/XDG settings: replay-control absence and normal
  preference save; simultaneous preview/audio/recording (including audio-only tick);
  chooser/media/timer cleanup and recording completion; audio-error/session-end
  cleanup; retained scaling; actual PNG capture of a retained frame; recording
  chooser session guard and audio selection.
- Four new media tests replace four obsolete replay-only tests. Actual GStreamer
  NTSC audio/video and PAL video-only recordings finalize and decode to EOS;
  initialization failure preserves the destination and cleans its owned temporary;
  mode-change refusal still permits finalization. One added stream regression
  verifies normal worker exit and reverse-order remote stop for audio/video and
  video-only sessions using a fake receiver/transport.
- Shared self-test against this **source checkout** passed **44 checks**. This is
  not installed-package acceptance. Debian staging regressions passed separately;
  no archive was built or installed.
- CI source inventory audit passed: 167 modules, 40 selected classes, 478 selected
  methods. This is inventory consistency, not execution of all CI selections or
  GitHub-hosted qualification. Current media preflight now requires the decoders
  exercised by the replacement tests and no splitmux factories.
- Tracked/untracked syntax and whitespace checks passed. Streaming/recording/Browser
  implementation and pinned historical packaging contract remain byte-identical
  to baseline. During this offline validation, no staging, commit, push, issue
  change or device operation occurred.

The focused runs used a temporary wrapper rejecting Python Internet-socket
connections; GTK used fake media/device objects and temporary preferences. Native
GStreamer tests use synthetic frames/PCM and local files. The first GTK attempt
was blocked by sandbox local-socket permissions; its permitted private-display
rerun passed. Desktop portal/GVFS warnings occurred in that isolated environment,
so these offline runs do not establish warning-free desktop or physical-hardware
acceptance. The separate physical acceptance is recorded above.
The initial new audio/video decoder fixture lacked separate playback queues and
timed out; adding queues fixed the fixture without changing recording code.

Reproduction: run the eight modules above with `PYTHONPATH=tests python3 -m unittest`.
The seven GTK methods are the six replay-removal/media checks in `PreferencesUI`
plus `test_scale_bounds_session_only_and_scroll_without_resize`, with
`ARGONAUT_UI_TESTS=1` on a disposable display and isolated preferences. Use
`python3 tests/run_ci_tests.py --audit` to check CI inventory. Independent review
and physical acceptance are complete for this slice; Git publication remains
pending. Issue #23 remains open with root-cause/verification gates outstanding;
no hang root cause or fix is claimed.

## Current Game Library State — PA-5.13 Published

This section records the current published managed Game Library state and the
operator-reported physical acceptance on Beige. Earlier checkpoint statements
below, including pending GUI acceptance and unavailable managed launching, remain
historical evidence; they do not describe the current capabilities. Historical
technical contracts in [Managed Library](MANAGED-LIBRARY.md) retain their original
checkpoint scope. See [Game Library](GAME-LIBRARY.md#current-managed-game-library-status)
for the distinction from the existing referenced-file catalog.

Scope reconciliation: [RM-031](ARGONAUT-ROADMAP.md#rm-031)'s original pinned
publisher/managed-display scope was approved **COMPLETE** during migration. This
is a historical migration decision, not a fresh Project-status assertion.
PA-5.10 pinned publication, PA-5.11 GUI, PA-5.12 discovery/restoration and PA-5.13
managed D64 launch do not close [RM-030](ARGONAUT-ROADMAP.md#rm-030): general
3B-2C workflow/lifecycle integration, 3B-3 recovery and general 3C manifest
publication remain open. Their technical and physical qualification gates remain.

### PA-5.10 — Managed Game Publication

C64Robots v1.3 was successfully published to the physical Beige C64 Ultimate in
`/USB0/ARGONAUT_LIBRARY`. The schema-1 managed manifest reached revision **1**;
the published D64 and manifest passed independent physical readback verification.
The publication checkpoint itself did not launch the game.

### PA-5.11 — Game Library GUI

Managed Game Library GUI integration is complete. Existing libraries can be
discovered and explicitly selected, and validated managed game records are
presented in the Game Library.

### PA-5.12 — Discovery and Restoration

Discovery now handles inaccessible advertised roots independently. The Beige
failure caused by `/SD` returning FTP **550** was corrected: validated libraries
on accessible roots are retained, and partial-discovery warnings identify the
inaccessible roots. The configured library automatically restores after connection
and reconnection to its matching device. Physical Beige acceptance passed.

Published commit: `0d8b174d4795225a95c52b1242a2c1b38ffddcbb`.

### PA-5.13 — Managed D64 Launching

Managed D64 launching is complete and published. Immutable selections bind the
device/session, library and game identity. Read-only preflight validates the exact
configured library UUID, revision, raw manifest digest, complete game record,
size, SHA-256 and D64 structure, producing an expiring, single-use launch plan.
Execution revalidates the library and content and dispatches the exact verified
bytes through authenticated DMA `RUN_IMG`; it does not ask the device to reread
a mutable remote path.

GTK requires explicit **Review & Launch**, followed by explicit **Launch**
confirmation. Canceling or closing the review discards the unused plan. Execution
reports **Accepted**, **Rejected** or **Uncertain**, with no automatic retry of
consequential launch operations. Accepted means DMA protocol acceptance, not an
automated claim of playable gameplay.

Physical Beige acceptance passed: C64Robots v1.3 reached playable gameplay.
Published commit: `0f90bd700c1596d3ed069f08b7fdbaa97da401bf`.

### Physical acceptance evidence — Beige C64 Ultimate

The following identifies the physically accepted artifact; these are acceptance
records, not hardcoded launch targets or authorization for another launch.

| Field | Accepted value |
| --- | --- |
| Device | Beige C64 Ultimate |
| Device identity | `id:25EA78` |
| Library | `/USB0/ARGONAUT_LIBRARY` |
| Library UUID | `a3b6d459-a989-4224-a372-0a995628f7ce` |
| Library revision | `1` |
| Game | C64Robots v1.3 |
| Game UUID | `56834b05-92d5-585f-9683-b4c79738cfaa` |
| Game path | `/USB0/ARGONAUT_LIBRARY/games/C64Robots v1.3.d64` |
| Format | D64 |
| Verified size | 174848 bytes |
| Game SHA-256 | `78d99754a49326515d55f69fc7ac55e1984e0bb3b38b8a46466621e0add44d51` |
| Manifest SHA-256 | `f2b2d1150e42f8b5207baa15f1fbd2817086432e938f6778bd918969d2cc9e71` |

Physical launch acceptance established DMA protocol acceptance, a C64 screen
transition/reset, the C64Robots title screen, and successful game start and
interaction. The latter observations establish gameplay for this accepted run;
they are separate from the application's protocol-level Accepted outcome.

### Outstanding work and unchanged limitations

- Managed **CRT launching is not implemented**. Existing referenced-catalog CRT
  launching is a separate capability and remains unchanged.
- Three optional P3 GTK lifecycle regression tests remain deferred: reconnect
  during an open review followed by a delayed Launch response; view closure during
  execution followed by an uncertain completion; and cancellation immediately
  after confirmation before the execution job runs.
- A post-launch remote manifest/game integrity recheck remains deferred. The
  recorded preflight and execution-time checks are not post-launch verification.
- Physical qualification of managed D64 launching on Founder's Edition remains
  pending. Beige acceptance does not qualify that device.
- Historical PA-5.14 workspace observation (not a current Git-state claim):
  the local `development` worktree in `argonaut-repository` may lag GitHub and
  contains unrelated local modifications and untracked files. It requires separate
  reconciliation; PA-5.14 does not modify it or reconcile its history.
- Existing managed-import/staging limitations and historical uncertain outcomes
  remain unchanged. In particular, PA-4.13 instruction-compliance **FAIL** and
  PA-4.2 **UNCERTAIN** are not erased or upgraded by these later milestones.
  No new recovery, cleanup, adoption, retry or broader publication qualification
  is implied. Earlier independent-resource-release limitations remain scoped to
  their recorded attempts.

## PA-5.1A transport and lifecycle foundation — offline implementation

Historical foundation checkpoint: publisher and publication restrictions below
describe this attempt. Later capability evidence is recorded in
[PA-5.10–13](#current-game-library-state--pa-513-published); it does not upgrade
this attempt's verdicts or independent-resource-release evidence.

PA-5.1B adds focused offline corrections for the four PA-5.1AR findings:
shared persistence/cancellation/dispatch ordering, evidence location identity
checks through receipt, sticky non-deferred cancellation at the new boundary,
and transport-layer readiness validation. Diagnostic/listener callbacks remain
outside the shared dispatch lock; late failures retain possible remote effects.
The existing architecture regression remains unchanged. Independent reinspection
is required before Git publication. The detailed synchronization boundary and
filesystem race limitations are documented in Managed Library below.

The additive `begin_evidenced_rename` interface returns durable accepted RNFR
evidence before an explicit, same-lease RNTO continuation. Both exact raw replies
are retained independently. A synchronous required-evidence channel propagates
persistence failures and blocks successors; existing diagnostic/listener callbacks
remain best-effort. `EvidenceLifecycle` owns admission, registration, cancellation,
actual terminal observation and explicit Core-close evidence. Internal resource
observations do not establish independent FTP/scheduler release.

Legacy rename/replacement APIs, staging schemas 1–5, execution policies 1–4,
remote record formats 1–3 and Game Library behavior remain unchanged. See
[Managed Library](MANAGED-LIBRARY.md#pa-51a-additive-rename-and-lifecycle-evidence-foundation)
for the ownership contract and failure policy.

This foundation awaits independent inspection. The Managed Game Publisher remains
unimplemented. Physical publication is unauthorized; no retry, cleanup, rollback,
adoption or recovery is introduced. Historical PA-4.13 instruction-compliance
**FAIL** and PA-4.2 **UNCERTAIN** remain unchanged.

## PA-4.6B versioned FTP context evidence — offline implementation

This section supersedes the earlier staging version and sizing status below.
New Managed Staging attempts use journal schema 5, execution policy 4 and remote
record format 3; resource policy remains 2. The historical schema-1/2/3/4 and
policy-1/2/3 codecs and format-1/2 canonical fixtures retain their meanings and
bytes. Reloaded journals remain inspection-only; there is no migration or resume.

The existing mkdir operation now has durable context-intent, cwd-observed,
pwd-observed, mkd-intent and mkd-observed barriers. One managed FTP connection and
its operation lock span `CWD /`, independent `PWD` verification of exact `/`, and
the unchanged absolute transaction MKD. The adapter and scheduler remain owned
through terminal handling. Failure, stale session/ownership, cancellation or
persistence uncertainty blocks the next command; accepted observations are saved
before cooperative cancellation is honored. STOR requires durable qualified MKD
proof. No reconnect, fallback, retry or context replay is provided.

Retention and acceptance are separate. Each context observation retains the exact
raw prefix up to 16384 bytes, including malformed framing, oversized lines and
non-UTF-8 octets, as lowercase hex. Capture stops at 16385 observed bytes with a
16384-byte retained prefix and explicit truncation. Complete, partial, truncated
and unavailable states carry checked observed/retained counts. Acceptance requires
exactly one CRLF line with body at most 4096 bytes, the strict CWD 250 / PWD 257
byte grammar, current ownership and exact parsed root; no path normalization is
allowed. Failure evidence is saved together with its terminal state. Immutable
context bindings and observations repeat in successors; they grant no authority.

For the actual one-item PA-4.2 Beige fixture, K=7 and R=2K+9=23 reserved checkpoints
(22 on success). Continuing envelope S=37235 and largest terminal envelope F=62000
include raw hex, escaping, all bindings, maximum counters/reasons, predecessor
hashes and newline. Branch-aware reservation `(R-1)*S+F` is **881170 bytes** under
the unchanged **1048576-byte** ceiling. The exact captured-budget boundary is
881147 (shorter budget encoding); 881146 fails. The two-item counterpart requires
1072716 and remains refused. Maximum supported path lengths are conservatively
sized and refused when they cannot fit. The historical schema-4 admission floor,
actual writer consumption checks and separate physical journal-space check remain.

Remote format 3 declares `(format, journal, execution, resource) = (3,5,4,2)` with
the prior field allowlist, sorted compact UTF-8 JSON and one LF. Bytes, length and
SHA-256 are precomputed before MKD and independently read back after upload.
CWD/PWD raw evidence stays local. A fixed format-3 fixture and digest are included.
The exact pinned Beige triple-slash MKD rule is unchanged; the PA-4.2 duplicated
path response remains unqualified. Generic FTP navigation and empty-library
creation retain their existing behavior.

PA-4.2 remains **UNCERTAIN**. Its empty transaction directory and all historical
evidence remain untouched. Beige behavior after explicit root establishment has
not been physically qualified; Founder remains unqualified. Connection-local CWD
control does not prevent external writers racing directory checks or uploads.
No recovery, cleanup, adoption or game publication is enabled. Independent review,
publication and new explicit physical authorization are required before another
staging attempt. Cleanup of the PA-4.2 leftover requires separate authorization
and a reviewed bounded driver; it must not occur automatically.

## PA-4F.3C targeted correction — pending independent reinspection

The PA-4F.3R findings are corrected within the existing uncommitted 19-file scope.
Schema-4 MKD `not-started` now requires both submission flags to be false; the
existing no-reply/no-acknowledgment constraints remain in force. Contradictory
observations fail capture, journal validation, canonical encoding and reload.
Staging retains the original unresolved intent with an explicit validation error;
it does not drop contradictory fields into a fabricated outcome. Legitimate
unknown submission, including an observed positive acknowledgment followed by
transport uncertainty, remains representable and never permits STOR.

Both 256-character capacity binding fields now use four-byte UTF-8 scalars:
1024 bytes each. The complete field audit retains the conservative full-checkpoint
strategy and unchanged 1 MiB ceiling. The one-item Beige fixture now has
M4=42978, R=20, reservation=859560 bytes, superseding the original PA-4F.3 sizing
below. An exact captured allowance of 859540 passes (its six-digit value shortens
each checkpoint by one byte); 859539 fails. Maximum raw reply, escaped identity,
Unicode binding, terminal and actual-history-consumption regressions are retained.
Two-item imports may still be refused even for small payloads; capacity optimization
is deferred to a separate follow-up.

Validation: 648 affected offline tests passed (15 new adversarial tests), zero
failures/errors/skips, on Linux/Python 3.13.5 with the loopback-only runner.
Tracked and all new-file whitespace checks passed.

Historical schemas/policies and format-1/2 fixtures are unchanged. Qualified Beige
and ordinary strict matching remain supported. Physical staging is unauthorized;
one-item readiness is conditional on independent reinspection and separately
authorized fresh physical checks. Founder remains unqualified. No recovery,
publication, automatic retry, reconnect, adoption or cleanup is enabled.

## PA-4F.3 versioned staging MKD evidence — pending independent inspection

Uncommitted offline implementation against published baseline
`dd6d17398326c307a2ee39b7314ba3fa9e903695`. New Core staging attempts use journal
schema **4**, execution policy **3**, remote transaction record format **2**;
captured resource policy remains **2**. Historical schema-1/2/3 journals,
execution policies 1/2 and format-1 record bytes retain their original meaning.
There is no implicit migration, reinterpretation of uncertain history or resume
permission from loaded evidence. Unknown version combinations fail closed.

An immutable MKD proof is attached to the exact transaction operation and derived
destination. It retains request bytes, lossless lowercase-hex reply lines,
submission/acknowledgment observations, explicit complete/unavailable/truncated
availability, generic path status, separate acceptance decision and allowlisted
rule/reason, live REST identity provenance and Core/adapter/session binding.
The dedicated schema-4 validator leaves historical scalar limits unchanged.
Reply bounds are 64 lines, 4096 raw bytes per line, 16384 total including CRLF;
identity fields are bounded to 128 UTF-8 bytes each. Parsed returned paths are
reconstructed from raw proof, not independently normalized or repaired.

Ordinary strict matching remains supported. The separate staging rule is
`c64u-25ea78-1.1.0s2-api0.1-staging-usb0-mkd-extra-two-slashes-v1`.
It requires current REST-reported Beige `25EA78`, C64 Ultimate `1.1.0s2`/API `0.1`,
matching live adapter binding, and the exact generated transaction directory
under `/USB0/ARGONAUT_LIBRARY`. For destination bytes P, only the single completed
257 reply `b'257 "//' + P + b'" created.'` qualifies. Generic path status stays
`invalid`; the separate decision is `firmware-compatible`. Generic FTP validation
and the initializer's existing four-path exception remain unchanged.
Founder remains unqualified; the observed slash convention is not claimed to be
Beige-exclusive. Physical staging acceptance remains pending.

Ordering remains durable intent, one MKD, actual observation/classification,
durable outcome plus proof, then first STOR. Cooperative cancellation does not
interrupt acknowledgment-to-persistence. Changed identity/session/adapter,
unqualified evidence or persistence uncertainty blocks uploads. The parser may
lose partial reply bytes before returning evidence; absence is recorded honestly.
No observation is fabricated, and unsaved proof is not claimed durable. Scheduler,
snapshot, one-use authorization, exclusive-writer acknowledgment and FTP lease
boundaries remain in force. No retry, adoption, cleanup, UI enablement, recovery,
game publication or modification of the game manifest is added.

Format 2 preserves the existing remote field allowlist and declares schema 4,
execution policy 3 and resource policy 2. It is sorted compact UTF-8 JSON with one
trailing LF, exact length/SHA-256 expectations and independent readback. Raw proof
and session data remain local. The fixed 783-byte format-2 fixture has SHA-256
`07f857f75eaa7e3f358be469ee958b2c77bcb56e441854e133113e77f0ec39ce`.

Capacity reserves K=2N+5 operations and R=4N+16 full maximum checkpoints, including
terminal evidence and repeated maximum proof. `R * M4(tx)` must fit both captured
journal allowance and the unchanged 1 MiB ceiling; the live writer also meters
actual canonical bytes. For the retained Beige library identity and intended
174848-byte D64 metadata fixture, M4=42466, R=20 and reservation=849320 bytes.
Normal one-payload success retains 19 checkpoints. Two-payload fixtures are refused
before an FTP lease or MKD; no unchanged maximum batch size is promised. Logical
reservation is not physical disk-space insurance. Missing trailing history remains
undetectable solely from the hash chain.

Validation: 633 affected deterministic tests passed on Linux/Python 3.13.5,
zero failures, errors or skips, using `tests/run_import_regressions.py` with a
loopback-only socket guard. Tracked and new-file whitespace checks passed.

Independent code inspection and separately authorized physical acceptance are
still required. No physical device was contacted for this implementation. Earlier
milestone entries below are retained as historical checkpoint descriptions.

## PA-3E.2 MKD path evidence compatibility — pending independent inspection

Uncommitted correction against `305ac47bb37a642d6958530bcbd163c85d2c848d`.
Initializer-only compatibility accepts the exact observed triple-slash 257 reply
only for live session-bound Beige `25EA78`, C64 Ultimate firmware `1.1.0s2`,
API `0.1`, and the four exact library-creation MKD paths under USB0.
The managed adapter preserves raw reply/path evidence and records the separate
stable compatibility-rule identifier; generic FTP parsing and path validation,
ordinary mutation semantics, and Managed Staging remain unchanged.

The original PA-3E attempt remains failed/uncertain. PA-3E.1 observed an empty
`/USB0/ARGONAUT_LIBRARY` leftover; its separate disposition is not authorized.
Child-MKD and rename physical qualification, a reviewed driver baseline/checksum
update after manual publication, and fresh one-use creation authorization remain
pending. No physical contact, game staging or publication occurred in this pass.
See [the detailed qualification and evidence contract](MANAGED-LIBRARY.md#pa-3e2-mkd-path-evidence-compatibility--pending-independent-inspection).

Offline validation: **434 tests passed, zero failures/errors/skips**, including
12 new permanent adversarial test methods. Architecture checks remain unchanged.
`git diff --check` and new-file whitespace checks passed. Exact command and
initial-run correction are recorded in the detailed contract linked above.

## PA-3F library creation safety correction — pending independent review

Uncommitted correction against `1edd5ae9ce19b893671969ecddcc4d447c0061e1`.
Managed-library initialization now requires an exact, unambiguous quoted 257 MKD
path for the library root and all three child directories. Accepted status alone
never establishes ownership. Unknown MKD/STOR/rename outcomes stop further remote
operations and automatic cleanup. Definite failures retain bounded cleanup of
operation-owned, freshly verified empty directories; an uncertain cleanup stops
at that command and retains its evidence. Creation results preserve the observed
operation outcomes and bounded reply/path evidence. Generic FTP defaults are
unchanged; creation opts into exact RNFR 350 / RNTO 250 acknowledgment.

Offline validation: **781 affected tests passed, zero failures/errors/skips**;
the focused creation/mutation/architecture run passed **98 tests**. Both PA-3
reproductions now fail closed. `git diff --check` and the new-file whitespace
check passed. See [the detailed contract and commands](MANAGED-LIBRARY.md#pa-3f-library-creation-safety-correction--pending-independent-review).
Firmware-specific exact MKD reply qualification and Beige `/USB0` initialization
remain pending, requiring separate approval and fresh identity/session/collision
checks. No physical device contact, staging, game publication, recovery engine,
Import/Stage enablement or acceptance driver was part of this correction.

## Published baseline and future planning status

Scope reconciliation: [RM-031](ARGONAUT-ROADMAP.md#rm-031)'s original pinned
publisher/managed-display scope was approved **COMPLETE** during migration. This
is a historical migration decision, not a fresh Project-status assertion.
PA-5.10 pinned publication, PA-5.11 GUI, PA-5.12 discovery/restoration and PA-5.13
managed D64 launch do not close [RM-030](ARGONAUT-ROADMAP.md#rm-030): general
3B-2C workflow/lifecycle integration, 3B-3 recovery and general 3C manifest
publication remain open. Their technical and physical qualification gates remain.
See [PA-5.10–13 acceptance evidence](CURRENT-STATE.md#current-game-library-state--pa-513-published).
The pending 3C wording below refers to the general workflow, not the completed
pinned publication. Older future-planning recommendations are checkpoint context;
GitHub Project **Argonaut Development** owns live priority, status and ordering.

Managed Import E2/E2F is published in
`d6c7ed62cf23d196928247177bd8b2a2cb07e88c`. Older uncommitted/pending-publication
entries below are historical checkpoint records, retained without rewriting them.
Publication does not complete physical FTP acceptance. Exclusive-writer consent,
residual external-writer races and point-in-time receipts with mandatory later
verification remain part of the contract. 3B-2C workflow/lifecycle integration,
3B-3 recovery, 3C manifest publication and earlier C0/native-chooser/focus/lifecycle
and physical qualification gates remain pending.

The roadmap now records **ARGONAUT OFFLINE LIBRARIES AND PLAYBACK — PLANNED**:
local/removable-media preparation, multiple independent libraries per medium,
read-only discovery with explicit adoption, content/version/location identity and
future external VICE/VSID playback. This is a documentation-only future track;
new offline preparation and emulator capabilities are not implemented. Existing
local catalog references and SID metadata parsing are foundations, not completion
of this initiative. See the [future roadmap track](ARGONAUT-ROADMAP.md#n-argonaut-offline-libraries-and-playback--planned-future-track)
for sequencing and unresolved architecture decisions.

## Managed Import Phase 3B-2B.3E2F — exclusive-writer correction; pending inspection

Baseline remains `2a03ab4b29d4b91c46e59cb39bffb8c060bed712`; all E2 changes remain
uncommitted. The approved Option A is an exclusive-writer operating contract, not
an atomic technical lock. Core staging confirmation now requires the separate
`exclusive_writer_acknowledged=True` argument (exact True) alongside ordinary
confirmation. The exact reviewed device, root/library, transaction and staging-only
consequences include the requirement that no other FTP client, Argonaut instance
or C64U-side operation modify selected managed-library storage during staging.
Only this acknowledged confirmation issues the existing one-use staging capability;
read-only consent cannot substitute. Existing identity checks, consumption before
admission, 120-second admission deadline and continuous ownership remain intact.

Collision and membership checks still refuse detected existing targets or changed
contents. Argonaut's scheduler/lease excludes competing managed operations on its
controlled device path; it does not lock out external clients. A writer violating
the operating requirement can create a target after absence checking and before
STOR, and ordinary FTP can overwrite that target. No automatic overwrite, retry,
adoption or cleanup workflow is provided. This explicit residual risk qualifies
all earlier E2 no-overwrite wording.

Verified-staged receipts are point-in-time readback evidence, not current-content
or immutability guarantees. They expose `evidence_scope='point-in-time'` and
`requires_publication_revalidation=True`, with no execution or publication authority.
A later phase must independently rehash record/payload bytes and revalidate manifest
identity, destination collisions and device/library bindings, refusing any mismatch.
Equal-length external edits after readback may pass final membership/size checks.

Permanent loopback regressions now demonstrate both residual races and enforce the
new acknowledgment prerequisite. Journal format/order/capacity, independent staging
readback, cancellation, partial-send accounting and cleanup blocking are unchanged.
Physical acceptance remains pending, including the exclusive-writer operating
procedure. No Import/Stage UI, recovery or manifest publication is enabled. Earlier
C0/native-chooser/focus/lifecycle qualifications remain open.

Validation: **649 affected tests passed**, zero failures/errors/skips (96.630 s),
including six new regressions. Focused staging: 36 passed (20.745 s). Both permanent
race reproductions passed as residual-risk demonstrations. Loopback-only testing;
diff and new-file whitespace checks passed. See MANAGED-LIBRARY for exact commands.
PASS for independent inspection under approved Option A; physical acceptance and
publication remain pending.

## Managed Import Phase 3B-2B.3E2 — Core staging executor; pending inspection

Baseline: `2a03ab4b29d4b91c46e59cb39bffb8c060bed712` (published E1 prerequisites).
Older pending-publication statuses below are historical. This pass remains uncommitted.

Core now provides worker-only review/confirm/stage methods for managed-library staging.
Staging uses a distinct, identity-checked, one-use confirmation/capability registry and
schema-3 execution policy 2. Read-only execution confirmation still cannot mutate.
The 120-second deadline survives admission through the final pre-MKD gate, then stops
being a transfer deadline. Device/session, library, policy and cancellation checks continue.
No Import/Stage UI action is enabled; no game manifest or game content is published.

The exact snapshot set, device scheduler reservation, managed FTP lease and live journal
writer cover admission, staging, independent readback and durable terminal handling.
Intent precedes each operation. Accepted MKD/STOR outcomes become durable before later
cooperative cancellation or commands. Execution performs one MKD, canonical transaction
record/payload uploads, separate SIZE/RETR/SIZE hash verification, and final manifest,
directory-membership and destination-collision checks before verified-staged. Its receipt
is non-executable evidence. No rename, overwrite of an observed target, retry, reconnect,
resume, adoption, remote cleanup or recovery is dispatched.

Logical capacity (K=2N+5, R=4N+16) is reserved before mutation eligibility. Actual bounded
snapshot/control/payload accounting includes failed sends and reads. Persistence failures,
snapshot identity uncertainty and every unsuccessful attempt with possible remote effects
retain evidence and block snapshot cleanup. Definite pre-persistence refusal remains
separate. Release order is FTP lease, scheduler reservation, then snapshot ownership.

Physical C64U acceptance and workflow integration remain pending. Exact path/manifest
checks do not exclude external-writer races; FTP atomic create-if-absent, durable storage
and a remote filesystem lock are not claimed. Unexpected observations stop execution and
retain leftovers; there is no automatic disposition. Logical capacity cannot guarantee
physical disk space; loaded journals remain inspection-only and missing trailing history
is not detectable solely from the hash chain. 3B-2C lifecycle work, 3B-3 recovery and 3C
manifest publication remain separate. Earlier C0/native-chooser/focus/lifecycle physical
qualification limits remain open. No device access, fetch, commit or push occurred.

Final validation: **643 tests passed**, zero failures/errors/skips (94.340 s),
including 30 new staging tests and all 613 affected baseline regressions. The focused
staging-plus-architecture run passed 31 tests. Loopback-only networking; Linux/Python
3.13.5. Diff and new-file whitespace checks passed. Independent inspection is next.

See MANAGED-LIBRARY's E2 entry for lifecycle, limits and exact validation commands.

## Managed Import Phase 3B-2B.3E1 — transport/evidence prerequisites; pending inspection

Baseline: `7ca9212c943afabbf417351248bec71792afda9f` (published policy-2
journal foundation). This entry supersedes the historical pending statuses below.
Changes remain uncommitted. No managed staging executor, staging authorization,
Import/Stage enablement, recovery, remote cleanup or game publication was added.

- A hand-authored format-1 record fixture fixes exact UTF-8 bytes, sorted compact
  keys, escaping, one LF, length (783 bytes) and SHA-256 independently of the encoder.
  Policy-1's 36,581-byte historical fixture and original capacity remain unchanged.
- Permanent capacity tests cover all payload counts 1–64 and maximum identities,
  paths, UTF-8/escaping; operation-prefix and terminal checkpoint boundaries at
  N=1,2,10,32,64; maximum counters/reasons/digests; exact and one-byte-low allowances.
  K=2N+5, R=4N+16 and an independent serialized envelope constrain B*R. Structurally
  valid batches can exceed 1 MiB and are refused; this is not an all-batches-fit claim.
- Transport evidence separates actual reply acknowledgment from sender bytes.
  Lost STOR completion and lost/ambiguous MKD replies fail closed. Rejection alone
  does not prove absence, cleanup or ownership. Existing generic reply behavior stays.
- Uploads count attempted blocks before sendall; only returned sends count as
  confirmed. A failed block remains entirely uncertain. Optional shared byte budgets
  charge attempted exposure once without refunds. Sender success is not durability.
- MKD retains bounded private reply/path evidence; only an unambiguous quoted 257
  path matching the exact requested bytes passes the separate staging prerequisite.
  Unavailable, relative, malformed, mismatched and ambiguous paths fail that check.
  Raw paths/peer text stay out of diagnostic dictionaries. No atomicity is assumed.

Final offline validation: **613 tests passed**, zero failures/errors/skips (6 record/
capacity + 607 affected regressions, including 13 new transport tests). Diff and
new-file whitespace checks passed.

Validation commands/results and proof limits are recorded in MANAGED-LIBRARY's
3B-2B.3E1 entry. Tests use synthetic content and loopback only; physical C64U FTP
compatibility and staging acceptance remain unqualified. Existing C0/native-chooser/
focus/lifecycle qualification limits remain open. Journal capacity is logical, not
physical disk reservation; loaded journals remain inspection-only and missing trailing
history is still undetectable from the chain alone. Capacity reservation remains
mandatory before execution admission or remote mutation. Independent inspection is
next; executor work requires a separate checkpoint. 3B-2C, 3B-3 recovery and 3C
manifest publication remain outside this pass. No fetch, commit or push occurred.

## Managed Import Phase 3B-2B.3C.1 — policy-2 journal foundation; pending inspection

Baseline: `f6c8e77304088f14be554052fa4a2386d4e5cb58` (published 3B-2B.2).
Older pending-publication entries below are historical. This pass remains uncommitted.

Schema 3 now explicitly isolates execution policy 2 while preserving policy-1
canonical fields, bytes, histories and combined-record semantics. Schema-1/2 and
Core's policy-1 read-only admission are unchanged. No execution authorization,
FTP dispatch, Import/Stage action, recovery or game publication was added.

Policy 2 separates record-upload acknowledgment from record-readback, orders payload
uploads/readbacks exactly, and requires a final-validation operation before success.
The pure format-1 record encoder uses an explicit transaction-derived allowlist,
canonical UTF-8 JSON plus LF, strict byte bounds and exact-byte SHA-256 expectations.
Control upload attempted exposure is control_upload_bytes; operation size records
confirmed control sender bytes and their difference records uncertain exposure.
Payload counters retain their existing meaning. Accepted upload is not verification.

Reservation uses K=2N+5, R=2K+6=4N+16 and a policy-specific canonical checkpoint
upper bound B. B*R must fit the captured journal allowance. This is logical capacity,
not physical disk allocation. Existing writer synchronization, uncertainty blocking,
inspection-only loading and missing-trailing-history limitations remain in force.

Validation: 432 tests passed, zero failures/errors/skips: 26 new policy-2 tests plus
the existing 406 affected regressions. Linux/Python 3.13.5; 17.334 seconds. The
15-checkpoint baseline policy-1 fixture round-trips all 36,581 bytes exactly and
preserves its original reservation and hash chain. No device/external-service test.
New tests forbid sockets; the runner restricts other networking to loopback.

```sh
PYTHONPATH=.:tests PYTHONDONTWRITEBYTECODE=1 python3 /tmp/argonaut-3b2b1/run_regressions.py tests.test_import_execution_policy2 tests.test_import_admission tests.test_import_execution tests.test_import_transaction tests.test_import_policy tests.test_import_snapshots tests.test_import_plan tests.test_managed_library tests.test_scheduler tests.test_ftp_ownership tests.test_ftp_reads tests.test_c64u_ftp tests.test_ftp_streaming tests.test_core
```

Working diff and new-file whitespace checks passed. Initial focused testing found
three fixture errors (copied checkpoint permissions and an overflowing aggregate
counter); these were corrected before the successful combined run.

See MANAGED-LIBRARY's 3B-2B.3C.1 entry for the full contract, accounting and proof.
Independent inspection is next. The FTP staging executor and physical C64U staging
qualification remain pending; no 3B-2C work has begun. 3B-3 recovery and 3C manifest
publication remain separate. Earlier C0/native-chooser/focus/lifecycle qualification
limits remain open. No fetch, commit or push was performed.

## Managed Import Phase 3B-2B.2 — read-only admission; pending independent review

Baseline: `3137bd28fbd2b0392cf80e5880d96de8ba348a1c` (published 3B-2B.1).
Older uncommitted/publication entries below are historical. This implementation
remains uncommitted and pending independent inspection and publication.

3B-2B.2F correction: the execution store now explicitly identifies a definite
pre-write refusal using an internal, non-serialized identity marker. Read-only
validation and collision checks precede the first persistence boundary. From before
the first directory fsync onward, failures are uncertain, including temporary-file
creation/partial writes, file fsync, replacement, directory fsync and cleanup. Unknown
or unclassified failures remain uncertain; exception class/message alone is never
proof of safety. The permanent advisory lock is coordination metadata, not checkpoint
or temporary evidence. Existing journal bytes remain unchanged on duplicate refusal.

Admission consumes authorization in both cases. A store-proven creation refusal
reports `not-created`, releases its snapshot pin and permits explicit discard or
normal shutdown cleanup, provided no independent blocker exists. Genuine uncertainty
still retains snapshots and blocks unsafe cleanup. A live writer's failed outcome
persistence remains blocked even if its particular append failed before writing.
No authority is restored, no retry/recovery is introduced, and no schema, reservation
formula or read-only terminal semantics changed.

Core now owns a separate exact-object, one-use execution confirmation with the
existing 120-second deadline, captured device/client/session/library/manifest/policy,
Core generation and exact snapshot owner/evidence. Authorization is consumed before
busy or failed admission and is never persisted or restored. Exclusive snapshot
handoff blocks discard/shutdown cleanup while bounded independent size/SHA-256 and
sealed-identity checks run. Cancellation, failure and shutdown release FTP and the
scheduler reservation before releasing snapshot ownership; uncertain evidence stays
retained and blocks cleanup/preparation.

Read-only admission checks the current manifest, complete library/games listings,
transaction/final-path collisions, policy, ownership and bounded actual read accounting.
It uses only the managed FTP lease, rejects contention, and disables fallback/retry.
Logical journal capacity is reserved using canonical worst-case checkpoint bytes and
revision slots, including terminal evidence. The reserved writer enforces the planned
operation prefix and actual encoded consumption. This is not physical disk allocation
or a guarantee against storage failure; conservative sizing can reject larger batches.

No remote staging or FTP mutation, Import/Stage UI action, manifest change, recovery,
automatic resume or game-content publication is enabled. Read-only success ends the
journal as canceled with reason `read-only-admission-complete`; its inspection report
has `mutation_enabled=False` and cannot authorize later staging. Schemas 1/2/3 remain
compatible; loaded schema-3 journals are inspection-only. Missing trailing history
remains a limitation. Future remote execution must require a live capacity reservation
and freshly reviewed live admission; this report and old journals are insufficient.

Validation after 3B-2B.2F: 406 deterministic tests passed: 55 admission/capacity/localhost
checks and 351 affected regressions, with zero failures, errors or skips. Final
combined command (from the repository root):

```sh
PYTHONPATH=.:tests PYTHONDONTWRITEBYTECODE=1 python3 /tmp/argonaut-3b2b1/run_regressions.py tests.test_import_admission tests.test_import_execution tests.test_import_transaction tests.test_import_policy tests.test_import_snapshots tests.test_import_plan tests.test_managed_library tests.test_scheduler tests.test_ftp_ownership tests.test_ftp_reads tests.test_c64u_ftp tests.test_ftp_streaming tests.test_core
```

The existing offline runner rejects non-loopback socket addresses; new pure admission
tests forbid sockets and wire tests use localhost fake FTP only. The final run took
9.995 seconds on the Linux/Python 3.13 host. `git diff --check` passed. No physical
device or external-service testing occurred.
The focused admission/journal run also passed 103 tests without failures, errors
or skips. Seven new tests include both refusal cases with explicit discard and
shutdown variants, seven persistence-fault subcases, unknown-error fail-closed behavior,
and actual managed-lease release ordering. Existing cross-Core and shutdown tests
were strengthened.

See [the admission contract](MANAGED-LIBRARY.md#phase-3b-2b2--read-only-execution-admission-pending-independent-review)
for the precise ownership sequence, capacity proof and limits. No physical C64U, GTK,
cross-platform durability or power-loss acceptance was performed. Earlier C0/native-
chooser/focus/lifecycle qualifications remain open. Independent review is the next
checkpoint; remote staging, 3B-3 recovery and 3C manifest publication are not started
by this pass. No fetch, commit or push.


## Managed Import Phase 3B-2B.1 — journal infrastructure; uncommitted review checkpoint

Baseline: `6c35c5fb19c294ff8fa8a1c7438f0cf8a5bf9e52`. Schema 3 adds immutable,
redacted execution evidence and an internal host-only persistence writer. No Core
execution admission, snapshot handoff, FTP writes, Stage/Import action, recovery,
cleanup or publication is enabled. Schema-1/2 and 3B-2A behavior remain unchanged.

Durable, bounded, hash-linked checkpoints retain prior intents. Expected-previous
checks and mandatory file/directory synchronization precede acknowledgment; any
persistence failure blocks the writer without advancing its in-memory checkpoint.
Loaded evidence remains inspection-only. Verified-staged is evidence, never
publication or execution permission. Actual accounting remains distinct from policy.

Proposed phase division: 3B-2B owns admission, remote staging/upload/readback,
durable evidence and cancellation safety; 3B-2C owns supported workflow integration,
progress/results, snapshot lifecycle and integrated physical qualification; 3B-3
owns explicit recovery inspection/reconciliation/disposition; 3C owns separately
authorized final placement and manifest publication. Bounded physical C64U FTP
staging acceptance is required before 3B-2B's Core FTP-write portion is complete.
This journal-only pass does not authorize or complete those later portions.

See [the schema-3 contract](MANAGED-LIBRARY.md#phase-3b-2b1--execution-journal-foundation-uncommitted-review-checkpoint)
for states, accounting, durability, limits, tests and remaining review decisions.

3B-2B.1F correction: schema-3 operation hashes now require exact string type at
construction and journal validation. Empty strings are accepted only where the
operation permits absence; nonempty values must be 64 lowercase hexadecimal
characters. No coercion or repair occurs. Schema-1/2 behavior is unchanged.

Validation after correction: 236 deterministic tests passed, no skips (48 schema-3
tests, including nine new adversarial tests, and 188 existing transaction/journal,
policy, snapshot, planner and managed-library tests). The focused execution,
transaction and policy run separately passed 111 tests with no skips. All six
requested suites ran using the existing offline runner with a non-loopback socket
guard; new journal tests forbid sockets. `git diff --check` passed. No physical
device contact, remote staging/publication, package/GTK acceptance, fetch, commit
or push occurred.

No journal capacity reservation exists yet; it is mandatory before execution
admission or FTP writes. The hash chain alone cannot detect missing trailing
history. Loaded journals remain inspection-only. Earlier C0/native-chooser/focus/
lifecycle qualifications and POSIX-only durability limitations remain open.
Changes remain uncommitted for final review; no 3B-2B.2 work is authorized.

## Managed Import Phase 3B-2A — authorization and host snapshots approved; pending manual publication

Published compatibility baseline: `9b04bbe748a2216c32114116f3e2880c72d87cb5`
(`Add versioned managed import resource policies`). Earlier publication/status
entries below describe historical checkpoints.

Core now exposes internal review, explicit confirmation, one-use preparation and
owned-snapshot discard methods. No new UI action is exposed; Import remains
disabled. Confirmation states: “Stage and Verify prepares files but does not
import them into the Game Library.” In this slice all preparation is host-only;
there is no remote staging, upload, remote readback or manifest publication.

Consent lives only in bounded Core memory, binds the immutable schema-2 transaction,
device/session/library, manifest and policy, and expires after 120 seconds
(including preparation). A copied token, transaction UUID or journal is not consent.
Reconnect/selection changes invalidate pending consent. Preparation consumes it
once, even on admission failure, and uses the existing device scheduler lane with
busy rejection. Manifest identity/revision/digest are reread before and after
snapshots; state and captured policy are checked between streaming chunks.

Local sources are revalidated and read with fixed 8192-byte buffers; remote sources
use the existing session-bound managed FTP streaming reader. Exact size and SHA-256
must match the approved transaction. Source bytes consumed are charged even on
failure/cancellation, separately from payload and planned future transfers.
Private host snapshots enforce disk limits using allocated file blocks/logical
size and directory allocation, with space checks and bounded writes.

Snapshot ownership is descriptor-based, exclusive, restrictive and rejects symlinks.
Failure/cancellation cleans only proven owned files, releases FTP leases and returns
non-ready accounting evidence. Successful snapshots need explicit discard or Core
shutdown; restart never adopts/resumes or automatically cleans old directories.
Uncertain cleanup preserves unexpected content and blocks further preparation in
that Core session. Runtime evidence is volatile; durable transaction journals
remain separate and unchanged. No journal schema or reserved state is added.

Validation: 341 combined affected offline tests passed without skips, followed by
31 passing snapshot/admission tests including four additional lifecycle probes.
Fake FTP checks verified lease release and absence of mutation verbs. No physical
C64U contact or acceptance. Phase 3A's 256 MiB planning-read budget, schema-1/2
compatibility and POSIX/cooperating-writer journal limitations remain unchanged.
Remote staging, execution/publication, importing and Phases 3B-2B/3B-2C/3C remain
unimplemented by this checkpoint.

Independent final review approved this authorization and host-snapshot checkpoint
for publication. The review confirmed Core-owned one-use authorization with a
120-second deadline and captured transaction/device/session/library/manifest/policy
identity; bounded 8192-byte local and remote streaming; exact size and SHA-256
verification; actual source-read and temporary-disk accounting; and incremental
filesystem allocation accounting. Cleanup retains admission until proven complete.
Initialization failures preserve primary and cleanup-error evidence; uncertain
cleanup blocks further preparation. Cancellation and managed FTP lease release
remain protected. No remote mutation or enabled Import action was introduced.

Evidence: 178 previously passing targeted offline tests; 23 independently rerun
focused tests all passed with no skips, including the eight initialization-cleanup
regressions and the original allocation-setup/interrupted-removal reproduction.
No physical acceptance is required for this offline checkpoint.

Limits remain: POSIX filesystem assumptions, allocation races and conservative
estimates rather than OS disk quotas, no implemented recovery for uncertain
cleanup, and non-resumable snapshots. No remote staging, upload, readback or
manifest publication exists. Phases 3B-2B/3B-2C/3C remain unimplemented.

### Bounded cleanup/admission and disk-accounting correction — approved in final review

Cleanup now retains snapshot ownership/admission until its definitive outcome.
Concurrent preparation and repeated discard are refused while cleanup runs.
Failure or interruption retains a blocking uncertainty state and cleanup evidence;
shutdown neither races active cleanup nor retries uncertain content. No recovery
mechanism or deletion of unrelated files is introduced.

Disk reservation now charges only the increase beyond already-counted allocation.
Fragmented writes reuse existing capacity, including a one-byte append at the
1 MiB allocation boundary. Runtime evidence records host bytes written separately
from peak disk footprint. Actual allocation is checked after partial writes and
exceptions. Missing/insufficient allocation evidence uses a labeled conservative
rounded-logical-size fallback; an unavailable allocation unit stops preparation.

Validation: 170 targeted offline tests passed without skips, including 15 new
cleanup/admission and disk regressions, existing snapshots, managed FTP,
foreground/scheduler and schema-1/2 compatibility tests. No physical acceptance,
remote mutation or transfer execution is claimed. Authorization, session/library/
manifest guards, hashes, journals and Phase 3A planning remain unchanged.

## Managed Import Phase 3B-2A — approved; pending manual publication

Baseline: `d2e37e3949690f935f4bf79388db9f33f47c15e0`, published
Phase 3B-1 transaction/journal foundation. Older pending-publication entries
below are historical.

This checkpoint adds an explicit schema-2 offline transaction policy alongside
unchanged schema-1 budget semantics. Schema-1 journals retain their original
128 MiB ceilings and validation/state restrictions; loading never upgrades,
resumes or authorizes either version. Execution/publication states remain reserved.

Validated host preferences use existing atomic preference persistence:
Maximum Import Batch Size (`import_batch_mib`) defaults to 128 MiB, range
1–4096 MiB; Maximum Temporary Disk Usage (`import_temp_mib`) defaults to
512 MiB, range 1–8192 MiB. These are preference-model fields, without new
Settings controls in this compatibility checkpoint. Invalid values are rejected;
missing fields receive bounded defaults. There is no unlimited option.

New explicit schema-2 attempts freeze the effective policy, separately recording
selected payload, temporary disk ceiling, planned upload/readback payload,
cumulative I/O allowances and measured accounting evidence. Preference changes
do not alter existing attempts. Verification rereads are not additional game
payload. These records are contracts and evidence, not actual I/O enforcement,
free-disk checks or consent.

Phase 3A is unchanged: its aggregate 256 MiB source-read budget includes
verification rereads. A configured 4096 MiB batch does not guarantee eligibility.
No snapshots, execution admission, transfers, remote staging/readback, manifest
publication, recovery cleanup, retries or Import UI are added. POSIX journal
publication and cooperating-writer locking retain their existing guarantees.
Phase 3B-2B and later work remain pending.

Validation: 142 affected offline tests passed, no skips (49 existing transaction/
journal, 44 planner, 27 managed-library, eight existing preference and 14 new
compatibility/preference tests). No physical device acceptance was performed.

Independent compact review approved this schema-2 compatibility checkpoint for
publication. It confirmed unchanged schema-1 limits and state restrictions,
byte-for-byte round trips for five existing schema-1 journal fixtures, immutable
schema-2 policy capture and separation of payload, temporary disk, planned
transfers and actual-I/O allowances. Reserved execution states remain unavailable.

Review evidence: 142 previously passing tests, plus 63 independently rerun focused
tests, all passing with no skips. Additional published-format compatibility and
eight schema-version/evidence rejection probes passed with network access forbidden.
No physical acceptance was required for this offline-only checkpoint.

Documentation closure prepares manual publication only. No actual transfer
metering, execution or remote staging exists; Phase 3A's 256 MiB planning-read
budget and POSIX/cooperating-writer journal limitations remain unchanged.
No later-phase work is complete, and no staging, commit or push was performed.

## Managed Import Phase 3B-1 — approved; pending manual publication

Published Phase 3A baseline: `5996d7081411dfd1a17f55112ddad7679165c054`
(`Add managed game import planning and review`). The older pending-publication
headings below record the pre-publication checkpoint and are historical.

Phase 3B-1, including the reviewed safety correction, adds immutable
transaction/item/budget/evidence records, strict matching
original/revalidated plan admission, safe visible staging-path construction, an
offline state model and bounded durable host journals. It has no Core execution
entry point, network operation, source spooling, remote directory/record creation,
upload, remote readback, cleanup or UI changes. Import remains unavailable.

Proposed offline limits are 64 selected files, separately capped 128 MiB source
snapshots, 128 MiB host spool, 128 MiB upload and 128 MiB readback, 1 MiB per
journal/record, 256 operation records per journal and 64 journals per store.
Phase 3A's 268,435,456-byte planning-read allowance is unchanged. Execution policy,
resource accounting and physical staging qualification require later approval.

Host journals record intents before outcomes, preserve partial/uncertain evidence,
and use private files, file fsync, atomic host replacement and directory fsync.
Unsupported directory fsync is reported; other persistence errors stop the caller.
Loading is inspection only, never transfer/retry/cleanup permission. Prepared and
awaiting-confirmation remain available; staging, verifying, verified-staged and
published are reserved and rejected on construction, transition and journal load.
Canceled/failed/uncertain recovery records cannot resume. Fields, nesting and
collections are bounded before incremental UTF-8 JSON encoding; contradictory
operation/checkpoint evidence is rejected. Planned payload ceilings are not actual
I/O metering, which remains a 3B-2 concern.

Correction validation: 120 affected offline tests passed, including 49
transaction/journal tests (14 added safety regressions), 44 Phase 3A tests and
27 managed-library tests; no skips. Production modules
from Phase 3A and existing tests are unchanged. No physical acceptance is claimed.
See MANAGED-LIBRARY.md for the contract, durability scope and future authorization
boundary. Phases 3B-2, 3B-3 and 3C remain pending; transfers/imports are not operational.

Independent compact re-review approved Phase 3B-1 for publication. Reviewed
capabilities include immutable transaction/recovery contracts, strict plan
eligibility and safe staging paths, reserved execution/publication states and
rejection of forged authorization fields, consistent operation ordering and
acknowledged checkpoints, bounded encoding/validation, durable POSIX host-journal
publication and inspection-only restart recovery.

Evidence: 120 previously passing tests, no skips (49 contract/journal, 44 planner,
27 managed-library). The final review additionally passed the 1 MiB journal-load
boundary, one-byte overflow, quoted structural-character and multibyte UTF-8
encoding boundary probes. These are prior results; tests were not rerun during
documentation closure. No physical acceptance is required for this offline-only
checkpoint.

Limitations remain: POSIX host filesystem guarantees and cooperating-process
locking only; planned payload ceilings are not actual-I/O metering. There is no
execution admission, FTP upload, remote staging, automatic retry, recovery cleanup,
manifest publication or enabled Import action. Phases 3B-2, 3B-3 and 3C remain
pending. Documentation closure prepares manual publication only; no Git staging,
commit or push was performed in this pass.

## Managed Library Phase 3A — accepted; pending manual publication

Against published Settings baseline `b45828c39d7521732569a6ec3350a84de397cb81`,
Add Games now offers shared-picker selection, explicit Prepare Plan and read-only
review in the main Game Library tab. Import remains unavailable; configuration
stays exclusively in Settings. No game importing is operational.

Immutable plans bind typed sources to the selected device/session/root/path/UUID,
manifest revision and exact-byte digest. Local and managed remote reads validate
D64/CRT content and SHA-256. Relevant catalog duplicates require actual-byte
verification; missing/unverified content and filename conflicts block candidates.
Identical content is skipped deterministically. Sources and relevant destination
content are reread before completion. Revalidate Review rejects changed evidence.
Plans are point-in-time observations, never execution authority.

Preparation uses existing Core scheduling, B5 foreground admission and contextual
Cancel. No writes, staging, metadata publication, manifest changes, legacy catalog
changes, mount/launch, recovery or cleanup are implemented. Phase 3B/3C/3D remain
pending. Review bounds are 64 sources, 256 MiB of aggregate source bytes read
(including failed reads and verification rereads), and at most 128 relevant
catalog entries totaling 256 MiB. Required verification must fit the source budget.

Validation: 227 affected unit tests passed, including 31 new planner/Core/managed
wire tests. The 38 planning/managed-library/creation GTK checks passed, including
10 new planning UI/foreground checks. Tests use fake or localhost transports;
no physical C64U was contacted. The old foreground chooser test still calls
`FilePicker.emit`, which does not exist; the same error was reproduced on an
isolated copy of the published baseline. Dedicated B5 and picker regressions pass.
The previously documented GTK focus warning and native lifecycle issue are not
claimed fixed. Compact re-review and bounded physical acceptance subsequently
passed; their evidence and limitations are recorded below.


Source-budget correction — re-review passed: the original success-only counter
was replaced by one operation-wide 268,435,456-byte source-read allowance. Known
sizes are checked before payload reads; local reads and optional managed FTP
receives are capped to the remaining allowance and charged before buffering.
Failed/rejected reads retain their charges, including final-reply/length failures.
Verification rereads use the same allowance. Exhaustion returns
`import-source-budget` and no complete plan; it never skips hashing/verification.
Manifest and relevant-catalog reads retain their separate existing bounds.
The existing read stack gained an optional budget; no-budget consumers retain
existing behavior. No transfer execution or mutation was added.

Correction validation: the combined planner/FTP/foreground selection passed 286
tests; the final planner suite passed 44 tests after one additional end-to-end
case (13 new budget regressions in total). All 11 focused planning GTK checks
passed, including a new budget-error review-invalidation check. Localhost wire
checks cover misleading SIZE, exact EOF, streaming exhaustion, cancellation,
lease release, unchanged files/preferences and no mutation commands. Those checks
were offline; subsequent physical acceptance is recorded below. Earlier broad-suite
evidence below is historical.

Additional offline GTK checks passed: B5 (3), shared picker (16), game picker (9),
SID picker (4), Drives picker (3), C1 storage (6) and C4 layout (6): 47 checks,
or 85 with the 38 checks above. Broader foreground testing has one baseline
native-chooser error. Full C0 input testing reported six failures in 28 checks
on both current and baseline, with differing cases; two current keyboard failures
passed individually, while one also failed individually on baseline. C0 input
qualification remains incomplete; no new 3A-attributable failure was established.

### Phase 3A GNOME Wayland physical acceptance — passed; pending manual publication

Read-only acceptance used source Development on C64 Founder's Edition `25BE71`,
with destination `/USB1/ARGONAUT_LIBRARY`, revision `0`. UI results were reported
by Bruce; process exit and repository authority were checked separately.

- Local planning classified one new game, proposing 1,050,688 transfer bytes.
  Explicit revalidation passed with unchanged classification and workload.
- Remote planning classified one new game, proposing 174,848 transfer bytes.
- Cancellation reported "operation canceled by request": no completed plan was
  returned, the UI returned to idle, and no automatic retry occurred.
- USB1 remained at revision `0`, with zero games. Import remained disabled;
  no game import or device-storage mutation occurred.
- Normal shutdown returned exit code `0`; no Argonaut runtime or launcher remained.

Limits: source filenames and SHA-256 values were not independently inspected;
the displayed library UUID and SD contents were not independently verified.
Session/library-change invalidation was not physically exercised. This is bounded,
user-reported UI acceptance, not broader physical qualification. The known
`GtkText - did not receive a focus-out event` warning appeared and remains
unresolved. No crash occurred in this run; the previously documented native
GTK/PyGObject lifecycle fault remains unresolved.

The source-budget re-review approved physical acceptance: 77 targeted tests
passed (44 planner, including 13 budget regressions, plus 33 shared-read/download
tests), as did 11 focused GTK checks and 10 additional exact-limit/one-byte-over
wire probes. No skips were reported; these are prior review results, not test
runs repeated during documentation closure. Phase 3B/3C/3D remain unimplemented.
Publication is prepared only; no staging, commit or push was performed in closure.

## Game Library Settings relocation — accepted; pending manual publication

The pending Forget correction is retained within a dedicated native Settings →
Game Library page. Current identity/status, explicit discovery and selection,
Create Library and confirmed host-only Forget now live there. The main Game
Library tab presents the selected library and read-only catalog, or an explicit
unconfigured/unavailable state with Go to Settings. Importing remains deferred.
Discovery lists candidates without adoption or merging. Selection revalidates the
captured device/session/path/UUID before saving; persistence must succeed before
the selected view changes. Creation protocol and storage restrictions are unchanged.

Physical evidence supplied by Bruce is separate from these offline implementation
checks: SD recognition passed for Founder `25BE71`, `/SD/ARGONAUT_LIBRARY`, UUID
`2b8b17e2-6778-49f1-9fef-f8ee9bd5a691`. Subsequent USB1 fresh creation also passed,
for `/USB1/ARGONAUT_LIBRARY`, UUID `56dc72d1-d607-4a7e-9174-d72f82155fb6`.
Both libraries are revision 0 with zero games. The prior outstanding-fresh-creation
wording below is historical and superseded by this supplied USB1 acceptance.
Neither library was contacted or changed during this implementation. This does
not qualify importing, populated manifests, recovery, moves, deletion or scanning.
Compact review approved physical acceptance; the user-confirmed result is recorded
below. No packaging, release or Phase 3 work is included.

### User-confirmed Settings physical acceptance — passed

Bruce confirmed the following on GNOME Wayland using C64 Founder's Edition
`25BE71`. The two existing libraries remained distinct:

- SD: `/SD/ARGONAUT_LIBRARY`, UUID `2b8b17e2-6778-49f1-9fef-f8ee9bd5a691`.
- USB1: `/USB1/ARGONAUT_LIBRARY`, UUID `56dc72d1-d607-4a7e-9174-d72f82155fb6`.

Both were revision `0` with zero games. Settings → Game Library displayed
correctly and discovered both libraries. Explicit USB1 selection updated the
main Game Library without restarting; the selected library persisted after an
application restart. Explicit Discover Libraries populated the available choices.
Switching from USB1 to SD then updated the main Game Library to SD. Cancelling
the Forget Library confirmation preserved the selected host association.
Normal shutdown returned to the terminal with exit code `0`, as reported by Bruce.
No game imports or device-storage mutations were performed during this acceptance.

The existing warning `GtkText - did not receive a focus-out event` appeared;
it remains unresolved and is nonblocking for this acceptance. The separately
reproduced native GTK/PyGObject lifecycle crash also remains unresolved; no fix
is claimed. This acceptance does not certify screen-reader use, comprehensive
keyboard navigation, or new library creation. The earlier USB1 fresh-creation
acceptance and SD recognition evidence remain separate.

The reviewed Settings/Forget implementation and this acceptance record are ready
for manual publication preparation, but remain uncommitted and unpublished.
No Managed Import, Folder Scan, migration, Move Library, Delete Library or Phase 3
work is included.


## Managed Library Forget correction — historical implementation checkpoint

Against published Phases 1–2 baseline `74f0a766f208404e688e6718966e0b9533119742`,
Game Library now offers confirmed **Forget Library** for a loaded library or a
stored association. Confirmation identifies device, path and UUID and explains
that files are not deleted. Forget clears only the host library association and
current view, returning to the unconfigured state with Create Library available.
The existing library remains discoverable through explicit Load managed library;
there is no automatic rediscovery, replacement selection or remote mutation.
Active foreground operations and stale confirmations refuse the action.

This historical implementation checkpoint preceded review and the physical
acceptance recorded above. The correction remains uncommitted and unpublished.
SD recognition and subsequent USB1 fresh creation passed in separate acceptance
work; no USB1 creation or device contact was part of this implementation.
Creation protocol, manifest format, picker, legacy catalog, SIDJuke, Drives,
storage permissions and B5 handling are unchanged. Move/Delete Library, managed
imports, Folder Scan and migration remain outside this correction.

## Published checkpoint reconciliation

Section C is complete. C4 was published in
`43a3f6ae28e41a6a3a3a6ae604e281d3062eb11e` (`Polish Files user experience`).

The shared picker remains Section D. Its foundation and SIDJuke migration are
complete and published in `fbb974c7ef04ab539188de232817189e6c55d566`
(`Integrate SIDJuke with shared file picker`). Remaining consumer migrations are
pending; their order and bounded scope require separate design review. Section D
is not complete. This reconciliation starts no further D implementation or E work.

Historical acceptance records below are preserved, including their test counts,
limitations and statements that publication had not yet occurred during those
passes. Those historical stop markers do not override the published status above.

## C4 — Bounded Files polish: published; Section C complete

Starting HEAD/local origin/development:
`c62e345ec3e6b6dea193fd7ab3e6da6129d9589d`, divergence 0 0, clean index/worktree.
C4 retains the two Gtk.ListBox panes and native selection/activation. Filename
labels ellipsize within the pane with separately right-aligned byte sizes; full
names remain available through tooltips and accessible row labels. Both path
entries and file lists now have explicit This Computer / C64 Ultimate names.

Menu and Shift+F10 open the existing context menu without activation or selection
changes. Dismissal restores focus; selected groups retain their existing actions.
Partial-upload recovery is hidden unless its captured device/session matches the
current connection; confirmation and Core cleanup authorization remain unchanged.
Files wording uses This Computer and C64 Ultimate. Disconnected storage prompts
for a connection; connected storage with no discovered roots prompts Refresh.
Empty directory listings and unavailable-root error behavior are unchanged.

Only GTK presentation and focused tests change. Core/services, C0 activation,
C1 storage authorization, C2 backup UI retirement, C3 Flash/Temp browsing-only
policy, R6 and B5 foreground ownership/cancellation remain unchanged. No device
contact, staging, commit, push, package or release is part of this implementation.
C4 compact review and GNOME Wayland physical acceptance passed. C4 is published
in `43a3f6ae28e41a6a3a3a6ae604e281d3062eb11e`; Section C is complete.

Verification: 93 affected unit tests passed, no skips. The combined GTK run passed
48 checks; after the final dialog-focus guard, 21 directly affected GTK checks
passed, including six C4 checks. Together with the 28 C0 checks this covers 49
distinct GTK checks, no skips. Coverage includes bounded names/aligned sizes,
accessible properties, real Menu/Shift+F10/Escape input, selection preservation,
dialog focus, recovery session visibility, root wording, C1/C3 restrictions,
C2 control absence and B5 behavior. An isolated fake-device render confirmed
1057x672 (GTK minimum when requesting 900x650), 1200x850 and 1600x1000 layouts.
Fixtures used temporary preferences, memory GSettings and blocked device access;
unit networking was synthetic loopback only. One known GtkText focus-out warning
appeared in the final GTK run with passing assertions. Actual GNOME Wayland and
screen-reader acceptance were not part of that offline run. No broad application
suite was run.

### C4 physical acceptance — 2026-10-10

Compact review approved the exact six-file implementation (+271/-33). Acceptance
used source `./run-development` from the active Development worktree, explicitly
with the Wayland backend on the actual GNOME Wayland desktop. Starting and ending
HEAD/local origin/development were `c62e345ec3e6b6dea193fd7ab3e6da6129d9589d`,
divergence 0 0, empty index. The six approved pending files were unchanged through
shutdown; only this file and ARGONAUT-ROADMAP were subsequently updated to record
acceptance. No installed package was used or built.

Bruce connected normally with session-only credentials entered in the app and
confirmed C64 Founders through the acceptance checklist. He reported passes for
normal/smaller/larger layouts, pane labels/toolbars, aligned sizes, bounded long
filenames and the full-name tooltip, and hidden inactive partial-upload recovery.
Single/double-click behavior, native highlighting, Ctrl/Shift/Ctrl+A, arrows/Enter,
independent pane selections, keyboard context menus, Escape and focus return passed.
The Menu-key item was conditional on availability; separate key availability was
not recorded. Right-click selected-group/unselected-row/background checks and
canceled selected-group/rapid click-then-drag checks passed without transfer.

USB, SD, Flash and Temp root browsing, icons, labels/descriptions, Flash/Temp
unavailable generic operation controls, bottom status and absence of local Cancel
controls passed the user checklist. No mutation or mount action was requested.
Bruce confirmed normal Quit and no transfer, remote mutation, mount, reset/reboot
or Save Flash action during acceptance. The launched process exited with code 0;
a process check found no remaining Argonaut GUI process. Its runtime log was empty,
with no logged GTK warning or traceback in this physical session.

Limits: these visual/interaction results are user-reported, not a packet-level
network audit. Accessible property presence/full-name assignment retains source
and offline-test evidence; no independent physical accessibility-property audit
or screen-reader certification was performed. Canceled drags do not qualify actual
transfers. No remote mutation, active recovery target, failed-upload recovery or
unavailable-root fault was deliberately exercised. The known offline focus-out
warning remains a nonblocking limitation. No broad tests were rerun for acceptance.

C4 is approved for publication following its separate publication safety gates.
Section C is not complete until C4 publication is complete. No staging, commit,
push, package, release or C5/D/E work occurred in this acceptance pass.

## C3 — Flash/Temp design review complete: current policy retained

The C3 design review is complete. Bruce approved retaining the published C1
Flash/Temp behavior as the final current policy; no production implementation or
additional generic Files operations are approved.

Authority for this documentation closure: HEAD/local origin/development
`522906e9f8f4c31fda226a9dfe501d52c934e898`, subject
`Update file listing test selection mocks`, divergence 0 0, clean index/worktree.

- Flash remains visible and browsable through its actual directory tree. Generic
  Files mutation remains disabled; specialized Flash workflows remain separate.
- Temp remains visible and browsable with generic mutation disabled. Its temporary
  nature is explicit; no persistence guarantee is made.
- C1 remains directory-browsing-only for these roots: no new generic download,
  upload, copy, rename, delete, overwrite, folder creation or mount/launch route.
- Existing R6 validated Flash publication, save-copy, configuration preview and
  reviewed exact-file cleanup retain their existing scope and safeguards.

Generic Flash/Temp mutation is deferred. Flash export/snapshot, Flash recovery,
Flash restore and incremental backup systems are future possibilities only, not
planned implementation items. Any future Flash export/recovery or other expansion
requires separate design review and approval; Flash restore remains unapproved.
No backup/export UI is introduced.

This policy supersedes the roadmap's earlier generic Flash copy/add and Temp
copyable-storage direction while retaining both locations' visibility. Storage
authorization, file-service permissions, C0 selection, C1 browsing and B5 operation
handling are unchanged. This closure changes documentation only; validation is
limited to documentation consistency and hygiene, with no device contact.

C4 is published and Section C is complete; see the reconciliation above.
Shared file-picker work remains Section D. No D/E work was included in the
C3 documentation closure.

## C2 — Redundant Backup/Restore UI removed: published

Published in `9dbbb29d3e95876464b9081701d19993085a1ef9`.
Bruce approved retiring the dedicated Backup/Restore interface after the bounded
storage benchmarks. No replacement Storage & Backups tab or dialog is planned.
The preferred bulk-media workflow is preparation on a PC/Mac with the source
library retained there; ordinary Argonaut Files copying remains supported.

Starting HEAD/local origin/development was
`4b77705510d99af2cba940064cfd7ca987a25082`, divergence 0 0, clean index/worktree.
C0/C1 are published and complete at that checkpoint. C2 removes the Files
`Back up USB/SD…` and `Restore USB/SD…` buttons, their row, chooser/review/result
callbacks, chooser helper and obsolete sensitivity/busy-control references.
Files now contains contextual partial-upload recovery above the normal two panes;
B5 status and contextual Cancel remain at the bottom of the main window.

Settings no longer displays the unused USB/SD backup-root editor. Its stored
`usb_backup_root` value, config round-trip and Core accessor remain compatible;
ordinary Settings edits, Undo and Restore defaults must preserve this hidden value.
All backup/restore Core/service methods and existing service regressions remain.
No managed FTP, scheduler, session binding, replacement, cancellation, cleanup,
C0 selection or C1 storage-authorization implementation changed.

The controlled Founder benchmark observed comparable 16 MiB reads of 0.357 MiB/s
on SD, 0.489 on USB1 and 0.488 on USB0. These are measurements from one device,
firmware and workload, not universal media specifications. USB3.2 media showed no
meaningful network read advantage. Small-file overhead was substantial. File
modification timestamps advanced on tested same-size replacements, but directory
timestamps did not track child changes; apparent two-second granularity and a
clock offset further limit metadata-only conclusions. The earlier benchmark used
separately approved temporary content and verified its removal on all three roots.
This implementation pass makes no device contact.

Verification: **94 focused tests and 44 explicit offline GTK checks passed, no
skips**. The focused run covers retained backup/restore services, partial-upload
and replacement consequence reporting, legacy preferences, foreground admission,
operation status, C1 managed restrictions and disk-image navigation. GTK checks
cover removal/no replacement entry point, two-pane layout at 900x650 and 1200x850,
keyboard traversal, Copy/Paste upload/download routing, context/disk actions,
partial-upload recovery, hidden preference survival through settings/defaults,
C0 pointer/key/drag behavior and C1/B5 nonregression. Tests used fake devices,
loopback-only networking and an isolated nested X11 display with memory GSettings.
The initial restricted run could not open local test sockets; the permitted rerun
passed. GTK emitted one GtkText focus-out warning with passing focus assertions;
this remains a nonblocking limitation, not an upstream GTK fix. No broad
normal/optimized suite or physical acceptance was run.

Incremental USB/SD backup and PC-created baseline adoption are deferred indefinitely.
Flash backup is only a possible future feature requiring separate feasibility and
safety review; Flash restore is unapproved. No Temp backup expansion is planned.
C3 design review is complete with C1 policy retained; C4 is published and
Section C is complete. D/E, Test Lab and Streams work were
out of scope for C2. Streaming remains **OPEN / intermittent / instrumented**.


## C0 — Conventional file selection and activation: published

C0 passed final narrow re-review and combined read-only C0/C1 physical acceptance.
C0 and C1 are **published and complete** at `4b77705510d99af2cba940064cfd7ca987a25082`.
Section C is complete; C3 retains C1 policy and C4 is published as recorded above.
Starting authority was published HEAD/local origin/development
`c26da8e73b6e8604895ba9da67a32b099c900629`, divergence 0 0, empty index, with
exactly 15 pending C1 files (+559/-51). C1 production/tests/assets are preserved
byte-for-byte except the necessary shared Files presentation changes in gui.py.

Both Files panes retain Gtk.ListBox MULTIPLE selection. GTK owns Ctrl toggling,
Shift ranges, Ctrl+A, arrow navigation and theme-native highlighting. Hard-coded
inactive selection colors are removed; the theme-colored border and Active label
identify the active pane. Focus tracking now covers path entries and toolbar
controls as well as lists. Pointer motion does not change focus or the active pane.
The parent row remains activatable but is nonselectable, including with Ctrl+A.
Plain empty-background clicks clear only that pane; background dragging does not.

Optional read-only Nautilus click-policy compatibility supports single/double and
live changes; missing/invalid/unreadable preferences fall back to double. Argonaut
never writes this desktop setting. GTK's single-click property stays disabled:
the small activation adapter lets GTK complete native selection, then dispatches
one qualified plain single/double-click activation after release. Modifiers, right-click, drag,
replaced rows, navigation, policy changes and canceled/stale sequences cannot
trigger that deferred activation. Double-click and Enter retain existing directory,
parent and disk-viewer meanings; no automatic mount/launch/transfer is introduced.

Same-directory refresh retains surviving selected names. Navigation clears
selection, and remote preservation also requires the same client and exact path.
Pane selections remain independent; clipboard/operation targets remain separately
captured. Existing context menus, COPY-only internal cross-pane dragging, reviewed
delete/rename, C1 storage authorization and B5 cancellation contracts are retained.
No Core, FTP, session or managed operation execution code changed for C0.

Initial verification: **20 C0 checks, 140 focused/affected existing tests, and the same 16
C1/B5 offline GTK checks passed, no skips**. C0 uses real X11/XTest pointer/key
sequences and memory-only GSettings, including native drag/drop, modifiers, parent
navigation, refresh, focus, text Ctrl+A, context menus and captured operation
routing. Fixtures forbid device connections; backend tests allow synthetic loopback
only. The 16 GTK checks again emitted two GtkText focus-out warnings, matching the
previous baseline count; focus assertions passed. C0's X11 run emitted none, which
does not establish that the native-backend warning is fixed. No upstream GTK fix
or full-application test rerun was attempted.

Compact C0 review found a missing rapid click-then-drag case: GTK emitted native
activation on the second button-down before drag recognition. The approved narrow
correction suppresses pointer-origin native activation and dispatches only after
a qualifying release (count 1 for single mode, count 2 for double mode), once GTK
has completed selection. The existing UI-idle boundary adds no timer or arbitrary
wait. Enter remains synchronous. Drag/cancellation, modifiers, row replacement,
root/client transitions and mismatched rows discard pending pointer activation.
Only file_selection.py changed in production; GUI, C1 authorization, Core, FTP,
scheduler and foreground execution remain byte-identical to the reviewed baseline.

Correction verification: **28 C0 GTK checks (including eight new real-pointer
regressions), 33 affected selection/navigation/Files/C1 tests, and 16 C1/B5 GTK
checks passed, no skips**. Rapid select-click followed immediately by dragging
both a directory and disk-image row produces zero activation, navigation or viewer
opening while a drag begins with the correct captured source. Completed single
and double clicks activate once after release; no third click or timer is needed.
Canceled/rebuilt-row/root-client-change cases activate zero times. Existing COPY
routing and Flash/Temp restrictions pass. The C1/B5 run again emitted two GtkText
focus-out warnings with passing focus assertions; these remain a nonblocking
limitation, not an upstream GTK fix. No broad application suites were rerun.

### Combined C0/C1 physical acceptance — 2026-10-10

Accepted on the actual GNOME Wayland desktop using source `./run-development`,
not the installed dev2 package. HEAD/local origin/development remained
`c26da8e73b6e8604895ba9da67a32b099c900629`, divergence 0 0, index empty;
starting scope was exactly 18 files (+1288/-70). The saved C64 Founders profile
connected with firmware 1.1.0 / API 0.1; Bruce confirmed device identity and entered
session-only credentials directly in the app.

Bruce explicitly approved the visual appearance: familiar GNOME Files selection,
clear active pane, no clipping/overlap. He confirmed single-click selection,
double-click directory opening, Ctrl toggle, Shift range, Ctrl+A excluding `..`,
arrows/Enter, path-entry Ctrl+A and independent pane selections. Right-click on
selected groups, unselected rows and empty background passed. Selected-group and
rapid click-then-drag gestures did not activate or start a transfer; drags were
canceled without a cross-pane drop. Refresh retained selections; directory and
parent navigation cleared them. No focus trap, unexpected scrolling or freeze was
reported. GNOME click-policy was `double` and was not changed.

USB1 and SD listings/navigation worked, including the existing SD/arm2sid path;
normal SD file controls remained available but were not invoked. Accessible root
labels matched /USB1, /SD, /Flash and /Temp. Bruce approved the USB thumb-drive,
SD-card, internal-storage and memory icons. Flash exposed its actual carts, html
and roms directories; Bruce confirmed browsing all three with clear paths.
Flash/Temp generic file controls were unavailable. Temp displayed its temporary
RAM-disk description without a persistence promise; its current listing was empty
apart from `..`, so no Temp child-directory traversal was exercised.

Normal window-close shutdown exited Development with code 0 and no remaining
Argonaut GUI process. The application runtime log was empty: no GTK focus warning,
traceback or other logged error occurred in this session. The two existing offline
GtkText focus-out warnings remain a documented nonblocking limitation. Based on
the performed actions and Bruce's confirmation, no transfer, remote mutation or
machine command was invoked; this was not a packet-level network audit.

Limits: physical single-click mode remains unqualified; existing deterministic
single-click evidence applies. No unavailable-root fault was induced because all
advertised roots were available; deterministic error-path tests remain the evidence.
No writes, deletes, restores, mount/launch, reboot or persistence experiments were
performed. Other themes/platforms and cross-pane transfer execution were not tested.
Existing 28 C0 GTK, 33 affected and 16 C1/B5 GTK passing checks (no skips) were not
rerun. Production, test and asset hashes were unchanged by acceptance; only this
file and ARGONAUT-ROADMAP were updated. No staging, commit, push, package or release
occurred. C2/C3/C4 and D/E remain untouched. C0/C1 are approved for a separately
executed, allowlisted commit/push; Section C is not complete.

## C1 — Storage roots and safe browsing: published

C1 is implemented, deterministically verified, compact-review approved and
**read-only physical acceptance passed; published in 4b77705510d9**. See the combined
acceptance record above. Section C is now complete following C4 publication.
Starting HEAD/local origin/development was
`c26da8e73b6e8604895ba9da67a32b099c900629`, parent
`627698b1dd0a3e0a7ebd7b9384a86b0332a507eb`, subject
`Polish Debian development packaging`; divergence 0 0, clean index/worktree.

Discovery recognizes only advertised exact directory roots `/USB[digits]`, `/SD`,
`/Flash`, `/Temp`. `recognized_root` classifies browsing paths; `storage_root`
retains the USB/SD operation gate, with absolute-path, component, control-character
and backslash validation. Visibility does not confer file-operation permission.
The existing managed directory-listing adapter supports arbitrary Flash/Temp
subdirectories, including Flash/html; exact returned paths are checked. No FTP
ownership, scheduler, service execution or cancellation redesign was needed.
USB/SD startup preference/fallback remains ahead of newly visible internal roots.

Files keeps its two panes, labeled This Computer and C64 Ultimate. Flash and Temp
have concise contextual descriptions. Temp says RAM Disk and temporary storage;
it promises neither reboot erasure nor persistence. System solid-state artwork
represents Flash. Three small symbolic vectors represent SD cards, USB thumb drives
and RAM because the installed theme lacks suitable symbols. Accessible location
labels remain. Local mounted-media buttons use the thumb-drive symbol; local
filesystem behavior is unchanged.

C1 is directory browsing only for Flash/Temp in Files: Copy, Paste, folder/D64
creation and mutation/launch context actions are unavailable. Keyboard, drag,
direct handlers and captured copy targets enforce the same policy. Core file
services independently refuse generic Flash/Temp copy, delete, rename and folder
creation; REST create/mount/path-based launch operations enforce the storage gate
at execution, separate from syntax-only SID parameter validation. Existing job
failure timing is retained. Storage roots themselves cannot be renamed/deleted or
used as replacement files. No generic internal download route is added.

The separate R6 native Flash upload, save-copy, configuration-preview and reviewed
exact-file cleanup contracts are unchanged. At the C1 checkpoint, USB/SD backup/restore remained scoped
and in Files; C2 above retires that UI while preserving its services. No C2/C3 operations are introduced. Existing
two-pane COPY-only dragging remains; external/same-pane drops are not added.
B5 foreground admission/global contextual cancellation is unchanged.

Unreadable or redirected roots report errors, never successful empty listings.
Refresh updates discovered location buttons even when the current root disappears;
the previous listing/path remain with the error, rather than becoming an empty
success. Connection failure classification is preserved. No polling is added.

Verification: **444 focused/affected deterministic tests and 16 explicit offline
GTK checks passed, no skips.** Coverage includes exact discovery/path mappings,
arbitrary Flash/Temp managed listings on a synthetic loopback server, permission
refusal before device access, root/traversal protection, REST launch/create guards,
USB/SD transfers/deletion/replacement/backup, R6 publication/cleanup, session safety,
foreground/cancellation, GTK history/parent navigation, unavailable-root reporting,
icons/action sensitivity, keyboard/context/Paste/drop parity, retained USB folder
confirmation targets, resize/focus sanity and existing USB D64 conflict handling.
The runner refused non-loopback networking; GTK fixtures trapped connections and
used temporary preferences. GTK emitted two GtkText focus-out warnings during the
test run; assertions passed, so this is not evidence of warning-free physical UX.

Initial sandbox runs could not open loopback sockets or the display. Reruns used
the required local permissions. Earlier iterations corrected obsolete hidden-Flash
test expectations, navigation fixtures, asynchronous root-refusal timing and a
syntax-only SID validation regression. No assertions were skipped or removed to
obtain the final results. Syntax/whitespace and bounded change review passed.

Combined read-only physical acceptance passed as recorded above. Hardware mutation
workflows were not exercised; Files retains the C1 browsing-only restrictions.

- C2: dedicated backup UI retired; published in `9dbbb29d3e95`.
- C3: design review complete; current C1 policy retained, generic mutation deferred.
- C4: bounded polish reviewed, physically accepted and published in `43a3f6ae28e4`;
  Section C is complete.
- Shared file picker remains D; foundation and SIDJuke migration are published
  in `fbb974c7ef04`. Remaining consumer migrations await separate design review.

The implementation/test pass made no C64U contact; the subsequent authorized
acceptance used read-only connection/browsing as recorded above. No staging, commit,
push, package or release occurred. Test Lab and Streams implementation is unchanged. Streaming remains **OPEN / intermittent /
instrumented**.


## B6 — Debian Development package accepted and installed

B6 implementation and compact review passed; local archive/self-test/offline smoke
acceptance passed. Bruce subsequently confirmed installation of the reviewed dev2 package.
Stable stays 1.9. Source Development now displays `1.10-dev` with the existing
checkout/build identity. The reviewed, installed local Debian package is `1.10~dev2`,
displaying `1.10-dev2`; no public Stable 1.10 tag/release is implied.

Debian Development deliberately selects maintained `RELEASE-DEVELOPMENT.md` and
fails before staging if it is missing. Stable note selection and strict release
checks remain separate. The builder exposes staging for deterministic tests without
running dpkg. Package self-test verifies Debian version/notes identity and current
resources, including Commodore SVG/attribution and B5 modules; existing credential
isolation checks remain intact. General module/asset-copy coverage is tested.

README, DEVELOPMENT and RELEASING now distinguish released Stable 1.9 from current
1.10 Development. The single local build command is in RELEASING. Historical
notes/screenshots are retained. The shared `1.8-replay.3` packaging workflow is
explicitly deferred and must not be dispatched as current 1.10 guidance. No
Windows/macOS packaging changed; the shared source Development label changes there
naturally. Public-release trademark review remains pending.

Verification: 52 focused Debian staging/package/version/channel/credential/resource
and Stable-contract tests passed with no skips. The existing full GTK package
self-test also passed 49 checks against temporary staged Development modules and
metadata, with isolated configuration and socket connections forbidden. Its notes
lookup was redirected to the temporary staged documentation directory; no archive
was built, installed or represented as final package acceptance. Version reported
`1.10-dev2` with the current commit plus `-modified`. Syntax, whitespace, modes,
bounded secret scan and current documentation references were checked.

Compact review confirmed the exact 13-file implementation scope (+376/-86) and
reran 52 focused tests successfully. Review approved B6 package acceptance. Exactly
one local Debian Development package was built using the documented command:

- Artifact: `/tmp/argonaut-b6-dev2/argonaut-c64u-development_1.10~dev2_all.deb`
- Size: 3,837,840 bytes.
- SHA-256: `cd647750ae1cc4a134e55111def695e89302544b49252af5d3843e5885d0c329`
- Control: `argonaut-c64u-development`, `1.10~dev2`, architecture `all`.
- Stamp: display `1.10-dev2`, Development true, build
  `627698b1dd0a3e0a7ebd7b9384a86b0332a507eb-modified`.

This is the reviewed uncommitted B6 worktree on published B5, not a published B6
commit. Archive inspection matched all application modules/assets against the
reviewed worktree, including B5 modules and Commodore SVG/attribution. Active notes
matched RELEASE-DEVELOPMENT.md byte-for-byte and by stamped SHA-256; no old 0.1.0
notes were selected. Desktop entry and launchers use Development identities.

The extracted archive's actual launcher and unmodified packaged self-test ran in
a read-only filesystem namespace, with extracted application/docs/launcher mounted
at their normal paths, fresh XDG configuration, and a separate network namespace.
All 49 packaged checks passed. The first harness attempt lacked writable temporary
storage; supplying an isolated TMPDIR fixed the test environment without changing
or rebuilding the package. Read-only desktop isolation emitted dconf/GVFS warnings;
they did not fail the self-test and are not evidence of an installed-package fault.

A separate launch of the extracted package passed the minimal offline smoke:
Development title; About `1.10-dev2` and matching modified build stamp; disconnected
idle status with no stale Cancel; session-only credential messaging; B5 imports;
and Commodore SVG decoding (130 x 122). Settings closed and normal Quit exited 0.
No C64U, stream, native Stable keyring persistence test or external network was used.

Only CURRENT-STATE and roadmap changed after the reviewed build; implementation,
tests and packaged resources stayed unchanged. Bruce subsequently installed the
reviewed `1.10~dev2` package. Read-only closure verification confirms installed
`1.10~dev2`, display `1.10-dev2`, and the original B5-plus-modified build stamp.
All 122 installed application modules/assets and Development notes match current
source byte-for-byte. The offline smoke above used the extracted package; no new
installed-app launch is claimed. The temporary archive directory is gone; no
rebuild or reinstall was needed. Source publication follows the final review and
remote-base safety gates. Stable remains 1.9; public 1.10, cross-platform qualification,
shared-workflow modernization and trademark-release review remain future work.
Streaming remains **OPEN / intermittent / instrumented**.

## B5 — contextual operation status/cancellation, published

**B5 COMPLETE AND PUBLISHED** at `627698b1dd0a3e0a7ebd7b9384a86b0332a507eb`,
parent `5cb37571fa5192d71b012aa57027cc3d9459a518`, subject
`Centralize foreground operation status and cancellation`. Publication verified
local/remote equality, divergence 0 0 and clean index/worktree; 17 files, +1267/-177.
Compact review passed with 40 focused tests and eight offline GTK checks, no skips.
Streaming remains **OPEN / intermittent / instrumented**.

One GTK-independent Browser presenter owns IDLE, RUNNING,
CANCELLATION_REQUESTED and TERMINAL views for the admitted job/token. The compact
bottom status row has one contextual **Cancel**, absent when unavailable. Files,
SIDJuke and Game Library permanent Cancel controls are retired. Bulk Import retains
its modal **Cancel import**, subscribing to the same view and cancellation authority.
Both routes consume one request before invoking the existing service; accepted
cancellation stays sticky until authoritative completion and retains foreground
admission. Refusal/error is reported without claiming acceptance or automatic retry.

Progress uses service phase text and truthful counts/optional totals, with no
percentage or progress bar. Ordinary status cannot replace an active operation or
Cancelling. Identity checks reject stale progress/cancel/completion; the existing
completion fallback remains. Terminal messages and existing feature consequence
handlers retain publication/cleanup/uncertain-outcome distinctions. After terminal
completion the next ordinary message replaces status, following the existing
lifetime convention. Malformed progress yields generic diagnostic evidence and
safe text; no raw malformed payload is logged. Current managed Core jobs retain
existing cooperative cancellation; explicit noncancellable presentation is supported,
and ordinary workers gain no cancellation. Core, scheduler, recovery and services
are unchanged; independent scheduler lanes are preserved.

Deterministic evidence: 446 focused/affected tests and 17 offline real-GTK checks
passed, no skips. Coverage includes known/unknown counts, malformed progress,
noncancellable jobs, sticky one-shot cancellation, stale SID progress and retained
live callbacks, foreground retention, completion/fallback races, terminal consequences,
modal/global synchronization, keyboard focus recovery, transfers, native Flash,
SID/Game/Bulk workflows, USB backup/restore and late-publication cleanup semantics.
No full normal/optimized suites were rerun. Global Cancel has accessible name Cancel;
GTK checks exercise focus while visible and recovery when unavailable/terminal.

Physical acceptance used `./run-development` from the current modified source
worktree, with Development identity verified, and the saved C64 Founders profile
(firmware 1.1.0 / API 0.1). Initial authentication required Bruce to enter a
session-only credential through normal Device details; no credential was recorded.
Bruce assisted with file-pane navigation where desktop accessibility was incomplete.

Exactly one remote-to-local download was started: the existing
`/USB1/GAMES/NTSC & PAL/Lykia - The Lost Island/Lykia - The Lost Island.crt`
(993,232 bytes), to an empty local `/tmp/argonaut-b5-acceptance-*` directory.
Idle Files had neither permanent Cancel transfer nor contextual Cancel. During the
managed copy, the bottom presenter showed Preparing copy, Copying, then truthful
Transferred byte counts without percentages, with contextual Cancel available.
One global Cancel activation was issued after byte progress. Bruce visually
confirmed Cancelling appeared and did not revert before the terminal result.
Automated accessibility sampling did not capture that brief intermediate state;
its sticky-state physical evidence is Bruce's direct observation, supported by the
deterministic regressions, not an inferred screenshot or sampled status.

Authoritative terminal text: "0 items completed; 0 skipped; 1 unfinished. Stopped:
Operation cancelled by request." Cancel disappeared. The temporary destination
was empty, including no staging file, consistent with managed-download cleanup.
A subsequent ordinary read-only remote refresh succeeded; ordinary Connected status
returned and no stale progress/Cancel reappeared. Brief keyboard navigation caused
no observed error; no UI hang or GTK warning/error was emitted during this run.
The accessibility Cancel activation did not establish keyboard focus on that button;
focused-control disappearance remains covered by the prior offline GTK checks.
Normal application Quit exited with status 0; no Development worker/process remained.
Core.close clears session credentials; process exit removed the in-memory session.

No remote mutation, second download, stream, hardware command, or unrelated physical
qualification occurred. Production and tests were unchanged during acceptance;
only these acceptance notes and the roadmap were updated at that time. Starting cumulative scope
was 17 files, +1230/-177 against published B4
`5cb37571fa5192d71b012aa57027cc3d9459a518`; the index remains empty. No staging,
commit, push, package, tag, release or later-roadmap work occurred during acceptance.
The subsequent approved B5 publication is recorded above.

## B5 prerequisite history — now approved

The following records the prerequisite before final approval and before B5
implementation; its old review gate and permanent-button references are historical.

Compact prerequisite review found two blockers: live Cancel handlers could resolve
replacement jobs, and the admission mutex was held for the entire operation. Both
approved narrow corrections are implemented. Files/SID/Game button signal handlers
now capture the admitted job and reservation, replace their previous live binding,
and validate authority before cancellation. Bulk Import captures the same authority
for its modal route. Terminal invalidation makes retained callbacks harmless even
when their widgets survive; no fallback to the current job exists. Repeated requests
for the same active job retain existing cooperative service semantics.

The mutex now protects only in-memory reserve/bind/inspect/release transitions.
State/token retain exclusive ownership between transitions. Submission, execution,
UI callbacks and service cancellation run outside the mutex. Admission acquisition
is nonblocking; a second request refuses based on RESERVED/ACTIVE state without
queueing. Failed reservation release and active terminal release require matching
identity; active release additionally requires the matching job. A stale failure
handler cannot clear a replacement operation's busy state or status. Synchronous
submission has no normal path that invalidates its own reservation before binding.

New deterministic checks retain actual registered permanent-button and modal
callbacks, verify current cancellation still works, and prove stale/repeated handlers
leave replacement jobs RUNNING with zero cancellation calls. Short-mutex tests
inspect availability during RESERVED, ACTIVE, submission, execution and cancellation;
existing barrier/reentrant races still prove exclusive admission. CoreScheduler and
service execution/cancellation contracts remain unchanged. No presenter, button
retirement, sticky Cancelling state or Bulk Import presentation redesign was added.

Starting authority: HEAD = local origin/development =
`5cb37571fa5192d71b012aa57027cc3d9459a518`, parent
`9d0c543b7f7497428463a4890098fae6c30d937b`, subject
`Refine global navigation and session-safe machine controls`; divergence 0 0,
clean worktree/index. B4 is published; its older pre-publication text below is history.

Inspection proved that independent foreground submissions could replace Browser's
single tracked job, leaving the original running without its completion/cancel route.
Bruce approved ONE Browser-managed foreground operation at a time, with refusal
before service submission and no automatic queue. This is a Browser admission policy;
CoreScheduler's independent local-computer/device execution lanes are unchanged.

Foreground means managed jobs presented through Browser.run_file_job: Files copy,
delete, folder/rename, USB backup/restore, native Flash file operations, SID catalog
and playback jobs, Game Library catalog/scan/relink/launch, and Bulk Import execution.
Preparation and execution acquire separately; reviews hold no reservation. Existing
sequential multi-file additions continue through terminal callbacks. Bulk Import is
one scan job followed, after review, by one execution job, not concurrent children.
Ordinary Browser.run workers keep their existing mutual busy exclusion and cannot
enter during a reservation; no new cancellation is exposed for them. Recovery,
internal/background work, synchronous metadata editing and Core scheduling are unchanged.

The small ForegroundSlot uses nonblocking admission and an opaque reservation identity.
GTK owns binding/release. Browser reserves and marks busy before invoking a submission
factory, then binds its returned job. Busy/reserved attempts refuse without invoking
the factory. Submission failure/refusal releases the reservation before error handling.
Inspected service/client paths return the scheduler's job directly; no fallible UI
work remains between scheduling and returning that handle. No ambiguous post-submit
exception path was found in those launchers.

All managed launch boundaries now defer service calls, including delayed Game Library
and SID choosers, USB review/choosers, Files confirmations, SID/Game launch/relink,
Flash upload/save and Bulk Import. Completion observation is installed before feature
presentation. Cancellation retains ownership until authoritative terminal state.
Normal completion and the existing 250-ms snapshot fallback release only their own
reservation; stale completion/progress cannot clear or overwrite a newer job. Tab
cancellation passes its admitted job identity. SID and Bulk Import queued progress
check active-job identity. Existing consequence reporting and service cancellation
semantics remain intact. No new polling, queue, timeout/retry or execution policy.

Verification: **221 focused tests passed**, including **21 new admission regressions**,
plus **14 explicit/affected offline GTK checks**, no skips. Coverage includes atomic
concurrent/reentrant admission, zero second submission, submission failure/refusal,
late completion/progress/cancel, cancellation retention, missed-event fallback,
delayed SID/Game chooser acceptance, USB/SID/Game/Flash/Files confirmations,
Bulk Import refusal and actual execution, sequential additions, and independent
Core local/device execution. Development GTK checks use synthetic/local fixtures;
Python socket connections are trapped. Real chooser response signals and continued
GTK heartbeat passed. Cancel controls remain in their existing locations.

Focused modules: test_foreground_admission, test_app_lifecycle, test_ftp_mutations,
test_game_library_client, test_sid_jukebox_client, test_jobs, test_scheduler,
test_machine_safety, test_header_navigation, test_usb_backup_preferences,
test_game_library_bulk, test_sid_playback, test_game_launch, test_cancel_copy.
GTK: foreground_gtk_check plus nine affected PreferencesUI methods covering the
heartbeat, SID preparation/cursor behavior, Game launch/batch addition, and Bulk Import.
Initial fixture assumptions were updated for deferred factories; local fake FTP
sockets required sandbox permission. Final checks pass; no tests were removed.

Syntax, tracked and explicit-untracked whitespace, file modes and bounded added-line
privacy checks passed. Worktree contains only this prerequisite; index remains empty.
No physical qualification is required. No device contact, staging, commit/push,
packaging, tag/release or later-roadmap work. Streaming remains OPEN / intermittent /
instrumented. Stop for compact prerequisite re-review before starting the B5 presenter.

## B4 — bounded physical acceptance passed; publication approved, not executed

Historical B4 acceptance: the separate Reconnect/Disconnect presentation below
is evidence for this checkpoint. [Later approved UI direction](UI.md#global-controls-and-status)
removes manual header Reconnect while preserving internal reconnect, automatic
recovery, identity/session safeguards and stale-settings protections. That design
direction is not an additional implementation or acceptance claim.

**APPROVE COMMIT/PUSH — not executed.** The approved bounded physical acceptance
used this current worktree through `./run-development`, not the installed package.
Starting HEAD/local origin was `9d0c543b7f7497428463a4890098fae6c30d937b`, divergence
0 0, empty index; pending scope was 19 files (+1359/-142). The following acceptance
supersedes earlier B4 review/physical-pending stop markers without rewriting history.

Development session-only mode connected once through the normal saved connection
flow to **C64 Founders / Founder 25BE71**, firmware 1.1.0, API 0.1. The user entered
the password locally; persistence controls were hidden and storage was unchanged.
One explicit Reconnect preserved the active profile, host and verified identity,
created a new session and completed without duplicate reconnect/recovery.

Read-only Ultimate Menu loading returned 213 settings in 17 sections before
Reconnect. Afterward the stale rows, Apply and Save to Flash were disabled, with
truthful reload guidance and the Core connection valid. A deliberate read-only
reload restored fresh rows/normal eligibility. No edits, Apply or Flash save.

Header order, original blue/red 24-pixel Commodore artwork, Settings title/pages,
and keyboard traversal through all four actions passed. The user verified the
Ultimate Power hover tooltip and that the physical C64U stayed normal. Ultimate
Power exposed only Reset/Reboot; both real confirmations opened and were CANCELLED.
Zero machine-command submissions, no unexpected recovery. Machine and Quick Connect
were absent; saved connection management remained available in Device details.

Header remained usable without overlap/clipping at actual sizes 1121x850 and
1300x1000. A requested 900-pixel width was constrained by the existing full-window
minimum; smaller-width header evidence remains the prior offline GTK qualification.
Normal close exited the Development process and cleared all session credentials;
no recovery worker remained. Observation tooling/screenshots stayed outside the
repository. Production/test files were unchanged by physical acceptance.

No device configuration/storage/power mutation, stream, discovery/scan, command
execution or repeated qualification. Prior 207 focused and 16 offline GTK results
remain unchanged; suites were not rerun. Streaming remains **OPEN / intermittent /
instrumented**. Section H remains pending broader power/memory capability review.
Only this status and the roadmap were updated; no staging/publication/package work.

**Stale Flash confirmation correction implemented; pending final B4 re-review.**
Final narrow review exposed an already-open Save to Flash confirmation surviving
loss/restoration: Core's reusable facade passed the dialog identity check, while
the final callback omitted the freshness guard. `save_to_flash` now rechecks
`requires_refresh` in that callback before worker submission, refusing with reload
guidance. It preserves stale settings/drafts and the valid restored Core session;
no worker, reload, retry or replacement confirmation is started on refusal.
The existing fresh-confirmation behavior is unchanged. No separate settings
version token exists; the correction uses the established authoritative gate.

Four new offline real-GTK regressions passed: old confirmation across loss/recovery,
old confirmation across actual connected Reconnect, retained drafts, and a fresh
confirmation executing exactly once. Stale tests repeat the real dialog response
and verify zero submissions/writes. All **207 focused B4/settings/Flash tests**
and **16 explicit offline GTK checks** passed, no skips. Production amendment is
three lines in SettingsTab only; Core/scheduler/recovery and other B4 contracts
are unchanged. No broad suite rerun or device contact. Earlier evidence below
remains history. **READY FOR FINAL B4 RE-REVIEW**; physical acceptance stays
blocked until review approves this correction.

**Fresh-settings correction implemented; pending compact B4 re-review.** The
compact review found that connected Reconnect bypassed the loss callback which
previously established Ultimate Menu's stale-settings gate. Restoration displayed
reload guidance but could leave Apply and Save to Flash enabled. The existing
`requires_refresh` transition is now centralized in
`SettingsTab.require_fresh_settings()` and invoked on both loss and restoration.
It retains drafts/pending edits, disables stale rows and recalculates actions;
the restored Core session remains valid. Existing Apply/apply-reviewed/Flash
controller guards refuse stale operations. Discard followed by a fresh reload
clears the gate normally; no draft replay or automatic discard occurs. Even with
no edits, Save to Flash remains unavailable until reload.

Correction verification: four new offline real-GTK regressions exercise actual
connected Reconnect and loss/recovery, each with/without drafts, including stale
programmatic action refusal, retained edits, discard/reload and session validity.
All **159 focused tests** passed (the previous 146-test B4 set plus configuration
and settings-safety tests), followed by all **12 explicit offline GTK checks**,
with no skips. GTK traps Python socket connections. No Core/scheduler/recovery,
Reset/Reboot, credential, discovery, header layout or asset changes in this
correction. Earlier broad prerequisite evidence remains applicable and was not
rerun. No device contact. **READY FOR B4 RE-REVIEW**; physical acceptance remains
pending, and the earlier B4 review stop below is superseded by this re-review gate.

**APPROVE PREREQUISITE — B4 MAY RESUME.** Final compact re-review of the amended
Reset/Reboot prerequisite passed before B4 implementation. Its immutable target,
one-shot response before destruction/scheduling, failed-handoff disposal, privately
retained transport, atomic admission/dispatch, nonblocking GTK handoff and no-replay
contracts remain intact. Admission → device reservation has no reverse waiting
path: session transitions refuse contention. Earlier prerequisite stop markers
below record the review history and are superseded by this final-review result.
No physical qualification was required for that deterministic race correction.

B4 started at HEAD = local `origin/development` =
`9d0c543b7f7497428463a4890098fae6c30d937b`, parent
`b075bddd795b1b104dc5632477444bd85bb7ba39`, subject
`Refine Device Details connection profile layout`; divergence `0 0`, empty index,
and exactly nine pending prerequisite files (+595/-27), including its new test.

Header is now **Reconnect → Disconnect → Settings → original blue/red Commodore
C= icon**. Quick Connect's button and route are retired; two obsolete lifecycle
tests were replaced by eight explicit Reconnect routing tests. Connected or
retained-offline Reconnect invokes existing Core reconnect for the ACTIVE profile,
ignoring unrelated selection. Disconnected Reconnect uses Core connect-selected
with required saved identity binding; absent/unbound selection refuses. The GUI
shares Recovery's in-flight guard, refuses concurrent attempts, and sends results
through existing recovery/activation paths. Neither route persists credentials.
Core/session/scheduler/recovery implementations are unchanged by B4 itself.

The Settings header, dialog title, messages and related navigation guidance use
Settings; General / Device details / About and persistence semantics are unchanged.
Internal preferences APIs retain their names. Feature-specific legacy wording
outside this header/dialog scope, including Streams, was not edited.

Ultimate Power is an icon-only global button with accessible name `Ultimate Power`
and tooltip `Ultimate Power` / `Power, reset, and memory actions for the connected
C64 Ultimate.` It opens a closeable/reopenable dialog containing only Reset C64
and Reboot C64 plus the existing operational explanation. Machine contained no
other operation and its top-level tab/module/routes are retired. The reviewed
command handler moved structurally unchanged into `power_dialog.UltimatePower`;
all 22 machine-safety tests now exercise that class. Real GTK button-route tests
also prove cancellation, exactly-once dispatch, stale refusal and failed-handoff
cleanup. No expanded F1 commands; section H remains deferred.

Asset: `c64u_browser/assets/commodore-c-equals.svg`, the unchanged 454-byte Commons
`Commodore C= logo.svg` by Alien426, canvas crop by DigitalIceAge. CC BY-SA 4.0;
source/revision/license links and trademark/public-release review note are bundled
in `assets/COMMODORE-ATTRIBUTION.txt`. Original blue/red paths, no fonts, no recolor.
GTK loads it through module-relative ASSETS at a verified 24×24 allocation. Native
SVG decoding passed. Debian copies the complete asset directory; Windows/macOS
specifications include it likewise. No manifest redesign or package build.

Verification: **146 focused/affected tests passed**, including 22 machine safety,
eight Reconnect, lifecycle, Core, recovery, scheduler, API machine routes,
credential/device-details, discovery, connection layout and preferences/channel
regressions. **Eight explicit offline real-GTK checks passed**, with Python socket
connections trapped, testing widget order, accessible label assignment, SVG decode,
header keyboard traversal and non-overlap at 640/740/900 widths, existing Settings
pages, Power close/reopen, action keyboard access and actual button safety routes.
These display checks live in `tests/b4_gtk_check.py` and are invoked explicitly;
no default-suite skips were added. Two existing display-test tab indices now resolve
the Streams page by widget, avoiding a stale numeric index after Machine removal.

Commands: `PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=tests python3 -m unittest
 test_header_navigation test_machine_safety test_app_lifecycle test_recovery
 test_core test_scheduler test_drives test_connections test_connection_layout
 test_device_details test_package_credential_channel test_app_preferences`;
`PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=tests python3 -m unittest b4_gtk_check`.
The first GTK run exposed delayed destroy-signal cleanup of the Power dialog;
explicit response/close-request cleanup fixed it before the passing rerun.
The unchanged prerequisite full-suite/Offline Test Lab evidence below remains
prior evidence, not a new B4 full-suite result. B4 is presentation/wiring only.

No C64U contact. Physical acceptance remains pending: inspect header/icon and
Settings, explicitly Reconnect once and verify identity/status, open Ultimate
Power, and CANCEL both confirmations. Executing either hardware command requires
separate explicit authorization. Streaming remains **OPEN / intermittent /
instrumented**. Test Lab/Developer Mode, expanded section H and later roadmap work
are unchanged. No staging, commit, push, package, tag or release. **READY FOR B4
REVIEW**; stop before physical acceptance or publication.

## B4 prerequisite — Machine confirmation safety, pending review

**Amended after compact review — pending final re-review:** a failure before
Core execution could retain the confirmation target. The response handler now
marks itself one-shot before dialog destruction or scheduling, discards the target
on synchronous handoff errors and terminal completion, and rejects all repeated
responses. `Browser.run` now explicitly returns submission acceptance/refusal;
refusal discards authorization without recovery. Core's reviewed binding, admission,
reservation and uncertain-outcome lifecycle are unchanged.

Five new regressions cover both Reset and Reboot: actual worker-submission failure
and old-callback reuse, synchronous handoff exception, busy submission refusal,
dialog-destruction exception, and reentrant destruction/double response with an
accepted deferred worker. All five passed, then all **22 machine-safety tests**
and **48 directly related Core/scheduler/recovery/API-route/connection/layout tests**
passed without skips. Syntax and whitespace passed. Earlier full normal/optimized,
credential and Offline Test Lab results below remain prior evidence, not reruns
of this amendment. No device contact or broader B4 work. **PREREQUISITE READY FOR
FINAL RE-REVIEW**; B4 stays paused.

B4 inspection exposed a pre-existing Reset/Reboot race: confirmation retained
Core's reusable facade, so recovery could replace the intended session before
confirmation and the old dialog would dispatch through the replacement transport.
The explicitly approved prerequisite correction is implemented and deterministically
verified; broader B4 implementation remains paused pending review.

Starting authority: HEAD = local `origin/development` =
`9d0c543b7f7497428463a4890098fae6c30d937b`, parent
`b075bddd795b1b104dc5632477444bd85bb7ba39`, subject
`Refine Device Details connection profile layout`; divergence `0 0`, clean index
and worktree. That layout checkpoint is published; its older publication-pending
wording below is historical.

Confirmation now captures a frozen, single-use Core target: action, physical-device
session, profile ID, host and opaque token. Core privately retains the exact client;
no transport or credential is returned to GTK. Cancellation discards the target.
Core validates session, profile, target identity and exact client before dispatch.
A per-Core nonblocking admission gate is shared with connect, reconnect, disconnect
and connection-loss transitions, covering validation through command outcome.
The existing `CoreScheduler.inline` / `JobBinding.device` reservation serializes
machine commands with device jobs; its new opt-in busy refusal does not queue a
machine action behind existing work. Default FIFO diagnostic behavior is unchanged.
GTK only captures the target and submits worker work; it never waits on admission.

Both Reset and Reboot consume the target on admission/refusal/uncertainty. Stale
confirmation reports `Connection changed. Reset was not sent.` (or Reboot).
The unguarded machine route on the reusable facade is removed. Existing API
allowlisting and post-command recovery remain; contention is not a network loss.
Disconnect refuses contention without cancelling the recovery watch. Late command
completion cannot invalidate a newer session. No automatic command replay exists.

Verification: 109 focused/affected methods passed (machine confirmation, Core,
scheduler, recovery, API, connection/layout and R5 diagnostic reservation tests);
52 credential/device-details/channel checks passed. Normal and optimized full
suites each ran **1,253 methods: 1,217 passed, 36 unchanged display skips**.
Seventeen new machine regressions plus one recovery regression; no tests removed
and no new skips. Offline Test Lab passed **17/17**. Syntax and whitespace checks
passed. Deterministic cases cover cancellation, stale and reused sessions/bindings,
worker admission races, busy lane/recovery refusal, no redirection at dispatch,
nonblocking callbacks, and no replay after uncertain responses.

The initial sandbox full run hit 660 loopback-socket permission errors. With local
fixture sockets permitted, two R5 diagnostic observer tests exposed an optional
argument compatibility regression; preserving the original default submission call
resolved it before the passing focused and full reruns. No C64U was contacted.
No physical acceptance is needed for this prerequisite. No header, logo, Settings,
Machine-tab removal, new power command, streaming, credential or discovery change.
Streaming remains **OPEN / intermittent / instrumented**. No staging, commit,
push, package, tag or release. **PREREQUISITE READY FOR REVIEW**; resume B4 only
once this correction passes review.

## Device Details / connection-profile layout — accepted, publication pending (7 October 2026)

Starting authority: HEAD = local `origin/development` =
`b075bddd795b1b104dc5632477444bd85bb7ba39`, parent
`17ad4e2bb7acd441560a3160fbcc224d13d30536`, subject
`Stabilize Device Details credentials and discovery`; divergence `0 0`, clean
worktree and empty index. That credential/discovery checkpoint is published;
its older pre-publication wording below is historical. Its contracts stay intact.

The current selector contains only saved Core profiles (ID/name), not a mixture
of machines and discovery candidates. Selection copies that profile into the
form and reconstructs exact-bound credential state. Discovery has a separate
address/port result list; selection starts an unsaved form, without binding an
advertised device ID or automatically saving. Existing profile semantics remain:
rename/metadata edits retain ID; host/port changes follow Core's new-ID rule;
New clears the editor; Delete removes the selected profile through the same Core
path and disconnects it if active. No persistence or confirmation policy changed.

Layout now reads identity/details → credentials → status/errors → Network
Discovery → Saved Network Connections/profile actions → separate Test/Connect.
The saved selector moved from the top to the bottom; it is labeled Connection.
New / Save Profile / Delete Profile share one group, with Test / Connect separate.
Read-only Saved device ID describes the existing binding, not live verification.
Saved, new and discovered-unsaved editing states are explicit. Ethernet/Wi-Fi
remain separate network profiles for a physical C64 Ultimate. Quick Connect is
owned by the global header in gui.py; its planned removal stays with header cleanup.

Validation: **117 focused tests passed** (109 preserved plus eight layout/controller
regressions). Real GTK offline construction, rendered-layout inspection and keyboard
traversal passed in Installed, Development and Portable modes with synthetic profiles,
fake stores and mocked network enumeration. Password Enter still invokes Connect;
no persistence action is a window default. The initial new-test run exposed a fixture
method-binding error; it was corrected before the passing run. Broad suites were
not rerun: production edits are widget construction and presentation-state labels.
Authentication/persistence/discovery execution bodies and existing tests are unchanged.

Small user-authorized physical/UI acceptance subsequently passed through the current
worktree's `./run-development`, build `b075bddd795b-modified`, using the existing
Development configuration and Founder profile. The installed Debian package was
not used or rebuilt. Starting acceptance inventory was exactly the reviewed four
files, +344/-44; index empty, authority and divergence unchanged.

Acceptance observations:

- At normal 740×680 Device Details size, identity/details → credentials → safe
  status → discovery → saved connections → Test/Connect remained clearly grouped.
  Vertical scrolling is required; this is a long form, with no overlap or broken
  grouping observed. Saved Network Connections / Connection and the separate
  profile-action and connection-action groups were clear.
- Founder `.69` populated the saved name, endpoint and stored ID `25BE71`, with
  `Editing saved connection: C64 Founders`. New showed the unsaved state; returning
  to the existing profile left the preferences file byte-for-byte unchanged.
  No Save Profile, Delete Profile or new-profile persistence was exercised.
- The exact Development session-only text was visible; Remember/Forget remained
  hidden and disabled. The user entered the valid password locally; no secret
  text was printed or saved in acceptance artifacts.
- Real GTK forward-Tab traversal reached name, host, ports, identity/metadata,
  model controls, Password, status, Discover, subnet/Scan Subnet, discovery area,
  saved selector, New/Save/Delete, automatic-connect, Test and Connect in visual
  order. Read-only/selectable and composite-widget focus stops also occurred;
  no focus trap or unexpected jump back to an upper control was observed.
- One PasswordEntry activation (the Enter action) invoked Connect. The normal
  Core path verified Founder `25BE71`, hostname `C64-Ultimate-2B02C3`, firmware
  `1.1.0`, API `0.1`. Status explicitly said `Connected · Authenticated. Connection
  profile updated; password storage unchanged.` A separate Test ran once and
  succeeded. No second Connect was performed.
- Discover ran once, remained responsive and completed with `2 network connections
  found`: verified Beige `.70:80` / `25EA78`; password-required Founder `.69:80`
  advertisement. Saved selection, form name/host and typed input remained intact;
  results stayed separate from saved profiles. No Scan Subnet invocation occurred.
- Device Details was rendered and inspected at 640×600, 740×680 and 900×850 while
  the main app was also resized smaller/larger. Labels/results wrapped readably,
  buttons did not overlap, no horizontal clipping was seen, and saved connections
  and Test/Connect remained reachable. Normal size was restored before closing.
- Normal close cleared the session dictionary; no Development GUI/discovery
  worker remained. Credential backend method counters stayed at zero. The external
  observer attempted one snapshot after the dialog was destroyed; that observer-only
  error did not affect normal app exit (exit 0) or cleanup verification.

This was automated inspection of the real desktop GTK workflow with user-entered
credentials; focus traversal and PasswordEntry activation used GTK's own APIs.
No device configuration/storage/power changes, stream, subnet scan, repeated 403
or credential-state qualification, or broad test rerun occurred. Screenshots and
observer data stayed outside the repository. Production/test file hashes remained
unchanged throughout acceptance; only these current-state/roadmap notes were updated.

**APPROVE COMMIT/PUSH — not executed.** Index remains empty. No staging, commit,
push, package, tag, release or next-roadmap work. Streaming remains
**OPEN / intermittent / instrumented**. Historical R4–R6/FTP records are untouched.

## Device Details stabilization — publication gate passed (7 October 2026)

Credential UX and Discover / Scan Subnet are implemented against published
`17ad4e2bb7acd441560a3160fbcc224d13d30536`, preserving the pending roadmap.
Test/Connect never persist passwords; Save Profile owns the Remember decision,
including removing the exact-profile stored password when unchecked. Fixed saved
indication uses a boolean existence boundary, including the explicitly approved
Windows opaque-buffer exception. UNKNOWN blocks Save before persistence; deliberate
retry preserves edits without replaying Save. Development and Portable are session-only.

Compact re-review passed; all 109 focused tests passed again. Earlier broad suites
remain historical evidence, not rerun results. User-authorized `./run-development`
physical acceptance passed with existing profiles: Founder typed-password Test,
Connect, one visible HTTP 403 rejection, restored valid authentication, and clean
session clearing across normal close/restart. Development labels and hidden/disabled
persistence controls were verified, with no credential-store calls.

One Discover found two network connections. One `192.168.68.0/24` scan within the
host's actual connected `/22` completed with 254-host progress to 100%, finding
Beige. Password-protected Founder was retained by Discover's Ident advertisement
but excluded by the existing credential-free subnet verification policy. Invalid
input started no scan; GTK remained responsive. No device mutations or lingering
acceptance processes. See [detailed evidence and limitations](DEVICE-DETAILS-STABILIZATION.md).

Installed native Secret Service/macOS/Windows store acceptance remains later
packaging/release work. The installed Debian package was not rebuilt or replaced;
this qualifies the current source worktree using supported Development semantics.
Streaming P0 remains **OPEN / intermittent / instrumented**, untouched.
**APPROVE COMMIT/PUSH — not executed.** Index empty; no staging, commit, push,
package, tag, release or next-roadmap work. Include the reviewed pending roadmap
consolidation with its narrow current-state updates in the same coherent commit.
Earlier documentation-only statements below record the preceding consolidation.

## Roadmap consolidation — documentation only, pending review

[ARGONAUT-ROADMAP.md](ARGONAUT-ROADMAP.md) consolidates the current product
priorities, settled walkthrough decisions, deferred scope, and open investigations.
It supersedes older next-work sequencing, not historical qualification evidence.
No roadmap implementation or item #1 diagnosis has begun in this pass.

Verified consolidation baseline: HEAD = local `origin/development` =
`17ad4e2bb7acd441560a3160fbcc224d13d30536`, parent
`f9457acd3bcef4269d9d98e95ef3c6dc33f90ff1`, subject
`Close FTP ownership compatibility paths`; divergence `0 0`, initially clean.
FTP ownership closure is published and complete; earlier uncommitted/review
wording below is historical. Do not reopen ownership work without evidence.
Per the current handoff, local Debian `argonaut-c64u-development` `1.10~dev1`
was built from that exact commit for walkthrough; ignored packaging output stays
out of Git. No public 1.10 release/tag yet. Stop for Bruce/ChatGPT roadmap review.

## Authority and workspace

This document records accepted development state and checkpoint-specific evidence.
GitHub Project **Argonaut Development** owns live priority, status, ordering and
scheduling; this document does not select next work. The strategic roadmap owns
stable scope, dependencies and release gates.
[C64U-FTP.md](C64U-FTP.md) and [SERVER-FIRST.md](SERVER-FIRST.md) provide detailed
subsystem and Core architecture/contracts. Older roadmap/pass documents,
including NEXT-PASS.md, remain useful context, but sequencing demonstrably
superseded by completed development and release history does not override the
current state recorded here.

- Stable 1.9 is released as `v1.9`. Its release artifacts are immutable.
- `main` and `v1.9` are not the 1.10 development workspace. Current 1.10 work
  belongs on `development`.
- Verified post-R5 development authority:
  `dab627979b9d3bb085c955c6e3bea8cdaff8b338`
  (`Implement R5 Core-owned headless reads`), parent
  `8ac1b24cb70f996b877b3eef81fd1c5817748bff`. R5 is accepted, committed and pushed.
  On 4 October 2026, HEAD and local `origin/development` matched with divergence
  `0 0` and a clean worktree before the R6 documentation-only design pass.
  R2–R5 physical acceptance evidence remains recorded below and in their docs.
- Argonaut 1.10 direction: **C64U Network Foundation**.

## Completed FTP work

**Slice 1 — dedicated compatibility layer:** `C64UFtpClient` provides typed
capabilities/errors and session lifecycle, IPv4/classic PASV, explicit binary
behavior, FEAT negotiation, bounded byte-oriented MLSD and controlled LIST
fallback. A real socket-level fake C64U FTP server exercises the protocol.
Transport objects and credentials do not escape to clients.

**Slice 2 — read-only production migration and physical acceptance complete:**
ordinary listings, raw/octet-preserving identity listings and bounded remote
reads use the new client. Full-volume fingerprint traversal reuses one
operation-scoped lease. At that checkpoint, mutation/write paths and remaining
streaming downloads retained their legacy implementation. The Development
package self-test now enforces channel-specific credential behavior; credential
implementations are unchanged.

Slice 2 automated baseline: normal and optimized suites each ran 791 tests
with 36 opt-in display skips; 78 focused FTP/adapter/credential tests passed.
See C64U-FTP.md for migration boundaries and detailed acceptance evidence.

## Architectural decisions to preserve

- Use specialized protocol clients, not a generic `C64UNetworkClient`.
- Core owns physical-device identity and connection-session binding. An FTP
  session is not a Core connection epoch; opening a lease must not regenerate it.
- Prefer negotiated and observed/verified capabilities over firmware-version
  assumptions. Advertisement alone is not verification.
- Use IPv4/classic PASV with no EPSV dependency. Prefer MLSD; permit only the
  narrowly defined LIST fallback.
- Preserve raw filename octets independently from display text.
- Default to one operation-scoped FTP lease per device, no idle FTP pool.
  Nested helpers reuse the existing lease; do not retain it across user review.
- Never automatically replay an uncertain mutation.
- Transport completion is distinct from higher-level content integrity,
  conflict/replacement policy and destructive authorization.
- Keep device rules, credentials, scheduling and safety in headless Core;
  user interfaces remain clients.

## Physical FTP acceptance

Both devices passed on their currently installed firmware; no firmware changes
were required. FEAT, MLSD, PASV, SIZE and RETR were verified without LIST fallback.

| Device | Address | Physical ID | Firmware | API | Accepted evidence |
|---|---|---|---|---|---|
| Beige C64 Ultimate | `192.168.68.70` | `25EA78` | `1.1.0s2` | `0.1` | GUI/root/PWD/USB1/USB2 browsing; deterministic full USB1 fingerprint; SID catalog validation and repeated 8,952-byte reads; cancellation/reconnect |
| Founder's Edition C64 Ultimate | `192.168.68.69` | `25BE71` | `1.1.0` | `0.1` | Root, USB1 and SD browsing; `/SD/test.txt`; repeated SIZE → RETR → SIZE and exact four-byte reads |

Beige full USB1 scans used **34 directory listings through one control
connection, one authentication and one FEAT negotiation**. Repeated digest:

`40922faa550ffb0beab47992263af1167d015db10512cbfd5a5bae1792b899f5`

Elapsed times were approximately **10.992 s / 10.943 s**. Cancellation after
five directory listings, fresh reconnect and post-cancel root browsing passed.
No relevant FTP behavioral difference or compatibility quirk was observed on
the Founder's Edition; the firmware strings do not establish materially
different FTP implementations.

## Known observations and planned improvements

- An advertised storage root may lack accessible media; startup-root selection
  can therefore receive FTP 550. The external acceptance probe's assumption that
  connecting with `/` would remain there was corrected separately. Acceptance
  used the corrected probe; production initial-folder behavior is unchanged.
- No Stable 1.9 physical fingerprint timing benchmark exists. Do not claim a
  measured wall-clock speedup. Reduced connection churn is physically proven by
  the complete 34-directory traversal using a single session.
- Cancellation during blocking I/O can remain bounded by the socket timeout.
- Improved Reset/Reboot recovery UX remains future work.
- Historical plan: Quick Connect → Reconnect; B4 later recorded its bounded
  acceptance. [Later UI direction](UI.md#global-controls-and-status) removes manual
  header Reconnect while retaining internal reconnect and automatic recovery.
  This direction does not establish implementation or new acceptance.
- A System/Light/Dark theme preference is planned.

## Slice 3A — accepted, committed and pushed

Slice 3A was physically accepted on both C64Us and committed/pushed to
`development` as `0f5b77f88f4fac6bddac0fa5e3cc2f5929ab544a`, with parent
`4f7a86745239e60b3c6f4e2287d94af8b3c00508`. Authorized read-only physical
checks passed on 27 September 2026; final review and the approved commit/push
are complete.

Core-bound streaming downloads and USB content hashing now use the managed FTP
client. Their SIZE → RETR → SIZE observations preserve exact counts and received
hashes, including zero-byte files. Downloads retain local staging, flush/fsync,
no-replace publication and failure/cancellation cleanup. USB backup retains its
preview read, execution download, local reread and independent remote reread;
the execution listing and two remote reads share one per-file lease. Preview
and execution remain separate lifetimes.

The private operation lifetime is shared by nested read helpers: fixed Core
binding, lazy acquisition, outermost release and operation-owned cancellation.
Structured transport outcome/count evidence survives translation. Binding and
recovery checks remain independent of cooperative cancellation. Context exit
does not itself check cancellation. A failed lease cannot implicitly reconnect;
the existing preferred-directory fallback explicitly ends its read attempt.
Bounded reads and full-volume fingerprints preserve their existing contracts.

3A automated verification: **139 focused tests passed**; complete normal and
optimized suites each ran **806 tests with 36 opt-in display skips**, no failures.
The increase over the accepted 791-test baseline is 15 new integration tests;
no existing tests were removed and the skip count is unchanged.

Physical 3A coverage: normal Core file-copy download, nested streaming download
and independent USB hash, selected-file backup preview/execution, local reread
verification, idle Core reconnect and rejection of the old binding before wire
access. Beige `25EA78` (`192.168.68.70`, firmware `1.1.0s2`) used the existing
8,952-byte `/USB1/sid/arcademem.sid`; Founder's `25BE71` (`192.168.68.69`, firmware
`1.1.0`) used the existing four-byte `/SD/test.txt`. Both retain API `0.1`.

Nested listing/download/hash and each backup file's execution verification used
one FTP session, one authentication and one FEAT. Preview and execution retained
separate observations; no active leases remained after measured operations.
Hashes matched the existing Slice 2 file evidence and local backup manifests.
No zero-byte file existed in the inspected source directories; none was created.
No remote mutation, active-transfer interruption or production code change was
performed during acceptance. See C64U-FTP.md for counts, hashes and limitations.

## Slice 3B — accepted, committed and pushed

Slice 3B was physically accepted on both C64Us and committed/pushed to
`development` as `fd0e205deece43865293d2a61d64bdc3834b3c05`, with parent
`0f5b77f88f4fac6bddac0fa5e3cc2f5929ab544a`. Authorized physical checks passed
on 27 September 2026, including automated actual-display GTK rename
qualification. Final acceptance review and the approved commit/push are complete.

Managed RNFR/RNTO, MKD, DELE and RMD retain structured mutation certainty,
submission evidence, actual reply codes and acknowledged prior steps. No result
authorizes replay. Remote rename now enters a dedicated FileService device job.
Standalone FileService folder creation and reviewed remote deletion explicitly
use the same private operation owner as reads; nested validation listings reuse
one lease. Deletion preview and execution remain separate operations.

Cooperative cancellation is deferred through each submitted mutation's reply,
through RNFR/RNTO as one serialized pair, and across both case-only rename pairs.
Binding/recovery and transport failures remain effective. Case verification
restores cancellation and retains both completed steps if verification stops.
Reviewed deletion records only acknowledged removals, the stopped target and
its mutation evidence, and unattempted reviewed items. Existing review, expiry,
session, revalidation, ordering, bounds and root protections remain in force.

After the approved GUI session-guard correction, deterministic verification is
**7 GUI/routing tests and 223 focused tests passed**. Complete normal and
optimized suites each ran **849 tests, 36 opt-in display skips, no failures**.
The original 38 mutation tests plus five GUI regressions add 43 tests to the
accepted 806-test / 36-skip baseline. The existing in-memory USB partial
cleanup test now supplies the managed cleanup seam; socket coverage verifies
real managed partial cleanup. No prior test was removed.

Physical results: beige `192.168.68.70` / `25EA78`, firmware `1.1.0s2`, and
Founder's `192.168.68.69` / `25BE71`, firmware `1.1.0`, both API `0.1`, passed
managed standalone MKD, ordinary and case-only file/directory rename, content
readback, and reviewed DELE/RMD. Unique disposable trees under beige `/USB2`
and Founder's `/SD` were emptied and removed through reviewed deletion only.

Each managed mutation operation used one session, one authentication and one
FEAT, including both case-only rename pairs and nested validation. Leases were
released and connection epochs stayed unchanged within each phase. The real GTK
prompt, busy controls, completion and refreshed name were exercised by an
external driver on display `:0`; this is automated GUI qualification, not human
visual sign-off. The stale-session GUI race remains deterministically covered;
no active mutation was interrupted and no uncertain-outcome fault was induced.
Production/test source hashes were unchanged throughout qualification. Details,
hashes, disposable paths and external probe limitations are in C64U-FTP.md.

## Slice 3C — accepted, committed and pushed

The approved 3C implementation is based on accepted 3B commit
`fd0e205deece43865293d2a61d64bdc3834b3c05`. It migrates normal FileService
Core-host → C64U file additions, including folder-plan files, and USB restore
addition files. Explicit routing leaves legacy `upload()` consumers unchanged.
Authorized physical 3C checks passed on both devices on 27 September 2026.
Final acceptance review passed; 3C was committed and pushed as
`6a09af5b8559df73d83e12db3eeeeba3d8106a1a`, with parent
`fd0e205deece43865293d2a61d64bdc3834b3c05`. No package or release was created.

Each file's plan validation and preflight listings, STOR, independent bounded
RETR/hash, SIZE, destination recheck and publication rename reuse one managed
operation lease. Files do not share a batch-wide lease. Publication uses 3B
RNFR/RNTO; no post-publication read or cancellation check is added.

The source is opened once and sized with fstat on the transferred descriptor.
Short/overlong sources fail; same-length rewrites remain outside the guarantee.
No source locking, snapshot, second source open or mtime/inode stability check
is introduced. Verification RETR is bounded by the sent count and rejects an
excess block before accepting it. Its order remains RETR/hash → SIZE.

Structured results retain STOR submission/replies/count/length evidence,
verification states and publication evidence. A lost RNTO reply yields
location-unknown evidence with both possible paths, without a staging-only
cleanup shortcut. Acknowledged publication remains completed despite late
cancellation. Staging candidates still require fresh, session-bound reviewed
deletion; they are not proof of existence or exclusive ownership. No automatic
retry, rollback or remote cleanup is introduced.

After the pre-physical evidence correction, **234 focused tests passed**; normal
and optimized suites each ran **883 tests with 36 opt-in display skips, no
failures**. This is the accepted 849-test baseline plus 34 new tests (29 initial
3C tests and five correction regressions); no existing tests were removed.
Pre-STOR setup failures now retain STOR not-started evidence separately from
the sanitized setup failure, including its phase and reply code.
Details are recorded in C64U-FTP.md. Implementation/pre-physical review and
the evidence correction were approved before physical qualification.

Both devices passed zero-byte and 1,076-byte known-content FileService uploads,
independent published-file readback, case-insensitive collision refusal, and a
genuine USB backup/restore addition with verified manifest and result accounting.
Beige `25EA78` used `/USB2` (firmware `1.1.0s2`); Founder's `25BE71` used `/SD`
(firmware `1.1.0`); both reported API `0.1`. Each normal upload and each restore
file upload used one session/authentication/FEAT across preflight, STOR, RETR,
SIZE, recheck and publication. All measured operations released their leases
and preserved the Core epoch. Independently inspected disposable trees were
removed through accepted reviewed deletion and verified absent.

Physical cancellation/partial cleanup was intentionally not attempted: no safe
controlled timing boundary was available. Fault injection and uncertain outcomes
remain qualified by deterministic fixtures. Production/test source hashes were
unchanged during qualification; only this document and C64U-FTP.md were updated.
C64U-FTP.md records exact paths, hashes, external evidence and limitations.

At the 3C checkpoint, replacement, composites, Flash, CLI and AI provisioning
remained deferred. The implemented 3D boundary and remaining exceptions follow.

## Slice 3D — accepted, committed and pushed

The approved 3D implementation is based on the accepted 3C commit above.
`managed_replacement.replace_managed` is selected explicitly for FileService
reviewed local-source and remote-source replacements with a C64U destination,
and USB restore replacement steps. Legacy `replace_file()` is unchanged; AI
upgrade and local-destination replacement do not silently migrate.

Each replacement owns one managed lifetime across execution validation, staging
MKD, original observation, staged copy, signature revalidation, independent
original observation, backup inspection and protected exchange/cleanup. Nested
listings, 3A reads/downloads, 3C uploads and 3B mutations reuse its fixed-binding
lease. A failed operation cannot reconnect, replay, reset as a read fallback or
continue cleanup. Preview and subsequent failure inspection are separate operations.

Both original observations now use exact SIZE → RETR/hash → SIZE. This approved
change rejects unavailable/malformed/changing SIZE and short/overlong reads.
Generic remote review still contains name/size only; these two execution reads
provide neither a review-time hash nor a source snapshot or atomic exchange.
USB restore retains content-bound comparison only where its existing equal-size
classification hashes the destination; different-size classification remains
size-based. Independent observations are never replaced with cached hashes.

Local sources use managed upload into the unique staging directory. Remote
sources first use managed download into a private local temporary directory,
then managed upload; local temporary cleanup runs on all exits. The nested
upload's published state means publication inside staging, not final replacement.

After backup-name inspection, a final binding/cooperative-cancellation check
precedes the protected original→backup, staged→final, DELE backup, RMD staging
sequence. Cooperative cancellation alone is deferred across that finite sequence.
There is no exit cancellation check or automatic rollback. Completed replacements
remain completed; pending cancellation takes effect before the next item.
Binding/recovery/transport failures and unrelated exceptions still stop work.

Ordered replacement evidence is carried separately in copy/restore results:
staging MKD/upload, original observations/signatures, each exchange/cleanup
mutation, acknowledged prefix, uncertain paths and publication versus cleanup
status. Publication-completed/cleanup-failed is explicitly reported, even though
whole-workflow accounting leaves that item unfinished. Replacement evidence never
authorizes cleanup and does not become an ordinary PartialUpload shortcut.
Later inspection and explicitly selected reviewed deletion require new operations.

The pre-physical corrections preserve normalized remote/cancellation evidence
before local temporary cleanup. A cleanup error is recorded separately with a
sanitized category; acknowledged remote success remains success in the remote
state even when local cleanup fails. Core-formatted inspection summaries now
reach copy and USB reports, including cancelled copy jobs with replacement
evidence. They identify relevant paths and uncertainty without granting replay,
rollback or cleanup authorization. Ordinary PartialUpload behavior is unchanged.

After the pre-physical corrections, **8 targeted and 266 focused tests passed**.
Complete normal and optimized suites each ran **939 tests with 36 opt-in display
skips, no failures** (931 reviewed tests + 8 correction regressions; equivalently
883 accepted tests + 48 replacement tests + 8 corrections; no removals/skip changes).
The separately authorized physical pass passed on both C64Us on 27 September
2026, with 65 recorded checks per device. Beige `25EA78` (`192.168.68.70`,
firmware `1.1.0s2`, API `0.1`) used a unique disposable tree under `/USB2`;
Founder’s `25BE71` (`192.168.68.69`, firmware `1.1.0`, API `0.1`) used `/SD`.
Reviewed local-source and remote-source replacement and genuine USB backup/restore
replacement passed with independent 640-byte SHA-256 readbacks. Remote source
and sentinel were preserved; backup/staging artifacts and local temporary data
were removed. Each replacement reused one FTP session, one USER and one FEAT;
leases released and Core epochs stayed stable. Final reviewed deletion removed
each disposable tree and absence was independently verified. Cancellation and
fault injection were intentionally omitted. Source/test hashes are unchanged
from the reviewed implementation; the deterministic baseline remains 939/36.
See C64U-FTP.md for exact paths, hashes, evidence and physical-test limitations.
No commit, push, package or release was performed.

**At the 3D checkpoint, deferred:** Flash; CLI fresh-folder uploads;
AI installation/upgrade/provisioning; general compatibility/raw-FTP retirement
and final ownership audit. R1 has since migrated remote-to-remote nonreplacement
additions and general folder-plan directory creation; R2 has migrated CLI
fresh-folder uploads, as recorded below.
Local-destination replacement retains its existing behavior. Slice 3 as a whole
is not complete. Slice 3D is accepted, physically qualified, committed and
pushed at `8315985317086e52460c981a8135bffb359da958`.

## Later Network Foundation boundaries

Likely specialized boundaries are `C64URestClient`, `C64UStreamService`, a DMA
client where justified, and the existing Ident discovery capability. Shared
concepts may include identity, connection epoch, capabilities, credentials,
recovery, cancellation and structured diagnostics. Protocol-specific behavior
and consequence-specific safety remain explicit.
## Current checkpoint

R1 — Managed Folder Composites is implemented and physically qualified on both
C64 Ultimates. The authoritative contract and detailed physical acceptance
record are in
[R1-MANAGED-FOLDER-COMPOSITES.md](R1-MANAGED-FOLDER-COMPOSITES.md).

R1 migrates remote folder-plan MKD and same-device remote-to-remote
nonreplacement additions while preserving the accepted 3C addition and 3D
replacement boundaries. Implementation review added truthful pre-validation
`setup` evidence and explicit ancestor-change and genuine USB restore
missing-directory coverage.

Authorized physical qualification passed on 29 September 2026. Beige `25EA78`
used `/USB2`; Founder's `25BE71` used `/SD`. Both devices passed managed nested
directory creation, normal and zero-byte same-device remote-to-remote additions,
source preservation, independent destination verification, genuine backup and
missing-directory restore, stable Core epoch, zero remaining leases, reviewed
cleanup and independent absence verification.

Immediately after physical qualification, the focused R1 suite passed **20/20**,
the USB backup/restore regression suite passed **19/19**, and the FTP regression
family passed **186/186**. `git diff --check` was clean.

R1 is committed and pushed at
`d0e605ebdc29cca15558d7fb6c5bf2dcfc6690bc`.

R2 — Managed CLI Fresh-Folder Upload is implemented and physically qualified
on both C64 Ultimates as of 3 October 2026. The approved contract, implementation
boundary, deterministic evidence and physical acceptance record are in
[R2-MANAGED-CLI-FRESH-FOLDER.md](R2-MANAGED-CLI-FRESH-FOLDER.md).
Only production CLI put-new now uses saved bound profile authority and the
Core/FileService fresh-folder composite. Legacy read CLI, compatibility
upload_new_folder, Flash and AI routes remain unchanged. The opt-in nonempty
source descriptor guard preserves default 3C zero-byte support.

Final pre-physical deterministic verification passed **66 focused R2 methods**,
**276 affected regression methods**, and **17 offline Test Lab checks**. Normal
and optimized full suites each ran **1025 methods: 989 passed, 36 existing opt-in
display skips, zero failures**. No existing test was removed or renamed and
`git diff --check` passed.

Authorized physical qualification then passed independently on Beige `25EA78`
using `/USB2` and Founder's `25BE71` using `/SD` through the actual CLI put-new
path and saved identity-bound profiles. Independent readback verified the exact
byte counts and SHA-256 hashes, no staging artifacts remained, Core epochs stayed
stable, and active leases returned to zero. Reviewed cleanup removed exactly each
disposable acceptance tree and fresh-session listings independently verified
absence.

R2 is complete, committed and pushed at
`13bbc8a85d02cf75b1e58efde4e20b35d575e0df`. Pre-commit language in the R2
append-only design/acceptance record describes historical stages, not its
current status.

The post-R2 ownership assessment found four live raw-FTP consumer groups:
legacy CLI `ls`/`browse`/`get`, headless Test Lab `hardware.storage`, native Flash
writes, and AI installation/upgrade. CLI `info` remains an unmanaged REST read,
not a raw-FTP consumer. Their ownership is unchanged by R3.

**R3 — Compatibility Retirement is complete, committed and pushed.**
See [R3-COMPATIBILITY-RETIREMENT.md](R3-COMPATIBILITY-RETIREMENT.md) for the
approved contract, static audit and deterministic evidence. Removed
`transfers.upload_new_folder`, `_upload_new_folder`, `ConnectionDialog.credential`,
`file_copy.conflicts` and `CoreDeviceOperations.info`; renamed the Core resolver
to private `_credential_for` with unchanged signature/body and exactly four
internal callers. Only the explicitly commented saved-report diagnostic label
retains the old fresh-folder name in application source.

The four unreachable raw read fallbacks and folder-copy compatibility closure
remain deferred. The four live raw consumer groups listed above remain unchanged.
Physical qualification is not required because no live transfer workflow changed;
no C64U was contacted. R3 was committed and pushed as
`a081b01c4a62198b35b88199c4c8e48f9c535f90`; no package or release was created.

R3 deterministic acceptance: **162 focused methods** (including all 66 R2),
**257 FTP/USB regression methods**, and **17/17 offline checks** passed.
Normal and optimized suites each ran **1032 methods: 996 passed, 36 existing
opt-in display skips, zero failures/errors**. Three obsolete helper-only methods
were removed and ten added; useful assertions were re-homed or strengthened.
`git diff --check` passed. Earlier final-review/uncommitted wording in the R3
record describes historical stages, not current status.

## R4 — accepted, committed and pushed

The following qualification record preserves the pre-commit evidence; the
post-R4 authority above supersedes its former final-review stop.

[R4 — Managed C64 AI Installation](R4-MANAGED-C64-AI-INSTALL.md) now routes AI
file work through a single-use Core capability and the captured device's scheduler
lane. Exact-current verification uses full bytes at execution. Missing files use
3C; recognized same-config ai.1 uses 3D with full-byte predicates at both original
observations. Generic 3D defaults remain unchanged.

Private pending configuration precedes file work; publication, pairing, service
activation and health enablement require trustworthy file evidence and matching
configuration/session immediately before each new consequential command and the
active-config publication. File success and bridge failure remain separate, with
safe bridge command outcomes. Eligible retained pending configuration is reviewed
and reused before token generation; ambiguous/stale/context-mismatched candidates
stop safely. Every explicit re-entry has fresh Core binding/classification.
Successful verified commit consumes the private pending copy. Pre-submission
errors have safe phase categories and no private exception text/chains. Neither
remote rollback nor automatic replay is introduced. The accepted final-observation-to-rename external-writer window remains.

Corrected deterministic R4 evidence: 160 focused methods, 257 FTP/USB regressions,
normal and optimized suites each 1093 methods (1057 passed, 36 existing display
skips), and 17/17 offline checks. This pass adds 17 methods and renames two to
accurately describe session-field invalidation and mutation-before-reply
cancellation; no methods were retired and no skips added. Total additions since
R3 are 61. Historical implementation and review evidence remains in the R4
record, including failed iterations and exact commands. Static ownership/privacy
and whitespace checks pass, including untracked files.

`CoreDeviceOperations.open_ftp` is retained: automatic approval review rejected
its conditional removal because the production `transfers.connect` dynamic call
remains. AI has no raw/facade transport route. This leaves the conditional
retirement proof for review, without expanding into other consumers. Flash,
legacy CLI, headless Test Lab and broader ownership closure remain deferred.
Authorized controlled physical qualification passed on 4 October 2026: Beige
`25EA78` under `/USB2`, then Founder `25BE71` under `/SD`. Both passed actual Core
missing installation, exact-current no-op with zero mutation commands, synthetic
ai.1 upgrade with both authoritative full-byte matches, foreign/directory
refusals, independent byte/hash verification, stable session/epoch, zero leases,
exact reviewed cleanup and fresh absence verification. No staging/backup residue
remained. See the R4 physical record for exact roots, identities and hashes.
Only disposable files and synthetic private configuration were used; deployed
client, production bridge configuration, pairing/services/health and launch
were untouched. No commit, push, branch/worktree, package or release was performed.
The final review and subsequent R4 commit/push are complete (authority above).

## R5 — Core-owned headless reads: accepted, committed and pushed

[R5 implementation record](R5-CORE-OWNED-HEADLESS-READS.md) records the approved
saved-bound-profile CLI ls/get migration, retirement of browse, REST-only info,
and managed headless Test Lab storage. Core now supports optional initial browsing
without changing default GUI connection behavior. Identity establishes the session;
storage performs the first FTP read. Directly obsolete raw listing/download and
`Profile.client()` are retired; Flash and broader compatibility remain deferred.

Starting implementation RU baseline: **55% remaining**. Deterministic verification:
normal and optimized suites each **1,123 methods = 1,087 pass + 36 existing skips**;
104 focused tests, 120 affected regressions, and 17 Offline Test Lab checks passed.
R5 adds 30 methods to the R4 baseline, with no new skips. See the R5 record for
commands, corrected iterations, ownership proof and complete changed-file inventory.

**Read-only physically qualified on Beige and Founder on 4 October 2026;
subsequently accepted, committed and pushed at the authority above.** Actual bound-profile CLI ls/get
and all four headless hardware checks passed on both devices. Separate local
readbacks matched historical sizes/hashes (8,952 and 4 bytes), followed by local
cleanup. No initial FTP browse, stable per-run sessions, zero terminal leases
and successful shutdown were observed. No remote writes occurred; evidence is
send-boundary diagnostics, not packet capture. See the R5 physical record for
exact profiles, paths, hashes and observer limitations. The R5 document's older
final-review/unpublished wording records the pre-publication checkpoint; the
verified R5 authority above supersedes it. Flash and Network Foundation remain
incomplete.

## R6 — Managed Flash publication: published

[R6 design, historical stop and resumed evidence](R6-MANAGED-FLASH-PUBLICATION.md)
records the original approved design, the stopped partial implementation and the
explicitly authorized resumption at user-supplied RU baseline 41% remaining.
The original stop history is preserved: a 16-byte CRT slice was compared against
a 17-byte literal, rejecting every CRT. Review authorized only correction to the
exact 16-byte space-padded signature. All other Flash validation rules remain.
The independent directory-race fixture now models CWD plus argument-free MLSD.

Both source workflows now use private bounded immutable snapshots and one managed
Flash publisher, including optional known-directory MKD, exact-length STOR,
independent readback/hash/SIZE and destination recheck before managed rename.
Structured consequences survive job cancellation/failure and GUI rendering;
queued refusal releases consumed snapshot bytes. The raw Flash publisher is
retired. Shared/deferred compatibility and generic 3C behavior remain unchanged.

Deterministic verification passed: 56 focused methods; 274 affected regressions;
normal and optimized suites each 1,153 methods / 1,117 passed +36 existing skips;
Offline Test Lab 17 checks. Thirty added methods, none removed/renamed, no new
skips. R6 records the sandbox socket failures, original stopped iteration and
later obsolete raw-Flash ownership assertion correction, with passing reruns.
Ownership/policy, bounded privacy and tracked/untracked whitespace checks passed.

R6 is **physically qualified, accepted, committed and published** at
`f9457acd3bcef4269d9d98e95ef3c6dc33f90ff1`, parent R5
`dab627979b9d3bb085c955c6e3bea8cdaff8b338`, subject
`Implement R6 managed Flash publication`. The final-closure starting inspection
verified HEAD = local `origin/development`, divergence `0 0`, clean worktree.
The exact-path cleanup prerequisite added 18 tests after the 1,153-test run above:
published R6 contains 1,171 discovered test methods (1,135 plus 36 display skips).
Its focused/affected verification passed 293/293 tests. Older unpublished wording
in the R6 checkpoint record describes history, superseded by this authority.

Controlled physical qualification passed on 4 October 2026, Beige fully finished
before Founder. Saved bound Development profiles reported Beige `25EA78` at
`192.168.68.70` / firmware `1.1.0s2`, and Founder `25BE71` at `192.168.68.69` /
firmware `1.1.0`, both API `0.1`. Each used existing `/Flash/roms` and one unique
one-byte disposable `.bin`: actual FileService R6 publication, independent full
readback/hash, staging inspection, reviewed exact-path cleanup with one acknowledged
DELE, cleanup absence and fresh final absence all passed. Stable separate Core
sessions and zero terminal leases were verified. No fixture or staging remained.
Missing-directory MKD stayed deterministic-only; Founder's absent configs was not
created. No activation/application/reset/reboot/settings mutation occurred.

The R6 physical record contains exact paths, hashes, identities, sessions, managed
send/reply evidence and limitations (not packet capture; external-writer races
remain). Implementation/tests were preserved through publication.

## Final FTP ownership closure — implementation for final review

The final bounded compatibility deletion and fixture conversion is implemented
against published R6, with starting user-supplied RU baseline 32% remaining.
Supported live FTP has one owner: `C64UFtpLeaseManager` / `C64UFtpClient`, through
managed adapters and accepted primitives. Missing managed context refuses; raw
factories, remote alternatives, and raw-selecting switches are removed. Offline
fixtures remain explicit and cannot be selected as a production fallback.

[Closure evidence and complete inventory](FTP-OWNERSHIP-CLOSURE.md) records exact
commands, test accounting, corrected iterations and ownership checks. Verification:
125 closure/affected tests and 466 managed/R4/R5/R6 tests passed; normal and
optimized full suites each ran 1,177 tests (1,141 passed, 36 unchanged display
skips); Offline Test Lab passed 17/17 checks. Six methods added, none deleted,
four renamed. Syntax, ownership, whitespace and bounded privacy/secret scans pass.
No supported
managed wire sequencing or policy changed, so no new physical qualification was
needed or performed. This work remains uncommitted for compact final review.
FTP ownership closure does not complete all Network Foundation/product work:
Streams, Ultimate Menu and cartdumper remain separate roadmap features.


## PA-5.1C offline implementation checkpoint

A headless, one-use managed publisher now implements the pinned one-item sequence:
two small JSON uploads, four controlled rename pairs and no D64 reupload. A separate
versioned journal, permanent source-attempt exclusion, bounded capacity admission,
phase-aware collision checks and independent readback precede receipt issuance.
Manifest schema 1 advances revision 0 to 1 while preserving library identity and
creation timestamp. Existing managed discovery displays the confirmed title;
unmanaged catalog behavior is unchanged. There is no GUI publication or launch.

PA-5.1B's cancellation check at the actual RNTO dispatch boundary supersedes
PA-5.0's pair-wide deferral. Cancellation before dispatch prevents RNTO; accepted
RNFR evidence is retained. Post-dispatch consequences remain definitive or uncertain
according to captured evidence. No retry, rollback, cleanup or adoption is added.

The attempt owns one Core job and requires explicit terminal/lifecycle completion
before returning a publication receipt. The journal reserves 13631488 bytes within
the unchanged 16 MiB ceiling, with additional actual-filesystem admission. Historical
staging schemas and fixtures remain unchanged. See MANAGED-LIBRARY.md for APIs,
exact paths, canonical hashes, resource limits and failure semantics.

This checkpoint is offline implementation pending independent inspection. It does
not qualify physical publication or Founder. PA-4.13 historical FAIL and PA-4.2
historical UNCERTAIN remain unchanged; independent resource release is unverified.
Git publication and physical publication require their separate later checkpoints.


## PA-5.10 physical publication and PA-5.11 offline GUI checkpoint

Historical checkpoint: pending GUI acceptance and unavailable launch below are
superseded within the scope of the [PA-5.10–13 current-status record](#current-game-library-state--pa-513-published).
The original tests, outcomes and attempt-specific limitations remain evidence.

This checkpoint supersedes the earlier pending physical-publication status for
this Beige publication; earlier milestone entries remain historical records.

PA-5.10 physically published **C64Robots v1.3** on Beige C64 Ultimate `25EA78`
at `/USB0/ARGONAUT_LIBRARY/games/C64Robots v1.3.d64`. The managed library is
schema **1**, revision **1**. One publication attempt completed, and final
independent file/manifest readback passed. No D64 reupload or game launch was
performed.

PA-5.11 Managed Game Library rows display the validated title, the `Commodore 64`
platform label, `D64` media and the full published path. The platform is a
presentation label, not a manifest field. Device/library association, duplicate
prevention and stale-result handling passed offline verification. The affected
offline tests, including GUI tests, passed **113/113**; independent review also
passed **8/8** probes. Live Beige GUI acceptance remains pending. Managed game
launch remains unavailable.

Historical PA-4.13 instruction-compliance **FAIL** and PA-4.2 **UNCERTAIN** remain
unchanged. Independent FTP/scheduler resource release remains unverified.
