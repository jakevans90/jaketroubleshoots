---
schemaVersion: 1
title: "Omnicell XR2 Medication Dispensing Robot - XR2 Controller, Server, or UPS Will Not Recover After Power Loss"
issueTitle: "XR2 Controller, Server, or UPS Will Not Recover After Power Loss"
description: "Troubleshoot failed power-loss recovery involving facility power, external connections, UPS status, controller startup, server availability, or communication restoration."
assetType: "Medication Dispensing Robot"
manufacturer: "Omnicell"
model: "XR2"
slug: "omnicell-xr2-xr2-controller-server-or-ups-will-not-recover-after-power-loss"
dateAdded: "2026-12-10"
taxonomyMode: "reuse"
ccr:
  complaint: "Pharmacy reported that the XR2 controller remained unavailable following a facility power interruption."
  cause: "Clinical Engineering identified a UPS fault condition that prevented the connected controller from receiving normal power."
  resolution: "Qualified personnel restored the approved power arrangement after UPS service, and Clinical Engineering verified normal controller startup and authorized test processing with pharmacy confirmation of inventory accuracy."
helpfulDetails:
  - "Date and time of power interruption"
  - "Components affected"
  - "Facility power status"
  - "Power cord and connection condition"
  - "UPS indicators and fault messages"
  - "Controller startup behavior"
  - "Server and application status"
  - "Network connectivity"
  - "Pending medication transactions"
  - "Inventory reconciliation"
  - "Approved recovery actions"
  - "Final functional and communication tests"
  - "Final device status"
---

## What This Guide Helps With

Troubleshoot failed power-loss recovery involving facility power, external connections, UPS status, controller startup, server availability, or communication restoration.

## Step-by-Step Troubleshooting

### 1. Protect Medication Operations Following Power Loss
- Notify pharmacy leadership that the XR2 has not recovered normally.
- Confirm whether medication dispensing, replenishment, or inventory processing is interrupted.
- Activate approved pharmacy downtime procedures.
- Prevent automated operation until transaction states and medication inventory are verified.
- Do not attempt robotic motion immediately after an uncontrolled shutdown.

Expected outcome: Medication distribution continues through an approved alternate process, and incomplete transactions remain controlled.

### 2. Confirm the Scope of the Power Failure
- Ask when the original power interruption occurred.
- Determine whether the XR2, external server, connected peripherals, or UPS are affected.
- Identify which components have recovered and which remain unavailable.
- Record displayed messages, indicator lights, and abnormal startup behavior.
- Determine whether multiple nearby systems experienced the same outage.

Expected outcome: The power-recovery failure is localized to an identifiable system or shared infrastructure.

### 3. Verify Facility AC Power
- Check the approved power source and visible power connection.
- Confirm the power cord and connector are secure and undamaged.
- Have qualified personnel verify the outlet using approved test equipment when necessary.
- Check with Facilities for a circuit outage or upstream power problem.
- Do not relocate equipment to an unapproved power source.

Expected outcome: The required facility power source is present and stable.

### 4. Inspect External Power Connections
- Inspect accessible power cords, plugs, and power-distribution connections.
- Look for physical damage, loose connections, discoloration, or evidence of overheating.
- Verify that external components are connected to their intended approved power sources.
- Stop if there is burning odor, visible damage, unusual heat, or evidence of electrical arcing.

Expected outcome: External power connections are intact and show no evidence of unsafe operation.

### 5. Verify UPS Condition
- Identify the UPS supplying the affected equipment, if present.
- Check available indicators for normal AC operation, battery operation, fault, or overload.
- Determine whether the UPS is supplying its intended connected load.
- Review available UPS status information without changing protected settings.
- Do not open the UPS enclosure, bypass protection, or perform battery replacement outside approved service procedures.

Expected outcome: The UPS operates normally or its failure is identified for authorized service.

### 6. Check Controller and Server Startup
- Verify normal power indicators on the controller and relevant server equipment.
- Observe whether startup completes or repeatedly restarts.
- Record displayed errors and the point at which startup stops.
- Confirm any associated external display or peripheral connections are secure.
- Do not repeatedly power-cycle equipment while incomplete medication transactions remain unresolved.

Expected outcome: The affected controller or server completes normal startup, or its startup fault is documented.

### 7. Verify Communication and Application Availability
- Confirm accessible network connections remain secure.
- Coordinate with IT to verify required network and server availability.
- Have authorized application personnel confirm that the expected XR2 services are available.
- Determine whether the application reports pending recovery or transaction errors.
- Do not change server configuration, restore databases, or modify software services without authorization.

Expected outcome: Required applications and communication paths are available for the approved recovery process.

### 8. Coordinate Manufacturer-Approved Recovery
- Coordinate recovery with pharmacy, IT, and Omnicell support as necessary.
- Follow the authorized recovery sequence for the installed XR2 configuration.
- Preserve available transaction and error information.
- Have pharmacy personnel review incomplete transfers, pending dispensing requests, and inventory differences before restoring automation.
- Do not assume an apparent successful reboot means the robotic workflow is safe to resume.

Expected outcome: The XR2 reaches its normal operating state with incomplete transactions identified and reconciled.

### 9. Perform Final Functional and Transaction Verification
- Verify stable power and normal UPS status.
- Confirm the controller, applicable applications, and connected services are operational.
- Coordinate an approved test transaction.
- Confirm robotic operation completes normally.
- Verify medication identity, destination, transaction history, and inventory updates with pharmacy personnel.
- Confirm any connected interface successfully processes the test transaction.

Expected outcome: Normal power, application operation, robotic function, and medication tracking are restored. If all checks pass, troubleshooting can stop.

### 10. Escalate Unresolved Recovery Problems
- Stop recovery attempts if power instability, repeated restarts, application failures, or unexplained inventory conditions continue.
- Preserve startup messages and relevant logs.
- Escalate electrical infrastructure problems to Facilities and IT infrastructure.
- Refer UPS, controller, server, or XR2-specific failures to the appropriate qualified service team.
- Do not perform internal power-supply or board-level repairs.

Expected outcome: The unresolved system remains unavailable for medication automation until qualified personnel complete service and verification.

## If the Problem Persists

Common external causes involving facility power, accessible connections, UPS status, basic startup, network connectivity, and approved recovery procedures have been investigated.

Remaining possibilities include internal power components, UPS battery or electronics, controller hardware, server storage or operating-system faults, software services, or database recovery problems.

The XR2 or affected supporting equipment should be:

- Removed from service.
- Labeled **Out of Service**.
- Sent for authorized repair or service evaluation as appropriate.
- Evaluated using Omnicell and applicable equipment-manufacturer documentation with approved electrical and diagnostic test equipment.
- Repaired or configured only by qualified personnel.

Return to service requires verification of stable power, any applicable UPS functions, normal application startup, safe robotic operation, complete transaction processing, and pharmacy-confirmed inventory integrity.

Knowing when to stop external troubleshooting is proper troubleshooting.

## Clinical Use Tip

After an uncontrolled shutdown, confirm medication inventory and incomplete transactions before resuming automation; restarting the controller alone does not establish dispensing readiness.

## Work Order Documentation (CCR Method)

<!-- CCR examples come from front matter. -->

## Helpful Details to Include (If Known)

<!-- rendered from front matter -->

## Final Thought

Power-loss recovery requires more than restoring electrical power. Maintain medication continuity, verify external power and supporting infrastructure before assuming internal failure, confirm transaction and inventory integrity, escalate unresolved problems, and document the complete recovery process.

That is successful troubleshooting.
