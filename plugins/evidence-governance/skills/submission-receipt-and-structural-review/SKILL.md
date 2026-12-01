---
name: submission-receipt-and-structural-review
description: Inventories submission parts exactly as received, in multipart receipt order, and applies only the structural checks that the applicable submission contract requires. Reports the structural result, as the contract or validator defines it, separately from checks performed, checks skipped, missing predecessor history, failed or unavailable validation, warnings and coverage. When no applicable submission contract is supplied, returns an ordered receipt only and requests the contract. Never sorts, repairs or replaces submissions, and does not appraise evidence or accept content. Use when submission parts arrive and need a receipt and a contract-scoped structural review.
metadata:
  version: "0.3"
  status: beta
---

# Submission Receipt and Structural Review

## 1. Purpose and boundary
This skill takes submissions as they arrive. It makes an ordered inventory of the parts without changing them, and it runs only the structural checks that the applicable submission contract requires. Its output is a receipt and structural review that keeps the structural result apart from what was checked, what was skipped, what history was missing, what validation could not be completed and what the review covered. The skill stops there. Evidence appraisal and substantive acceptance are separate tasks, and this skill does neither.

## 2. Inputs
- **Submission parts (required):** the raw parts, unchanged, in the order they were received.
- **Applicable submission contract (required for structural review):** the contract that defines which structural checks apply to this submission and what form the structural result takes.
- **Instruction parameters (only when the contract requires them):** the parameters the contract's checks need.
- **Predecessor records (only when the contract requires them):** earlier records that the contract's history checks depend on.

If no applicable submission contract is supplied, follow "No applicable contract" in Section 3. Run no checks.

If contract-required parameters or predecessor records are unavailable, continue. The review must still report each skipped check and each missing-history limitation, as set out in Section 3.

## 3. Rules
**Receipt**
- Inventory the raw submissions unchanged, in receipt order.
- The receipt identifies each submitted part. Reproduce a part's full content only when the contract requires it.
- Do not sort, repair or replace raw submissions.

**No applicable contract**
- Produce the ordered receipt only.
- State that structural review was not performed.
- Request the applicable submission contract.
- Run no checks.

**Check selection**
- Select only the checks that the applicable contract requires. Do not add checks the contract doesn't call for.

**Running checks**
- Requires tool: submission-specific validator; inputs: the unchanged parts in receipt order, the contract-required parameters and any required predecessor records; outputs: the validator's structural result and check outcomes. Use the validator only when the contract requires it. Its interface has not been verified.

**Condition branches**
- If all contract-required parameters and history are available, perform the applicable structural checks and record their results.
- If parameters are unavailable, report every check that was actually skipped.
- If a required predecessor is unavailable, report every applicable missing-history limitation with its history warning.
- If both occur, report both. One never stands in for the other.
- Report skipped checks and missing history even when the validator exits successfully or reports success. A successful validator run does not show that every required check was performed.

**Validation that cannot be completed**
- If required validation fails or is unavailable, keep the receipt.
- Identify the validation that failed or was unavailable, and record it separately from the structural result.
- Report only check outcomes that actually occurred.
- Do not state or imply that the structural review succeeded.

**Structural result**
- Preserve any structural result that was actually produced, in the form the applicable contract or validator defines. Do not translate it into a different set of result values.
- If no structural result was produced, state explicitly that no structural result is available.
- Do not invent result values.

**Coverage**
- Report how complete the review was separately from the structural result, in `coverage`.
- Claim complete coverage only when every submitted part was inspected in full and every contract-required check was performed.
- Otherwise, state what was not inspected or not performed, and why.

**Boundary**
- Do not appraise evidence and do not accept or approve content. Those are separate tasks.

## 4. Output
A receipt and structural review containing the components below. They may be presented in any clear format, such as headed sections or a table, but each component must remain distinct and identifiable. Do not combine results or limitations in a way that conceals them or changes their meaning.

1. **Receipt inventory:** an ordered list identifying each submitted part as received, unchanged, in receipt order. Full content appears only where the contract requires it.
2. **Structural result:** any result actually produced, in the form the contract or validator defines. If no result was produced, an explicit statement that no structural result is available. No invented values and no implied success.
3. **Checks performed:** each contract-required check that ran, with the outcome that actually occurred.
4. **Checks skipped:** each contract-required check that did not run, with the reason (for example, a required parameter was unavailable).
5. **Missing history:** each contract-required predecessor that was unavailable, with its history warning.
6. **Failed or unavailable validation:** any required validation that could not be completed, identified separately from the structural result.
7. **Warnings:** any other warnings raised during receipt or review.
8. **`coverage`:** a plain statement of what this review examined and where it stopped. It claims completeness only when every submitted part was inspected in full and every contract-required check was performed; otherwise it states what was skipped and why.

A successful structural result must not hide skipped checks, missing history or failed validation.

**When no applicable submission contract is supplied,** return only:
1. The receipt inventory.
2. A statement that structural review was not performed.
3. A request for the applicable submission contract.

This section is a contract for the model's output. It is not executable validation, and it does not certify that a submission is correct or acceptable.
