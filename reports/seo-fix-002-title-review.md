# SEO-FIX-002: guide title review

Baseline: the 72 `title_mismatch_html_json` findings in the committed site-quality report before this assignment. Each row compares the published title and H1 with the symptom/description, catalog title, manufacturer/model/asset type, URL, and article subject. `HTML` means the title tag (and H1 only where specified); `catalog` means the authoritative guide shard. No technical instructions were changed. Numbering follows the baseline report.

Classes: **A** incorrect equipment identity; **B** misleading troubleshooting subject; **C** typo/grammar; **D** unnecessary repetition; **E** meaningful naming inconsistency; **F** accurate concise editorial title; **G** harmless punctuation/formatting; **H** qualified technical review needed. `Keep` means the existing difference is intentional/harmless, not an instruction to make strings equal.

| # | Affected guide URL | Class | Decision and evidence |
|---:|---|:---:|---|
| 1 | `guides/3m-bair-hugger-775-series-hose-connection-damage.html` | F | Keep; catalog adds “to Blanket,” while HTML identifies the same poor-airflow issue. |
| 2 | `guides/3m-ranger-245-temperature-sensor-malfunction.html` | F | Keep; catalog adds consequence, HTML names the same sensor fault. |
| 3 | `guides/abbott-i-stat-1-analyzer-lockout-or-qc-failures.html` | F | Keep; HTML uses the product name and the same lockout/QC subject. |
| 4 | `guides/beckman-coulter-gem-premier-4000-5000-series-lis-network-communication-failures.html` | H | Hold for equipment-ownership review: title difference is concise, but catalog/H1/manufacturer call GEM Premier a Beckman Coulter product; FDA records identify Instrumentation Laboratory. No scoped title-only fix is safe. |
| 5 | `guides/cardinal-health-kendall-scd-express-display-keypad-startup-failure.html` | F | Keep; HTML adds the familiar SCD acronym. |
| 6 | `guides/conmed-system-2450-5000-series-internal-cooling-fan-failure.html` | F | Keep; catalog adds thermal-shutdown consequence. |
| 7 | `guides/drager-evita-v300-flow-sensor-error.html` | D | Correct catalog title; duplicate “Ventilator” after device label removed. |
| 8 | `guides/drager-perseus-bellows-not-cycling.html` | H | Hold; page/catalog say “Perseus Ventilator” and bellows, while manufacturer describes the Perseus A500 as an anesthesia workstation with a blower ventilator. Confirm model and mechanism before editing. |
| 9 | `guides/enthermics-dc-series-display-control-panel.html` | D | Correct catalog title; remove repeated “Blanket Warmer.” |
| 10 | `guides/enthermics-dc-series-overheat.html` | D | Correct catalog title; remove repeated “Blanket Warmer.” |
| 11 | `guides/erbe-vio-300-series-module-communication-errors.html` | F | Keep; catalog adds affected communication endpoints. |
| 12 | `guides/ge-aisys-cs2-flow-control-malfunction.html` | D | Correct catalog title; remove repeated “Anesthesia Machine.” |
| 13 | `guides/ge-aisys-cs2-leak-test-failures.html` | F | Keep; HTML adds “Guide.” |
| 14 | `guides/ge-b850-power.html` | F | Keep; H1 and catalog use full equipment identity; concise HTML uses GE and model. |
| 15 | `guides/ge-mac-vu360-leads-noisy.html` | F | Keep; HTML shortens GE Healthcare to GE, with same model and symptom. |
| 16 | `guides/ge-r860-fails-pre-use-check.html` | F | Keep; HTML shortens GE Healthcare to GE; model R860 remains correct. |
| 17 | `guides/getinge-gss-series-heating-failure.html` | F | Keep; HTML adds “Troubleshooting,” while catalog gives the specific heating symptom. |
| 18 | `guides/getinge-gss-series-washer-disinfector-spray-arm-blockage.html` | F | Keep; HTML adds “Troubleshooting,” catalog gives spray-arm symptom. |
| 19 | `guides/getinge-servo-i-fails-pre-use-check.html` | G | Keep; only quotation-mark style around “Leak Detected” differs. |
| 20 | `guides/hamilton-c1-pre-use-check.html` | G | Keep; separator punctuation differs. |
| 21 | `guides/hamilton-c3-battery.html` | G | Keep; hyphen/spacing of C3 differs, not device identity. |
| 22 | `guides/hillrom-progressa-wont-move.html` | B | Correct HTML title; old generic “Troubleshooting” omitted bed movement/intermittent-function subject present in H1/catalog. |
| 23 | `guides/hologic-selenia-series-detector-calibration-or-flat-panel-artifacts.html` | G | Keep; capitalization difference only. |
| 24 | `guides/masimo-rad-97-power-issue.html` | D | Correct catalog title; remove repeated “Pulse Oximeter.” |
| 25 | `guides/medtronic-valleylab-force-fx-no-output.html` | F | Keep; catalog adds equipment type; HTML names model and issue. |
| 26 | `guides/medtronic-valleylab-force-fx-return-electrode-alarm.html` | G | Keep; dash punctuation differs. |
| 27 | `guides/mindray-a7-flowmeter-fault.html` | G | Keep; dash punctuation differs. |
| 28 | `guides/mindray-a7-system-boot-failure.html` | G | Keep; dash punctuation differs. |
| 29 | `guides/mindray-sv800-pressure-alarm.html` | G | Keep; separator punctuation differs. |
| 30 | `guides/mindray-sv800-software-freezes.html` | G | Keep; separator punctuation differs. |
| 31 | `guides/mindray-sv800-trigger-sensitivity.html` | G | Keep; separator punctuation differs. |
| 32 | `guides/mindray-te-series-system-freezing.html` | F | Keep; “System Freezing” vs “Freezing” describes the same subject. |
| 33 | `guides/philips-efficia-cm-series-battery.html` | G | Keep; dash punctuation differs. |
| 34 | `guides/philips-efficia-cm-series-network-connectivity-drop.html` | G | Keep; dash punctuation differs. |
| 35 | `guides/philips-efficia-cm-series-touchscreen.html` | G | Keep; dash punctuation differs. |
| 36 | `guides/philips-heartstart-mrx-battery.html` | F | Keep; HTML adds “Defibrillator” and remains accurate. |
| 37 | `guides/philips-heartstart-mrx-charging-faults.html` | G | Keep; dash punctuation differs. |
| 38 | `guides/philips-heartstart-mrx-failed-self-test.html` | G | Keep; dash punctuation differs. |
| 39 | `guides/philips-heartstart-mrx-pads-connectivity.html` | F | Keep; HTML omits manufacturer but retains HeartStart MRx and issue; H1 supplies Philips. |
| 40 | `guides/philips-v60-flow-error.html` | B | Correct HTML title; H1/catalog identify failed self-test / flow-sensor error more clearly than the old broad “Troubleshooting.” |
| 41 | `guides/physio-control-lifepak-12-alarms-stuck-or-muted.html` | F | Keep; concise HTML omits manufacturer but identifies LIFEPAK 12 and alarm issue. |
| 42 | `guides/physio-control-lifepak-12-battery.html` | H | Hold meta-description identity review: it combines “LIFEPAK 12 MRx,” apparently two device names. Title difference alone is harmless; no title-only fix addresses the metadata issue. |
| 43 | `guides/physio-control-lifepak-12-not-charging-to-energy-level.html` | F | Keep; HTML includes manufacturer in uppercase; same model and symptom. |
| 44 | `guides/physio-control-lifepak-12-printer-faults.html` | F | Keep; manufacturer case/style differs, not meaning. |
| 45 | `guides/physio-control-lifepak-15-battery.html` | F | Keep; HTML adds equipment type. |
| 46 | `guides/physio-control-lifepak-15-charging-faults.html` | F | Keep; HTML adds equipment type. |
| 47 | `guides/physio-control-lifepak-15-ecg-misreading.html` | F | Keep; HTML adds “Troubleshooting,” same ECG subject. |
| 48 | `guides/physio-control-lifepak-15-failed-self-test.html` | F | Keep; separator wording differs, same self-test subject. |
| 49 | `guides/physio-control-lifepak-15-touchscreen.html` | H | Hold for qualified technical review: the whole guide assumes a LIFEPAK 15 touchscreen, while manufacturer comparison describes hard controls for LIFEPAK 15 and touchscreen for LIFEPAK 35. This is not a title-only edit. |
| 50 | `guides/siemens-rapidpoint-500-500e-series-sample-aspiration-failure.html` | E | Correct HTML title to include “Series” and the catalog/H1 sample-aspiration subject. |
| 51 | `guides/siemens-rapidpoint-500-500e-series-sample-path-blockage.html` | G | Keep; dash punctuation differs. |
| 52 | `guides/siemens-somatom-series-patient-table-will-not-move.html` | E | Correct HTML title to retain “SOMATOM Series” model scope and full manufacturer identity. |
| 53 | `guides/skytron-6500-series-table-movement-functions-inoperative.html` | F | Keep; HTML adds equipment type, same movement failure. |
| 54 | `guides/smiths-medical-medfusion-4000-premature-occlusion-alarm.html` | F | Keep; HTML adds “Infusion Pump,” same alarm subject. |
| 55 | `guides/spacelabs-healthcare-qube-power-on-boot-failure.html` | F | Keep; HTML adds “Guide,” same boot failure. |
| 56 | `guides/spacelabs-healthcare-ultraview-sl-series-power-on-boot-failure.html` | F | Keep; HTML adds “Troubleshooting Guide,” same subject. |
| 57 | `guides/steris-amsco-400-series-drain-trap-faults.html` | G | Keep; dash punctuation differs. |
| 58 | `guides/steris-amsco-4085-error-charger-def.html` | F | Keep; catalog expands the CHARGER DEF alarm to charger failure; HTML names the error. |
| 59 | `guides/stryker-s3-bed-exit-alarm.html` | C | Correct HTML title and H1 typo “Hopital” to “Hospital.” |
| 60 | `guides/stryker-sdc-ultra-image-capture-or-recording-not-initiating.html` | H | Hold asset-taxonomy review: “Documentation System” in HTML and “Endoscopic / OR Camera System” in catalog are meaningfully different; verify device classification before changing either. |
| 61 | `guides/stryker-sdc-ultra-touchscreen-or-soft-key-failure.html` | H | Same unresolved SDC Ultra taxonomy issue; hold for review. |
| 62 | `guides/tuttnauer-3870-door-gasket-wear-cycle-abort.html` | B | Correct HTML title; catalog/H1 identify cycle abort due to door-gasket wear, not just generic gasket troubleshooting. |
| 63 | `guides/verathon-prime-plus-touchscreen.html` | G | Keep; slash spacing differs. |
| 64 | `guides/welch-allyn-suretemp-plus-692-stuck-on-lo-hi.html` | G | Keep; quotation marks around LO/HI differ. |
| 65 | `guides/zoll-aed-3-pad-connection-errors-or-pad-not-detected.html` | F | Keep; catalog adds “Defibrillator”; model and pad issue agree. |
| 66 | `guides/zoll-aed-3-self-test-failure-or-status-indicator-fault.html` | F | Keep; catalog adds “Defibrillator”; model and self-test subject agree. |
| 67 | `guides/zoll-aed-3-touchscreen-or-display-unresponsive.html` | F | Keep; catalog adds “Defibrillator”; model and display issue agree. |
| 68 | `guides/zoll-aed-3-wi-fi-connectivity-or-cloud-monitoring-failure.html` | F | Keep; catalog adds “Defibrillator”; model and connectivity issue agree. |
| 69 | `guides/zoll-aed-plus-audio-prompt-or-speaker-failure.html` | F | Keep; catalog adds “Defibrillator”; model and audio issue agree. |
| 70 | `guides/zoll-aed-plus-rescue-ready-indicator-not-showing-green.html` | F | Keep; catalog adds “Defibrillator”; model and indicator issue agree. |
| 71 | `guides/zoll-aed-plus-self-test-failure-on-power-on.html` | F | Keep; catalog adds “Defibrillator”; model and self-test issue agree. |
| 72 | `guides/zoll-x-series-battery-wont-charge-or-hold-power.html` | F | Keep; HTML gives fuller battery symptom; catalog gives concise issue. |

Evidence for held identity questions: [FDA GEM Premier 4000 record](https://www.accessdata.fda.gov/cdrh_docs/pdf11/K112995.pdf), [FDA GEM Premier 5000 record](https://www.accessdata.fda.gov/cdrh_docs/pdf16/K160412.pdf), [Dräger Perseus A500 product page](https://www.draeger.com/en-us_us/Products/Perseus-A500), and [Stryker LIFEPAK 35 versus 15 controls comparison](https://www.stryker.com/content/dam/stryker/ems/products/lifepak-35/resources/LIFEPAK%2035%20product%20comparison%20vs%20LIFEPAK%2015.pdf). These sources are prompts for qualified verification, not authorization to rewrite technical guides. The SDC Ultra classification and LIFEPAK 12 meta description require internal technical/content review. Other duplicate equipment wording in Enthermics catalog titles falls outside the original 72 and was not mass-edited.

## Applied title edits

The table above is the decision record. Exact before/after wording for the 11 changed titles follows; the Stryker H1 also changed `Hopital` to `Hospital`.

| # | Field | Before | After |
|---:|---|---|---|
| 7 | Catalog | Drager Evita V300 Ventilator - Ventilator Flow Sensor Error | Drager Evita V300 Ventilator - Flow Sensor Error |
| 9 | Catalog | Enthermics DC Series (Blanket Warmer) Blanket Warmer – Erratic or False “High Temp” / Overheat Alarms | Enthermics DC Series (Blanket Warmer) – Erratic or False “High Temp” / Overheat Alarms |
| 10 | Catalog | Enthermics DC Series (Blanket Warmer) Blanket Warmer – Display / Control Panel Unresponsive or Intermittent | Enthermics DC Series (Blanket Warmer) – Display / Control Panel Unresponsive or Intermittent |
| 12 | Catalog | GE Aisys CS2 Anesthesia Machine - Anesthesia Machine - Electronic Flow Control Malfunction | GE Aisys CS2 Anesthesia Machine - Electronic Flow Control Malfunction |
| 22 | HTML | Hillrom Progressa Hospital Bed Troubleshooting | Hillrom Progressa Hospital Bed - Bed Won’t Move / Functions Intermittently |
| 24 | Catalog | Masimo Rad-97 Pulse Oximeter Pulse Oximeter - Power / Battery Issues | Masimo Rad-97 Pulse Oximeter - Power / Battery Issues |
| 40 | HTML | Philips V60 Ventilator - Flow Sensor / Self-Test Troubleshooting | Philips V60 Ventilator - Fails Self-Test / Flow Sensor Error |
| 50 | HTML | Siemens RAPIDPoint 500 / 500e - Sample Aspiration Failure or Clot Detection Error | Siemens RAPIDPoint 500 / 500e Series - Sample Aspiration Failure or Clot Detection Errors |
| 52 | HTML | Siemens SOMATOM CT Scanner Patient Table Will Not Move or Position Error | Siemens Healthineers SOMATOM Series - Patient Table Will Not Move / Position Error |
| 59 | HTML | Stryker S3 Hopital Bed Exit Alarm Malfunction | Stryker S3 Hospital Bed - Exit Alarm Malfunction |
| 62 | HTML | Tuttnauer 3870 Autoclave – Door Gasket Wear Troubleshooting | Tuttnauer 3870 Autoclave – Door Gasket Wear Causing Cycle Abort |

The #50 HTML/catalog pair still differs only by hyphen versus en dash, which is a class G review candidate, not a remaining naming defect. No URLs, canonical URLs, indexing directives, review dates, or troubleshooting instructions changed. The title audit now treats plain wording differences as Low review candidates and separately reports explicit same-family numeric model conflicts as High. This targeted check is tested using a deliberately incorrect R850 title/H1 against an R860 catalog record.

## Verification and remaining work

- Audit before: 0 Critical, 72 High, 16 Medium. After: 0 Critical, 0 High, 16 Medium, 62 Low title-review candidates. The 16 Medium findings remain 10 expected-outcome phrasing reviews and 6 duplicate section headings; they were not part of this assignment. A lower severity is a more accurate classification of editorial differences, not proof that technical accuracy has been fully reviewed.
- 186 Python and 43 JavaScript tests passed. Legacy validator: 4,704 guide records, 5,139 HTML files, 0 errors/warnings. Content directory: 5,067 destinations, 52 listing pages, no stale pages. Discovery generator check passed. Sitemap renderer matched existing `sitemap.xml` byte-for-byte. Static crawl: 5,139 pages, zero duplicate/missing/unexpected sitemap entries, one pre-existing static orphan. `git diff --check` passed.
- Served local pages over HTTP in Edge. Philips V60 and Kendall SCD 700 pages rendered with their headings and “On this page” navigation. Clicking the V60 troubleshooting link moved to the matching `#section-step-by-step-troubleshooting` anchor. CSS, shared JavaScript, guide discovery data, and learning data returned HTTP 200. DevTools showed no first-party console errors; it showed browser tracking-prevention warnings. The server also logged a browser default `/favicon.ico` 404 and a DevTools-only `/.well-known/appspecific/com.chrome.devtools.json` 404; neither was introduced by this change.
- Six held rows need qualified review before treating the content as technically cleared. Of greatest concern is the LIFEPAK 15 touchscreen guide (#49). No held page was modified. The 11 title edits are suitable for editorial review, but second-release deployment should wait for an explicit decision on the held equipment-identity/content questions, especially #49.

## Changed-file inventory

Direct guide pages: `guides/hillrom-progressa-wont-move.html`, `guides/philips-v60-flow-error.html`, `guides/siemens-rapidpoint-500-500e-series-sample-aspiration-failure.html`, `guides/siemens-somatom-series-patient-table-will-not-move.html`, `guides/stryker-s3-bed-exit-alarm.html`, `guides/tuttnauer-3870-door-gasket-wear-cycle-abort.html`.

Guide catalog shards: `data/guides-drager.json`, `data/guides-enthermics.json`, `data/guides-ge-healthcare.json`, `data/guides-masimo.json`.

Regenerated discovery/directory outputs: `data/guide-discovery.json`, `directory/troubleshooting-guides-009.html`, `directory/troubleshooting-guides-012.html`, `directory/troubleshooting-guides-013.html`, `directory/troubleshooting-guides-025.html`. The search-terms index remained byte-identical.

Audit, test, and review: `tools/audit_site.py`, `tests/test_audit_site.py`, `docs/site-quality-audit.md`, `reports/site-quality-audit.json`, `reports/site-quality-audit.md`, `reports/seo-fix-002-title-review.md`.

Four unrelated pre-existing status-only modifications (`biomed-jobs.html`, `data/htm-hiring-pulse-public.json`, `data/htm-hiring-pulse/weekly-history.json`, `index.html`) were not edited or staged for this assignment.
