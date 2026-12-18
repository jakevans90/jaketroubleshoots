# CONTENT-FIX-003B — SDC Ultra storage and cluster review

Reference: Stryker, *SDC Ultra User Guide*, 1000-401-050 B (August 2007), https://acmerevival.com/wp-content/uploads/2021/11/2-Stryker-SDC-Ultra-Digital-Capture-M.pdf. This is a Stryker-authored manual hosted by a third party; applicability to the installed software/configuration still requires local confirmation. Page numbers below are printed manual pages, not PDF page indices. This review is not qualified technical approval.

## Five published guides and model profile

| Guide | Review outcome |
| --- | --- |
| `guides/stryker-sdc-ultra-image-capture-or-recording-not-initiating.html` | Prior CONTENT-FIX-003 edits distinguish capture to the built-in hard drive from later USB export. Manual pp. 6, 18–25, 35–36 support that distinction. No additional change here. |
| `guides/stryker-sdc-ultra-touchscreen-or-soft-key-failure.html` | Prior edits identify documented touchscreen, remote, and camera-head controls instead of asserting separate physical soft keys. Manual pp. 6–9, 43–45 support these interfaces. No additional change here. Legacy URL remains unchanged. |
| `guides/stryker-sdc-ultra-usb-or-external-storage-not-recognized.html` | Corrected in this assignment; see below. |
| `guides/stryker-sdc-ultra-network-dicom-export-failure.html` | Network save, PACS/FTP destinations, and Ethernet are documented (pp. 35–40, 43–44). The guide's DICOM AE Title/IP/port and specific PACS workflow need version/configuration-specific confirmation. The manual does not establish every listed DICOM troubleshooting action for every installation. Flagged for qualified review; no speculative rewrite. |
| `guides/stryker-sdc-ultra-system-freeze-or-boot-failure.html` | General boot/restart advice is present, but the claims that USB peripherals or network/DICOM initialization cause boot hangs, the fixed 30–60-second AC disconnect, and the example attributing a freeze to USB media are not established by this manual. These are review candidates, not confirmed causes. No speculative rewrite. |

`data/hub-model.json` SDC Ultra profile: corrected the suggestion that selecting an external storage destination is a prerequisite to recording, replaced vague formatting advice with preservation and approved-media guidance, and removed a separate “soft key” implication. Existing asset type and URL remain unchanged. Network/DICOM and reboot tips should be checked against the installed version during qualified review.

## Confirmed USB guide corrections

| Prior claim/action | Manual evidence | Correction |
| --- | --- | --- |
| NTFS unsupported; FAT32/exFAT commonly supported | pp. 40, 43: NTFS supported; FAT32 cannot save an individual file larger than 4 GB. ExFAT support not stated. | Explicit NTFS support; 4 GB *single-file* limitation; no exFAT or drive-capacity assertion. |
| USB needed for recording; USB recognition and internal recording treated as one fault | pp. 6, 18–25, 35–36: capture to built-in hard drive; save/export to USB is a later path. | Separate internal recording, USB recognition, and case export in description, checks, and CCR example. |
| Generic external-storage setting | p. 40: “No videos written to the USB” maps to the “write videos to USB” save setting. | Check the documented setting with clinical approval, preserving the case. |
| Formatting, disabling write protection/encryption, moving the unit to provoke failure | No support in the applicable manual; data loss/privacy/physical-connector risks. | Removed. Explicitly protect recordings and institutional controls; no format or erase action during troubleshooting. |
| NTFS blamed in CCR; FAT32 replacement described as restoring recording | Contradicts pp. 6, 40, 43. | Consistent example of documented USB video-save setting and nonpatient export verification. |

The HTML guide and authoritative `data/guides-stryker.json` entry were updated together. No URL, canonical, review date, or catalog identifier changed. The HTML heading and URL retain the broader historical “USB or External Storage Not Recognized” wording, but the content limits advice to documented USB behavior.

## Taxonomy assessment

“Surgical Video Documentation System” would identify the SDC Ultra more precisely than “Endoscopic / OR Camera System,” because the manual characterizes it as a capture/archiving unit rather than a camera control unit (pp. 5–9). A search of current model profiles found no other clearly documented digital surgical recorder to migrate. Camera systems such as Stryker 1688/1788 should not be moved solely by association. Defer a new asset type until other models and all affected hub, guide, PM, discovery, and navigation records are reviewed. No taxonomy change was made.

## Repository reconciliation

Local `codex-edits` HEAD is 11 commits behind `origin/main` as of 2026-12-17. Remote main changed only jobs/Hiring Pulse/homepage files, not the SDC Ultra guide/catalog targets. The four apparently modified local jobs, public Hiring Pulse JSON, weekly history, and homepage files have identical Git object hashes to local HEAD; their status reflects stale file metadata, not unique uncommitted work. Compared with remote main, they contain older generated Hiring Pulse data (Dec. 11 versus Dec. 16). They were not touched, reset, merged, or regenerated here. The remote-only collection-source/employer/posting/observation updates also remain intact on remote main. Sync before any release, preserving the SDC work and using current-main Hiring Pulse data. No worktree was needed for this read-only reconciliation because main does not overlap the SDC target files.

## Qualified review before publication

Confirm manual revision and installed configuration. Have qualified personnel review the corrected USB workflow and the two flagged network/boot guides, especially DICOM configuration and unsupported boot-cause claims. Preserve both existing safety withdrawal notices. No commit, push, merge, or deployment in this assignment.
