---
schemaVersion: 1
title: "Hocoma LokomatPro Physical Therapy Robot - Hip/Knee Drive Will Not Home or Reports a Position Error"
issueTitle: "Hip/Knee Drive Will Not Home or Reports a Position Error"
description: "Addresses hip or knee drive homing failures, position errors, mechanical obstructions, incorrect orthosis positioning, and external connection problems."
assetType: "Physical Therapy Robot"
manufacturer: "Hocoma"
model: "LokomatPro"
slug: "hocoma-lokomatpro-hip-knee-drive-will-not-home-or-reports-a-position-error"
dateAdded: "2026-12-11"
taxonomyMode: "reuse"
ccr:
  complaint: "Therapy staff reported that the right knee drive would not complete homing and displayed a position error during startup."
  cause: "Clinical Engineering found that a displaced external orthosis strap was obstructing the right knee assembly during initialization."
  resolution: "Repositioned and secured the strap, completed successful homing and functional verification, and returned the LokomatPro to service."
helpfulDetails:
  - "Exact position error message"
  - "Affected joint and side"
  - "Startup or training phase when the error appeared"
  - "Drive movement observed"
  - "External obstructions or mechanical damage"
  - "Cable and adjustment condition"
  - "Results of controlled homing"
  - "Safety-stop verification"
  - "Final device status"
---

## What This Guide Helps With

Addresses hip or knee drive homing failures, position errors, mechanical obstructions, incorrect orthosis positioning, and external connection problems.

## Step-by-Step Troubleshooting

### 1. Ensure Patient Safety and Remove the Device From Clinical Use
- Stop the training session immediately if the drive cannot establish or maintain its expected position.
- Ensure the patient is safely supported and transferred out of the LokomatPro using the facility's approved procedure.
- Do not attempt to reset or home the orthosis while a patient is attached.
- Prevent further patient use until the drive issue has been resolved and verified.

Expected outcome: The patient is safe, and the LokomatPro is available for controlled troubleshooting without a patient.

### 2. Confirm the Exact Homing or Position Error
- Record the displayed error message and identify whether the problem involves the left or right hip or knee drive.
- Determine whether the error occurs during startup, initial homing, or an attempted training session.
- Observe whether the affected drive attempts movement, remains stationary, or stops partway through its normal sequence.
- Do not repeatedly command motion if the drive binds, makes abnormal noise, or moves unexpectedly.

Expected outcome: The affected drive and failure conditions are identified without risking uncontrolled movement.

### 3. Verify System Power and Startup
- Inspect the external power connection and accessible system power indicators.
- Confirm the control computer and required LokomatPro subsystems have completed startup.
- Check for other active system faults that could prevent drive initialization.
- If permitted by the manufacturer's instructions, perform one controlled restart with the patient removed.

Expected outcome: The system starts normally and the drive becomes available for initialization. If homing completes without errors, proceed to final functional verification.

### 4. Inspect the Orthosis for External Obstructions
- Inspect the affected hip and knee assembly for displaced straps, loose padding, foreign objects, or accessories interfering with movement.
- Check that external orthosis components are properly positioned and secured.
- Look for visible mechanical damage, bent brackets, or misaligned external components.
- Do not force the joint through its travel or disengage internal drive mechanisms.

Expected outcome: No external obstruction or visible damage prevents the orthosis from moving through its manufacturer-approved initialization sequence.

### 5. Verify Orthosis Adjustments and External Connections
- Check that accessible leg-length adjustments, cuffs, and positioning hardware are correctly secured.
- Inspect accessible drive cable connections for looseness, damage, or strain.
- Verify that cables cannot become trapped during movement.
- Compare the affected side with the opposite side for obvious differences in external configuration.

Expected outcome: External adjustments and connections are secure, and no observable condition explains the position error.

### 6. Check Safety Conditions and Control Software
- Confirm that emergency-stop devices are released and all applicable safety conditions are satisfied.
- Review active status messages in the standard operator interface.
- Verify that the correct orthosis configuration is selected.
- Do not modify protected calibration data, motor parameters, or service settings.

Expected outcome: The system reports that normal initialization is permitted, with no outstanding external safety or configuration issue.

### 7. Perform Controlled Homing Verification
- With the orthosis unoccupied and the surrounding area clear, perform the manufacturer-approved initialization or homing sequence.
- Observe the affected joint for smooth, controlled movement.
- Confirm that the position error does not return.
- Stop immediately if movement is irregular, obstructed, or accompanied by abnormal sound.

Expected outcome: All required joints complete initialization without errors. If successful, continue to final verification.

### 8. Complete Functional Verification or Escalate
- Verify controlled orthosis movement using the approved service or operational checkout procedure.
- Confirm normal drive status, emergency-stop response, and appropriate system readiness indicators.
- Complete all required manufacturer return-to-service tests before releasing the robot.

Expected outcome: The LokomatPro completes initialization and approved functional checks without recurring errors. Troubleshooting can stop when all checks pass.

## If the Problem Persists

Common external causes have been ruled out. Remaining possibilities include drive feedback, position sensing, actuator mechanics, motor control, internal wiring, or calibration-related conditions.

- Remove the LokomatPro from service.
- Label it **Out of Service**.
- Arrange repair or bench evaluation by Hocoma-authorized or appropriately qualified service personnel.
- Evaluate the affected drive using manufacturer documentation and approved test equipment.
- Permit internal repair, calibration, or configuration changes only by qualified personnel.
- Require documented functional and safety verification before return to clinical use.

Knowing when to stop external troubleshooting is part of proper troubleshooting.

## Clinical Use Tip

Never initiate orthosis homing while a patient is secured in the LokomatPro unless the manufacturer's approved procedure specifically requires it.

## Work Order Documentation (CCR Method)

<!-- CCR examples come from front matter. -->

## Helpful Details to Include (If Known)

<!-- rendered from front matter -->

## Final Thought

Protect the patient before evaluating robotic movement. Start with external positioning, power, connections, and safety conditions before suspecting internal drive failure. Verify normal function, escalate unresolved faults, and document the complaint, cause, and resolution clearly.

That is successful troubleshooting.
