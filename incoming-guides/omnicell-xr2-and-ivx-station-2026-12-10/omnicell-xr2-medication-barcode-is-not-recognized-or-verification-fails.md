---
schemaVersion: 1
title: "Omnicell XR2 Medication Dispensing Robot - Medication Barcode Is Not Recognized or Verification Fails"
issueTitle: "Medication Barcode Is Not Recognized or Verification Fails"
description: "Troubleshoot medication recognition failures involving damaged barcodes, package positioning, scanner visibility, inventory records, or verification-system communication."
assetType: "Medication Dispensing Robot"
manufacturer: "Omnicell"
model: "XR2"
slug: "omnicell-xr2-medication-barcode-is-not-recognized-or-verification-fails"
dateAdded: "2026-12-10"
taxonomyMode: "reuse"
ccr:
  complaint: "Pharmacy reported repeated barcode verification failures when loading a specific medication package."
  cause: "Clinical Engineering identified a wrinkled manufacturer barcode that prevented reliable scanning."
  resolution: "Pharmacy replaced the affected package with an approved intact package, and Clinical Engineering verified successful barcode recognition and correct pharmacy identification."
helpfulDetails:
  - "Exact barcode error"
  - "Medication and package format"
  - "Barcode condition"
  - "Read failure versus verification rejection"
  - "Package orientation"
  - "Scanner window condition"
  - "Known-good package results"
  - "Pharmacy database verification"
  - "Final functional test"
  - "Final device status"
---

## What This Guide Helps With

Troubleshoot medication recognition failures involving damaged barcodes, package positioning, scanner visibility, inventory records, or verification-system communication.

## Step-by-Step Troubleshooting

### 1. Protect Medication Identification and Dispensing Accuracy
- Notify pharmacy personnel that automated medication verification is unreliable.
- Prevent affected medication from progressing through an unverified dispensing process.
- Use the pharmacy-approved alternate identification workflow.
- Do not override barcode verification or manually approve medication identity outside authorized procedures.

Expected outcome: Medication identity is maintained through a verified process, and no medication is released based on an unverified scan.

### 2. Confirm the Reported Barcode Failure
- Record the displayed message and the medication involved.
- Determine whether the scanner fails to read the barcode or reads it but rejects the medication.
- Establish whether the failure affects one product, one packaging format, or multiple products.
- Check whether the problem began after a new inventory load, software change, or barcode-label change.

Expected outcome: The problem is classified as a barcode-reading failure or a medication-data verification failure.

### 3. Inspect the Medication Barcode
- Have pharmacy personnel inspect the affected barcode.
- Look for torn labels, poor printing, smearing, wrinkles, glare, or barcode coverage.
- Confirm that the medication package is approved for the automated workflow.
- Compare the affected package with a pharmacy-verified acceptable package.

Expected outcome: The barcode is complete, visible, legible, and appropriate for the transaction. If a defective package explains the issue, pharmacy personnel can correct it under approved procedures.

### 4. Verify Package Orientation and Presentation
- Inspect the medication's accessible presentation position.
- Confirm the barcode is oriented and presented according to the approved loading method.
- Look for packaging that obstructs the barcode or changes its position.
- Do not alter robotic alignment or scanner geometry.

Expected outcome: The barcode is presented in the expected reading area.

### 5. Inspect Accessible Scanner Surfaces and Connections
- Place the equipment in the approved safe access state.
- Inspect accessible scanner windows or optical surfaces for dust, adhesive residue, or physical damage.
- Clean only surfaces approved for routine maintenance using manufacturer-compatible materials.
- Check accessible external scanner connections where applicable.

Expected outcome: The scanner's accessible optical path is clean, undamaged, and properly connected.

### 6. Verify Medication Data With Pharmacy
- Ask pharmacy personnel to confirm the product identifier and associated inventory record.
- Determine whether the barcode exists in the authorized medication database.
- Check for mismatches involving package type, inventory record, or product identification.
- Do not modify medication databases or barcode associations without authorized pharmacy oversight.

Expected outcome: The scanned product has a valid, pharmacy-approved identification record.

### 7. Compare With an Approved Known-Good Package
- Coordinate a controlled test using an approved, pharmacy-verified package.
- Determine whether the known-good barcode reads successfully.
- Repeat only approved verification tests.
- Confirm that any testing does not generate an unintended dispensing or inventory transaction.

Expected outcome: A verified barcode is recognized correctly. If the original barcode alone fails, the issue is isolated to the medication package or its associated data.

### 8. Complete Verification or Escalate
- Confirm successful barcode recognition and correct medication identity.
- Have pharmacy personnel verify the transaction and inventory record.
- If multiple known-good barcodes fail, remove the affected verification workflow from service.
- Escalate suspected scanner, vision-system, or software problems to Omnicell.

Expected outcome: Barcode verification is reliable and matches pharmacy records, or the unresolved equipment fault is referred for service.

## If the Problem Persists

Common external causes involving barcode quality, package positioning, accessible optical surfaces, and medication records have been ruled out.

Remaining possibilities include scanner hardware, optical alignment, software interpretation, database integration, or service-level configuration.

The affected XR2 function should be:

- Removed from service.
- Labeled **Out of Service**.
- Sent for authorized repair or service evaluation.
- Evaluated using Omnicell documentation and approved test equipment.
- Repaired or configured only by qualified personnel.

Return-to-service testing must confirm barcode recognition and accurate medication identification across representative, approved test conditions, with pharmacy approval.

Knowing when to stop external troubleshooting is proper troubleshooting.

## Clinical Use Tip

A barcode that scans successfully is not necessarily a valid medication match; confirm both successful reading and correct pharmacy verification.

## Work Order Documentation (CCR Method)

<!-- CCR examples come from front matter. -->

## Helpful Details to Include (If Known)

<!-- rendered from front matter -->

## Final Thought

Medication verification problems require preserving identification safeguards while checking barcode quality, positioning, optical accessibility, and authorized inventory records. Confirm the complete verification process before assuming equipment failure, escalate unresolved problems, and maintain accurate documentation.

That is successful troubleshooting.
