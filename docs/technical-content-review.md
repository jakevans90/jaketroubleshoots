# Technical content review and publication standard

This standard applies to new and materially revised troubleshooting guides and
PM procedures. It is a publication control, not a claim that the existing
library has been technically approved. Existing published pages keep their
current URLs, canonicals, dates, and discovery status until individually
reviewed. The nine withdrawn pages remain governed by
`data/withdrawn-guides.json` and must not be reactivated by a routine edit.

## Source and claim standard

Before approval, record the exact manufacturer, model, asset type, and the
hardware, software, accessories, options, and installed configuration to which
the content applies. Do not transfer a capability or procedure between models
or revisions merely because they share a product family. For each material
claim about a component, control, alarm, specification, test, PM interval,
calibration, acceptance limit, or return-to-service decision, identify the
supporting manufacturer document (title, publisher, revision, relevant pages,
and URL when available). Record explicitly when a revision/page is not stated.
Institutional policies may add constraints; they do not establish a device
capability absent manufacturer evidence. Unavailable evidence is not evidence
that a claim is false, but unsupported instructions must be held for review.

Start with patient safety and external checks. Identify removal-from-service
and escalation boundaries, test equipment, required measurements, applicable
configuration, objective pass/fail criteria, and model-specific verification
before return to service. Never invent service menus, internal repair steps,
error codes, limits, tolerances, PM intervals, or acceptance criteria. Distinguish
inspection, functional verification, performance testing, calibration, repair,
electrical safety testing, and scheduled PM. Document unresolved claims and
disposition before publication. If a material claim cannot be supported, remove
it from the proposed content or leave the item pending technical review; do not
silently replace it with a plausible-sounding procedure.

The FDA's [medical-device servicing overview](https://www.fda.gov/medical-devices/quality-and-compliance-medical-devices/remanufacturing-and-servicing-medical-devices)
frames servicing in relation to the original equipment manufacturer's safety
and performance specifications. This site standard does not replace applicable
manufacturer instructions, facility policy, or qualified professional judgment.

## Risk and approval

| Level | Typical scope | Publication requirement |
| --- | --- | --- |
| Low | Non-procedural educational explanation without device-specific service or return-to-service advice | Editorial fact/source review; no technical approval claim. This level is not accepted by the troubleshooting-guide publisher. |
| Moderate | External, non-invasive device-specific observations with no new acceptance limit or internal service action | Documented technical review by a person competent for the exact equipment and configuration, plus editorial review. |
| High | PM, testing/calibration, service-level actions, patient-result or alarm integrity, therapy delivery, internal access, or any return-to-service criterion | Explicit approval by a qualified reviewer for the exact model/configuration, with applicable manufacturer evidence and a recorded approval of the exact draft. |

When uncertain, classify upward. A PM procedure is high risk by default. A
reviewer must resolve the risk category; an automated keyword score cannot
downgrade it. Approval is a human decision. Automation checks record presence,
field consistency, and hashes, **not** technical truth, document applicability,
or the reviewer's actual qualifications. The site owner must verify those facts
and require a qualified human review of high-risk changes before merging.

## Editorial states

`draft` means content is being authored. `pending_technical_review` means it is
not yet approved. `approved` means the named human reviewer has explicitly
approved the exact version and scope in a review record. `withdrawn` means a
previously public guide is unavailable for use; the withdrawal register and
technical review notice remain authoritative for its public URL. Existing
published pages without this new metadata are **legacy published, approval
unrecorded**; they must not be backfilled as approved by automation.

No pending or withdrawn draft may be registered in an active guide shard. The
single and batch publishers require an `approved` companion record for every
new Markdown input, even if the draft predates this policy. This leaves the
1,920 editorial drafts in Git but does not treat them as approved. The
companion file is `<draft-name>.review.json` beside the `.md` input under
`incoming-guides/`, which GitHub Pages excludes. The record must include:

- `schemaVersion: 1`, `contentType: "troubleshooting-guide"`, `state`, and
  `riskLevel` (`moderate` or `high`);
- `draftSha256` of the complete UTF-8 Markdown file;
- exact `scope.manufacturer`, `scope.model`, `scope.assetType`, and explicit
  hardware/software/configuration applicability;
- `technicalReviewer.name`, `qualification`, ISO `reviewedAt`, and the exact
  approval statement required by `tools/content_review.py`;
- at least one traceable evidence item with title, publisher, revision, pages,
  URL when available (otherwise a traceable `offlineLocator`), applicability,
  supported claim, and source type. High-risk guides need applicable
  manufacturer evidence;
- `unresolvedClaims: []` after resolving or removing unsupported claims;
- `ccrBasis: "illustrative"` unless the single CCR event is traceably based on
  real, appropriately de-identified experience. `"documented"` requires a
  nonempty `ccrSource`.

The publisher renders generated Complaint/Cause/Resolution text as
**Illustrative example** unless the review record identifies documented
experience. It does not fabricate a work order or claim that an example was
observed in the field. Changing either draft or review record changes the
publication plan digest. The browser catalogs do not receive private review
details.

## Review workflow

1. Keep a proposed guide in `incoming-guides/`; keep PM drafts and review notes
   out of the public `preventive-maintenance/` directory. Confirm exact model,
   configuration, claims, sources, and risk before approving.
2. Calculate the draft SHA-256, create the companion review record, and have
   the named qualified reviewer verify the exact draft and source documents.
   A missing or stale record blocks the guide publisher's dry run and write.
3. Run `python tools/publish_guide.py <draft.md>` or the batch equivalent.
   Review the proposed HTML, catalog/taxonomy decisions, canonical, links,
   CCR label, and digest. Then use the documented confirmed-write command only
   for the exact approved plan. A local write is **not** public publication.
4. For a new or materially edited public guide, PM, or source catalog, obtain
   a new qualified review of the changed claims and resulting full file before
   a PR is merged. Keep one record at
   `reports/content-reviews/<public path>.review.json`, which Pages excludes.
   It uses the same reviewer, evidence, state, risk, scope, and unresolved-claim
   fields as the draft record, plus `contentPath` and `publishedSha256` of the
   exact public file. Use `contentType: "troubleshooting-guide"`,
   `"pm-procedure"`, or `"catalog-change"` as appropriate. PM records must be
   high risk. There is no write-capable PM publisher today; PM updates remain
   manually controlled and must not be represented as machine-approved.
5. Regenerate guide discovery (when guides change), the static directory, and
   sitemap using the established tools. Run all validators, inspect the diff,
   and verify the rendered page. Keep editorial drafts/reviews out of the
   Pages artifact with `_config.yml` and `tools/check_pages_artifact.py`.
6. A qualified human reviews the PR and its evidence before merge. If a guide
   must be withdrawn, use the existing withdrawal register/notice procedure;
   never restore disputed instructions through a routine rollback.

## Safety withdrawal and restoration

`data/withdrawn-guides.json` is a controlled publication record. For a new
withdrawal, preserve the original URL and Git history; create an owner-authorized
record at `reports/withdrawals/<guide URL>.json` with `schemaVersion: 1`,
`action: "withdraw"`, the exact `contentPath`, `authorizedBy`, ISO
`authorizedAt`, a `reasonCode` from `tools/withdrawal_notice.py`, the exact
authorization statement defined there, `equipmentName`, `hubSlug`, and an HTTPS
`manufacturerDocumentationUrl`. These records remain out of Pages. Run
`python tools/withdrawal_notice.py guides/<slug>.html` for a dry-run hash, then
use `--write` only after review. Add the URL to the sorted withdrawal register,
remove only its active catalog record, and rebuild discovery, directory, and
sitemap outputs. The checker accepts the nine previously reviewed notices only
at their pinned byte hashes; future notices must match the deterministic
template exactly. Adding extra instructions, hidden content, or CCR examples
changes the bytes and fails. The changed catalog shard may omit only the newly
withdrawn record without a technical-approval claim.

Restoration is a separate high-risk technical release. Remove the URL from the
register only with a changed, active guide and a new qualified review record
for its exact HTML. The record must include `restoresWithdrawnUrl`, the prior
`withdrawnNoticeSha256`, and the exact `restorationApproval` statement from
`tools/check_reviewed_changes.py`; it also needs applicable manufacturer
evidence under the normal high-risk rule. Re-register the reviewed guide and
rebuild all discovery outputs. Mere register removal or reuse of a maintenance
attestation is not restoration approval. A human must verify the reviewer and
model-specific evidence before merging.

## Nontechnical maintenance

Formatting, navigation, accessibility, and site-chrome changes may use a
`reports/content-reviews/<public path>.maintenance.json` record rather than
asserting technical approval. It must identify `schemaVersion: 1`,
`kind: "nontechnical-maintenance"`, exact `contentPath`, `scope: "site-chrome"`,
`baseSha256`, `publishedSha256`, and a named `maintainer` with ISO `reviewedAt`
and the exact `MAINTENANCE_ATTESTATION` statement in
`tools/check_reviewed_changes.py`. The PR checker compares the committed base
file with the proposed file. Only the standard skip link, header, footer, and
stylesheet cache version may differ; all other HTML, including guide or PM
instructions, warnings, metadata, canonicals, and scripts, must remain
byte-identical. It rejects newly added executable or hidden chrome markup.
Changes within the protected article body, uncertain semantic changes, or
technical wording changes require qualified technical review. Shared CSS and
JavaScript files do not claim article approval but still need ordinary PR and
functional review. An attestation records human maintenance review; it is not
medical approval.

The fictional Acme Alpha fixture in `tests/test_publish_guide.py` is a complete
machine-valid submission example: `normal_input()` supplies the Markdown and
`write_review()` creates its hash-bound companion record. It is **test data,
not medical guidance or genuine human technical approval**.

## Coverage and limitation

This release gates new submissions through `tools/publish_guide.py` and
`tools/publish_guides.py`. `tools/check_reviewed_changes.py --base <main-sha>`
checks only changed public guide/PM HTML and authoritative guide, PM, and hub
catalog files; its PR workflow runs on every PR to `main` so a required check
does not remain pending on unrelated changes. It does not retroactively inspect
untouched legacy pages. A withdrawn URL remains an equipment-specific noindex notice under the
existing register. Content and catalog review records bind to the exact final
file bytes, so later edits invalidate the approval record. The repository
owner must make the uniquely named `technical-content-review` GitHub Actions
job check required in branch protection for a fail-closed merge process, after
confirming its actual check-run name in the first PR. Changes to this checker,
the withdrawal renderer, the workflow, or their tests need explicit owner
review; a PR author can otherwise weaken a self-hosted gate. Protect those
paths with a qualified human code owner once an independent reviewer with
repository access is designated. Do not enable a merge queue without adding
and testing a `merge_group` trigger. The Hiring Pulse bot opens PRs instead
of pushing main; its `GITHUB_TOKEN`-created PR check may require a maintainer
to approve the workflow run before it can become required/passing. Until
protection and that automation path are verified, CI failure is advisory.
No script can prove a named reviewer is qualified or that a cited document
supports a medical claim. Do not treat passing tests as technical approval.
