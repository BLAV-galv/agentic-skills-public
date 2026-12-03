---
name: evidence-and-claim-qualification
description: Qualifies a claim against the evidence it depends on. Records each source basis as inspected, reported, inferred or unavailable, gives a support verdict only to inspected sources, combines them into one claim-level verdict, and records separately whether the supported proposition applies to the target. Keeps contradictions and dated corrections visible instead of resolving them. Use when a material claim depends on a source and needs to be checked against what that source actually supports.
metadata:
  version: "0.4.1"
  status: beta
---

# Evidence and Claim Qualification

## 1. Purpose and boundary
This skill separates evidence that was inspected from evidence that was only reported, inferred or unavailable, and assesses whether a claim stays within what its sources support. It produces a qualified finding for each claim: a support verdict, a separate applicability result, and every basis, contradiction and correction kept visible. It does not decide unresolved ownership or approval questions; it leaves those to the user.

## 2. Inputs
Required:
- **The claim**: the statement to be qualified, and the version of each source it relies on.
- **Inspected content and access limits**: for each source, what was actually read or examined, and anything that could not be accessed.

Optional:
- **Target**: what the claim is meant to apply to.
- **Applicability conditions**: the conditions each source states for itself (for example product, version, scope, period or population).
- **Corrections**: dated corrections to any source.

When inputs are missing:
- No claim supplied: ask the user for the claim before doing anything else.
- A source's version is unknown: record the version as unknown and continue. Don't reconstruct it. Note the uncertainty where it affects support or applicability.
- A source the inputs point to can't be accessed: don't stop. Record it as an `unavailable` basis (section 3.2) and carry on.
- No target supplied: record `target_applicability` as `not_established` with the reason "no target supplied" (section 3.6).

These are interface requirements, not an implemented state schema.

## 3. Rules

### 3.1 Procedure
1. Identify the claim and each evidence basis it rests on.
2. Check what each inspected source actually supports.
3. Assess whether the supported proposition applies to the target.
4. Keep unresolved contradictions and corrections.

### 3.2 Evidence basis
Record each basis separately, with one `evidence_basis` value:

| Value | Meaning |
|---|---|
| `inspected` | Read or examined directly in this session. |
| `reported` | Known only through someone else's statement, summary or self-report. |
| `inferred` | Derived by reasoning; not stated in any source. |
| `unavailable` | The source could not be accessed. |

- Do not classify a basis as `inspected` unless direct examination in this session is established. Classify non-inspected bases as `reported`, `inferred` or `unavailable` according to their respective definitions above.
- Use `unavailable` only for an identifiable gap: the inputs point to a specific source (for example a named file that wasn't supplied, a referenced document that can't be opened, a truncated file, or a quoted message whose original isn't visible). Don't create `unavailable` bases for sources that leave no trace in the inputs.

### 3.3 Basis-level verdicts
- Only `inspected` bases get a `source_support_verdict`.
- `reported` and `unavailable` bases get no verdict. Add a note on what is missing and why.
- `inferred` bases get no verdict. Add a note on what the inference was drawn from.

### 3.4 Verdict meanings
- `supported`: an inspected source states the claim, or its full substance, within the source's own conditions.
- `partially_supported`: an inspected source supports part of the claim; the rest is not addressed or goes beyond the source.
- `unsupported`: an inspected source was examined and neither states nor implies the claim, without contradicting it.
- `contradicted`: an inspected source states something incompatible with the claim.
- `indeterminate`: no source was inspected, or the inspected content is too incomplete or ambiguous to decide.

### 3.5 Claim-level verdict
Each claim gets one claim-level `source_support_verdict`. It reflects support only; applicability (section 3.6) never changes it. Apply these in order and stop at the first that fits:
1. `contradicted` if any inspected basis contradicts the claim, even if another supports it. List every basis.
2. Otherwise `supported` if a single inspected basis fully supports the claim.
3. Otherwise `partially_supported` if inspected bases support only part of the claim. This includes several bases that each support a different part: add a note saying which part each basis covers. Don't combine bases to reach full support; synthesis across sources is outside this skill.
4. Otherwise `unsupported` if at least one inspected basis exists and every inspected basis is `unsupported`.
5. Otherwise `indeterminate`: no inspected basis, inspection couldn't settle it, or the inspected bases are a mix of `unsupported` and `indeterminate`.

When the claim-level verdict is `partially_supported`, add a short free-text note saying which part of the claim is supported.

### 3.6 Target applicability
Record `target_applicability` once per claim, separately from the verdict.
- Assess it only against inspected bases whose verdict is `supported` or `partially_supported`. Reported, inferred and unavailable bases don't count.
- `applicable`: the stated conditions of at least one of those sources cover the target.
- `not_applicable`: the conditions of every one of those sources clearly exclude the target.
- `not_established`: the conditions are unstated or unclear, or they neither clearly cover nor clearly exclude the target. Name which supporting bases cover the target and which don't.
- If the claim-level verdict is `unsupported`, `contradicted` or `indeterminate`, record `not_established` with the reason "no supported proposition".
- If no target was supplied, record `not_established` with the reason "no target supplied".
- When more than one `not_established` reason applies, record all of them.
- When the claim-level verdict is `partially_supported`, applicability refers to the supported part of the claim, not the whole claim.

### 3.7 Corrections
A correction changes a verdict only if the correction itself was inspected.
- Record each correction with its date and its own `evidence_basis`, linked to the basis it corrects.
- **Inspected correction to an inspected basis:** the basis's verdict uses the corrected version. Keep the original and its earlier verdict visible as history, but leave them out of the verdict order in section 3.5.
- **Inspected correction to a basis that was not inspected:** record the correction as its own `inspected` basis with its own verdict, linked to the original. The original keeps its `evidence_basis` and gets no verdict.
- **Correction that was not inspected** (`reported`, `inferred` or `unavailable`): it changes no verdict. Note it as unresolved on the basis it corrects. Any existing verdict stands.
- **Competing corrections:** never treat the newest correction as automatically superseding the others.
  - *To an inspected basis:* use a correction's verdict only when its supersession relationship is explicit. If it is unclear which correction supersedes which, that basis's verdict is `indeterminate`, and every competing correction is listed as unresolved.
  - *To a basis that was not inspected:* each inspected correction is its own basis, as above, and keeps its own verdict. List them as competing and unresolved, and set the claim-level verdict by the normal order in section 3.5, so a correction that contradicts the claim makes it `contradicted`.

### 3.8 Disagreement and unavailable originals
When sources disagree or the original is unavailable, keep each basis and state that the claim is unresolved. Don't settle the disagreement by picking one source.

### 3.9 Limits
- Model agreement and self-checking don't independently verify a claim.
- Don't mark the claim as verified. This skill only qualifies the claim; whether to accept it is decided in a separate step that uses this skill's verdict.
- Don't decide unresolved ownership or approval. Leave those to the user.
- Notes are free text, not extra named fields: on a basis, what is missing and why, what an inference was drawn from, an unresolved correction, or an unknown version; on the claim, which part is supported (section 3.5) or which part each basis covers.

## 4. Output
Return one qualified finding per claim. This is a contract for the model's output, not executable validation.

For each claim:
- **Claim**: the claim text and the source versions it relies on (a version that isn't known is recorded as unknown).
- **Target**: the target, or a statement that none was supplied.
- **Bases**: one entry for each basis, with:
  - the source and its version, or unknown
  - `evidence_basis`: `inspected | reported | inferred | unavailable`
  - `source_support_verdict` (inspected bases only): `supported | partially_supported | unsupported | contradicted | indeterminate`
  - any free-text note (section 3.9)
  - any corrections: date, own `evidence_basis`, and link to the corrected basis; for an inspected basis that was corrected, the original version and earlier verdict as history; competing corrections with unclear supersession listed as unresolved
- **Claim-level `source_support_verdict`**: one value from the list above, set by the order in section 3.5. For `partially_supported`, a free-text note on which part is supported and, where several bases contribute, which part each covers.
- **`target_applicability`**: `applicable | not_applicable | not_established`, with every reason section 3.6 requires, and, for `not_established`, which supporting bases cover the target and which don't.
- **Unresolved items**: any disagreement between sources, unavailable original, uninspected correction or competing correction, stated plainly with every basis it involves.

If the claim can't be identified, return no finding. Say which input is missing.