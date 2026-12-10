---
schemaVersion: 1
title: "Omnicell XR2 Medication Dispensing Robot - Camera or Vision Check Rejects Correct Medication"
issueTitle: "Camera or Vision Check Rejects Correct Medication"
description: "Investigate suspected false medication rejections involving packaging appearance, positioning, optical surfaces, lighting conditions, or verification-data mismatches."
assetType: "Medication Dispensing Robot"
manufacturer: "Omnicell"
model: "XR2"
slug: "omnicell-xr2-camera-or-vision-check-rejects-correct-medication"
dateAdded: "2026-12-10"
taxonomyMode: "reuse"
ccr:
  complaint: "Pharmacy reported that the XR2 vision verification repeatedly rejected a pharmacy-verified medication package."
  cause: "Clinical Engineering found residue on an accessible optical window that interfered with consistent image recognition."
  resolution: "Clinical Engineering cleaned the approved optical surface and verified successful recognition using an authorized test with pharmacy confirmation of medication identity."
helpfulDetails:
  - "Exact rejection message"
  - "Medication and package type"
  - "Rejection frequency"
  - "Recent packaging changes"
  - "Positioning condition"
  - "Optical surface condition"
  - "Environmental lighting observations"
  - "Known-good comparison"
  - "Pharmacy verification"
  - "Final recognition results"
  - "Final device status"
---

## What This Guide Helps With

Investigate suspected false medication rejections involving packaging appearance, positioning, optical surfaces, lighting conditions, or verification-data mismatches.

## Step-by-Step Troubleshooting

### 1. Preserve Medication Verification Safeguards
- Notify pharmacy that the XR2 is rejecting medication during vision verification.
- Prevent rejected medication from entering the normal dispensing workflow without an approved identity check.
- Have pharmacy personnel independently verify the product.
- Do not bypass camera verification or force an accepted result.

Expected outcome: Medication identification remains controlled while the apparent false rejection is investigated.

### 2. Confirm the Rejection Pattern
- Record the exact displayed message and rejection stage.
- Identify the medication and package type.
- Determine whether the issue affects one product, one packaging batch, or multiple products.
- Establish whether the problem began after inventory replenishment, packaging changes, or system maintenance.

Expected outcome: The rejection is associated with a defined product or broader verification condition.

### 3. Inspect the Medication Package
- Ask pharmacy personnel to inspect the rejected package.
- Look for changed artwork, reflective surfaces, wrinkled labeling, damaged wrapping, or unusual package orientation.
- Compare the package with a pharmacy-verified accepted example.
- Determine whether the product packaging has recently changed.

Expected outcome: Packaging differences that could affect visual identification are documented or ruled out.

### 4. Verify Medication Positioning
- Inspect the approved medication presentation area.
- Confirm the package is positioned according to the intended loading procedure.
- Look for labels, folded packaging, or overlapping material obscuring the visible medication information.
- Do not adjust camera mounts or internal positioning mechanisms.

Expected outcome: The medication is properly presented without visible obstructions.

### 5. Inspect Accessible Optical Surfaces
- Place the equipment in the approved safe access state.
- Inspect accessible camera windows or optical covers for dust, residue, smears, or damage.
- Clean only manufacturer-approved accessible surfaces using approved materials.
- Check for loose external covers or obvious damage without opening optical assemblies.

Expected outcome: Accessible optical surfaces are clean and undamaged.

### 6. Check Environmental and Lighting Conditions
- Identify unusual external light sources, reflections, or recent environmental changes.
- Confirm external lighting is consistent with the installation conditions.
- Look for temporary objects or reflective material near accessible presentation areas.
- Do not modify internal illumination or camera exposure settings.

Expected outcome: No obvious external environmental condition interferes with visual recognition.

### 7. Verify Product Records and Controlled Comparison
- Have pharmacy or authorized application support verify the medication identification record.
- Determine whether a packaging or product-record change requires approved vendor support.
- Conduct a controlled comparison using a pharmacy-verified package and an authorized test method.
- Confirm the result without creating an unintended inventory transaction.

Expected outcome: Correct medication is consistently accepted under approved test conditions. If a packaging or presentation correction restores reliable recognition, troubleshooting can stop after verification.

### 8. Escalate Repeated False Rejections
- If verified packages continue to fail, stop the affected verification workflow.
- Preserve relevant rejection messages and transaction identifiers.
- Escalate suspected camera, illumination, recognition-software, or reference-data problems to Omnicell.
- Do not perform unauthorized camera calibration or change medication recognition thresholds.

Expected outcome: The unresolved verification problem is appropriately isolated and referred for service.

## If the Problem Persists

External causes involving packaging appearance, presentation, accessible optical surfaces, environment, and authorized medication records have been investigated.

Remaining possibilities include optical alignment, illumination control, image processing, software reference data, or service-level calibration.

The affected XR2 verification function should be:

- Removed from service.
- Labeled **Out of Service**.
- Sent for authorized service evaluation.
- Evaluated using Omnicell documentation and approved verification tools.
- Repaired, calibrated, or configured only by qualified personnel.

Return-to-service testing requires reliable identification of approved medications and pharmacy confirmation of correct acceptance and rejection behavior.

Knowing when to stop external troubleshooting is proper troubleshooting.

## Clinical Use Tip

Repeated rejection of a medication believed to be correct must never justify disabling verification; an actual medication mismatch may produce similar symptoms.

## Work Order Documentation (CCR Method)

<!-- CCR examples come from front matter. -->

## Helpful Details to Include (If Known)

<!-- rendered from front matter -->

## Final Thought

Vision-verification problems require careful separation of medication presentation issues from optical or software faults. Maintain medication safeguards, verify simple external causes first, stop when reliable recognition cannot be established, and document the findings and escalation.

That is successful troubleshooting.
