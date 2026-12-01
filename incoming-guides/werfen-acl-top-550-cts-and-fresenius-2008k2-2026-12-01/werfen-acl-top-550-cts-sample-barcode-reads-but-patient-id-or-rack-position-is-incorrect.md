---
schemaVersion: 1
title: "Werfen ACL TOP 550 CTS Coagulation Analyzer - Sample Barcode Reads but Patient ID or Rack Position Is Incorrect"
issueTitle: "Sample Barcode Reads but Patient ID or Rack Position Is Incorrect"
description: "Identifies barcode-to-specimen mismatches involving label quality, rack positioning, worklist information, sample mapping, or analyzer communication."
assetType: "Coagulation Analyzer"
manufacturer: "Werfen"
model: "ACL TOP 550 CTS"
slug: "werfen-acl-top-550-cts-sample-barcode-reads-but-patient-id-or-rack-position-is-incorrect"
dateAdded: "2026-12-01"
taxonomyMode: "reuse"
ccr:
  complaint: "Laboratory reported that sample barcodes were readable but rack position information did not correspond to the loaded specimens."
  cause: "Clinical Engineering found a damaged sample rack that was not seating consistently in its intended position."
  resolution: "Replaced the damaged rack, verified correct barcode and position mapping with nonpatient test samples, and confirmed accurate identification through the LIS."
helpfulDetails:
  - "Exact displayed mismatch"
  - "Affected rack or position"
  - "Barcode label condition"
  - "Rack identification and positioning"
  - "Known-good rack comparison"
  - "Barcode reader verification"
  - "Worklist and order mapping checks"
  - "Interface status"
  - "End-to-end verification results"
  - "Final equipment status"
---

## What This Guide Helps With

Identifies barcode-to-specimen mismatches involving label quality, rack positioning, worklist information, sample mapping, or analyzer communication.

## Step-by-Step Troubleshooting

### 1. Protect Patient Identification and Result Integrity
- Immediately stop processing specimens affected by an identification mismatch.
- Notify laboratory personnel and follow the laboratory's specimen identification and result hold procedures.
- Do not manually assign uncertain results to patients.
- Arrange alternate testing if required.
- Preserve available barcode, rack, and transaction information for investigation.

Expected outcome: No result is released with uncertain patient or specimen identification.

### 2. Confirm the Exact Identification Problem
- Determine whether the barcode is read correctly but displays the wrong patient ID, sample ID, or rack position.
- Record the displayed identifier and the expected identifier without unnecessarily copying patient information into the work order.
- Determine whether the problem affects one sample, an entire rack, or multiple racks.
- Identify whether the error occurs before testing, during processing, or after result transfer.

Expected outcome: The mismatch is classified as a labeling, positioning, worklist, or information-mapping problem.

### 3. Inspect Barcode Labels
- Have laboratory personnel verify that the specimen barcode matches the intended order.
- Inspect labels for wrinkles, smearing, overlapping labels, or poor placement.
- Check that the correct approved barcode format is in use.
- Avoid altering patient labels without following the laboratory's identification procedures.

Expected outcome: Barcode labels are readable and correspond to verified specimen identities.

### 4. Inspect Sample Rack Positioning
- Verify that tubes occupy the intended rack positions.
- Check for cracked, damaged, or contaminated rack identification features.
- Confirm that tubes are properly seated.
- Determine whether the mismatch follows a particular rack or position.
- Compare using a verified compatible rack and nonpatient verification materials.

Expected outcome: The analyzer associates sample positions with the correct physical locations.

If replacing a defective rack resolves the mismatch and end-to-end identification verification passes, troubleshooting can stop.

### 5. Verify Barcode Reader Operation
- Inspect accessible reader areas for contamination or obstructions.
- Confirm that rack and tube labels are presented correctly.
- Use approved nonpatient test identifiers to check repeatability.
- Perform only manufacturer-permitted external cleaning.
- Do not adjust internal scanner alignment.

Expected outcome: The reader consistently returns the correct verification identifiers.

### 6. Verify Worklist and Sample Mapping
- Work with laboratory personnel to compare analyzer identifiers against the originating LIS worklist.
- Check for duplicate or outdated orders.
- Determine whether the analyzer is displaying stale sample information.
- Confirm the expected relationship among sample ID, patient order, and rack position.
- Do not change patient records or order mappings without authorized laboratory involvement.

Expected outcome: Worklist data and physical specimen positions agree.

### 7. Check Configuration and Communication Status
- Verify that the selected laboratory workflow matches the intended specimen identification method.
- Check available communication and synchronization indicators.
- Determine whether recent LIS, interface, or analyzer configuration changes occurred.
- Escalate suspected mapping or interface configuration problems to the responsible laboratory IT or LIS team.
- Do not modify validated interface settings without authorization.

Expected outcome: Identification settings and communication paths are verified or the discrepancy is isolated to the appropriate support team.

### 8. Perform End-to-End Identification Verification
- Use laboratory-approved nonpatient verification samples and orders.
- Confirm that the correct barcode is read.
- Verify that rack position, sample ID, and order information agree.
- Confirm that resulting data appears under the correct verification record in the LIS.
- Obtain laboratory acceptance before resuming clinical testing.

Expected outcome: Specimen identification remains correct through the entire analyzer-to-LIS workflow.

If identification is consistent and the original error does not recur, troubleshooting can stop.

## If the Problem Persists

External label, rack, reader-access, and worklist issues have been checked.

Remaining possibilities include barcode reader hardware, rack-position sensing, sample mapping, interface configuration, or analyzer software problems.

The analyzer should be:

- Removed from service and labeled **Out of Service**.
- Sent for authorized repair or bench evaluation as appropriate.
- Evaluated using Werfen documentation and approved test equipment.
- Investigated jointly with laboratory IT or LIS personnel when interface mapping is suspected.
- Repaired or configured only by qualified personnel.
- Returned to service only after successful end-to-end specimen identification verification.

Do not bypass identifier mismatches to continue processing.

Knowing when to stop external troubleshooting is proper troubleshooting.

## Clinical Use Tip

Correct barcode recognition alone does not establish correct patient identification. Verify the physical sample, analyzer record, and LIS order agree.

## Work Order Documentation (CCR Method)

<!-- CCR examples come from front matter. -->

## Helpful Details to Include (If Known)

<!-- rendered from front matter -->

## Final Thought

Specimen identification errors demand immediate containment because analytical accuracy is meaningless without correct patient association. Verify labels, rack positions, scanner operation, and information mapping before assuming internal failure, and document the complete correction.

That is successful troubleshooting.
