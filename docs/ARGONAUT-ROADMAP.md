# Argonaut roadmap

## Session handoff — 6 December 2026 UTC

See the [current-state handoff](CURRENT-STATE.md#session-handoff--6-december-2026-utc)
for the 5 December local-session closeout. The prior three-document reconciliation
is published at `ff9081197e3f02e4ecf1c4e385dca15a2c800cd2` (107 additions,
zero deletions), with Test Lab #239 8/8 PASS and #24/#49 tracking notes recorded.
Its preparation/application wording below is historical. This new handoff was
prepared as an unapplied, unpublished host patch on the read-only Work mount.
P0 stabilization remains first: #18 In Progress; #23 Backlog. The bounded #18
geometry follow-up is complete; #23 remains unresolved. Offline incident-capture
preparation and independent review are recommended, **not authorized or executed**.
Issue #24 remains Backlog/P1; #49 remains Closed/Not planned/Done with obligations
under #24. Acceptance, containment, dependency and release gates are unchanged.

## Documentation application status — 6 December 2026 UTC

The 95-line reconciliation is **applied locally, uncommitted and unpublished**;
see the [application record](CURRENT-STATE.md#documentation-application-status--6-december-2026-utc).
The 5 December entry below retains historical preparation wording.

## Documentation reconciliation — 5 December 2026

See the [current factual reconciliation](CURRENT-STATE.md#documentation-reconciliation--5-december-2026)
for bounded R4 88/88 and topology 22/22 passes, gateway static FAIL with 0/119
executed, historical RAID-path availability, the proposed workspace policy and
unchanged #24/#49 obligations and release priorities. This is a proposed patch;
application and publication remain pending. Dated checkpoints below are preserved.

## Verified publication and pending work — 25 November 2026 UTC

The six-document reconciliation is published at `5a635d8d77a0bb790cde857bd917316f39185747`;
Test Lab #237 passed **8/8 jobs for that exact commit**. See the immutable
[publication record](CURRENT-STATE.md#verified-publication-record--25-november-2026-utc)
and [pending work and unchanged acceptance limits](CURRENT-STATE.md#pending-work-and-unchanged-acceptance-limits).
The older sections below retain historical checkpoint wording, including their
unpublished/next-publication and HEAD/preservation assertions. They do not describe
current Git state or prove preservation of the missing historical candidate.
Future publication evidence belongs to the session record for that exact candidate;
this dated record does not require updating for the commit that later contains it.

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
seven preserved untracked artifacts. The owner-approved Class A independent-review
waiver, exact approved inventory/diff, justification and validation are recorded in
[CURRENT-STATE](CURRENT-STATE.md#issue-49-november-2-result-and-ultimate-menu-requirements--5-november-2026).
The waiver applies only to this documentation slice and preserves all safety
acceptance gates. The final slice was subsequently published at
`88809b271862471a606c2e96a66445114b41c4de`, as recorded above; its waiver
does not cover later reconciliation edits.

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


## Live planning authority — GitHub Project

GitHub Project **Argonaut Development** is authoritative for live work status,
priority, ordering and scheduling. Consult and update the Project when selecting
or scheduling work and when its live status changes. This document defines stable
scope, dependencies, safety principles and evidence links; its order is not a queue.

RM-001 through RM-031 are permanent scope identities. Preserve their aliases when
linking issues, Project items and repository evidence. Do not renumber or reuse
an ID; retain retired IDs with successor references. R1–R6, PA-* and Managed Import
phase identifiers remain separate technical checkpoints, not replacement RM IDs.

Record planning changes in the Project and technical decisions and acceptance in
the relevant repository documents. A Project status change neither satisfies a
dependency or safety gate nor authorizes execution. Keep design approval,
implementation, review, physical acceptance and Git publication distinct.

## Stable scope register

The identity/alias mapping is recovered from the pre-migration audit preserved in
stash commit `1cd2cdad5f4e42c508d596f9e6181839c3a38934`; its old statuses and
authority claims are not adopted here. Parent relationships organize scope;
technical dependencies below do not prescribe Project scheduling.

| Stable ID | Historical alias / scope | Parent or technical dependency | Evidence / boundary |
| --- | --- | --- | --- |
| <a id="rm-001"></a>RM-001 | A / network foundation | Foundation for device work | Preserve managed FTP ownership and R1–R6 qualification boundaries. [History](ARGONAUT-ROADMAP-HISTORY.md#a-baseline--completed-foundation) |
| <a id="rm-002"></a>RM-002 ([#18](https://github.com/Mrbruceybruce/argonaut-c64u/issues/18)) | B / stabilization | Children RM-015–020 | Reliability, credentials, connection UX, header, cancellation and local packaging. [History](ARGONAUT-ROADMAP-HISTORY.md#b-stabilization--spit-shine--do-first) |
| <a id="rm-003"></a>RM-003 | C / Files storage UX | Children RM-021–025 | Selection, root visibility, backup UI retirement, storage policy and polish. [History](ARGONAUT-ROADMAP-HISTORY.md#c-files--storage-ux) |
| <a id="rm-004"></a>RM-004 ([#28](https://github.com/Mrbruceybruce/argonaut-c64u/issues/28)) | D / shared picker | Core file references and consumer-specific permissions | Local/C64U selection; audit each consumer before further migration. [History](ARGONAUT-ROADMAP-HISTORY.md#d-shared-argonaut-file-picker--reusable-component) |
| <a id="rm-005"></a>RM-005 ([#29](https://github.com/Mrbruceybruce/argonaut-c64u/issues/29)) | E / Drives redesign | RM-004; firmware mode/ROM investigation | Drive operation versus configuration; preserve three write modes; see UI-36 below. [History](ARGONAUT-ROADMAP-HISTORY.md#e-drives-redesign) |
| <a id="rm-006"></a>RM-006 ([#19](https://github.com/Mrbruceybruce/argonaut-c64u/issues/19)) | F / Streams | RM-015 diagnosis and independent verification | Replay removal, scaling, remote keyboard and interaction; OBS remains separate. [History](ARGONAUT-ROADMAP-HISTORY.md#f-streams--stability-then-interaction) |
| <a id="rm-007"></a>RM-007 ([#20](https://github.com/Mrbruceybruce/argonaut-c64u/issues/20)) | G / Ultimate Menu redesign | Children RM-026–029 | Capability-aware tree/property sheets with physical-menu parity. [History](ARGONAUT-ROADMAP-HISTORY.md#g-ultimate-menu-redesign--major-category-not-spit-shine) |
| <a id="rm-008"></a>RM-008 ([#30](https://github.com/Mrbruceybruce/argonaut-c64u/issues/30)) | H / broader power controls | Per-action API and safety review | Global Ultimate Power; B4 Reset/Reboot acceptance does not qualify additional actions. [History](ARGONAUT-ROADMAP-HISTORY.md#h-machine--global-power-controls) |
| <a id="rm-009"></a>RM-009 ([#31](https://github.com/Mrbruceybruce/argonaut-c64u/issues/31)) | I / Test Lab placement | Channel gating and lifecycle preservation | Settings → Developer → Open Test Lab; see later UI decision below. [History](ARGONAUT-ROADMAP-HISTORY.md#i-test-lab--developer-mode) |
| <a id="rm-010"></a>RM-010 ([#32](https://github.com/Mrbruceybruce/argonaut-c64u/issues/32)) | J / SIDJuke follow-ups | RM-004; trustworthy duration evidence | Preserve playlists, playback and manual navigation; multi-select/directory add needs review. [History](ARGONAUT-ROADMAP-HISTORY.md#j-sidjuke) |
| <a id="rm-011"></a>RM-011 ([#21](https://github.com/Mrbruceybruce/argonaut-c64u/issues/21)) | K / Game Library and managed import | Children RM-030–031 | Separate referenced-file catalog, managed import/publication and launch evidence. [History](ARGONAUT-ROADMAP-HISTORY.md#k-game-library) |
| <a id="rm-012"></a>RM-012 ([#33](https://github.com/Mrbruceybruce/argonaut-c64u/issues/33)) | L / Cartridge Tools | Clean reboot without cartridge saved to Flash; RM-011 handoff | Review cartdumper integration and machine-state guard; optional dumped CRT catalog handoff. [History](ARGONAUT-ROADMAP-HISTORY.md#l-cartridge-tools--separate-feature-category) |
| <a id="rm-013"></a>RM-013 | M / later tracks | Track-specific qualification | Core/API, PWA, OBS/YouTube, release, themes, recovery UX and media extensions. [History](ARGONAUT-ROADMAP-HISTORY.md#m-later--deferred--including-recovered-existing-roadmap-items) |
| <a id="rm-014"></a>RM-014 ([#22](https://github.com/Mrbruceybruce/argonaut-c64u/issues/22)) | N / offline libraries and playback | Six-step design sequence below | Multiple libraries, local preparation, discovery/adoption, VICE and VSID. [History](ARGONAUT-ROADMAP-HISTORY.md#n-argonaut-offline-libraries-and-playback--planned-future-track) |
| <a id="rm-015"></a>RM-015 ([#23](https://github.com/Mrbruceybruce/argonaut-c64u/issues/23)) | B1 / streaming hang | Parent RM-002; prerequisite to RM-006 expansion | Capture hung process/thread evidence; replay causality is unproven. [History](ARGONAUT-ROADMAP-HISTORY.md#1-p0--streamingnavigation-permanent-hang) |
| <a id="rm-016"></a>RM-016 | B2 / credential UX | Parent RM-002 | Preserve bounded credential acceptance; native-store platform qualification is separate. [History](ARGONAUT-ROADMAP-HISTORY.md#2-credential--saved-network-connection-ux) |
| <a id="rm-017"></a>RM-017 | B3 / Device Details | Parent RM-002 | Network connections, discovery and layout; retain subnet and credential limitations. [History](ARGONAUT-ROADMAP-HISTORY.md#3-device-details--connection-profile-ux) |
| <a id="rm-018"></a>RM-018 | B4 / header cleanup | Parent RM-002; distinct from RM-008 | Preserve identity/session, stale-settings and Reset/Reboot safety; later UI direction below. [History](ARGONAUT-ROADMAP-HISTORY.md#4-global-headernavigation-cleanup) |
| <a id="rm-019"></a>RM-019 | B5 / contextual cancellation | Parent RM-002 | Scoped foreground admission and sticky cancellation; not all-worker cancellation. [History](ARGONAUT-ROADMAP-HISTORY.md#5-contextual-operation-statuscancellation) |
| <a id="rm-020"></a>RM-020 | B6 / local packaging | Parent RM-002; separate public release gates | Local dev2 acceptance does not qualify public 1.10 or other platforms. [History](ARGONAUT-ROADMAP-HISTORY.md#6-packaging-spit-shine) |
| <a id="rm-021"></a>RM-021 | C0 / selection | Parent RM-003 | Native selection/activation and focus; retain later chooser/lifecycle acceptance gaps. [History](ARGONAUT-ROADMAP-HISTORY.md#c-files--storage-ux) |
| <a id="rm-022"></a>RM-022 | C1 / storage roots | Parent RM-003; Core permissions | USB/SD/Flash/Temp visibility; Flash/Temp generic operations remain restricted. [History](ARGONAUT-ROADMAP-HISTORY.md#c-files--storage-ux) |
| <a id="rm-023"></a>RM-023 | C2 / remove backup UI | Parent RM-003 | Retain ordinary copying and reviewed recovery; retained Core backup code is not a UI mandate. [History](ARGONAUT-ROADMAP-HISTORY.md#c-files--storage-ux) |
| <a id="rm-024"></a>RM-024 | C3 / storage policy review | Parent RM-003; preserve C1 policy | No generic Flash/Temp mutation; new export/recovery needs separate review; restore unapproved. [History](ARGONAUT-ROADMAP-HISTORY.md#c-files--storage-ux) |
| <a id="rm-025"></a>RM-025 | C4 / Files polish | Parent RM-003; C0–C3 and RM-019 contracts | Accessibility, labels, menus/focus and recovery visibility; bounded acceptance only. [History](ARGONAUT-ROADMAP-HISTORY.md#c-files--storage-ux) |
| <a id="rm-026"></a>RM-026 ([#24](https://github.com/Mrbruceybruce/argonaut-c64u/issues/24)) | G1 / capabilities | Parent RM-007; before dependent filtering | Firmware detection → configuration → visibility/dependencies → REST evidence. [History](ARGONAUT-ROADMAP-HISTORY.md#1-firmwarehardware-capability-investigation--first-engineering-phase) |
| <a id="rm-027"></a>RM-027 ([#25](https://github.com/Mrbruceybruce/argonaut-c64u/issues/25) qualified closure; [#49](https://github.com/Mrbruceybruce/argonaut-c64u/issues/49) closed historical evidence; continuing obligations under #24) | G2 / LED safety | Parent RM-007; prerequisite to dependent LED changes | Investigate payload/order and valid transitions; no casual lockup reproduction. [History](ARGONAUT-ROADMAP-HISTORY.md#2-led-safety-investigation--p0-device-safety-gate) |
| <a id="rm-028"></a>RM-028 ([#26](https://github.com/Mrbruceybruce/argonaut-c64u/issues/26)) | G3 / property-sheet redesign | Parent RM-007; RM-026 and applicable RM-027 findings | Hierarchical navigation, persistent properties, Advanced/F2 parity; remove Favorites. [History](ARGONAUT-ROADMAP-HISTORY.md#3-treeproperty-sheet-redesign--settled-direction) |
| <a id="rm-029"></a>RM-029 | G4 / LED enhancements | Parent RM-007; RM-026 and RM-027 | Profiles, random generation and color controls after capability and safety qualification. [History](ARGONAUT-ROADMAP-HISTORY.md#4-led-enhancements--later-within-redesign) |
| <a id="rm-030"></a>RM-030 ([#27](https://github.com/Mrbruceybruce/argonaut-c64u/issues/27)) | Managed Import / general workflow and recovery | Parent RM-011; staged phase gates | 3A/3B foundations; 3B-2C workflow, 3B-3 recovery and general 3C are not closed by pinned PA results. [History](ARGONAUT-ROADMAP-HISTORY.md#managed-import-phase-3b-2b3e2f--exclusive-writer-correction-pending-inspection) |
| <a id="rm-031"></a>RM-031 | PA / pinned publisher and managed display | Parent RM-011; exact reviewed publication/launch scope | Read PA-5.10–13 reconciliation in CURRENT-STATE; preserve attempt-specific limitations. [History](ARGONAUT-ROADMAP-HISTORY.md#pa-51c-offline-implementation-checkpoint) |

Historical migration decision: RM-031's original pinned publisher/managed-display
scope was approved **COMPLETE** during migration. Managed CRT launch, Founder
qualification and general import/recovery remain separate RM-011/RM-030 work.
GitHub Project **Argonaut Development** owns live status.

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

Historical pre-reconciliation snapshot (superseded by Stage 2 above): native
GitHub dependencies listed #26 as blocked by #24 and closed #25; #49 had no native
blocking links. #26's text and #48's body retained older #25 references, and #49's
creation-time text described a proposed handoff. These discrepancies required
separate authorization and have since been reconciled; their correction does not
clear safety gates. RM-029 remains under #20 / RM-007 and this roadmap; no dedicated
issue was identified at that checkpoint.

## RM-027 dependency-validation implementation candidate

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

The user approved recording **bounded keyboard-intensity functional success
(6→16, Fixed Color / Red), with the original C1 protocol incomplete**. Seven
validated GETs and one validated POST response were retained; the operator
reported brighter LEDs and a responsive keyboard. A separately authorized
authenticated keyboard-category GET returned HTTP 200, empty errors and intensity
16 with the other expected values/metadata retained.

The executor stopped with `premature terminal reply` before requests 9–14;
neither scheduled readback/observation round completed. The supplemental GET did
not reverify identity or LED Strip Settings. It does not make the original
14-request protocol pass or change its false completion/acceptance flags.
See [full disposition and evidence retention needs](CURRENT-STATE.md#gate-c1-functional-disposition--25-october-2026-utc).

Primary/live `development` were verified at `873fa34ecacaba56dc04db7694a2483e3e2c922e`.
Issue #25 remains **Open / P0 / In Progress**. Executor termination, the original
lockup, safe mode-transition qualification and hardware mapping remain unresolved;
firmware `1.1.0s2` remains unqualified. RM-026, RM-028 and RM-029 retain their gates.
The isolated executor remains uncommitted/unpublished. Independent documentation review
found no actionable findings; manual Git publication remains pending; no new hardware action or issue
closure is authorized. Earlier Gate A/B statements retain their historical scope.

### Gate A publication and Gate B read-only acceptance — 25 October 2026 UTC

Gate A is published on verified primary/live GitHub `development` at
`89c8eea956dc66d52124da5969fc14ede9a5a27b`: **33/33 isolated offline methods**
passed (11 real GTK, 20 Core, 2 LED), with zero failures/errors/skips and independent
integration review without actionable findings.
[Hosted Test Lab run 40154324070](https://github.com/Mrbruceybruce/argonaut-c64u/actions/runs/40154324070)
passed all eight jobs; the new Gate A module remains deferred from hosted suites,
so its offline result is separate evidence.

[Gate B READ-ONLY acceptance](https://github.com/Mrbruceybruce/argonaut-c64u/issues/25#issuecomment-6393217684)
records **5/5 validated GETs** on operator-identified Founder `25BE71`, REST product
`C64 Ultimate`, firmware `1.1.0`, API `0.1`. Both LED categories' seven-field
metadata matched qualified source. See [current evidence and limitations](CURRENT-STATE.md#gate-a-publication-and-gate-b-read-only-acceptance--25-october-2026-utc)
and [dependency evidence](CONFIGURATION-DEPENDENCIES.md#gate-ab-evidence-checkpoint--25-october-2026-utc).
The isolated Gate B executor remains uncommitted/unpublished.

Live Issue #25 remains **Open / P0 / In Progress**. RGB header-to-REST mapping is
unverified; firmware `1.1.0s2` remains unqualified. **Gate C remains unauthorized
and unaccepted**, and the original lockup remains unexplained and unproven resolved.
Read-only metadata acceptance does not qualify writes, prolonged stability, other
hardware, device-side atomicity, broader UI/package/cross-platform or release
acceptance. RM-026, RM-028 and RM-029 dependencies remain in force.
The checkpoints below preserve their historical scope, including the former
Gate A publication-pending and Gate B outstanding statements. This documentation
reconciliation awaits the user's manual publication gates; it changes no tracking
state and grants no hardware or issue-closure authorization.

### Gate A integration checkpoint — 25 October 2026 UTC / 24 October America/Chicago

The dependency validator is published on `development` at verified local/live
HEAD `6ff217c9aaaec834875e51e8cbe55d37585b998d` (implementation at `c3a4984`,
followed by publication-status documentation). The separate five-file GTK Gate A
infrastructure is integrated in the primary checkout but remains **unstaged,
uncommitted and unpublished**. Its 512 additions / 1 deletion and five hashes
match the independently reviewed candidate; no production behavior changed.

Primary isolated offline validation passed **33/33 methods** (11 real GTK,
20 Core, 2 existing LED), with zero failures/errors/skips and verified network
isolation. Independent final candidate execution also passed 33/33; independent
integration review found no actionable blocker within that offline scope.
See [current integration state and retained evidence](CURRENT-STATE.md#gate-a-integration-checkpoint--25-october-2026-utc--24-october-americachicago)
and [bounded Gate A coverage](ISSUE25-GATE-A.md). The latter remains the unchanged
pre-integration evidence record; CURRENT-STATE records its later integration.
The new GTK module is deferred from hosted suites; prior hosted CI success does
not qualify this candidate.

Issue #25 remains Open / P0 / In Progress on fresh read-only verification.
The intermittent lockup remains unexplained and unproven resolved. Physical
Gates B/C, native Restore chooser/real remote transport, exhaustive keyboard and
exact focus preservation, firmware `1.1.0s2`, broader hardware capabilities,
device-side atomicity and hosted/package/cross-platform/release qualification
remain outstanding. RM-026, RM-028 and RM-029 retain their separate dependencies.
Publication of Gate A still requires documentation review and the user's manual
staging, staged-diff review, commit, push and publication-verification gates.
This documentation-only reconciliation changes no issue/Project state and
authorizes no hardware operations or issue closure.

### Earlier dependency-validator publication checkpoint

Publication checkpoint — 24 October 2026: the reviewed bounded slice is published
on `development` at `c3a4984a1a4754830cf2b02aa202e3d75b0b37a7`.
[Hosted Test Lab run 40150212361](https://github.com/Mrbruceybruce/argonaut-c64u/actions/runs/40150212361)
passed all eight jobs. Issue #25 is verified as P0 / In Progress / Open
in Argonaut Development; the approved Project status update is complete. Physical acceptance and
lockup root-cause investigation remain pending. This supersedes
publication-pending wording in the candidate checkpoint below, without completing
RM-027 or its broader parent/dependent work.

The offline Issue #25 slice provides shared Core dependency admission for RM-007's
ongoing Ultimate Menu renovation. It validates whole proposed batches against
fresh controlling settings, with LED menu rules pinned to official 1.1.0 source.
See [contract and qualification boundaries](CONFIGURATION-DEPENDENCIES.md) and
[implementation evidence](CURRENT-STATE.md#issue-25--rm-007--offline-configuration-dependency-candidate).
This is neither the former blanket LED refusal nor a proven lockup correction.
RM-026 capability investigation, RM-028 structural redesign, RM-029 enhancements,
physical acceptance and publication remain separate gates. Live priority/status
remain with the Project; no issue or Project field was changed for this candidate.

## Strategic outcomes and boundaries

- **A–C:** preserve Network Foundation and bounded stabilization/Files acceptance.
  Diagnose streaming independently; maintain truthful credential/discovery outcomes,
  session-only modes, contextual cancellation, native selection and root permissions.
  Read [Device Details evidence](DEVICE-DETAILS-STABILIZATION.md) and
  [current acceptance records](CURRENT-STATE.md) before changing behavior.
- **D–F:** unify selection through Core-owned local/C64U references with per-consumer
  types and actions. Drives operate hardware; Ultimate Menu configures it. Retain
  enabled-switch and Run direction, and investigate D64/D71/D81, ROMs and JiffyDOS
  before removing mode/ROM controls. Streams includes aspect-preserving Fit to
  Window, scale expansion, obvious/escapable keyboard capture, C64 key mapping and
  UI/audio polish. Stream VIC/Stream Audio grouping is a deliberate exception to
  menu parity. Replay removal requires dependency review and does not prove a hang fix.
- **G–I:** investigate firmware capabilities across device variants before menu
  filtering and structural changes. Preserve physical-menu organization, Advanced/F2,
  Command Interface and Ultimate Audio placement. LED safety precedes enhancements.
  Qualify each additional power/memory action independently. Preserve deterministic
  Test Lab verdicts, diagnostics, reports, service isolation and channel access.
- **J–L:** retain SIDJuke playback and [duration policy](SID-JUKEBOX.md#duration-policy-and-deferred-work).
  Game Library distinguishes CRT/disk media and verified launch from catalog metadata;
  preserve [catalog and managed launch safety](GAME-LIBRARY.md). Cartridge dumping is
  separate from launching/copying CRTs: review the MIT-licensed
  `darkuni/c64-ultimate-cartdumper` integration and reboot/configuration guard before
  use; a successful dump can offer adding the CRT to Game Library.
- **M:** retain OBS/media qualification before a direct-YouTube go/no-go; audit the
  historical feature branch before reuse. Public 1.10 packaging/tag/release follows
  stabilization and release acceptance. Retain System/Light/Dark themes, Reset/Reboot
  recovery UX, song-length database/silence/advance investigations, SID reconfiguration,
  ZIP/7z/additional media, Tested/Playable user state and launch fingerprint performance.
  Tape/Datasette and cassette-to-TAP imaging require separate hardware/API investigation.
  Persistent Core/versioned API and CLI proof precede remote-client artifact ownership,
  limits/cleanup and then PWA work; preserve [server-first contracts](SERVER-FIRST.md).
- **N:** extend library management to offline local/removable storage and external
  VICE/VSID through separately reviewed contracts. Existing catalogs and C64U playback
  do not establish offline preparation or emulator integration. Do not reuse FTP
  staging unchanged for local filesystems or extend current game import formats implicitly.

### RM-006 replay-removal implementation checkpoint

The bounded Instant Replay removal is implemented locally and remains uncommitted;
see [inspection, preservation boundary and safety gates](CURRENT-STATE.md#issue-19--rm-006--instant-replay-removal-uncommitted).
Acceptance for this slice is **complete; Git publication remains pending**.
Independent code review passed with **no P0–P2 findings**; **95 regression tests
passed**. Operator-confirmed physical acceptance on the beige C64U passed for
streaming/tab navigation, clean shutdown, audio on/off, PNG capture, playable WebM
recording, stop/restart and disconnect/reconnect. RM-015 / Issue #23 stays open,
with causality unproven and independent hang retesting still required; no hang
root cause or fix is claimed.
This checkpoint does not complete RM-006 or change Project scheduling/status.

## Dependencies and safety gates

Technical prerequisites remain binding regardless of Project ordering:

- RM-027's qualified #25 closure does not satisfy the unresolved safety scope now
  preserved in closed #49 and handed off to #24. #26 retains #24 Open, #25
  Closed and #49 Closed dependency links; closure releases no safety obligation.
  RM-026 / #24 capability qualification remains required;
  RM-028 / #26 must incorporate applicable capability and safety findings, and
  RM-029 LED enhancements remain gated on capability and safety qualification.

- Core owns credentials, device rules, scheduling, identity, permissions and execution.
  UI changes must preserve managed ownership and accepted Network Foundation behavior.
- Keep approval, one-use authorization, durable intent/outcome, bounded capacity,
  independent readback and lifecycle evidence scoped to the exact operation and device.
  Loaded journals are inspection evidence, not migration/resume permission. Unknown
  effects or persistence failures block successors; no inferred retry, reconnect,
  cleanup, rollback, adoption or recovery authority comes from planning or receipts.
- Exclusive-writer acknowledgment is an operating contract, not an atomic FTP lock.
  External writers can race checks. Staged receipts are point-in-time evidence;
  publication must revalidate identity, content, collisions and manifest bindings.
- Preserve historical formats, hashes, test counts and acceptance limitations in the
  archive and [Managed Library contract](MANAGED-LIBRARY.md). Historical
  **PA-4.13 instruction-compliance FAIL** and **PA-4.2 UNCERTAIN** remain unchanged.
  Pinned physical publication does not close general import/recovery or qualify Founder.
- Read [current PA-5.10–13 evidence](CURRENT-STATE.md#current-game-library-state--pa-513-published)
  for publication, GUI, discovery/restoration and managed D64 launch. The archive's
  earlier “publisher/GUI unimplemented” statements are historical. Managed CRT launch,
  Founder qualification, specified GTK lifecycle regressions and post-launch remote
  integrity verification retain their recorded limitations; referenced-catalog CRT
  support is distinct. Protocol acceptance is not automatically gameplay acceptance.
- Physical testing requires its own reviewed scope and authorization. Do not casually
  reproduce the LED lockup or expand R6 exact-path qualification into generic Flash
  operations. Preserve sources and decline unsupported storage actions.
- Local Debian acceptance does not qualify Windows/macOS or public release. Retain
  portable implementation/automated checks, Linux-first hardware development and
  major-release cross-platform acceptance; old Stable 1.9 closure is historical.

### N: six-step design sequence

This is a technical design progression, not the live queue. Each slice requires
separate review/approval; this roadmap grants no implementation or device authority.

1. **Identity and compatibility:** define library/volume/catalog/content/location
   identities, versioning, explicit adoption/migration, non-overlap and rollback rules.
2. **Read-only locations/discovery:** bound roots, depth and scan budgets; retain
   detected/adopted/unavailable distinctions with no manifest writes or silent switching.
3. **Local preparation:** qualify permissions, names/case/links, shared capacity,
   rename/flush durability, source preservation, independent verification, interruptions,
   media removal and safe completion/ejection. No formatting or automatic cleanup.
4. **Offline game catalog and VICE:** multiple versions/locations, configured external
   executables (including investigation of x64sc), guarded process launch and CRT/D64/PRG
   compatibility/user-file protection per OS/player. Emulator writes must be addressed.
5. **SID Music Library and VSID:** bounded PSID/RSID metadata, original release text,
   subtunes, chip models/addresses and compatibility warnings; then reviewed playlists
   and future C64U media preparation. Share infrastructure, not game/music execution rules.
6. **Integrated workflow/platform acceptance:** selected library and playback target,
   unavailable media/reinsertion, multiple libraries and cross-platform behavior; explore
   Library Locations, Prepare USB/SD, Discover/Adopt, Emulator Settings, Play Locally and
   Launch on C64U without implicitly enabling or redesigning existing actions.

One physical device may contain multiple independent libraries, each with its own
UUID, manifest, managed root and catalog identity. Prevent overlapping roots and
path aliases; share capacity accounting and invalidate availability on media removal.
A mount path alone is not identity. Define duplicate/copied UUID handling without
silent merging, reidentification or manifest rewriting. Preserve unavailable catalog
references; never substitute a look-alike drive or file. Separate logical catalog
identity, exact content/version digest and storage location; cross-library relationships
and merges require explicit consent. Core-host storage differs from a remote client's
filesystem. Mounted/writable media is not proof of C64U compatibility.

Unresolved N decisions include shared versus separate game/music schemas, migration,
scan/network filesystem exclusions, metadata limits/provenance, local exclusive-writer
and recovery policy, filesystem durability, media identity/ejection, emulator discovery/
versions/arguments/lifecycle, SID compatibility and duplicate content/location handling.

## Design principles and later decisions

Preserve physical-menu familiarity; configuration belongs in Ultimate Menu, operations
in feature tabs and global machine actions in the header. Use intent labels such as
Run, switches for binary persistent state, checkboxes for properties and buttons for
actions, subject to the actual number of states. Do not hide storage merely because
mutations need stronger safeguards. Keep advanced capabilities discoverable without
burdening routine use; verify working credentials and firmware capabilities before change.

Later explicit decisions take precedence over superseded presentation proposals:

- [UI-36 three-mode drive writes](UI.md#revised-ui-36--approved-three-mode-drive-write-presentation)
  supersedes E's checkbox: preserve `readonly`, `readwrite` and `unlinked`, existing
  confirmations/session safety and Run's separate temporary-copy semantics.
- [Global controls and Test Lab direction](UI.md#global-controls-and-status): one
  contextual Connect/Disconnect, no manual Reconnect or relocation; preserve automatic
  recovery/internal reconnect and stale-settings protections. Test Lab moves to
  Settings → Developer → Open Test Lab, without a normal tab in either channel;
  preserve Stable restart/enablement gating and always-available Development access.
  These design decisions do not themselves establish implementation or acceptance.
- Follow [UI reconciliation and subsequent scoped records](UI.md) for later Files
  cancellation/recovery and presentation decisions; do not infer broader safety authority.
  Keep B4's earlier accepted technical behavior as evidence, not a mandate to restore
  superseded controls. C3 retains C1 Flash/Temp policy; C2 does not reopen backup UI.

## Evidence and history guide

[The immutable baseline archive](ARGONAUT-ROADMAP-HISTORY.md) retains the complete
1,706-line roadmap, including technical acceptance, both distinct 3B-2A records,
PA/3A/3B checkpoints, hashes and historical stop markers. Its provenance notice
identifies source commit and SHA-256. Historical status/priority/authority claims
are not live planning instructions and do not override the Project.

Use [CURRENT-STATE](CURRENT-STATE.md) for reconciled acceptance,
[MANAGED-LIBRARY](MANAGED-LIBRARY.md) for transaction contracts,
[UI](UI.md) for design decisions, [NEXT-PASS](NEXT-PASS.md) for older milestones,
and [RELEASING](RELEASING.md) for release gates. Preserve scoped foundation evidence:
[R1](R1-MANAGED-FOLDER-COMPOSITES.md), [R2](R2-MANAGED-CLI-FRESH-FOLDER.md),
[R3](R3-COMPATIBILITY-RETIREMENT.md), [R4](R4-MANAGED-C64-AI-INSTALL.md),
[R5](R5-CORE-OWNED-HEADLESS-READS.md), [R6](R6-MANAGED-FLASH-PUBLICATION.md) and
[FTP ownership closure](FTP-OWNERSHIP-CLOSURE.md). R5 was read-only; R6's physical
qualification used existing `/Flash/roms` and disposable one-byte fixtures, without
activation/reset; missing-directory MKD was deterministic-only.

### Legacy heading links

Existing heading fragments remain below as compact pointers. Their wording is
historical, including priority and pending labels; consult the linked record for
its original scope and the evidence guide above for later reconciliation.

| Historical section | Preserved record |
| --- | --- |
| <a id="pa-51a-publication-prerequisites--offline-foundation"></a>PA-5.1A publication prerequisites — offline foundation | [Archive](ARGONAUT-ROADMAP-HISTORY.md#pa-51a-publication-prerequisites--offline-foundation) |
| <a id="pa-46b-versioned-ftp-context-evidence--offline-implementation"></a>PA-4.6B versioned FTP context evidence — offline implementation | [Archive](ARGONAUT-ROADMAP-HISTORY.md#pa-46b-versioned-ftp-context-evidence--offline-implementation) |
| <a id="pa-4f3c-targeted-correction--pending-independent-reinspection"></a>PA-4F.3C targeted correction — pending independent reinspection | [Archive](ARGONAUT-ROADMAP-HISTORY.md#pa-4f3c-targeted-correction--pending-independent-reinspection) |
| <a id="pa-4f3-versioned-staging-mkd-evidence--pending-independent-inspection"></a>PA-4F.3 versioned staging MKD evidence — pending independent inspection | [Archive](ARGONAUT-ROADMAP-HISTORY.md#pa-4f3-versioned-staging-mkd-evidence--pending-independent-inspection) |
| <a id="pa-3e2-mkd-path-evidence-compatibility--pending-independent-inspection"></a>PA-3E.2 MKD path evidence compatibility — pending independent inspection | [Archive](ARGONAUT-ROADMAP-HISTORY.md#pa-3e2-mkd-path-evidence-compatibility--pending-independent-inspection) |
| <a id="pa-3f-library-creation-safety-correction--pending-independent-review"></a>PA-3F library creation safety correction — pending independent review | [Archive](ARGONAUT-ROADMAP-HISTORY.md#pa-3f-library-creation-safety-correction--pending-independent-review) |
| <a id="published-baseline-and-future-planning-status"></a>Published baseline and future planning status | [Archive](ARGONAUT-ROADMAP-HISTORY.md#published-baseline-and-future-planning-status) |
| <a id="managed-import-phase-3b-2b3e2f--exclusive-writer-correction-pending-inspection"></a>Managed Import Phase 3B-2B.3E2F — exclusive-writer correction; pending inspection | [Archive](ARGONAUT-ROADMAP-HISTORY.md#managed-import-phase-3b-2b3e2f--exclusive-writer-correction-pending-inspection) |
| <a id="managed-import-phase-3b-2b3e2--core-staging-executor-pending-inspection"></a>Managed Import Phase 3B-2B.3E2 — Core staging executor; pending inspection | [Archive](ARGONAUT-ROADMAP-HISTORY.md#managed-import-phase-3b-2b3e2--core-staging-executor-pending-inspection) |
| <a id="managed-import-phase-3b-2b3e1--transportevidence-prerequisites-pending-inspection"></a>Managed Import Phase 3B-2B.3E1 — transport/evidence prerequisites; pending inspection | [Archive](ARGONAUT-ROADMAP-HISTORY.md#managed-import-phase-3b-2b3e1--transportevidence-prerequisites-pending-inspection) |
| <a id="managed-import-phase-3b-2b3c1--policy-2-journal-foundation-pending-inspection"></a>Managed Import Phase 3B-2B.3C.1 — policy-2 journal foundation; pending inspection | [Archive](ARGONAUT-ROADMAP-HISTORY.md#managed-import-phase-3b-2b3c1--policy-2-journal-foundation-pending-inspection) |
| <a id="managed-import-phase-3b-2b2--read-only-admission-pending-independent-review"></a>Managed Import Phase 3B-2B.2 — read-only admission; pending independent review | [Archive](ARGONAUT-ROADMAP-HISTORY.md#managed-import-phase-3b-2b2--read-only-admission-pending-independent-review) |
| <a id="managed-import-phase-3b-2b1--journal-infrastructure-uncommitted-review-checkpoint"></a>Managed Import Phase 3B-2B.1 — journal infrastructure; uncommitted review checkpoint | [Archive](ARGONAUT-ROADMAP-HISTORY.md#managed-import-phase-3b-2b1--journal-infrastructure-uncommitted-review-checkpoint) |
| <a id="managed-import-phase-3b-2a--authorization-and-host-snapshots-approved-pending-manual-publication"></a>Managed Import Phase 3B-2A — authorization and host snapshots approved; pending manual publication | [Archive](ARGONAUT-ROADMAP-HISTORY.md#managed-import-phase-3b-2a--authorization-and-host-snapshots-approved-pending-manual-publication) |
| <a id="bounded-cleanupadmission-and-disk-accounting-correction--approved-in-final-review"></a>Bounded cleanup/admission and disk-accounting correction — approved in final review | [Archive](ARGONAUT-ROADMAP-HISTORY.md#bounded-cleanupadmission-and-disk-accounting-correction--approved-in-final-review) |
| <a id="managed-import-phase-3b-2a--approved-pending-manual-publication"></a>Managed Import Phase 3B-2A — approved; pending manual publication | [Archive](ARGONAUT-ROADMAP-HISTORY.md#managed-import-phase-3b-2a--approved-pending-manual-publication) |
| <a id="managed-import-phase-3b-1--approved-pending-manual-publication"></a>Managed Import Phase 3B-1 — approved; pending manual publication | [Archive](ARGONAUT-ROADMAP-HISTORY.md#managed-import-phase-3b-1--approved-pending-manual-publication) |
| <a id="managed-library-phase-3a--accepted-pending-manual-publication"></a>Managed Library Phase 3A — accepted; pending manual publication | [Archive](ARGONAUT-ROADMAP-HISTORY.md#managed-library-phase-3a--accepted-pending-manual-publication) |
| <a id="phase-3a-gnome-wayland-physical-acceptance--passed-pending-manual-publication"></a>Phase 3A GNOME Wayland physical acceptance — passed; pending manual publication | [Archive](ARGONAUT-ROADMAP-HISTORY.md#phase-3a-gnome-wayland-physical-acceptance--passed-pending-manual-publication) |
| <a id="game-library-settings-relocation--accepted-pending-manual-publication"></a>Game Library Settings relocation — accepted; pending manual publication | [Archive](ARGONAUT-ROADMAP-HISTORY.md#game-library-settings-relocation--accepted-pending-manual-publication) |
| <a id="user-confirmed-settings-physical-acceptance--passed"></a>User-confirmed Settings physical acceptance — passed | [Archive](ARGONAUT-ROADMAP-HISTORY.md#user-confirmed-settings-physical-acceptance--passed) |
| <a id="managed-library-forget-correction--historical-implementation-checkpoint"></a>Managed Library Forget correction — historical implementation checkpoint | [Archive](ARGONAUT-ROADMAP-HISTORY.md#managed-library-forget-correction--historical-implementation-checkpoint) |
| <a id="authority-sources-and-status-vocabulary"></a>Authority, sources, and status vocabulary | [Archive](ARGONAUT-ROADMAP-HISTORY.md#authority-sources-and-status-vocabulary) |
| <a id="a-baseline--completed-foundation"></a>A. Baseline / completed foundation | [Archive](ARGONAUT-ROADMAP-HISTORY.md#a-baseline--completed-foundation) |
| <a id="b-stabilization--spit-shine--do-first"></a>B. Stabilization / spit-shine — do first | [Archive](ARGONAUT-ROADMAP-HISTORY.md#b-stabilization--spit-shine--do-first) |
| <a id="1-p0--streamingnavigation-permanent-hang"></a>1. P0 — streaming/navigation permanent hang | [Archive](ARGONAUT-ROADMAP-HISTORY.md#1-p0--streamingnavigation-permanent-hang) |
| <a id="2-credential--saved-network-connection-ux"></a>2. Credential / saved-network-connection UX | [Archive](ARGONAUT-ROADMAP-HISTORY.md#2-credential--saved-network-connection-ux) |
| <a id="3-device-details--connection-profile-ux"></a>3. Device Details / connection-profile UX | [Archive](ARGONAUT-ROADMAP-HISTORY.md#3-device-details--connection-profile-ux) |
| <a id="4-global-headernavigation-cleanup"></a>4. Global header/navigation cleanup | [Archive](ARGONAUT-ROADMAP-HISTORY.md#4-global-headernavigation-cleanup) |
| <a id="5-contextual-operation-statuscancellation"></a>5. Contextual operation status/cancellation | [Archive](ARGONAUT-ROADMAP-HISTORY.md#5-contextual-operation-statuscancellation) |
| <a id="6-packaging-spit-shine"></a>6. Packaging spit-shine | [Archive](ARGONAUT-ROADMAP-HISTORY.md#6-packaging-spit-shine) |
| <a id="c-files--storage-ux"></a>C. Files / storage UX | [Archive](ARGONAUT-ROADMAP-HISTORY.md#c-files--storage-ux) |
| <a id="d-shared-argonaut-file-picker--reusable-component"></a>D. Shared Argonaut file picker — reusable component | [Archive](ARGONAUT-ROADMAP-HISTORY.md#d-shared-argonaut-file-picker--reusable-component) |
| <a id="e-drives-redesign"></a>E. Drives redesign | [Archive](ARGONAUT-ROADMAP-HISTORY.md#e-drives-redesign) |
| <a id="f-streams--stability-then-interaction"></a>F. Streams — stability then interaction | [Archive](ARGONAUT-ROADMAP-HISTORY.md#f-streams--stability-then-interaction) |
| <a id="g-ultimate-menu-redesign--major-category-not-spit-shine"></a>G. Ultimate Menu redesign — major category, not spit-shine | [Archive](ARGONAUT-ROADMAP-HISTORY.md#g-ultimate-menu-redesign--major-category-not-spit-shine) |
| <a id="1-firmwarehardware-capability-investigation--first-engineering-phase"></a>1. Firmware/hardware capability investigation — first engineering phase | [Archive](ARGONAUT-ROADMAP-HISTORY.md#1-firmwarehardware-capability-investigation--first-engineering-phase) |
| <a id="2-led-safety-investigation--p0-device-safety-gate"></a>2. LED safety investigation — P0 device-safety gate | [Archive](ARGONAUT-ROADMAP-HISTORY.md#2-led-safety-investigation--p0-device-safety-gate) |
| <a id="3-treeproperty-sheet-redesign--settled-direction"></a>3. Tree/property-sheet redesign — settled direction | [Archive](ARGONAUT-ROADMAP-HISTORY.md#3-treeproperty-sheet-redesign--settled-direction) |
| <a id="4-led-enhancements--later-within-redesign"></a>4. LED enhancements — later within redesign | [Archive](ARGONAUT-ROADMAP-HISTORY.md#4-led-enhancements--later-within-redesign) |
| <a id="h-machine--global-power-controls"></a>H. Machine / global power controls | [Archive](ARGONAUT-ROADMAP-HISTORY.md#h-machine--global-power-controls) |
| <a id="i-test-lab--developer-mode"></a>I. Test Lab / Developer Mode | [Archive](ARGONAUT-ROADMAP-HISTORY.md#i-test-lab--developer-mode) |
| <a id="j-sidjuke"></a>J. SIDJuke | [Archive](ARGONAUT-ROADMAP-HISTORY.md#j-sidjuke) |
| <a id="k-game-library"></a>K. Game Library | [Archive](ARGONAUT-ROADMAP-HISTORY.md#k-game-library) |
| <a id="l-cartridge-tools--separate-feature-category"></a>L. Cartridge Tools — separate feature category | [Archive](ARGONAUT-ROADMAP-HISTORY.md#l-cartridge-tools--separate-feature-category) |
| <a id="m-later--deferred--including-recovered-existing-roadmap-items"></a>M. Later / deferred — including recovered existing roadmap items | [Archive](ARGONAUT-ROADMAP-HISTORY.md#m-later--deferred--including-recovered-existing-roadmap-items) |
| <a id="n-argonaut-offline-libraries-and-playback--planned-future-track"></a>N. ARGONAUT OFFLINE LIBRARIES AND PLAYBACK — PLANNED future track | [Archive](ARGONAUT-ROADMAP-HISTORY.md#n-argonaut-offline-libraries-and-playback--planned-future-track) |
| <a id="existing-foundations-and-proposed-reuse"></a>Existing foundations and proposed reuse | [Archive](ARGONAUT-ROADMAP-HISTORY.md#existing-foundations-and-proposed-reuse) |
| <a id="planned--offline-preparation-and-multiple-libraries"></a>PLANNED — offline preparation and multiple libraries | [Archive](ARGONAUT-ROADMAP-HISTORY.md#planned--offline-preparation-and-multiple-libraries) |
| <a id="planned--discovery-explicit-adoption-and-availability"></a>PLANNED — discovery, explicit adoption and availability | [Archive](ARGONAUT-ROADMAP-HISTORY.md#planned--discovery-explicit-adoption-and-availability) |
| <a id="planned--offline-game-library-and-external-vice"></a>PLANNED — offline Game Library and external VICE | [Archive](ARGONAUT-ROADMAP-HISTORY.md#planned--offline-game-library-and-external-vice) |
| <a id="planned--sid-music-library-and-external-vsid"></a>PLANNED — SID Music Library and external VSID | [Archive](ARGONAUT-ROADMAP-HISTORY.md#planned--sid-music-library-and-external-vsid) |
| <a id="planned--catalog-content-and-location-identities"></a>PLANNED — catalog, content and location identities | [Archive](ARGONAUT-ROADMAP-HISTORY.md#planned--catalog-content-and-location-identities) |
| <a id="planned--ui-concepts-not-enabled-actions"></a>PLANNED — UI concepts, not enabled actions | [Archive](ARGONAUT-ROADMAP-HISTORY.md#planned--ui-concepts-not-enabled-actions) |
| <a id="proposed-development-sequence--all-planned-separate-approval-per-slice"></a>Proposed development sequence — all PLANNED, separate approval per slice | [Archive](ARGONAUT-ROADMAP-HISTORY.md#proposed-development-sequence--all-planned-separate-approval-per-slice) |
| <a id="unresolved-architecture-and-safety-decisions"></a>Unresolved architecture and safety decisions | [Archive](ARGONAUT-ROADMAP-HISTORY.md#unresolved-architecture-and-safety-decisions) |
| <a id="design-principles"></a>Design principles | [Archive](ARGONAUT-ROADMAP-HISTORY.md#design-principles) |
| <a id="open-investigations-and-review-reconciliation"></a>Open investigations and review reconciliation | [Archive](ARGONAUT-ROADMAP-HISTORY.md#open-investigations-and-review-reconciliation) |
| <a id="pa-51c-offline-implementation-checkpoint"></a>PA-5.1C offline implementation checkpoint | [Archive](ARGONAUT-ROADMAP-HISTORY.md#pa-51c-offline-implementation-checkpoint) |
