---
schemaVersion: 1
title: "Omnicell XR2 Medication Dispensing Robot - Reject Bin, Exception Queue, or Manual Recovery Will Not Clear"
issueTitle: "Reject Bin, Exception Queue, or Manual Recovery Will Not Clear"
description: "Troubleshoot unresolved medication exceptions involving rejected inventory, incomplete recovery transactions, access conditions, queue processing, or system communication."
assetType: "Medication Dispensing Robot"
manufacturer: "Omnicell"
model: "XR2"
slug: "omnicell-xr2-reject-bin-exception-queue-or-manual-recovery-will-not-clear"
dateAdded: "2026-12-10"
taxonomyMode: "reuse"
ccr:
  complaint: "Pharmacy reported that the XR2 reject exception remained active after staff removed the rejected medication."
  cause: "Clinical Engineering and pharmacy found that the associated recovery transaction had not been completed."
  resolution: "Pharmacy completed the authorized recovery transaction, and Clinical Engineering verified that the exception cleared and inventory records matched the reconciled medication."
helpfulDetails:
  - "Exact exception message"
  - "Medication and transaction identifier"
  - "Physical reject-area condition"
  - "Medication disposition"
  - "Door and access status"
  - "Pending recovery action"
  - "Interface communication status"
  - "Recovery results"
  - "Inventory reconciliation"
  - "Final functional verification"
  - "Final device status"
---

## What This Guide Helps With

Troubleshoot unresolved medication exceptions involving rejected inventory, incomplete recovery transactions, access conditions, queue processing, or system communication.

## Step-by-Step Troubleshooting

### 1. Protect Medication Accountability
- Notify pharmacy personnel that rejected medication or an unresolved exception is preventing normal processing.
- Prevent affected medication from being automatically redistributed.
- Have pharmacy personnel account for all medication associated with the exception.
- Follow approved handling procedures for medication requiring special inventory controls.
- Do not force-clear an exception or manually modify its database record.

Expected outcome: Medication involved in the exception remains controlled and traceable.

### 2. Identify the Exact Exception
- Record the displayed exception message.
- Identify the affected medication, transaction, and location when available.
- Determine whether the problem involves a physical reject location, an electronic queue, or an incomplete recovery operation.
- Check whether multiple exceptions appeared after the same event.

Expected outcome: The unresolved exception is associated with a specific condition or transaction.

### 3. Review Available Exception Information
- Coordinate with authorized pharmacy personnel to review the exception history.
- Look for missing medication verification, interrupted transfers, incomplete acknowledgments, or pending inventory reconciliation.
- Compare available transaction status with the actual medication disposition.
- Preserve relevant records before recovery actions.

Expected outcome: The exception's origin and outstanding action are identified.

### 4. Inspect Accessible Reject Areas
- Place equipment in the approved safe access condition.
- Have authorized personnel inspect accessible reject locations.
- Look for improperly positioned medication, damaged packages, or foreign material.
- Confirm that any rejected medication is identified and handled through the approved pharmacy process.
- Do not reach into restricted robotic areas.

Expected outcome: Rejected medication is accounted for, and accessible reject areas have no visible obstruction.

### 5. Verify Access and Status Detection
- Confirm doors and guards associated with authorized reject handling are properly closed.
- Inspect accessible latches and status indicators.
- Determine whether the system still reports an occupied or inaccessible condition after the approved physical action.
- Do not bypass occupancy sensors or interlocks.

Expected outcome: The system accurately recognizes the physical state of the accessible reject area.

### 6. Verify Recovery Workflow and Communication
- Ask pharmacy personnel to confirm whether all required authorized recovery steps were completed.
- Check whether an associated transaction remains pending or awaiting acknowledgment.
- Verify applicable communication status with the pharmacy-management system.
- Do not repeatedly retry recovery steps when the resulting transaction state is uncertain.

Expected outcome: Required recovery actions and transaction acknowledgments are complete.

### 7. Perform Controlled Exception Clearance
- Have authorized personnel execute the approved exception-clearance procedure.
- Confirm the system's displayed status changes appropriately.
- Verify that medication inventory and location records remain accurate.
- Run an authorized test transaction if necessary to confirm normal processing.

Expected outcome: The exception clears without creating an unexplained inventory difference. If normal operation and inventory accuracy are verified, troubleshooting can stop.

### 8. Escalate Persistent Exceptions
- If the exception remains despite completed approved steps, stop the affected operation.
- Preserve transaction identifiers, screenshots, and relevant logs.
- Escalate possible sensing, transaction-state, or software problems to Omnicell.
- Do not use unauthorized service functions to clear the queue.

Expected outcome: The unresolved exception is preserved for investigation and does not compromise medication accountability.

## If the Problem Persists

Common external causes involving medication disposition, accessible reject areas, access conditions, recovery steps, and communications have been checked.

Remaining possibilities include status sensing, transaction synchronization, database processing, or application-state faults.

The affected XR2 workflow should be:

- Removed from service.
- Labeled **Out of Service**.
- Referred for authorized repair or service evaluation.
- Evaluated using Omnicell documentation and approved diagnostic equipment.
- Repaired or configured only by qualified personnel.

Return to service requires successful exception handling, accurate inventory reconciliation, and pharmacy confirmation of normal transaction processing.

Knowing when to stop external troubleshooting is proper troubleshooting.

## Clinical Use Tip

Clearing an error message does not establish that the medication was accounted for; verify the physical item and corresponding transaction before releasing the workflow.

## Work Order Documentation (CCR Method)

<!-- CCR examples come from front matter. -->

## Helpful Details to Include (If Known)

<!-- rendered from front matter -->

## Final Thought

Unresolved exceptions require preserving medication accountability while distinguishing physical reject conditions from electronic transaction states. Check approved external recovery conditions first, verify inventory before resuming, escalate persistent faults, and document the complete event.

That is successful troubleshooting.
