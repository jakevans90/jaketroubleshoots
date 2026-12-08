---
schemaVersion: 1
title: "Cepheid GeneXpert XVI Molecular Diagnostic System - Optical Calibration or Dye-Channel Verification Fails"
issueTitle: "Optical Calibration or Dye-Channel Verification Fails"
description: "A module fails optical calibration or dye-channel verification because of optical performance, verification materials, environmental conditions, or module faults."
assetType: "Molecular Diagnostic System"
manufacturer: "Cepheid"
model: "GeneXpert XVI"
slug: "cepheid-genexpert-xvi-optical-calibration-or-dye-channel-verification-fails"
dateAdded: "2026-12-08"
taxonomyMode: "reuse"
ccr:
  complaint: "Laboratory personnel reported that a GeneXpert XVI module repeatedly failed an approved optical verification."
  cause: "Clinical Engineering found that the verification material had been stored outside its documented handling conditions."
  resolution: "Clinical Engineering coordinated replacement with properly stored approved material and confirmed successful optical verification and required laboratory QC."
helpfulDetails:
  - "Affected module identifier"
  - "Exact optical or dye-channel error"
  - "Verification type and reported channel"
  - "Most recent successful verification"
  - "Verification material identification"
  - "Material expiration and storage conditions"
  - "Room temperature and environmental observations"
  - "Module initialization and self-test status"
  - "Other modules' verification results"
  - "Repeat verification and QC results"
  - "Final module disposition"
---

## What This Guide Helps With

A module fails optical calibration or dye-channel verification because of optical performance, verification materials, environmental conditions, or module faults.

## Step-by-Step Troubleshooting

### 1. Protect Patient Testing and Result Reliability
- Notify laboratory personnel that the affected module has failed optical verification.
- Prevent the module from processing patient specimens until its performance is acceptable.
- Identify whether recent patient results require review under laboratory quality procedures.
- Redirect testing to another verified module or analyzer.
- Do not override a failed optical verification to resume clinical testing.

Expected outcome: The affected module is excluded from testing, and patient-result integrity is protected.

### 2. Confirm the Exact Optical Verification Failure
- Record the complete error message.
- Identify the affected module.
- Determine whether the issue was reported during calibration, dye-channel verification, assay processing, or another approved check.
- Identify the reported channel or verification stage if available.
- Determine whether this is a new failure or a recurring condition.
- Review the date and result of the most recent successful approved optical verification, if documented.

Expected outcome: The specific module, failed verification activity, and error history are established.

### 3. Verify Module Status and Basic Operation
- Confirm that the affected module is recognized by the GeneXpert software.
- Check whether it completes normal initialization and self-test.
- Verify that no unrelated door, temperature, or power errors are present.
- Compare its status with other modules.
- Do not begin additional optical tests on a module reporting unresolved basic hardware or safety faults.

Expected outcome: The module's overall operating condition is established before further optical verification.

### 4. Check Environmental Conditions
- Inspect the instrument's position and external ventilation.
- Confirm that ambient conditions satisfy Cepheid requirements.
- Check for unusual heat exposure, excessive vibration, or recent equipment movement.
- Verify that the instrument is positioned on a stable supporting surface.
- Avoid moving or disturbing the analyzer while tests are running.

Expected outcome: The instrument operates in an acceptable and stable environment.

### 5. Verify Approved Optical Check Materials
- Identify the calibration or verification material specified for the installed system and procedure.
- Have authorized personnel confirm that the correct approved materials were used.
- Check expiration, physical condition, storage, and handling requirements.
- Determine whether a preparation or handling issue may have affected verification.
- Do not substitute unapproved fluorescent materials or improvised optical targets.

Expected outcome: Verification materials are appropriate, within their permitted use conditions, and suitable for the intended procedure.

### 6. Inspect Accessible Module and Cartridge Areas
- With the module idle and accessible, inspect the door and cartridge opening.
- Look for visible debris, residue, liquid contamination, or cartridge damage.
- Check that the module door operates normally.
- Clean only accessible areas identified in approved manufacturer instructions.
- Do not attempt to clean internal optical assemblies, lenses, filters, or detectors without an authorized service procedure.

Expected outcome: No visible external condition interferes with normal cartridge positioning or module operation.

### 7. Compare Verification History Across Modules
- Review whether the optical failure is isolated to one module.
- Compare documented verification results from unaffected modules.
- Determine whether the failure appeared after an environmental change, software update, or service event.
- Check whether failures involve one reported dye channel or multiple channels, if that information is available.
- Do not assume a particular optical component has failed solely from a channel-specific message.

Expected outcome: The evidence distinguishes module-specific optical performance from broader system, material, or procedural problems.

### 8. Repeat Only Manufacturer-Approved Verification
- Coordinate with the laboratory and Cepheid support as required.
- Confirm that repeat verification is permitted after the identified external conditions have been corrected.
- Use the specified approved materials and procedure.
- Record the complete verification results.
- Do not modify calibration coefficients, detector settings, dye-channel assignments, or optical service parameters.

Expected outcome: The module passes all required optical acceptance criteria, or a reproducible failure is documented.

### 9. Confirm Readiness for Clinical Testing
- Verify normal module initialization.
- Confirm that required optical verification is current and acceptable.
- Complete any additional manufacturer-directed checks and laboratory QC.
- Obtain laboratory acceptance before restoring the module to patient testing.
- Do not release the module based solely on disappearance of an error message.

Expected outcome: All required optical, functional, and laboratory checks pass. The module can be returned to clinical use, and troubleshooting can stop.

### 10. Escalate Persistent Optical Verification Failure
- Record the affected module, exact error, verification material, and environmental findings.
- Preserve applicable calibration and verification records.
- Contact Cepheid technical support or authorized service personnel.
- Keep the affected module unavailable for patient testing.

Expected outcome: The unresolved optical performance issue is documented and referred for authorized evaluation.

## If the Problem Persists

Common external causes involving environmental stability, verification material condition, module status, and accessible cartridge positioning have been evaluated.

Remaining possibilities include internal optical excitation or detection components, optical alignment, temperature-dependent performance, module electronics, or manufacturer-controlled calibration data.

Remove the affected module from service and label it **Out of Service**. Arrange authorized repair or bench evaluation using current Cepheid service documentation and approved test equipment.

Internal optical adjustments, component replacement, and calibration must be performed only by qualified personnel using manufacturer-approved procedures.

Following service, complete required optical calibration or verification, module functional tests, laboratory QC, and any applicable assay validation before returning the module to clinical operation.

Knowing when to stop external troubleshooting protects the accuracy of molecular diagnostic results.

## Clinical Use Tip

A module may initialize and accept cartridges while still having unacceptable optical performance. Successful startup does not replace required optical verification.

## Work Order Documentation (CCR Method)

<!-- CCR examples come from front matter. -->

## Helpful Details to Include (If Known)

<!-- rendered from front matter -->

## Final Thought

Protect patient-result accuracy, verify approved materials and operating conditions before assuming optical hardware failure, and avoid unauthorized calibration adjustments. Escalate persistent faults, require successful return-to-service verification, and maintain complete CCR documentation.

That is successful troubleshooting.
