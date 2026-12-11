---
schemaVersion: 1
title: "Hocoma LokomatPro Physical Therapy Robot - Body-Weight Support Load Cell Will Not Zero or Calibrate"
issueTitle: "Body-Weight Support Load Cell Will Not Zero or Calibrate"
description: "Addresses load-cell zeroing failures, unstable weight readings, calibration errors, external loading, cable problems, and body-weight support configuration issues."
assetType: "Physical Therapy Robot"
manufacturer: "Hocoma"
model: "LokomatPro"
slug: "hocoma-lokomatpro-body-weight-support-load-cell-will-not-zero-or-calibrate"
dateAdded: "2026-12-11"
taxonomyMode: "reuse"
ccr:
  complaint: "Therapy staff reported that the body-weight support load cell would not zero before a training session."
  cause: "Clinical Engineering found that the suspension straps were caught against the frame and applying unintended tension."
  resolution: "Freed and correctly positioned the straps, completed zeroing and approved load verification, and returned the LokomatPro to service."
helpfulDetails:
  - "Exact zeroing or calibration message"
  - "Unloaded reading"
  - "Stability of displayed measurement"
  - "Harness and suspension position"
  - "External cable and connector condition"
  - "Calibration or verification equipment used"
  - "Test results before and after correction"
  - "Applicable safety checks"
  - "Final device status"
---

## What This Guide Helps With

Addresses load-cell zeroing failures, unstable weight readings, calibration errors, external loading, cable problems, and body-weight support configuration issues.

## Step-by-Step Troubleshooting

### 1. Ensure Patient Safety and Suspend Body-Weight Support Use
- Stop the training session if the displayed support load is unreliable.
- Ensure the patient is safely supported and transferred using an approved procedure.
- Do not rely on the affected load measurement to support or adjust a patient.
- Keep the system unavailable for clinical use until load measurement is verified.

Expected outcome: The patient is safely removed and the system is ready for unloaded troubleshooting.

### 2. Confirm the Exact Load-Cell Problem
- Record the displayed error or calibration message.
- Determine whether the load cell fails to zero, displays unstable values, or fails a verification procedure.
- Identify whether the problem began after harness adjustment, equipment movement, cleaning, or system startup.
- Record the displayed measurement with no patient connected.

Expected outcome: The nature of the measurement problem is identified and documented.

### 3. Verify the Unloaded Condition
- Confirm that no patient is suspended from the body-weight support system.
- Check that the harness and suspension components are positioned as required by the approved zeroing procedure.
- Look for tension caused by straps, cables, or equipment resting against the support assembly.
- Do not remove required components merely to force a zero reading.

Expected outcome: The load measurement system is in the correct unloaded reference condition for zeroing.

### 4. Inspect the Harness and Suspension Path
- Inspect visible suspension straps, attachment points, and accessible support components.
- Check for twisted straps, binding, trapped fabric, or external contact that could introduce unintended loading.
- Ensure the harness is not catching against the frame, treadmill, or orthosis.

Expected outcome: The suspension path is unobstructed and free from unintended external forces.

### 5. Check Accessible Load-Cell Connections
- Inspect external sensor cables and accessible connectors for damage, looseness, or strain.
- Check that cables are routed without pulling against moving support components.
- Reseat only connections specifically designated as user- or service-accessible, with the system in the appropriate safe state.

Expected outcome: External sensor connections are secure and undamaged.

### 6. Verify Software Status and Measurement Configuration
- Confirm that the body-weight support subsystem has initialized normally.
- Review standard interface messages for zeroing prerequisites or active faults.
- Verify that the correct approved measurement procedure is being used.
- Do not modify calibration coefficients or restricted measurement parameters.

Expected outcome: The system is ready to perform its approved zeroing or calibration check.

### 7. Attempt Approved Zeroing and Measurement Verification
- Perform the manufacturer-approved zeroing procedure with the system unloaded.
- Observe whether the reading stabilizes and the zero operation completes.
- Where authorized and equipped, verify measurement accuracy using approved calibrated test equipment and manufacturer-defined test conditions.
- Do not substitute improvised weights or unapproved loading methods.

Expected outcome: Zeroing completes and measurement verification meets manufacturer requirements. If all checks pass, troubleshooting can stop after final safety verification.

### 8. Verify Operational Readiness
- Confirm stable unloaded readings and normal body-weight support status.
- Verify that applicable safety functions remain operational.
- Document the test method, equipment used, and results.

Expected outcome: Load measurement and safety checks meet applicable requirements, allowing return to clinical service.

## If the Problem Persists

Common external loading, positioning, cable, and initialization causes have been ruled out. Remaining possibilities include load-cell sensing, signal conditioning, internal wiring, mechanical loading problems, or calibration-related faults.

- Remove the system from service.
- Label it **Out of Service**.
- Arrange qualified repair or bench evaluation.
- Use Hocoma documentation and approved calibrated test equipment.
- Restrict sensor replacement, calibration, and internal configuration changes to qualified personnel.
- Require documented load measurement and safety verification before return to service.

Knowing when to stop external troubleshooting prevents unreliable support measurements from affecting patient safety.

## Clinical Use Tip

A successful zero indication alone does not establish accurate body-weight support. Verify measurement performance before supporting another patient.

## Work Order Documentation (CCR Method)

<!-- CCR examples come from front matter. -->

## Helpful Details to Include (If Known)

<!-- rendered from front matter -->

## Final Thought

Reliable body-weight support measurement is essential for safe robotic rehabilitation. Verify the unloaded condition, inspect external loading and connections, and test accuracy before suspecting internal faults. Escalate unresolved measurement problems and document findings and verification clearly.

That is successful troubleshooting.
