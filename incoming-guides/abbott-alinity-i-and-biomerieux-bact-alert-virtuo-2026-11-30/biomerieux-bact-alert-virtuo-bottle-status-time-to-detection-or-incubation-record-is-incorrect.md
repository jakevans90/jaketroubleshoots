---
schemaVersion: 1
title: "bioMerieux BACT/ALERT VIRTUO Blood Culture System - Bottle Status, Time-to-Detection, or Incubation Record Is Incorrect"
issueTitle: "Bottle Status, Time-to-Detection, or Incubation Record Is Incorrect"
description: "Investigate incorrect bottle status, time-to-detection, or incubation records associated with identification discrepancies, timing inconsistencies, interrupted monitoring, or data synchronization."
assetType: "Blood Culture System"
manufacturer: "bioMerieux"
model: "BACT/ALERT VIRTUO"
slug: "biomerieux-bact-alert-virtuo-bottle-status-time-to-detection-or-incubation-record-is-incorrect"
dateAdded: "2026-11-30"
taxonomyMode: "reuse"
ccr:
  complaint: "Laboratory personnel reported that bottle incubation start times appeared one hour different in the LIS compared with the instrument records."
  cause: "Clinical Engineering and laboratory IT identified an incorrect time-zone conversion in the receiving interface that changed the displayed timestamps."
  resolution: "Laboratory IT corrected the approved interface configuration, and Clinical Engineering coordinated verification of timestamp consistency using a test record and laboratory reconciliation of affected results."
helpfulDetails:
  - "Affected bottle identifier"
  - "Incorrect status or record field"
  - "Instrument-reported incubation start time"
  - "Reported time-to-detection"
  - "Relevant positive or negative detection event"
  - "Instrument and application timestamps"
  - "Bottle loading and retrieval history"
  - "Power or monitoring interruptions"
  - "Bottle position information"
  - "Instrument and LIS record comparison"
  - "Network or synchronization status"
  - "Test record verification results"
  - "Laboratory reconciliation and final device status"
---

## What This Guide Helps With

Investigate incorrect bottle status, time-to-detection, or incubation records associated with identification discrepancies, timing inconsistencies, interrupted monitoring, or data synchronization.

## Step-by-Step Troubleshooting

### 1. Protect Patient Safety and Result Integrity
Notify laboratory personnel that one or more blood culture records may be inaccurate.

- Identify affected bottle and patient records.
- Determine whether incorrect information has reached the LIS or clinical care team.
- Coordinate laboratory review of any released results requiring correction.
- Prevent additional manual changes to questionable records without authorization.
- Preserve available instrument records and event history.
- Maintain an approved alternate process for critical result communication.

Expected outcome: Potentially inaccurate clinical information is identified, appropriate laboratory review is initiated, and original record evidence is preserved.

### 2. Confirm the Exact Record Discrepancy
Review the reported problem with laboratory personnel.

- Determine whether the issue involves bottle status, time-to-detection, incubation start time, or another recorded event.
- Record the displayed bottle identifier.
- Compare the instrument information with the corresponding laboratory record.
- Determine whether the discrepancy affects one bottle or multiple bottles.
- Identify when the information first became inconsistent.

Expected outcome: The affected record field and scope of the discrepancy are clearly established.

### 3. Verify Bottle Identification
Review the bottle's identification information using approved laboratory procedures.

- Confirm that the instrument bottle identifier matches the original specimen identifier.
- Check for barcode entry or recognition discrepancies.
- Verify the associated bottle type.
- Determine whether duplicate or incorrect registration occurred.
- Do not reassign bottle identity without the laboratory's approved correction procedure.

Expected outcome: Bottle identity is confirmed or an identification discrepancy is referred for laboratory correction.

### 4. Review the Bottle's Recorded Workflow
Examine available instrument events and laboratory records.

- Determine when the bottle was accepted.
- Confirm its recorded incubation start.
- Review any movement, retrieval, or unloading events.
- Check whether the bottle was subject to interrupted handling.
- Determine whether the record includes a relevant alarm or recovery event.

Expected outcome: The documented bottle workflow is understood and events that may explain the discrepancy are identified.

### 5. Verify Instrument Date and Time
Compare displayed time information with the facility's approved time reference.

- Check the instrument date and time.
- Compare relevant connected application timestamps.
- Determine whether a clock discrepancy exists.
- Review whether a recent power interruption or service event occurred.
- Do not manually change time settings without authorized procedures.

Expected outcome: Instrument and connected system time consistency is verified or an issue is identified for qualified correction.

### 6. Investigate Time-to-Detection Information
Coordinate with laboratory personnel to review the reported time-to-detection value.

- Confirm which event the instrument uses as the start of the reported interval according to applicable documentation.
- Compare the recorded incubation start with the documented positive-detection event.
- Determine whether a reporting or interface conversion could explain the discrepancy.
- Check for time-zone, display-format, or timestamp presentation differences in connected systems.
- Do not manually recalculate and overwrite the instrument-reported result.

Expected outcome: The reported time-to-detection discrepancy is traced to the appropriate timing records or identified as requiring service-level investigation.

### 7. Review Power and Monitoring Interruptions
Check whether the bottle was affected by an equipment interruption.

- Review available power interruption history.
- Determine whether incubation monitoring was paused or unavailable.
- Check for recorded temperature or instrument recovery alarms.
- Confirm whether the bottle remained associated with the expected instrument and position.
- Have laboratory personnel determine the clinical significance of any monitoring interruption.

Expected outcome: Interruptions that could affect incubation records are identified and documented.

### 8. Verify Bottle Position and Status Information
Compare current instrument records with authorized laboratory observations.

- Confirm whether the bottle is reported as loading, incubating, positive, negative, completed, or another supported state.
- Check whether the displayed position corresponds with the recorded handling history.
- Determine whether a previously interrupted loading or retrieval operation affected status updates.
- Do not manually move internal bottles or change position assignments outside approved procedures.

Expected outcome: The bottle's recorded status is consistent with the available handling history or the discrepancy is isolated for further evaluation.

### 9. Compare Instrument Records With Connected Applications
Review the applicable MAESTRIA, middleware, or LIS record when present.

- Determine whether the source instrument and connected application show the same bottle status.
- Compare relevant timestamps.
- Identify whether one system has an outdated or missing update.
- Check whether pending interface messages exist.
- Determine whether a data conversion or mapping issue affects the displayed information.
- Coordinate with laboratory IT for application-level investigation.

Expected outcome: The discrepancy is isolated to the source record, synchronization pathway, or receiving application.

### 10. Verify External Communication and System Availability
When synchronization appears involved, inspect accessible communication components.

- Confirm instrument network connectivity.
- Check Ethernet cables and available link indicators.
- Determine whether the connected application is accessible.
- Coordinate with laboratory IT to review network interruptions.
- Verify the intended communication path through approved diagnostic methods.

Do not modify network addressing or application configuration without authorization.

Expected outcome: External communication is functioning or an infrastructure problem is identified.

### 11. Perform Controlled Record Verification
After an approved correction, perform a laboratory-authorized functional check.

- Use an approved test record or manufacturer-supported verification method.
- Confirm that bottle identification is accurately recorded.
- Verify that applicable incubation events and status transitions are correctly represented.
- Confirm timestamp consistency across connected systems.
- Verify time-to-detection reporting only through a supported test method when applicable.
- Confirm that the receiving application displays the expected information.
- Have laboratory personnel reconcile affected clinical records.

Expected outcome: Record identification, status, timing, and communication are verified through approved methods. If all required checks pass, document the correction and stop troubleshooting.

### 12. Escalate Persistent Record Discrepancies
If source data remains inconsistent or a valid record cannot be established, stop attempting external correction.

Expected outcome: Questionable records remain under laboratory review and the affected system is referred for qualified evaluation.

## If the Problem Persists

Common bottle identification, workflow history, clock consistency, power interruption, and communication conditions have been evaluated.

Remaining possibilities include internal event processing, database integrity, position tracking, application synchronization, interface conversion, or service-level software configuration.

When accurate bottle records or clinical result integrity cannot be assured, remove the affected instrument or system from clinical service and label it **Out of Service**.

Arrange authorized service or bench evaluation using manufacturer documentation and approved diagnostic equipment.

Only qualified personnel should perform database recovery, software repair, record correction, or configuration changes.

Before return to service, verify:

- Correct bottle identification.
- Accurate status transitions.
- Consistent incubation records.
- Valid timestamp handling.
- Supported time-to-detection reporting.
- Successful communication with connected systems.
- Reconciliation of affected laboratory records.

Recognizing the limitations of external troubleshooting prevents unauthorized data changes and protects clinical result integrity.

## Clinical Use Tip

Do not manually adjust time-to-detection or incubation records to make them appear consistent; preserve the source data and have laboratory personnel determine the appropriate clinical correction.

## Work Order Documentation (CCR Method)

<!-- CCR examples come from front matter. -->

## Helpful Details to Include (If Known)

<!-- rendered from front matter -->

## Final Thought

Accurate blood culture records are essential to reliable clinical interpretation. Protect patient and specimen information, verify identification, timing, and communication before assuming internal failure, escalate unresolved data discrepancies, and document the verified cause and corrective action.

That is successful troubleshooting.
