---
schemaVersion: 1
title: "Cepheid GeneXpert XVI Molecular Diagnostic System - One Module Fails Self-Test or Is Unavailable for a Run"
issueTitle: "One Module Fails Self-Test or Is Unavailable for a Run"
description: "A GeneXpert XVI module fails initialization, reports a self-test error, or becomes unavailable due to module status, connections, software, or hardware issues."
assetType: "Molecular Diagnostic System"
manufacturer: "Cepheid"
model: "GeneXpert XVI"
slug: "cepheid-genexpert-xvi-one-module-fails-self-test-or-is-unavailable-for-a-run"
dateAdded: "2026-12-08"
taxonomyMode: "reuse"
ccr:
  complaint: "Laboratory staff reported that module 4 remained unavailable after the GeneXpert XVI initialized."
  cause: "Clinical Engineering found that the affected module door was not fully seated, preventing normal initialization."
  resolution: "Clinical Engineering cleared an external door obstruction, verified proper closure, and confirmed successful module initialization and required functional checks."
helpfulDetails:
  - "Affected module number or identifier"
  - "Exact self-test or initialization error"
  - "Status of other modules"
  - "Power condition and recent interruptions"
  - "Door and cartridge inspection findings"
  - "Software module status"
  - "Restart or recovery results"
  - "Required QC or verification results"
  - "Final module and instrument status"
---

## What This Guide Helps With

A GeneXpert XVI module fails initialization, reports a self-test error, or becomes unavailable due to module status, connections, software, or hardware issues.

## Step-by-Step Troubleshooting

### 1. Protect Patient Testing and Laboratory Workflow
- Notify laboratory personnel that the affected module cannot be used for patient testing.
- Identify pending specimens and determine whether they can be processed on another verified module or analyzer.
- Do not interrupt testing on other modules without coordinating with laboratory personnel.
- Follow laboratory procedures for specimen stability, assay availability, and alternative testing.

Expected outcome: Patient testing continues through an approved alternative, and the affected module is excluded from use.

### 2. Confirm the Exact Module Failure
- Open the GeneXpert software and review instrument and module status.
- Identify the affected module by its displayed position or identifier.
- Record the complete error message and when the failure occurred.
- Determine whether the module failed during startup, initialization, self-test, or run preparation.
- Compare the affected module's status with that of other modules.

Expected outcome: The failed module and its reported condition are identified. If the module returns to its normal ready state and passes required checks, troubleshooting can stop after verification.

### 3. Verify System Power and Basic Operation
- Check that the GeneXpert instrument and control computer have stable power.
- Inspect accessible power cords, approved power distribution equipment, and connections.
- Determine whether an outage or power disturbance occurred before the failure.
- Observe whether other modules initialize normally.
- Do not disconnect power from an instrument with active testing.

Expected outcome: Power is stable, and the failure is isolated to the affected module or a wider instrument issue is identified.

### 4. Inspect the Module Door and Cartridge Area
- Verify that the module door is fully closed and unobstructed.
- Check for a cartridge remaining in the module.
- Inspect accessible surfaces for visible debris, damaged cartridge components, or interference with the door.
- Do not force the door, manipulate internal locking mechanisms, or insert tools into the module.

Expected outcome: No external obstruction or cartridge condition prevents normal module initialization.

### 5. Check Software Recognition and Module Availability
- Review whether the software detects the module in the expected position.
- Look for offline, disabled, unavailable, or initialization-related status messages.
- Confirm that a module has not been administratively excluded from testing.
- Do not enable, disable, or reconfigure modules without authorization and approved procedures.

Expected outcome: Module recognition and availability are accurately established. An authorized correction of an incorrect status may resolve the issue.

### 6. Compare Other Modules
- Observe the initialization and readiness of unaffected modules.
- Determine whether failures are isolated to one module or shared across multiple positions.
- If permitted, perform an approved nonpatient verification on the affected module.
- Do not use patient specimens to test an unreliable module.

Expected outcome: Comparison identifies a module-specific condition or evidence of a system-wide problem.

### 7. Perform an Approved Recovery and Functional Check
- If no testing is active, coordinate an approved software or instrument restart according to laboratory and manufacturer procedures.
- Allow the module to complete normal initialization and self-test.
- Review status messages after recovery.
- Perform manufacturer-approved verification or laboratory-required quality control before patient testing resumes.

Expected outcome: The module initializes, passes required checks, and becomes available for testing. If successful, troubleshooting can stop.

### 8. Escalate an Unresolved Module Failure
- Record the affected module identifier, software messages, comparison results, and attempted recovery.
- Leave the module unavailable for patient testing.
- Contact Cepheid technical support or authorized service personnel for further evaluation.

Expected outcome: The unresolved failure is documented and referred for approved service without disrupting verified modules.

## If the Problem Persists

Common external, software-status, door, and power-related causes have been evaluated. Remaining possibilities include module electronics, mechanical positioning, internal sensing, temperature control, or software communication faults.

The affected module must be **removed from service**, labeled **Out of Service**, and referred for authorized repair or bench evaluation. If the instrument cannot reliably isolate the failed module, remove the entire instrument from service.

Qualified personnel should use current Cepheid documentation and approved test equipment. Following repair, complete required initialization, self-tests, quality control, and return-to-service verification.

Knowing when to stop external troubleshooting is proper troubleshooting.

## Clinical Use Tip

A GeneXpert XVI can contain multiple independently operating modules. Confirm which modules remain validated and available before allowing laboratory testing to continue.

## Work Order Documentation (CCR Method)

<!-- CCR examples come from front matter. -->

## Helpful Details to Include (If Known)

<!-- rendered from front matter -->

## Final Thought

Protect patient testing, identify the failed module, and verify external conditions before suspecting internal hardware. Return equipment to service only after successful verification, escalate unresolved failures, and document the complaint, cause, and resolution clearly.

That is successful troubleshooting.
