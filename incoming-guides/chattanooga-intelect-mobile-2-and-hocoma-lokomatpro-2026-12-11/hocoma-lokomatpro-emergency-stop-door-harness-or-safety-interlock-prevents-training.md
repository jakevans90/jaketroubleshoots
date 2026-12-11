---
schemaVersion: 1
title: "Hocoma LokomatPro Physical Therapy Robot - Emergency Stop, Door, Harness, or Safety Interlock Prevents Training"
issueTitle: "Emergency Stop, Door, Harness, or Safety Interlock Prevents Training"
description: "Addresses training lockouts caused by emergency-stop activation, applicable access interlocks, harness positioning, safety conditions, or external connection problems."
assetType: "Physical Therapy Robot"
manufacturer: "Hocoma"
model: "LokomatPro"
slug: "hocoma-lokomatpro-emergency-stop-door-harness-or-safety-interlock-prevents-training"
dateAdded: "2026-12-11"
taxonomyMode: "reuse"
ccr:
  complaint: "Therapy staff reported that the LokomatPro would not initiate training and displayed an emergency-stop warning."
  cause: "Clinical Engineering found that an accessible emergency-stop control remained engaged after the previous training session."
  resolution: "Confirmed the area was safe, reset the control using the approved procedure, verified emergency-stop operation and system readiness, and returned the robot to service."
helpfulDetails:
  - "Exact safety warning"
  - "Identified emergency-stop or interlock device"
  - "Installed safety features"
  - "State of applicable access components"
  - "Harness and suspension condition"
  - "External connector condition"
  - "Reset response"
  - "Results of safety-function testing"
  - "Recurrence of the warning"
  - "Final device status"
---

## What This Guide Helps With

Addresses training lockouts caused by emergency-stop activation, applicable access interlocks, harness positioning, safety conditions, or external connection problems.

## Step-by-Step Troubleshooting

### 1. Ensure Patient Safety and Maintain the Training Lockout
- Do not bypass or defeat an emergency stop, access interlock, or other safety mechanism to initiate training.
- If a patient is attached, ensure the patient is safely supported and removed using approved procedures.
- Keep the robot unavailable for clinical use until the safety condition is understood.
- Treat any unexpected safety activation as a potentially significant equipment fault.

Expected outcome: Patient safety is established, and the system remains prevented from performing unsafe movement.

### 2. Identify the Exact Safety Condition
- Record the displayed warning, status message, or safety indicator.
- Determine whether the lockout occurs at startup, during patient preparation, or after training begins.
- Identify which emergency-stop device, access interlock, harness-related condition, or subsystem the software identifies.
- Verify which optional safety features are installed on the particular LokomatPro configuration.

Expected outcome: The active safety condition and affected subsystem are identified.

### 3. Inspect Emergency-Stop Devices
- Inspect each accessible emergency-stop control for physical damage or visible activation.
- Determine whether any control was intentionally activated during patient handling.
- Reset only according to the manufacturer's approved procedure after confirming the movement area is safe.
- Never tape, wedge, disconnect, or otherwise defeat a safety control.

Expected outcome: All emergency-stop devices are physically intact and show their correct permitted operating state.

### 4. Inspect Applicable Access Doors, Guards, and Interlocks
- Check any installed safety doors, guards, or access components identified by the system.
- Look for obstructions, loose hardware, damage, or misalignment.
- Verify that accessible components close and secure normally.
- Do not manually actuate an interlock sensor to simulate a closed guard.

Expected outcome: Installed access components are properly secured without forcing or bypassing an interlock.

### 5. Check Harness and Suspension Conditions
- Inspect the patient harness, suspension straps, and attachment points for proper positioning and visible damage.
- Verify that required support components are secured according to the approved setup procedure.
- Look for twisted straps, trapped fabric, or components interfering with safety-related movement.
- Do not place a patient into an unverified support arrangement.

Expected outcome: Harness and support components are correctly positioned, undamaged, and free from external interference.

### 6. Verify External Connections and Subsystem Readiness
- Inspect accessible connections associated with the affected safety device or subsystem.
- Confirm that the control computer, body-weight support, treadmill, and orthosis report their expected readiness states.
- Review standard software messages for unmet startup or safety prerequisites.
- Do not alter safety input assignments or restricted interlock configuration.

Expected outcome: External connections are secure, required subsystems are initialized, and no unexplained safety condition remains.

### 7. Perform Approved Safety Reset and Functional Testing
- With the system unoccupied, attempt the approved safety reset or initialization procedure.
- Verify that the original lockout clears only when the required safety conditions are satisfied.
- Test applicable emergency-stop and safety functions using the manufacturer-approved procedure.
- Confirm that the system prevents motion when a tested safety condition is intentionally activated under controlled test conditions.

Expected outcome: Safety functions respond correctly, and normal operation becomes available only when all required conditions are satisfied.

### 8. Complete Return-to-Service Verification
- Verify the system completes its normal startup and required functional checks.
- Confirm there are no recurring interlock warnings.
- Document safety-device operation and the final status.
- Do not return the robot to service if an interlock operates inconsistently.

Expected outcome: All installed safety functions operate as intended, and the LokomatPro is ready for clinical use. Troubleshooting can stop.

## If the Problem Persists

Common external causes involving emergency-stop controls, guards, harness positioning, connections, and initialization have been ruled out. Remaining possibilities include safety-control circuitry, interlock sensing, internal communication, or service-level configuration faults.

- Remove the device from service.
- Label it **Out of Service**.
- Arrange qualified repair or bench evaluation.
- Use Hocoma documentation and approved safety test equipment.
- Permit internal interlock repair or configuration only by qualified personnel.
- Require complete applicable safety-system and functional verification before return to service.

An unresolved safety lockout must never be treated as an inconvenience to work around. Knowing when to stop is proper troubleshooting.

## Clinical Use Tip

A cleared safety warning does not prove that the protective function works. Verify the appropriate safety response before releasing the robot.

## Work Order Documentation (CCR Method)

<!-- CCR examples come from front matter. -->

## Helpful Details to Include (If Known)

<!-- rendered from front matter -->

## Final Thought

Safety interlocks protect patients and staff from unintended robotic movement. Identify and correct external causes without bypassing protective devices. Verify the actual safety function, escalate unresolved conditions, and document the findings and final disposition.

That is successful troubleshooting.
