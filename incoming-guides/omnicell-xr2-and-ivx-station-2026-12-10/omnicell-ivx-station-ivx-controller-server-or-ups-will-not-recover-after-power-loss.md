---
schemaVersion: 1
title: "Omnicell IVX Station IV Compounding Robot - IVX Controller, Server, or UPS Will Not Recover After Power Loss"
issueTitle: "IVX Controller, Server, or UPS Will Not Recover After Power Loss"
description: "Troubleshoot unsuccessful startup or system recovery involving AC power, UPS operation, controller status, server availability, or network connectivity."
assetType: "IV Compounding Robot"
manufacturer: "Omnicell"
model: "IVX Station"
slug: "omnicell-ivx-station-ivx-controller-server-or-ups-will-not-recover-after-power-loss"
dateAdded: "2026-12-10"
taxonomyMode: "reuse"
ccr:
  complaint: "Pharmacy reported that the IVX Station controller remained powered off after a facility power interruption."
  cause: "Clinical Engineering found that the UPS output remained disabled after facility power had been restored."
  resolution: "Restored the UPS output using the approved operating procedure and verified normal controller startup, required communication, and successful authorized nonpatient functional testing with pharmacy approval."
helpfulDetails:
  - "Power outage date and duration"
  - "Exact startup or recovery message"
  - "Facility outlet verification"
  - "UPS indicators and alarm status"
  - "Controller power status"
  - "Display and peripheral condition"
  - "Network and server availability"
  - "Recovery actions performed"
  - "Interrupted order reconciliation"
  - "Functional test results"
  - "Final pharmacy approval"
---

## What This Guide Helps With

Troubleshoot unsuccessful startup or system recovery involving AC power, UPS operation, controller status, server availability, or network connectivity.

## Step-by-Step Troubleshooting

### 1. Protect Patient Safety and Compounding Continuity
- Notify pharmacy personnel that the IVX Station is unavailable following the power interruption.
- Stop or isolate any incomplete compounding operations.
- Quarantine affected preparations until pharmacy determines their disposition.
- Arrange an approved alternative preparation process for required medications.
- Do not restart robotic motion until equipment status and the condition of any retained materials are established.

Expected outcome: The system is isolated from clinical production and interrupted preparations are safely controlled.

### 2. Confirm the Recovery Failure
- Determine whether the controller, server, UPS, or robotic equipment failed to recover.
- Record displayed errors and observed startup behavior.
- Ask when the power interruption occurred and whether automatic recovery was attempted.
- Identify which components are powered and which remain unavailable.

Expected outcome: The affected portion of the recovery sequence is identified.

### 3. Verify Facility AC Power
- Check the approved facility power source.
- Verify the outlet using an appropriate approved electrical test method.
- Inspect accessible power cords and connectors for damage or loose connections.
- Coordinate with Facilities if the outlet or branch circuit is not operating normally.
- Do not use an unauthorized extension cord or alternate power arrangement.

Expected outcome: The required facility AC supply is present and stable.

### 4. Inspect the UPS
- Check UPS indicators, audible alarms, and displayed status.
- Determine whether the UPS reports an input, battery, overload, or output condition.
- Verify that accessible approved input and output connections are secure.
- Inspect for unusual heat, odor, or visible damage.
- Do not open the UPS enclosure or attempt internal battery repairs.

Expected outcome: UPS operating status is established and no obvious external fault remains.

### 5. Verify Controller Power and Status
- Inspect accessible controller power and status indicators.
- Confirm that all required components appear to receive power.
- Look for loose approved external power connections.
- Check for signs of overheating or physical damage.
- Do not repeatedly power-cycle a controller that fails during startup.

Expected outcome: The controller's power condition and startup state are identified.

### 6. Check Display and Peripheral Connections
- Verify the display and required peripherals have power.
- Inspect accessible display, keyboard, and approved communication cables.
- Confirm connections are firmly seated.
- Determine whether the controller is operating but its display or peripheral is unavailable.

Expected outcome: Peripheral faults are distinguished from a controller startup failure.

### 7. Verify Server and Network Availability
- Determine whether the required server or connected service is reachable through approved status tools.
- Check physical network connections and link indicators.
- Coordinate with IT to confirm relevant network, server, and interface availability.
- Identify whether other authorized pharmacy clients are experiencing similar problems.
- Do not change network assignments or protected server settings.

Expected outcome: The issue is localized to the IVX Station or identified as a possible server or infrastructure failure.

### 8. Review Startup and Recovery Status
- Check accessible startup messages and operational status information.
- Determine whether the controller has completed initialization but is waiting for an external service.
- Identify any database, application, communication, or recovery error.
- Do not attempt manual database restoration or protected service recovery without manufacturer authorization.

Expected outcome: The recovery problem is associated with a specific startup or communication stage.

### 9. Perform an Approved Restart if Safe
- Confirm that the power source is stable and no active safety issue exists.
- Obtain pharmacy authorization.
- Follow the approved manufacturer startup or recovery sequence.
- Avoid uncontrolled shutdowns, repeated power cycling, or disconnecting equipment during active initialization.
- Stop if the system reports a recurring fault.

Expected outcome: The controller and required services recover normally, or the persistent failure is documented for escalation.

### 10. Verify Data and Operational Integrity
- Confirm required interfaces and application services are available.
- Have pharmacy personnel reconcile incomplete orders, interrupted preparations, and pending work.
- Verify that order data and compounding records are consistent.
- Do not assume interrupted compounding operations can safely resume from their previous state.

Expected outcome: Transaction records are accounted for and no unresolved interrupted workflow is returned to production.

### 11. Perform Final Functional Verification
- Complete the manufacturer-authorized startup and functional checks.
- Verify the operating interface, safety conditions, required communications, and robotic readiness.
- Perform an approved nonpatient test workflow when required.
- Confirm applicable UPS status and required recovery checks.
- Obtain pharmacy approval before returning the equipment to compounding.

Expected outcome: Power, application services, communication, and required functional checks operate normally. Troubleshooting can stop following documented verification and pharmacy authorization.

## If the Problem Persists

Facility power, external cables, UPS indications, controller status, and network connectivity have been evaluated.

Remaining possible causes include UPS battery or inverter faults, controller hardware problems, server or storage issues, application corruption, database recovery problems, or protected system configuration failures.

Remove the IVX Station from service and label it **Out of Service**.

Escalate to Omnicell, IT, Facilities, or authorized UPS service personnel as appropriate. Repair or bench evaluation must use manufacturer documentation and approved test equipment. Internal electrical repair, server restoration, software recovery, and protected configuration changes must be performed only by qualified personnel.

Return-to-service verification must include functional testing, confirmation of data integrity, and pharmacy approval. Any failed UPS battery or other component must be evaluated and replaced only through approved service procedures.

Knowing when to stop prevents further equipment damage, information loss, and unsafe restoration of interrupted compounding operations.

## Clinical Use Tip

Following a power interruption, reconcile interrupted medication orders and preparations before restarting production; restored power does not establish compounding or data integrity.

## Work Order Documentation (CCR Method)

<!-- CCR examples come from front matter. -->

## Helpful Details to Include (If Known)

<!-- rendered from front matter -->

## Final Thought

Reliable recovery requires more than restored electrical power. Verify facility supply, UPS status, external connections, controller startup, communication, and data integrity before assuming an internal failure. Escalate unresolved recovery issues and document both technical verification and pharmacy authorization.

That is successful troubleshooting.
