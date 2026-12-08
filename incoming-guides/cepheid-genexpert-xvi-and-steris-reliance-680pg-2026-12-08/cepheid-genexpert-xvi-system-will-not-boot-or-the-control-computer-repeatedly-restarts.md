---
schemaVersion: 1
title: "Cepheid GeneXpert XVI Molecular Diagnostic System - System Will Not Boot or the Control Computer Repeatedly Restarts"
issueTitle: "System Will Not Boot or the Control Computer Repeatedly Restarts"
description: "The GeneXpert XVI or its control computer fails startup, unexpectedly restarts, or loses operation because of power, peripheral, or system faults."
assetType: "Molecular Diagnostic System"
manufacturer: "Cepheid"
model: "GeneXpert XVI"
slug: "cepheid-genexpert-xvi-system-will-not-boot-or-the-control-computer-repeatedly-restarts"
dateAdded: "2026-12-08"
taxonomyMode: "reuse"
ccr:
  complaint: "Laboratory staff reported that the GeneXpert XVI control computer repeatedly lost power during startup."
  cause: "Clinical Engineering identified a loose AC power connection at the control computer."
  resolution: "Clinical Engineering secured the power connection and verified stable startup, normal GeneXpert software operation, module recognition, and required functional checks."
helpfulDetails:
  - "Instrument or computer affected"
  - "Startup messages or errors"
  - "Restart timing and frequency"
  - "AC receptacle test results"
  - "Power cord and connection condition"
  - "UPS status if applicable"
  - "Monitor and peripheral status"
  - "Ventilation and heat observations"
  - "Software and module initialization results"
  - "Data and interface verification"
  - "Final system disposition"
---

## What This Guide Helps With

The GeneXpert XVI or its control computer fails startup, unexpectedly restarts, or loses operation because of power, peripheral, or system faults.

## Step-by-Step Troubleshooting

### 1. Protect Patient Testing and Preserve System Data
- Notify laboratory personnel that the instrument or control computer is unreliable.
- Determine whether the failure interrupted active assays.
- Treat interrupted or incomplete assay results according to laboratory procedures.
- Redirect testing to another verified system.
- Do not repeatedly cycle power while specimen processing or result recovery is uncertain.

Expected outcome: Patient testing is redirected safely, incomplete results are controlled, and the system is not used until reliable operation is established.

### 2. Identify Which Component Is Failing
- Determine whether the GeneXpert instrument, control computer, or both fail to power on.
- Record any visible startup messages or operating-system errors.
- Determine whether the computer restarts before or after GeneXpert software launches.
- Identify whether the problem occurs consistently or intermittently.
- Ask laboratory personnel when the issue began and whether a recent outage, software change, or equipment movement occurred.

Expected outcome: The failure is isolated to the control computer, the analyzer, or a shared power-related condition.

### 3. Verify the AC Power Source
- Inspect the power cords for visible damage.
- Verify that all accessible power connections are securely seated.
- Check the receptacle using an approved electrical test method.
- Confirm that the instrument and computer are connected to appropriate power sources.
- If a UPS or approved power distribution device is present, review its status and alarms.
- Do not bypass protective grounding or use unauthorized extension cords.

Expected outcome: The required power sources are available and stable. A corrected external power problem may restore normal startup.

### 4. Inspect the Control Computer and Display
- Verify that the computer power indicator responds normally.
- Confirm that the monitor is powered and displaying the correct input.
- Inspect accessible monitor and peripheral connections.
- Distinguish a blank monitor from a computer that is actually failing to boot.
- Check for unusual fan noise, excessive heat, burning odor, or physical damage.
- Immediately isolate equipment showing signs of electrical damage.

Expected outcome: The display and computer power state are accurately identified, and obvious external defects are ruled out.

### 5. Check External Computer Connections
- Inspect accessible connections between the GeneXpert instrument and its control computer.
- Verify that cables are secure and undamaged.
- Check for loose peripheral connections that may have developed during equipment movement.
- Do not change proprietary interface arrangements or disconnect active laboratory interfaces without authorization.
- Record any abnormal cable or connector condition.

Expected outcome: External communication and peripheral connections are secure, or a connection defect is identified.

### 6. Evaluate Ventilation and Environmental Conditions
- Inspect computer and instrument ventilation openings.
- Remove external airflow obstructions.
- Check for excessive heat, restricted placement, liquid exposure, or high dust accumulation.
- Verify that room conditions satisfy published operating requirements.
- Do not open the computer or instrument chassis during external troubleshooting.

Expected outcome: Environmental and ventilation conditions are acceptable, and obvious overheating contributors are eliminated.

### 7. Review the Restart Pattern
- Determine whether the computer restarts at a consistent point.
- Record displayed operating-system messages, if any.
- Check whether the restart occurs only when GeneXpert software is opened.
- Determine whether the instrument itself remains powered during the computer restart.
- Avoid repeated restart attempts that could compromise database integrity.

Expected outcome: The behavior helps distinguish power instability, operating-system problems, application faults, and possible hardware issues.

### 8. Perform a Controlled Startup Verification
- Coordinate with the laboratory to confirm that no active testing will be affected.
- Follow the approved shutdown and startup sequence for the installed system.
- Observe computer startup, operating-system loading, application launch, and instrument recognition.
- Record whether the restart occurs again.
- Do not attempt operating-system repair, firmware installation, or software reinstallation without authorization.

Expected outcome: The system boots normally and recognizes the GeneXpert instrument, or the unresolved failure is reproducible.

### 9. Verify Normal Instrument and Software Operation
- Confirm that the GeneXpert software opens and displays expected modules.
- Check for instrument initialization errors.
- Verify access to required functions and existing result records.
- Perform approved system verification and laboratory QC as required.
- Coordinate a result-interface check if the computer failure may have affected communication.

Expected outcome: The computer and instrument remain stable, required modules initialize, and approved verification passes. Troubleshooting can stop.

### 10. Escalate Persistent Boot or Restart Failure
- Record power findings, startup messages, connection conditions, and failure timing.
- Remove the affected system from clinical operation.
- Refer the equipment to authorized Cepheid support and the responsible laboratory IT team.
- Preserve diagnostic information and data according to institutional policy.

Expected outcome: The unresolved startup problem is safely isolated and assigned for authorized service.

## If the Problem Persists

Common external causes involving AC power, display operation, connections, ventilation, and environmental conditions have been evaluated.

Remaining possibilities include computer hardware, operating-system corruption, application services, instrument communication, internal power components, or system storage faults.

Remove the affected GeneXpert XVI system from service and label it **Out of Service**. Arrange authorized repair or bench evaluation. Qualified personnel should use current Cepheid documentation and approved diagnostic equipment.

Do not replace storage devices, reinstall software, or alter the system image without considering data integrity, licensing, validated configuration, and manufacturer requirements.

Return to service requires stable startup, correct instrument recognition, functional testing, laboratory QC, and verification of data and result communication.

Knowing when to stop external troubleshooting protects instrument records and clinical operations.

## Clinical Use Tip

A control computer restart may interrupt multiple modules simultaneously. Confirm the status of every affected assay before laboratory testing resumes.

## Work Order Documentation (CCR Method)

<!-- CCR examples come from front matter. -->

## Helpful Details to Include (If Known)

<!-- rendered from front matter -->

## Final Thought

Maintain laboratory testing continuity, check external power and computer connections first, and protect stored clinical data. Escalate persistent startup problems, perform complete return-to-service verification, and document findings through CCR.

That is successful troubleshooting.
