---
schemaVersion: 1
title: "Hocoma LokomatPro Physical Therapy Robot - Force, Torque, or Gait-Phase Sensor Is Unstable or Will Not Calibrate"
issueTitle: "Force, Torque, or Gait-Phase Sensor Is Unstable or Will Not Calibrate"
description: "Addresses unstable sensor readings, failed calibration checks, external mechanical loading, cable problems, and incorrect sensor initialization conditions."
assetType: "Physical Therapy Robot"
manufacturer: "Hocoma"
model: "LokomatPro"
slug: "hocoma-lokomatpro-force-torque-or-gait-phase-sensor-is-unstable-or-will-not-calibrate"
dateAdded: "2026-12-11"
taxonomyMode: "reuse"
ccr:
  complaint: "Therapy staff reported that the left knee force feedback was unstable and the sensor verification would not complete."
  cause: "Clinical Engineering found that an external orthosis cable was caught against the moving knee assembly and introducing mechanical interference."
  resolution: "Corrected the cable routing, secured the cable, completed approved sensor and motion verification, and returned the LokomatPro to service."
helpfulDetails:
  - "Exact sensor or calibration message"
  - "Affected joint and side"
  - "Measurement behavior"
  - "Startup and subsystem status"
  - "Orthosis adjustment condition"
  - "External loading or mechanical interference"
  - "Cable and connector condition"
  - "Verification equipment and results"
  - "Functional and safety check results"
  - "Final device status"
---

## What This Guide Helps With

Addresses unstable sensor readings, failed calibration checks, external mechanical loading, cable problems, and incorrect sensor initialization conditions.

## Step-by-Step Troubleshooting

### 1. Ensure Patient Safety and Suspend Training
- Stop training if force, torque, or gait-phase feedback becomes unreliable.
- Ensure the patient is safely supported and removed using approved procedures.
- Do not continue robotic gait training using questionable feedback measurements.
- Keep the LokomatPro out of service until the affected sensing function is verified.

Expected outcome: Patient safety is maintained, and the robot is available for controlled, unoccupied testing.

### 2. Identify the Sensor and Reported Problem
- Record the exact error message, calibration failure, or abnormal reading.
- Determine which joint, side, or measurement function is affected.
- Ask whether the problem occurs during initialization, calibration, or active training.
- Note whether the reading is unstable, consistently offset, missing, or inconsistent with observed movement.

Expected outcome: The affected sensing function and failure pattern are identified.

### 3. Verify Startup and System Readiness
- Confirm the control computer and orthosis subsystems have initialized correctly.
- Review standard status indicators for related drive, position, or communication faults.
- If authorized, perform a controlled restart with the robot unoccupied.
- Do not repeatedly run calibration when the system reports an unresolved mechanical or safety fault.

Expected outcome: The required subsystems initialize without unrelated faults that could invalidate sensor verification.

### 4. Inspect for External Mechanical Loading
- Verify that the orthosis is in the manufacturer-specified condition for the intended sensor check.
- Check for straps, cuffs, cables, or accessories applying unintended force.
- Look for obstructions or contact between the orthosis and surrounding equipment.
- Do not manually force the joints or apply improvised loads to influence the sensor reading.

Expected outcome: No unintended external force or obstruction affects the measurement.

### 5. Check Orthosis Position and Adjustment Security
- Inspect leg-length adjustments, cuffs, and external attachment hardware.
- Verify that accessible adjustments are properly secured.
- Check for visible structural damage, binding, or misalignment.
- Compare the affected side with the opposite side for unusual mechanical conditions.

Expected outcome: External mechanical components are correctly positioned and secured, with no visible condition likely to distort sensor feedback.

### 6. Inspect Accessible Sensor Connections
- Check external sensor cables and accessible connectors for damage, looseness, or strain.
- Inspect cable routing near moving joints for pinching or contact.
- Reseat only approved accessible connectors with power isolated as required.
- Do not probe internal sensor circuits or disconnect powered drive feedback connections.

Expected outcome: External sensor connections are secure, intact, and properly routed.

### 7. Verify Calibration Prerequisites and Perform Approved Testing
- Review the standard interface for calibration prerequisites and active warnings.
- Confirm that the orthosis is configured as required for the specific approved check.
- Perform only manufacturer-authorized verification or calibration procedures using approved equipment.
- Record results without altering protected coefficients or service-level parameters.
- Stop if readings remain unstable or the test fails.

Expected outcome: Sensor readings stabilize and verification meets manufacturer requirements.

### 8. Verify Normal Sensor Response and System Operation
- Perform the manufacturer-approved unoccupied functional test.
- Confirm the sensor responds consistently during the permitted test sequence.
- Verify that associated orthosis movement and safety functions operate correctly.
- Document test equipment, observed results, and final system status.

Expected outcome: The sensor passes all required checks and the robot operates normally. Troubleshooting can stop when measurement and safety verification are complete.

## If the Problem Persists

Common external causes involving unintended mechanical loading, orthosis positioning, initialization, and accessible connections have been ruled out. Remaining possibilities include sensor degradation, internal wiring, signal conditioning, drive feedback, or calibration-related faults.

- Remove the device from service.
- Label it **Out of Service**.
- Arrange qualified repair or bench evaluation.
- Evaluate the sensing system using Hocoma documentation and approved calibrated test equipment.
- Permit internal sensor repair, replacement, or calibration only by qualified personnel.
- Require documented sensor, motion-control, and safety verification before return to service.

Unreliable feedback is a valid reason to stop troubleshooting and escalate.

## Clinical Use Tip

Stable sensor readings at rest do not prove accurate measurement during motion. Complete the applicable dynamic verification before clinical use.

## Work Order Documentation (CCR Method)

<!-- CCR examples come from front matter. -->

## Helpful Details to Include (If Known)

<!-- rendered from front matter -->

## Final Thought

Force, torque, and gait-phase feedback must be reliable before robotic training resumes. Eliminate external mechanical interference and connection problems before suspecting internal sensing faults. Verify the affected measurement, escalate unsuccessful calibration, and document the findings.

That is successful troubleshooting.
