---
schemaVersion: 1
title: "Omnicell IVX Station IV Compounding Robot - Barcode, Image Recognition, or Ingredient Verification Fails"
issueTitle: "Barcode, Image Recognition, or Ingredient Verification Fails"
description: "Identify barcode, camera, packaging, lighting, or product-data problems that prevent accurate ingredient identification and verification."
assetType: "IV Compounding Robot"
manufacturer: "Omnicell"
model: "IVX Station"
slug: "omnicell-ivx-station-barcode-image-recognition-or-ingredient-verification-fails"
dateAdded: "2026-12-10"
taxonomyMode: "reuse"
ccr:
  complaint: "Pharmacy reported repeated barcode verification failures when loading a particular vial into the IVX Station."
  cause: "Clinical Engineering identified a damaged barcode label that could not be reliably read."
  resolution: "Pharmacy supplied an approved replacement vial with an intact barcode, and the system successfully completed ingredient verification during an authorized test."
helpfulDetails:
  - "Exact verification error"
  - "Ingredient name and concentration"
  - "Product lot and barcode information"
  - "Barcode and packaging condition"
  - "Camera or scanner contamination"
  - "Product database recognition status"
  - "Known-good product comparison"
  - "Final verification result"
---

## What This Guide Helps With

Identify barcode, camera, packaging, lighting, or product-data problems that prevent accurate ingredient identification and verification.

## Step-by-Step Troubleshooting

### 1. Protect Patient Safety and Medication Accuracy
- Stop the affected compounding operation.
- Notify pharmacy personnel that ingredient verification is unreliable.
- Quarantine affected preparations or ingredients according to pharmacy procedures.
- Do not bypass barcode or image verification to continue production.
- Direct urgent medication needs to an approved alternative compounding process.

Expected outcome: No medication is compounded or released using unverified ingredient identification.

### 2. Confirm the Verification Failure
- Record the exact error or rejection message.
- Determine whether the failure involves barcode reading, camera recognition, or ingredient matching.
- Identify whether the issue affects one product, one lot, or multiple products.
- Check whether verification fails consistently or intermittently.

Expected outcome: The affected verification function and product scope are identified.

### 3. Inspect the Ingredient Barcode
- Examine the barcode for scratches, wrinkles, smudges, tears, or poor printing.
- Check whether curved packaging or reflective surfaces interfere with reading.
- Verify that the barcode is visible and oriented as required by the approved loading workflow.
- Do not alter barcode contents or substitute an unapproved label.

Expected outcome: The ingredient barcode is intact, readable, and correctly presented.

### 4. Verify Product and Packaging Compatibility
- Confirm the product, strength, concentration, and container type with pharmacy personnel.
- Check whether the product packaging or labeling has recently changed.
- Determine whether the affected item is recognized by the approved IVX Station ingredient database.
- Do not create unauthorized product mappings or barcode associations.

Expected outcome: The physical ingredient agrees with the approved product information used by the system.

### 5. Inspect Accessible Camera and Scanner Areas
- Safely stop the equipment before inspection.
- Check accessible scanner windows or camera viewing surfaces for contamination.
- Look for condensation, fingerprints, residue, or physical damage.
- Clean only accessible surfaces using manufacturer-approved materials and procedures.
- Avoid moving or adjusting optical alignment components.

Expected outcome: Optical viewing surfaces are clean and unobstructed.

### 6. Check Lighting and Container Position
- Verify that the ingredient is seated in its designated fixture.
- Inspect for shadows, excessive glare, or material obstructing the viewing area.
- Confirm that accessible lighting components appear to function normally.
- Do not modify installed lighting or camera settings without authorization.

Expected outcome: The ingredient is correctly positioned and visible to the verification system.

### 7. Compare With a Known-Good Ingredient
- With pharmacy approval, use an approved test item or another properly documented product.
- Compare barcode and recognition behavior.
- Determine whether the failure follows one package or occurs across multiple items.
- Record the differences without overriding the original failed verification.

Expected outcome: Testing helps distinguish a product-specific problem from a system-wide recognition problem.

### 8. Verify Complete Ingredient Recognition
- Repeat the authorized verification workflow using approved nonpatient test materials.
- Confirm the system recognizes the correct ingredient identity and attributes.
- Verify that any required barcode and image checks complete successfully.
- Obtain pharmacy approval before returning the system to production.

Expected outcome: The correct ingredient is consistently identified without bypasses or mismatches. Troubleshooting can stop once verification and pharmacy approval are complete.

## If the Problem Persists

After external checks, possible remaining causes include scanner or camera faults, optical alignment problems, outdated approved product data, image-processing problems, or service-level interface issues.

Remove the affected IVX Station from service and label it **Out of Service**.

Arrange evaluation by Omnicell or authorized service personnel using manufacturer documentation and approved test equipment. Camera calibration, protected product-database changes, software repairs, and component replacement require qualified personnel and pharmacy oversight where applicable.

Return-to-service testing must demonstrate correct identification using approved test materials and established pharmacy validation requirements.

Stopping when ingredient verification cannot be trusted is appropriate troubleshooting.

## Clinical Use Tip

A successful barcode scan does not independently establish that the medication, concentration, and required compounding attributes are correct.

## Work Order Documentation (CCR Method)

<!-- CCR examples come from front matter. -->

## Helpful Details to Include (If Known)

<!-- rendered from front matter -->

## Final Thought

Ingredient identification is a patient-safety-critical function. Inspect packaging, barcode quality, optical surfaces, positioning, and approved product records before suspecting internal failure. Escalate unresolved verification problems and document the entire corrective and validation process.

That is successful troubleshooting.
