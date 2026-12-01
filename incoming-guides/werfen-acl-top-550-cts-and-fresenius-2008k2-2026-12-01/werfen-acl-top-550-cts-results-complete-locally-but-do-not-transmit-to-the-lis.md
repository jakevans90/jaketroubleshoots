---
schemaVersion: 1
title: "Werfen ACL TOP 550 CTS Coagulation Analyzer - Results Complete Locally but Do Not Transmit to the LIS"
issueTitle: "Results Complete Locally but Do Not Transmit to the LIS"
description: "Identifies analyzer-to-LIS communication failures involving network connections, interface status, transmission queues, result mapping, or infrastructure problems."
assetType: "Coagulation Analyzer"
manufacturer: "Werfen"
model: "ACL TOP 550 CTS"
slug: "werfen-acl-top-550-cts-results-complete-locally-but-do-not-transmit-to-the-lis"
dateAdded: "2026-12-01"
taxonomyMode: "reuse"
ccr:
  complaint: "Laboratory reported that completed coagulation results remained on the analyzer and were not appearing in the LIS."
  cause: "Clinical Engineering found a damaged Ethernet cable causing loss of network connectivity at the analyzer."
  resolution: "Replaced the damaged cable, verified network connectivity, and confirmed successful transmission of approved test results to the correct LIS records."
helpfulDetails:
  - "Exact communication error"
  - "Last successful transmission time"
  - "Affected assays or result types"
  - "Physical cable and connector condition"
  - "Network port and link status"
  - "Interface status"
  - "Pending or rejected result information"
  - "Network or LIS outage information"
  - "Approved test transmission results"
  - "Pending result reconciliation"
  - "Final analyzer and interface status"
---

## What This Guide Helps With

Identifies analyzer-to-LIS communication failures involving network connections, interface status, transmission queues, result mapping, or infrastructure problems.

## Step-by-Step Troubleshooting

### 1. Protect Result Reporting and Patient Care
- Notify laboratory personnel that results are not reaching the LIS.
- Determine whether affected results are being held on the analyzer.
- Establish an approved alternative reporting workflow for urgent results.
- Do not manually release or transcribe results outside laboratory procedures.
- Preserve sample identifiers, result records, and transmission information for investigation.

Expected outcome: Patient results remain traceable, and urgent clinical reporting follows an approved contingency process.

### 2. Confirm the Exact Communication Problem
- Verify that the analyzer completes testing and displays results locally.
- Determine whether all results or only certain assays fail to transmit.
- Check whether results are pending, rejected, or otherwise flagged.
- Record available communication error messages.
- Identify when the last successful transmission occurred.

Expected outcome: The communication failure is distinguished from a testing, result-validation, or order-processing problem.

### 3. Verify Physical Network Connections
- Inspect the analyzer's accessible network connection.
- Confirm that the cable is fully seated.
- Check for damaged connectors, crushed cable sections, or loose patch connections.
- Observe available network link indicators.
- If authorized, substitute a verified compatible network cable.

Expected outcome: The analyzer has a stable physical network connection.

If a damaged cable caused the failure, replace it and complete end-to-end result verification before stopping.

### 4. Check Network Infrastructure Status
- Identify the connected network port and location.
- Verify that the appropriate network equipment is operating.
- Check for known network outages or infrastructure maintenance.
- Coordinate with IT to verify the assigned network connection.
- Do not move the analyzer to an unapproved network or make unauthorized VLAN changes.

Expected outcome: The analyzer's required network connection is available and supported by the appropriate infrastructure.

### 5. Review Analyzer Communication Status
- Check available analyzer interface or communication indicators.
- Review transmission messages or logs accessible through authorized functions.
- Determine whether results are waiting in a queue.
- Check for communication failures, connection timeouts, or rejected messages.
- Avoid deleting queued results during troubleshooting.

Expected outcome: The status of unsent or rejected results is identified.

### 6. Verify LIS Interface Availability
- Contact laboratory IT or LIS support.
- Confirm that the receiving interface and associated services are operational.
- Determine whether other analyzers are also experiencing transmission problems.
- Check whether recent LIS maintenance or interface changes coincide with the failure.
- Have IT verify approved addressing, routing, and service availability when applicable.

Expected outcome: The problem is isolated to the analyzer connection, interface service, or receiving system.

### 7. Check Result Release and Order Mapping
- Have laboratory personnel verify that affected results satisfy the configured release conditions.
- Determine whether results are awaiting validation or other authorized review.
- Confirm that orders and specimen identifiers match the expected LIS records.
- Identify whether only particular assays or result types are rejected.
- Do not change validated result mapping or release rules without authorization.

Expected outcome: Result-holding conditions and identification problems are distinguished from communication failures.

### 8. Verify Communication Recovery
- After correcting an identified network or interface problem, confirm that the connection is restored.
- Use an approved nonpatient test order and result to verify communication.
- Check whether the transmitted result reaches the expected LIS record.
- Verify that identifiers, assay names, units, flags, and result information are correct.
- Review pending results with laboratory personnel before any authorized retransmission to prevent duplicate or misassigned results.

Expected outcome: Result transmission completes correctly without duplicate or incorrect patient records.

### 9. Complete End-to-End Verification
- Confirm that the analyzer continues testing normally.
- Verify that communication remains stable.
- Have laboratory personnel reconcile any previously held results.
- Confirm that approved verification results appear correctly in the LIS.
- Document the restored communication path.

Expected outcome: Analyzer results reach the correct LIS records, pending results are reconciled, and laboratory personnel approve the workflow.

If the complete communication path is verified and the problem does not recur, troubleshooting can stop.

## If the Problem Persists

Physical network connections, available interface indicators, result release conditions, and common infrastructure causes have been checked.

Remaining possibilities include analyzer interface software, application configuration, network infrastructure, middleware, or LIS service problems.

The analyzer or affected interface should be:

- Removed from normal electronic result-reporting service and clearly identified as **Out of Service** for the affected communication function.
- Sent for authorized repair or bench evaluation if analyzer hardware or software failure is suspected.
- Investigated jointly with Werfen support, networking personnel, and LIS support.
- Evaluated using approved manufacturer documentation and authorized diagnostic equipment.
- Repaired or configured only by qualified personnel.
- Returned to normal reporting service only after successful end-to-end transmission and record reconciliation.

Do not bypass interface validation or modify protected network and LIS configuration settings without authorization.

Knowing when to stop external troubleshooting is proper troubleshooting.

## Clinical Use Tip

A result displayed correctly on the analyzer is not proof of successful reporting. Verify the receiving LIS record and patient association before restoring the normal workflow.

## Work Order Documentation (CCR Method)

<!-- CCR examples come from front matter. -->

## Helpful Details to Include (If Known)

<!-- rendered from front matter -->

## Final Thought

LIS communication failures require protecting result traceability and separating analyzer operation from network, interface, and receiving-system problems. Verify the entire reporting path before assuming internal failure, escalate appropriately, and document the resolution.

That is successful troubleshooting.
