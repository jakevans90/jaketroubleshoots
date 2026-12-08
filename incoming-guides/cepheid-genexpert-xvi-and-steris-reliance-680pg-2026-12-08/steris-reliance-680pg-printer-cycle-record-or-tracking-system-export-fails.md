---
schemaVersion: 1
title: "STERIS Reliance 680PG Washer-Disinfector - Printer, Cycle Record, or Tracking-System Export Fails"
issueTitle: "Printer, Cycle Record, or Tracking-System Export Fails"
description: "Troubleshoot missing cycle records, printer failures, and tracking-system communication problems involving supplies, connections, settings, or network infrastructure."
assetType: "Washer-Disinfector"
manufacturer: "STERIS"
model: "Reliance 680PG"
slug: "steris-reliance-680pg-printer-cycle-record-or-tracking-system-export-fails"
dateAdded: "2026-12-08"
taxonomyMode: "reuse"
ccr:
  complaint: "Sterile Processing reported that completed Reliance 680PG cycles were recorded locally but were not appearing in the instrument tracking system."
  cause: "Clinical Engineering found a loose external network cable at the washer communication connection."
  resolution: "Secured the cable and verified that a test cycle record appeared correctly in both the washer history and receiving tracking system."
helpfulDetails:
  - "Printer or export error message"
  - "Printer supply and cable condition"
  - "Local cycle record availability"
  - "Affected cycle identifiers"
  - "Network connection status"
  - "Receiving-system availability"
  - "Comparison with other washers"
  - "Successful test record transmission"
  - "Record integrity and traceability confirmation"
  - "Final equipment status"
---

## What This Guide Helps With

Troubleshoot missing cycle records, printer failures, and tracking-system communication problems involving supplies, connections, settings, or network infrastructure.

## Step-by-Step Troubleshooting

### 1. Protect Processing Traceability
- Notify Sterile Processing that cycle documentation may be unavailable or incomplete.
- Identify affected loads and cycle records.
- Follow facility policy for maintaining processing traceability.
- Do not assume successful disinfection solely because a cycle appears complete.
- Prevent release of loads when required verification or documentation is unavailable.

Expected outcome: Processing traceability is protected while the recording problem is investigated.

### 2. Identify the Exact Documentation Failure
- Determine whether printing fails, stored records are missing, or external tracking-system export fails.
- Check whether the problem affects all cycles or selected records.
- Identify when the issue began.
- Review displayed messages.
- Determine whether the washer still records cycle information locally.

Expected outcome: The failure is isolated to printing, local recording, or external communication.

### 3. Check Printer Supplies and Physical Condition
- Verify that the installed printer has the appropriate paper or other required supplies.
- Inspect for paper jams or damaged accessible parts.
- Confirm paper is loaded correctly.
- Check printer status indications.
- Do not use incompatible supplies or force jammed mechanisms.

Expected outcome: The printer has correct supplies and no visible mechanical obstruction.

### 4. Check Printer Power and Connections
- Verify printer power where independently supplied.
- Inspect accessible data and power cables.
- Confirm connectors are fully seated.
- Look for damaged cable insulation or loose connectors.
- Replace an externally replaceable cable with an approved known-good equivalent when appropriate.

Expected outcome: The printer has reliable power and a secure communication connection.

### 5. Verify Printer Operation
- Use an approved local print or test function if available.
- Determine whether the printer responds independently of cycle-record output.
- Check whether output is blank, incomplete, or unreadable.
- Do not alter protected service settings.
- Record the results.

Expected outcome: Printer operation is verified or a printer-specific fault is established.

### 6. Verify Local Cycle Record Availability
- Review available cycle history using authorized controls.
- Confirm that cycle identifiers, process status, and required information are present.
- Check whether records can be displayed even when they cannot be printed.
- Do not delete records, initialize storage, or reset databases.
- Record any missing or corrupted information.

Expected outcome: Local record availability and integrity are established.

### 7. Inspect External Communication Connections
- Identify whether the installed tracking interface uses an approved wired or other configured connection.
- Check accessible data cabling and network ports.
- Inspect link indicators where present.
- Compare with known working equipment or connections.
- Do not make unauthorized network changes.

Expected outcome: The physical communication connection is intact or an external connectivity problem is identified.

### 8. Coordinate Tracking-System Verification
- Ask the responsible IT or tracking-system support team to confirm system availability.
- Verify that the correct washer identity is associated with the receiving system.
- Check whether other washer-disinfectors are experiencing similar export failures.
- Determine whether records are delayed or rejected.
- Avoid changing interface addresses, mappings, or credentials without authorization.

Expected outcome: Infrastructure or receiving-system problems are identified or ruled out.

### 9. Perform End-to-End Record Verification
- Generate an authorized test record through an approved test cycle or supported test method.
- Confirm that the local record is complete.
- Verify printer output if required.
- Confirm successful transmission and correct association in the tracking system.
- Coordinate with Sterile Processing before restoring normal processing.

Expected outcome: Required documentation is accurate, retrievable, and available at its intended destination.

If end-to-end verification passes, troubleshooting can stop.

## If the Problem Persists

After checking supplies, accessible connections, local records, and receiving-system availability, common external causes have been ruled out.

Remaining possibilities include printer hardware faults, local recording or storage problems, interface configuration errors, or network application failures.

The affected recording function and washer should be managed according to facility policy, including:

- Removing the washer from service if required traceability cannot be maintained.
- Labeling it **Out of Service** when applicable.
- Sending it for repair or qualified service evaluation.
- Using STERIS documentation and approved diagnostic equipment.
- Allowing only qualified personnel to repair or configure the recording and communication systems.

Verify cycle record accuracy and complete end-to-end communication testing before return to normal operation.

Knowing when to stop external troubleshooting is proper troubleshooting.

## Clinical Use Tip

A locally completed cycle does not prove its record reached the instrument tracking system. Verify the correct cycle and load association.

## Work Order Documentation (CCR Method)

<!-- CCR examples come from front matter. -->

## Helpful Details to Include (If Known)

<!-- rendered from front matter -->

## Final Thought

Cycle documentation is part of the instrument processing record. Begin with printer supplies and external communications, verify local record integrity, coordinate with IT when necessary, and escalate unresolved recording failures. Clearly document both the technical correction and end-to-end verification.

That is successful troubleshooting.
