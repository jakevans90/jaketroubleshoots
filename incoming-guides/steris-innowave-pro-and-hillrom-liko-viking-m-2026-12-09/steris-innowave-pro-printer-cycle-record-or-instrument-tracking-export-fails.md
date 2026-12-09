---
schemaVersion: 1
title: "STERIS InnoWave Pro Ultrasonic Cleaner - Printer, Cycle Record, or Instrument-Tracking Export Fails"
issueTitle: "Printer, Cycle Record, or Instrument-Tracking Export Fails"
description: "Troubleshoot missing printed records or tracking exports caused by printer problems, connections, configuration, or network and software interruptions."
assetType: "Ultrasonic Cleaner"
manufacturer: "STERIS"
model: "InnoWave Pro"
slug: "steris-innowave-pro-printer-cycle-record-or-instrument-tracking-export-fails"
dateAdded: "2026-12-09"
taxonomyMode: "reuse"
ccr:
  complaint: "Sterile Processing reported that completed InnoWave Pro cycle records were not appearing in the instrument-tracking system."
  cause: "Clinical Engineering found a disconnected external network cable at the cleaner's communication connection."
  resolution: "The cable was securely reconnected, authorized test-record transmission was verified at the receiving system, and normal reporting was restored."
helpfulDetails:
  - "Printer, local history, or export affected"
  - "Exact displayed error"
  - "Cycle completion status"
  - "Availability of local records"
  - "Printer status and paper condition"
  - "External cable condition"
  - "Destination system affected"
  - "Receiving-system status"
  - "Test record transmission results"
  - "Final reporting status"
---

## What This Guide Helps With

Troubleshoot missing printed records or tracking exports caused by printer problems, connections, configuration, or network and software interruptions.

## Step-by-Step Troubleshooting

### 1. Protect Processing Traceability
- Notify Sterile Processing that cycle documentation or tracking may be incomplete.
- Follow facility procedures for retaining and reconciling affected records.
- Do not assume a cleaning cycle failed solely because reporting failed.
- Do not release loads when required cycle evidence cannot be established.
- Use an approved alternate documentation method when permitted.

Expected outcome: Instrument processing records remain controlled while reporting is investigated.

### 2. Identify the Reporting Failure
- Determine whether the problem involves a printer, local cycle history, or an external instrument-tracking system.
- Record whether the cycle completed successfully.
- Identify when the failure began.
- Check whether every cycle is affected.
- Record any displayed communication or reporting error.

Expected outcome: The affected record path is clearly identified.

### 3. Verify the Cleaner Is Operating Normally
- Confirm the touchscreen responds.
- Verify the equipment is not experiencing repeated resets or power interruptions.
- Review locally available cycle status information.
- Determine whether records are present locally but missing from the external system.

Expected outcome: A general equipment problem is distinguished from an isolated reporting problem.

### 4. Inspect the Printer, If Installed
- Confirm the printer has power.
- Check paper availability, loading, and obvious jams.
- Inspect accessible printer connections.
- Check printer status indicators.
- Use a supported printer test function when available.

Expected outcome: The printer is powered, supplied, connected, and capable of operating normally.

### 5. Inspect External Data Connections
- Check accessible network, serial, USB, or other installed communication connections as applicable.
- Inspect cables for damage.
- Verify plugs are fully seated.
- Check for disconnected or damaged ports.
- Do not change network connections without coordinating with the appropriate support team.

Expected outcome: The installed communication path is physically intact.

### 6. Check Record Availability and Identification
- Review the cycle history available through authorized controls.
- Confirm the required record exists locally.
- Check the displayed equipment identification and relevant cycle information.
- Determine whether the problem affects one destination or all destinations.
- Do not delete or overwrite records while troubleshooting.

Expected outcome: Clinical Engineering determines where the record is available and where transmission or printing fails.

### 7. Coordinate With IT or Tracking-System Support
- Verify whether the receiving system is operational.
- Ask whether other connected equipment is experiencing the same issue.
- Have authorized support personnel check the receiving application and communication infrastructure.
- Do not modify IP addresses, network security settings, or protected integration configuration without an approved change process.

Expected outcome: Infrastructure or receiving-system problems are separated from equipment-side failures.

### 8. Perform an Approved Reporting Test
- Use an available test record or approved functional test.
- Confirm printing or transmission at the intended destination.
- Verify that the record is complete, readable, and associated with the correct equipment and cycle.
- Avoid creating or altering production records improperly.

Expected outcome: The required record reaches its destination accurately. If the original problem is corrected and functional verification passes, troubleshooting can stop.

### 9. Escalate Persistent Reporting Failures
- Document the successful and unsuccessful reporting paths.
- Record affected destinations and relevant communication indicators.
- Do not attempt unauthorized software, database, or interface repairs.

Expected outcome: The unresolved reporting problem is documented for qualified service or IT evaluation.

## If the Problem Persists

After verifying the printer, physical connections, locally available records, and receiving-system status, remaining causes may involve printer hardware, software interfaces, communication configuration, databases, or network infrastructure.

The cleaner should be:

- Removed from service and labeled **Out of Service** when required traceability cannot be maintained under an approved alternative process.
- Sent for qualified repair or bench evaluation when an equipment-side failure is suspected.
- Evaluated using STERIS documentation and approved diagnostic tools.
- Repaired or configured only by qualified personnel.
- Returned to routine service after successful reporting verification and reconciliation of affected records.

Knowing when to involve IT, the tracking-system provider, or STERIS is appropriate troubleshooting.

## Clinical Use Tip

Verify both cycle completion and record delivery. A successful cleaning cycle and a successful tracking-system export are separate conditions.

## Work Order Documentation (CCR Method)

<!-- CCR examples come from front matter. -->

## Helpful Details to Include (If Known)

<!-- rendered from front matter -->

## Final Thought

Protect instrument traceability by separating processing performance from documentation failures. Check printers and physical connections first, verify the complete reporting path, involve the appropriate support teams, and document the results.

That is successful troubleshooting.
