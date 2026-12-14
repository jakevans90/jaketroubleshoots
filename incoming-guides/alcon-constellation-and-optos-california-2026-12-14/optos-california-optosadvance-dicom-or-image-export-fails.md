---
schemaVersion: 1
title: "Optos California Retinal Imaging System - OptosAdvance, DICOM, or Image Export Fails"
issueTitle: "OptosAdvance, DICOM, or Image Export Fails"
description: "Troubleshoot image transfer failures involving OptosAdvance, DICOM destinations, network connectivity, patient information, and export configuration."
assetType: "Retinal Imaging System"
manufacturer: "Optos"
model: "California"
slug: "optos-california-optosadvance-dicom-or-image-export-fails"
dateAdded: "2026-12-14"
taxonomyMode: "reuse"
ccr:
  complaint: "Clinical staff reported that Optos California images were not appearing in the configured DICOM destination."
  cause: "Clinical Engineering found a damaged external Ethernet cable preventing reliable network communication."
  resolution: "Replaced the cable with an approved equivalent and confirmed successful image transmission and correct patient association at the receiving system."
helpfulDetails:
  - "Failed destination"
  - "Exact export error"
  - "Local image availability"
  - "Network connection status"
  - "Ethernet cable condition"
  - "Network jack tested"
  - "Server availability"
  - "Patient information validation"
  - "Transfer queue status"
  - "End-to-end verification result"
  - "IT or PACS escalation"
  - "Final workflow status"
---

## What This Guide Helps With

Troubleshoot image transfer failures involving OptosAdvance, DICOM destinations, network connectivity, patient information, and export configuration.

## Step-by-Step Troubleshooting

### 1. Protect Patient Information and Maintain Clinical Workflow

Determine whether the imaging system is acquiring images but failing to transmit them.

- Notify clinical staff that image availability may be delayed.
- Confirm whether captured images remain accessible locally.
- Arrange an approved alternative image-review workflow if needed.
- Prevent duplicate or incorrectly associated patient examinations.
- Follow facility privacy and information-security requirements.

Expected outcome: Existing images are protected, and clinical staff understand the communication interruption.

### 2. Confirm the Exact Export Failure

Identify the affected workflow.

- Determine whether OptosAdvance access is unavailable.
- Check whether DICOM export fails.
- Confirm whether the issue affects automatic transfer, manual export, or both.
- Record any displayed communication messages.
- Determine when successful transfers last occurred.

Expected outcome: The failed transfer operation and affected destination are identified.

### 3. Verify Local Image Availability

Confirm that acquisition and local image storage function normally.

- Open an existing examination using authorized software.
- Verify that the expected images are present.
- Confirm that the images are associated with the correct patient.
- Check whether new images can be saved locally using an approved verification workflow.
- Avoid deleting or moving clinical records during troubleshooting.

Expected outcome: Images remain available locally and are correctly associated with patient records.

### 4. Inspect External Network Connections

Check the physical connection to the hospital network.

- Inspect the Ethernet connection when used.
- Verify that the cable is fully seated.
- Look for damaged connectors or cable insulation.
- Check for available network link indicators.
- Test with an approved known-good network cable when authorized.
- Coordinate network jack testing with IT.

Expected outcome: The imaging computer has a stable physical network connection.

If correcting a loose or damaged cable restores transfer, proceed to final verification.

### 5. Verify Network Availability

Perform permitted connectivity checks.

- Confirm the imaging computer has its expected network connection.
- Check whether other approved hospital network resources are accessible.
- Verify that the computer has not lost its assigned network configuration.
- Ask IT whether the destination server is reachable.
- Identify recent network outages or infrastructure changes.

Do not change IP addresses, VLAN assignments, DNS settings, or firewall rules without authorization.

Expected outcome: Basic connectivity is confirmed or the problem is identified as an infrastructure issue.

### 6. Review Application and Destination Status

Inspect authorized software interfaces.

- Confirm OptosAdvance is accessible when applicable.
- Verify the expected DICOM destination is selected.
- Check visible connection or export status.
- Review whether transfer requests remain queued.
- Confirm that the destination service is operational through the appropriate support team.

Do not modify protected application configuration.

Expected outcome: The software recognizes the intended image destination and reports its communication status.

### 7. Check Patient and Examination Information

Verify that records contain required information.

- Confirm the examination is associated with the correct patient.
- Check for incomplete or inconsistent patient identifiers.
- Verify that the examination is properly finalized when required by workflow.
- Determine whether failures affect all studies or specific records.
- Coordinate corrections with authorized clinical or application personnel.

Expected outcome: The examination contains the information required for the configured export workflow.

### 8. Perform a Controlled Transfer Test

After correcting an identified issue:

- Use an approved test record or authorized clinical study.
- Initiate the normal export operation.
- Verify that the transfer completes.
- Confirm image availability at the receiving destination.
- Check that patient identifiers and study association remain correct.

Do not assume successful transmission merely because the sending application reports completion.

Expected outcome: The image arrives at the intended destination with correct patient and examination information.

If end-to-end transfer verification passes, troubleshooting can stop.

### 9. Escalate Persistent Export Failures

If communication remains unsuccessful:

- Record destination information and error messages.
- Identify whether the problem affects all transfers.
- Escalate to IT, PACS, Optos application support, or the responsible interface team.
- Maintain an approved alternate workflow until restoration.

Expected outcome: The issue is assigned to the appropriate support group without compromising stored images.

## If the Problem Persists

After local storage, network cables, physical connectivity, patient information, and application status have been checked, remaining causes may involve network infrastructure, DICOM configuration, OptosAdvance services, application permissions, or internal communication software.

The affected Optos California workflow should be:

- Removed from service for clinical workflows requiring verified image transmission.
- Labeled **Out of Service** when the system cannot safely support its intended clinical use.
- Sent for repair or bench evaluation when a device-level fault is suspected.
- Evaluated using appropriate Optos documentation and approved network diagnostic tools.
- Repaired or configured only by qualified personnel.

Return-to-service verification must confirm complete image transfer and correct patient association.

Knowing when to stop equipment troubleshooting and involve IT or application support is essential.

## Clinical Use Tip

Verify that transmitted retinal images appear in the correct patient record before considering the communication problem resolved.

## Work Order Documentation (CCR Method)

<!-- CCR examples come from front matter. -->

## Helpful Details to Include (If Known)

<!-- rendered from front matter -->

## Final Thought

Image transmission failures require attention to both equipment function and patient data integrity. Start with local image availability and external connectivity, verify the complete transmission path, and escalate infrastructure or application problems without making unauthorized changes. Document the final result clearly.

That is successful troubleshooting.
