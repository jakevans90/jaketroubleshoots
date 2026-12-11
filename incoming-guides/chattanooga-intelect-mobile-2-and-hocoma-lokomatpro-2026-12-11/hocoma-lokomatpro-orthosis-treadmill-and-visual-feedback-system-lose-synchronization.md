---
schemaVersion: 1
title: "Hocoma LokomatPro Physical Therapy Robot - Orthosis, Treadmill, and Visual-Feedback System Lose Synchronization"
issueTitle: "Orthosis, Treadmill, and Visual-Feedback System Lose Synchronization"
description: "Addresses synchronization failures involving robotic gait movement, treadmill operation, visual feedback, software timing, and external communication connections."
assetType: "Physical Therapy Robot"
manufacturer: "Hocoma"
model: "LokomatPro"
slug: "hocoma-lokomatpro-orthosis-treadmill-and-visual-feedback-system-lose-synchronization"
dateAdded: "2026-12-11"
taxonomyMode: "reuse"
ccr:
  complaint: "Therapy staff reported that the LokomatPro visual-feedback display intermittently froze while the treadmill and orthosis continued operating."
  cause: "Clinical Engineering found a loose external video connection between the approved control computer and visual-feedback display."
  resolution: "Secured the video connection, verified continuous visual feedback during approved unoccupied synchronization testing, confirmed safety functions, and returned the LokomatPro to service."
helpfulDetails:
  - "Affected synchronization components"
  - "Exact warning or communication error"
  - "Training mode and settings"
  - "Physical movement versus visual-feedback behavior"
  - "Treadmill belt and orthosis condition"
  - "External communication cable condition"
  - "Display and video connection condition"
  - "Subsystem initialization results"
  - "Unoccupied synchronization test results"
  - "Emergency-stop verification"
  - "Final device status"
---

## What This Guide Helps With

Addresses synchronization failures involving robotic gait movement, treadmill operation, visual feedback, software timing, and external communication connections.

## Step-by-Step Troubleshooting

### 1. Ensure Patient Safety and Stop Training
- Stop the training session if orthosis movement, treadmill speed, or visual feedback becomes inconsistent.
- Ensure the patient is safely supported and removed using the approved procedure.
- Do not attempt to correct synchronization while the patient remains attached.
- Keep the system unavailable for clinical use until coordinated movement is verified.

Expected outcome: The patient is safe, and all affected subsystems are available for controlled troubleshooting without a patient.

### 2. Identify Which Systems Are Out of Synchronization
- Ask therapy staff whether the orthosis and treadmill move incorrectly relative to each other or whether the visual feedback alone appears delayed.
- Record when the problem occurs: startup, beginning of training, speed changes, or continuous operation.
- Note whether the problem is constant, intermittent, or associated with a specific training mode.
- Record any software warnings or communication errors.

Expected outcome: The failure is identified as a physical-motion synchronization issue, a visual-feedback issue, or a combination of both.

### 3. Verify Power and Subsystem Initialization
- Inspect accessible power connections and operating indicators.
- Confirm the control computer, treadmill, and orthosis complete normal initialization.
- Check that any installed visual-feedback equipment also starts correctly.
- Review standard status messages for subsystems that failed to initialize.
- Perform a controlled restart only when authorized and the system is unoccupied.

Expected outcome: All required subsystems complete startup and report normal readiness.

### 4. Inspect Treadmill and Orthosis Movement Areas
- Check the treadmill belt for damage, abnormal tracking, debris, or external interference.
- Inspect the orthosis for loose straps, obstructing accessories, or damaged external components.
- Confirm that accessible adjustments are properly secured.
- Do not manually force robotic joints or adjust internal drive mechanisms.

Expected outcome: No external obstruction or visible mechanical defect interferes with coordinated motion.

### 5. Inspect External Communication Connections
- Check accessible cables connecting the control computer, treadmill, visual-feedback equipment, and other installed components.
- Look for loose connectors, damaged insulation, pinched cables, or excessive strain.
- Inspect network connections and link indicators where applicable.
- Reseat only approved accessible connections after placing the system in the required safe state.

Expected outcome: External communication paths and connections are intact and secure.

### 6. Verify Visual-Feedback Equipment
- Confirm the display or projection system receives power and shows the expected application output.
- Check external video connections and any approved display peripherals.
- Look for freezing, delayed updates, blank screens, or intermittent image loss.
- Determine whether the visual problem occurs while the treadmill and orthosis otherwise operate normally.
- Do not install graphics drivers, alter protected display configurations, or replace system software without authorization.

Expected outcome: Visual-feedback equipment operates consistently, and any remaining problem can be distinguished from physical-motion synchronization.

### 7. Check Software Mode and Configuration
- Review the active training mode and displayed gait-related settings.
- Verify the intended visual-feedback application or module is selected and initialized.
- Confirm that the application reports normal communication with the installed subsystems.
- Check standard software messages for communication timeouts or incomplete initialization.
- Do not modify protected timing offsets, motor-control parameters, or synchronization settings.

Expected outcome: The standard software configuration is consistent with the intended operating mode, without active synchronization warnings.

### 8. Perform Controlled Unoccupied Synchronization Verification
- Clear the movement area and follow the manufacturer-approved test procedure.
- Verify treadmill and orthosis coordination under permitted unoccupied test conditions.
- Observe visual-feedback response during the same approved test, if supported.
- Determine whether movement and visual feedback remain consistent during permitted changes in test operation.
- Stop immediately if physical motion becomes unexpected or unsafe.

Expected outcome: The treadmill and orthosis remain synchronized, and the visual-feedback system responds appropriately without freezing or delay beyond manufacturer requirements.

### 9. Complete Final Functional and Safety Verification
- Confirm that the original synchronization issue does not recur.
- Verify that each required subsystem reports normal operational status.
- Test applicable emergency-stop and protective functions according to the approved procedure.
- Document tested modes, observed results, and any corrective action.
- Do not return the robot to service if synchronization remains intermittent.

Expected outcome: All applicable synchronization, communication, visual-feedback, and safety checks pass. Troubleshooting can stop, and the system may be returned to clinical use.

## If the Problem Persists

Common external causes involving startup, connections, mechanical interference, peripheral equipment, and accessible software settings have been ruled out.

Remaining possibilities include internal communication faults, controller timing, drive feedback, treadmill control, software compatibility, or visual-processing problems.

- Remove the LokomatPro from service.
- Label it **Out of Service**.
- Arrange repair or bench evaluation by Hocoma-authorized or appropriately qualified service personnel.
- Use manufacturer documentation and approved diagnostic and test equipment.
- Restrict synchronization calibration, controller configuration, software repair, and internal component replacement to qualified personnel.
- Require documented coordinated-motion, visual-feedback, and safety verification before return to service.

Knowing when to stop external troubleshooting is essential when robotic movement and system feedback cannot be relied upon.

## Clinical Use Tip

Verify the entire motion and feedback path. A functioning display does not establish that treadmill speed and orthosis movement are synchronized.

## Work Order Documentation (CCR Method)

<!-- CCR examples come from front matter. -->

## Helpful Details to Include (If Known)

<!-- rendered from front matter -->

## Final Thought

Safe robotic rehabilitation requires coordinated mechanical movement and dependable feedback. Separate actual motion problems from visual-display problems, eliminate external causes first, and verify the complete system before clinical use. Escalate unresolved synchronization faults and document the complaint, findings, corrective action, and final test results.

That is successful troubleshooting.
