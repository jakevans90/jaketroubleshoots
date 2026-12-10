---
schemaVersion: 1
title: "Omnicell XR2 Medication Dispensing Robot - Inventory Location or On-Hand Count Is Incorrect"
issueTitle: "Inventory Location or On-Hand Count Is Incorrect"
description: "Investigate inventory discrepancies involving incomplete transactions, incorrect location records, interrupted transfers, medication loading, or system synchronization."
assetType: "Medication Dispensing Robot"
manufacturer: "Omnicell"
model: "XR2"
slug: "omnicell-xr2-inventory-location-or-on-hand-count-is-incorrect"
dateAdded: "2026-12-10"
taxonomyMode: "reuse"
ccr:
  complaint: "Pharmacy reported that the XR2 on-hand count did not match the physically verified quantity after an interrupted medication transfer."
  cause: "Clinical Engineering and pharmacy identified an unresolved transaction associated with the interrupted transfer."
  resolution: "Pharmacy completed the approved transaction reconciliation, and Clinical Engineering verified that a subsequent authorized transaction updated the inventory correctly."
helpfulDetails:
  - "Medication identifier"
  - "Reported and physically verified quantities"
  - "Expected and actual locations"
  - "Last successful transaction"
  - "Interrupted or pending transactions"
  - "Rejected-item status"
  - "Communication status"
  - "Pharmacy reconciliation confirmation"
  - "Final transaction results"
  - "Final device status"
---

## What This Guide Helps With

Investigate inventory discrepancies involving incomplete transactions, incorrect location records, interrupted transfers, medication loading, or system synchronization.

## Step-by-Step Troubleshooting

### 1. Protect Medication Inventory and Patient Safety
- Notify pharmacy leadership that an inventory discrepancy has been reported.
- Prevent automated dispensing of affected inventory until the discrepancy is reconciled.
- Maintain medication availability through an approved alternate workflow.
- Follow pharmacy procedures for controlled substances and other medications requiring heightened accountability.
- Do not independently alter medication counts or location assignments.

Expected outcome: Affected inventory is controlled, and medication accountability is preserved.

### 2. Confirm the Exact Discrepancy
- Record the affected medication, expected count, displayed count, and reported physical count.
- Identify the relevant location or transaction.
- Determine whether the discrepancy involves quantity, location, medication identity, or more than one category.
- Document when the discrepancy was first observed.

Expected outcome: The reported inventory problem is clearly defined and reproducible in the authorized system view.

### 3. Review Recent Transactions With Pharmacy
- Have authorized pharmacy personnel review recent loading, dispensing, return, rejection, and recovery records.
- Look for transactions interrupted by alarms, power loss, or robotic cycle aborts.
- Compare available timestamps and transaction identifiers.
- Preserve logs before performing any approved reconciliation.

Expected outcome: Recent transactions are accounted for, and any incomplete operation is identified.

### 4. Verify Physical Inventory and Location
- Coordinate a physical inventory check by authorized pharmacy personnel.
- Confirm the medication identity and actual quantity.
- Inspect approved accessible locations for misplaced or unprocessed packages.
- Do not remove inventory from restricted compartments without appropriate authorization.

Expected outcome: Physical medication counts and locations are independently verified.

### 5. Check for Pending or Unresolved Transactions
- Review available status information for interrupted transfers, rejected items, or pending inventory operations.
- Determine whether the medication remains associated with an unfinished transaction.
- Have pharmacy personnel complete approved exception handling.
- Avoid repeated transaction attempts that could create duplicate records.

Expected outcome: No unresolved transaction is incorrectly affecting the inventory count.

### 6. Verify System Communication and Synchronization
- Check the XR2's normal communication status with associated pharmacy systems.
- Verify accessible network connections and infrastructure status.
- Determine whether inventory updates are delayed or failing.
- Coordinate comparison of local and central records with pharmacy IT or application support.

Expected outcome: Connected systems exchange inventory information without an identified communication interruption.

### 7. Perform Authorized Inventory Reconciliation
- Have authorized pharmacy personnel reconcile the physical and electronic inventory according to approved policy.
- Clinical Engineering should support technical verification without changing medication accountability records.
- Confirm the correction is reflected in the expected system views.
- Preserve the record of the original discrepancy and correction.

Expected outcome: Physical inventory and authorized electronic records agree, with an auditable correction.

### 8. Verify a Controlled Transaction
- Coordinate an approved test or authorized inventory movement.
- Confirm the medication is assigned to the correct destination.
- Verify the resulting inventory update with pharmacy.
- If count or location errors continue, stop affected automated inventory operations.

Expected outcome: A verified transaction updates inventory accurately. If successful, troubleshooting can stop.

## If the Problem Persists

Common causes involving physical inventory, incomplete transactions, pending exceptions, and accessible communication problems have been investigated.

Remaining possibilities include synchronization faults, database integrity problems, transaction-processing errors, or service-level configuration issues.

The affected XR2 inventory workflow should be:

- Removed from service.
- Labeled **Out of Service**.
- Referred for authorized repair or service evaluation.
- Evaluated with Omnicell documentation and approved diagnostic tools.
- Repaired or configured only by qualified personnel.

Return to service requires technical transaction verification and pharmacy reconciliation of affected medication inventory.

Knowing when to stop external troubleshooting is proper troubleshooting.

## Clinical Use Tip

Never resolve an electronic inventory discrepancy by changing counts without first having pharmacy verify the physical medication and transaction history.

## Work Order Documentation (CCR Method)

<!-- CCR examples come from front matter. -->

## Helpful Details to Include (If Known)

<!-- rendered from front matter -->

## Final Thought

Inventory discrepancies must be approached as medication-accountability events, not simply electronic errors. Protect affected inventory, investigate transactions and communication before suspecting system failure, verify reconciliation, escalate persistent problems, and document the complete correction.

That is successful troubleshooting.
