# Site Quality Audit

> Structural audit only. Technical and clinical accuracy is outside this audit's scope.

## Summary

- Guide HTML files: 4704
- Registered JSON shards: 122
- Guide records: 4704
- Individual findings: 109
- Unique affected guide pages: 90
- Unique affected files: 90
- Unique confirmed defect groups: 14
- Grouping method: Confirmed findings grouped by affected resource and cause; review candidates are not counted as confirmed defects.

### Counts by classification

| Classification | Count |
|---|---:|
| confirmed_problem | 27 |
| review_candidate | 82 |

### Counts by severity

| Severity | Count |
|---|---:|
| Critical | 0 |
| High | 72 |
| Medium | 37 |
| Low | 0 |

### Counts by issue type

| Issue type | Count |
|---|---:|
| duplicate_section_heading | 6 |
| missing_expected_outcome_statement | 10 |
| missing_required_section | 21 |
| title_mismatch_html_json | 72 |

### Counts by manufacturer

| Manufacturer | Count |
|---|---:|
| 3M | 3 |
| Abbott | 2 |
| Beckman Coulter | 1 |
| CONMED | 2 |
| Cardinal Health | 4 |
| Drager | 2 |
| ERBE | 1 |
| Enthermics | 2 |
| Fujifilm Sonosite | 1 |
| GE Healthcare | 12 |
| Getinge | 3 |
| Hamilton | 3 |
| Hillrom | 1 |
| Hologic | 1 |
| Masimo | 2 |
| Medtronic | 5 |
| Mindray | 6 |
| Nonin | 3 |
| Philips | 12 |
| Physio-Control | 10 |
| STERIS | 2 |
| Siemens Healthineers | 3 |
| Skytron | 1 |
| Smiths Medical | 2 |
| Spacelabs Healthcare | 2 |
| Stryker | 3 |
| Tuttnauer | 1 |
| Verathon | 8 |
| Welch Allyn | 3 |
| ZOLL | 8 |

### Counts by model

| Model | Count |
|---|---:|
| 3870 | 1 |
| 6500 Series | 1 |
| A7 | 2 |
| AED 3 | 4 |
| AED Plus | 3 |
| AMSCO 400 Series | 1 |
| AMSCO 4085 | 1 |
| Aisys CS2 | 2 |
| Bair Hugger 775 Series | 1 |
| Bair Paws 875 Series | 1 |
| C1 | 2 |
| C3 | 1 |
| CARESCAPE B450 | 6 |
| CARESCAPE B850 | 1 |
| CARESCAPE R860 | 1 |
| Connex 6000 Series | 2 |
| DC Series (Blanket Warmer) | 2 |
| Edge II | 1 |
| Efficia CM Series | 3 |
| Evita V300 | 1 |
| GEM Premier 4000 / 5000 Series | 1 |
| GSS Series | 2 |
| HeartStart MRx | 4 |
| Kangaroo OMNI | 1 |
| Kendall SCD 700 Series | 2 |
| Kendall SCD Express | 1 |
| LIFEPAK 12 | 4 |
| LIFEPAK 15 | 6 |
| LOGIQ E Series | 1 |
| MAC VU360 | 1 |
| Medfusion 4000 | 2 |
| Onyx II 9590 | 3 |
| Perseus | 1 |
| Precision Xceed Pro | 1 |
| Prime Plus | 8 |
| Progressa | 1 |
| Qube | 1 |
| RAPIDPoint 500 / 500e Series | 2 |
| Rad-5 | 1 |
| Rad-97 | 1 |
| Ranger 245 | 1 |
| S3 | 1 |
| SDC Ultra | 2 |
| SOMATOM Series | 1 |
| SV800 | 3 |
| Selenia Series | 1 |
| Servo-i | 1 |
| SureTemp Plus 692 | 1 |
| System 2450 / 5000 Series | 2 |
| TE Series | 1 |
| UltraView SL Series | 1 |
| V60 | 5 |
| VIO 300 Series | 1 |
| Valleylab Force FX | 5 |
| X Series | 1 |
| i-STAT 1 | 1 |

## Critical (0)

No findings.

## High (72)

### title_mismatch_html_json: `guides/3m-bair-hugger-775-series-hose-connection-damage.html`

- Guide: 3M Bair Hugger 775 Series - Hose Connection Damage or Poor Airflow to Blanket
- Resource URL: guides/3m-bair-hugger-775-series-hose-connection-damage.html
- Classification: review candidate
- Cause group: title_mismatch_html_json
- Explanation: HTML title is '3M Bair Hugger 775 Series - Hose Connection Damage or Poor Airflow'; JSON title is '3M Bair Hugger 775 Series - Hose Connection Damage or Poor Airflow to Blanket'.
- Recommended structural correction: Make the HTML and JSON titles identical.

### title_mismatch_html_json: `guides/3m-ranger-245-temperature-sensor-malfunction.html`

- Guide: 3M Ranger 245 - Temperature Sensor Malfunction Causing Inaccurate Warming
- Resource URL: guides/3m-ranger-245-temperature-sensor-malfunction.html
- Classification: review candidate
- Cause group: title_mismatch_html_json
- Explanation: HTML title is '3M Ranger 245 - Temperature Sensor Malfunction'; JSON title is '3M Ranger 245 - Temperature Sensor Malfunction Causing Inaccurate Warming'.
- Recommended structural correction: Make the HTML and JSON titles identical.

### title_mismatch_html_json: `guides/abbott-i-stat-1-analyzer-lockout-or-qc-failures.html`

- Guide: Abbott i-STAT 1 Blood Gas Analyzer - Analyzer Lockout or QC Failures
- Resource URL: guides/abbott-i-stat-1-analyzer-lockout-or-qc-failures.html
- Classification: review candidate
- Cause group: title_mismatch_html_json
- Explanation: HTML title is 'Abbott i-STAT 1 Analyzer - Analyzer Lockout or QC Failures'; JSON title is 'Abbott i-STAT 1 Blood Gas Analyzer - Analyzer Lockout or QC Failures'.
- Recommended structural correction: Make the HTML and JSON titles identical.

### title_mismatch_html_json: `guides/beckman-coulter-gem-premier-4000-5000-series-lis-network-communication-failures.html`

- Guide: Beckman Coulter GEM Premier 4000 / 5000 Series - LIS / Network Communication Failures for Result Transmission
- Resource URL: guides/beckman-coulter-gem-premier-4000-5000-series-lis-network-communication-failures.html
- Classification: review candidate
- Cause group: title_mismatch_html_json
- Explanation: HTML title is 'Beckman Coulter GEM Premier 4000 / 5000 Series - LIS / Network Communication Failures'; JSON title is 'Beckman Coulter GEM Premier 4000 / 5000 Series - LIS / Network Communication Failures for Result Transmission'.
- Recommended structural correction: Make the HTML and JSON titles identical.

### title_mismatch_html_json: `guides/cardinal-health-kendall-scd-express-display-keypad-startup-failure.html`

- Guide: Cardinal Health Kendall SCD Express Sequential Compression Device - DISPLAY / KEYPAD / STARTUP FAILURE
- Resource URL: guides/cardinal-health-kendall-scd-express-display-keypad-startup-failure.html
- Classification: review candidate
- Cause group: title_mismatch_html_json
- Explanation: HTML title is 'Cardinal Health Kendall SCD Express Sequential Compression Device (SCD) - DISPLAY / KEYPAD / STARTUP FAILURE'; JSON title is 'Cardinal Health Kendall SCD Express Sequential Compression Device - DISPLAY / KEYPAD / STARTUP FAILURE'.
- Recommended structural correction: Make the HTML and JSON titles identical.

### title_mismatch_html_json: `guides/conmed-system-2450-5000-series-internal-cooling-fan-failure.html`

- Guide: CONMED System 2450 / 5000 Series - Internal Cooling Fan Failure Causing Thermal Shutdown
- Resource URL: guides/conmed-system-2450-5000-series-internal-cooling-fan-failure.html
- Classification: review candidate
- Cause group: title_mismatch_html_json
- Explanation: HTML title is 'CONMED System 2450 / 5000 Series - Internal Cooling Fan Failure'; JSON title is 'CONMED System 2450 / 5000 Series - Internal Cooling Fan Failure Causing Thermal Shutdown'.
- Recommended structural correction: Make the HTML and JSON titles identical.

### title_mismatch_html_json: `guides/drager-evita-v300-flow-sensor-error.html`

- Guide: Drager Evita V300 Ventilator - Ventilator Flow Sensor Error
- Resource URL: guides/drager-evita-v300-flow-sensor-error.html
- Classification: review candidate
- Cause group: title_mismatch_html_json
- Explanation: HTML title is 'Drager Evita V300 Ventilator - Flow Sensor Error'; JSON title is 'Drager Evita V300 Ventilator - Ventilator Flow Sensor Error'.
- Recommended structural correction: Make the HTML and JSON titles identical.

### title_mismatch_html_json: `guides/drager-perseus-bellows-not-cycling.html`

- Guide: Drager Perseus Ventilator / Bellows Not Cycling
- Resource URL: guides/drager-perseus-bellows-not-cycling.html
- Classification: review candidate
- Cause group: title_mismatch_html_json
- Explanation: HTML title is 'Drager Perseus Ventilator / Bellows Not Cycling Troubleshooting Guide'; JSON title is 'Drager Perseus Ventilator / Bellows Not Cycling'.
- Recommended structural correction: Make the HTML and JSON titles identical.

### title_mismatch_html_json: `guides/enthermics-dc-series-display-control-panel.html`

- Guide: Enthermics DC Series (Blanket Warmer) Blanket Warmer – Display / Control Panel Unresponsive or Intermittent
- Resource URL: guides/enthermics-dc-series-display-control-panel.html
- Classification: review candidate
- Cause group: title_mismatch_html_json
- Explanation: HTML title is 'Enthermics DC Series (Blanket Warmer) – Display / Control Panel Unresponsive or Intermittent'; JSON title is 'Enthermics DC Series (Blanket Warmer) Blanket Warmer – Display / Control Panel Unresponsive or Intermittent'.
- Recommended structural correction: Make the HTML and JSON titles identical.

### title_mismatch_html_json: `guides/enthermics-dc-series-overheat.html`

- Guide: Enthermics DC Series (Blanket Warmer) Blanket Warmer – Erratic or False “High Temp” / Overheat Alarms
- Resource URL: guides/enthermics-dc-series-overheat.html
- Classification: review candidate
- Cause group: title_mismatch_html_json
- Explanation: HTML title is 'Enthermics DC Series (Blanket Warmer) – Erratic or False “High Temp” / Overheat Alarms'; JSON title is 'Enthermics DC Series (Blanket Warmer) Blanket Warmer – Erratic or False “High Temp” / Overheat Alarms'.
- Recommended structural correction: Make the HTML and JSON titles identical.

### title_mismatch_html_json: `guides/erbe-vio-300-series-module-communication-errors.html`

- Guide: ERBE VIO 300 Series - Module Communication Errors Between Generator and Accessories
- Resource URL: guides/erbe-vio-300-series-module-communication-errors.html
- Classification: review candidate
- Cause group: title_mismatch_html_json
- Explanation: HTML title is 'ERBE VIO 300 Series - Module Communication Errors'; JSON title is 'ERBE VIO 300 Series - Module Communication Errors Between Generator and Accessories'.
- Recommended structural correction: Make the HTML and JSON titles identical.

### title_mismatch_html_json: `guides/ge-aisys-cs2-flow-control-malfunction.html`

- Guide: GE Aisys CS2 Anesthesia Machine - Anesthesia Machine - Electronic Flow Control Malfunction
- Resource URL: guides/ge-aisys-cs2-flow-control-malfunction.html
- Classification: review candidate
- Cause group: title_mismatch_html_json
- Explanation: HTML title is 'GE Aisys CS2 Anesthesia Machine - Electronic Flow Control Malfunction'; JSON title is 'GE Aisys CS2 Anesthesia Machine - Anesthesia Machine - Electronic Flow Control Malfunction'.
- Recommended structural correction: Make the HTML and JSON titles identical.

### title_mismatch_html_json: `guides/ge-aisys-cs2-leak-test-failures.html`

- Guide: GE Aisys CS2 Anesthesia Machine - Leak Test Failure
- Resource URL: guides/ge-aisys-cs2-leak-test-failures.html
- Classification: review candidate
- Cause group: title_mismatch_html_json
- Explanation: HTML title is 'GE Aisys CS2 Anesthesia Machine - Leak Test Failure Guide'; JSON title is 'GE Aisys CS2 Anesthesia Machine - Leak Test Failure'.
- Recommended structural correction: Make the HTML and JSON titles identical.

### title_mismatch_html_json: `guides/ge-b850-power.html`

- Guide: GE Healthcare CARESCAPE B850 Patient Monitor – Will Not Turn On
- Resource URL: guides/ge-b850-power.html
- Classification: review candidate
- Cause group: title_mismatch_html_json
- Explanation: HTML title is 'GE CARESCAPE B850 – Will Not Turn On'; JSON title is 'GE Healthcare CARESCAPE B850 Patient Monitor – Will Not Turn On'.
- Recommended structural correction: Make the HTML and JSON titles identical.

### title_mismatch_html_json: `guides/ge-mac-vu360-leads-noisy.html`

- Guide: GE Healthcare MAC VU360 – Leads Not Detected / Noisy ECG
- Resource URL: guides/ge-mac-vu360-leads-noisy.html
- Classification: review candidate
- Cause group: title_mismatch_html_json
- Explanation: HTML title is 'GE MAC VU360 – Leads Not Detected / Noisy ECG'; JSON title is 'GE Healthcare MAC VU360 – Leads Not Detected / Noisy ECG'.
- Recommended structural correction: Make the HTML and JSON titles identical.

### title_mismatch_html_json: `guides/ge-r860-fails-pre-use-check.html`

- Guide: GE Healthcare CARESCAPE R860 Ventilator - Fails Pre-Use Check / Self-Test
- Resource URL: guides/ge-r860-fails-pre-use-check.html
- Classification: review candidate
- Cause group: title_mismatch_html_json
- Explanation: HTML title is 'GE CARESCAPE R860 Ventilator - Fails Pre-Use Check / Self-Test'; JSON title is 'GE Healthcare CARESCAPE R860 Ventilator - Fails Pre-Use Check / Self-Test'.
- Recommended structural correction: Make the HTML and JSON titles identical.

### title_mismatch_html_json: `guides/getinge-gss-series-heating-failure.html`

- Guide: Getinge GSS Series Washer-Disinfector - Heating Failure Preventing Disinfection Temperature
- Resource URL: guides/getinge-gss-series-heating-failure.html
- Classification: review candidate
- Cause group: title_mismatch_html_json
- Explanation: HTML title is 'Getinge GSS Series Washer-Disinfector - Heating Failure Troubleshooting'; JSON title is 'Getinge GSS Series Washer-Disinfector - Heating Failure Preventing Disinfection Temperature'.
- Recommended structural correction: Make the HTML and JSON titles identical.

### title_mismatch_html_json: `guides/getinge-gss-series-washer-disinfector-spray-arm-blockage.html`

- Guide: Getinge GSS Series Washer-Disinfector - Spray Arm Blockage Causing Poor Cleaning Alarms
- Resource URL: guides/getinge-gss-series-washer-disinfector-spray-arm-blockage.html
- Classification: review candidate
- Cause group: title_mismatch_html_json
- Explanation: HTML title is 'Getinge GSS Series Washer-Disinfector - Spray Arm Blockage Troubleshooting'; JSON title is 'Getinge GSS Series Washer-Disinfector - Spray Arm Blockage Causing Poor Cleaning Alarms'.
- Recommended structural correction: Make the HTML and JSON titles identical.

### title_mismatch_html_json: `guides/getinge-servo-i-fails-pre-use-check.html`

- Guide: Getinge Servo-i Ventilator - Fails Pre-Use Check / 'Leak Detected'
- Resource URL: guides/getinge-servo-i-fails-pre-use-check.html
- Classification: review candidate
- Cause group: title_mismatch_html_json
- Explanation: HTML title is 'Getinge Servo-i Ventilator - Fails Pre-Use Check / "Leak Detected"'; JSON title is "Getinge Servo-i Ventilator - Fails Pre-Use Check / 'Leak Detected'".
- Recommended structural correction: Make the HTML and JSON titles identical.

### title_mismatch_html_json: `guides/hamilton-c1-pre-use-check.html`

- Guide: Hamilton C1 Ventilator - Pre-Use Check Failures
- Resource URL: guides/hamilton-c1-pre-use-check.html
- Classification: review candidate
- Cause group: title_mismatch_html_json
- Explanation: HTML title is 'Hamilton C1 Ventilator Pre-Use Check Failures'; JSON title is 'Hamilton C1 Ventilator - Pre-Use Check Failures'.
- Recommended structural correction: Make the HTML and JSON titles identical.

### title_mismatch_html_json: `guides/hamilton-c3-battery.html`

- Guide: Hamilton C3 Battery Won’t Hold Charge
- Resource URL: guides/hamilton-c3-battery.html
- Classification: review candidate
- Cause group: title_mismatch_html_json
- Explanation: HTML title is 'Hamilton‑C3 Battery Won’t Hold Charge'; JSON title is 'Hamilton C3 Battery Won’t Hold Charge'.
- Recommended structural correction: Make the HTML and JSON titles identical.

### title_mismatch_html_json: `guides/hillrom-progressa-wont-move.html`

- Guide: Hillrom Progressa Hospital Bed - Bed Won’t Move / Functions Intermittently
- Resource URL: guides/hillrom-progressa-wont-move.html
- Classification: review candidate
- Cause group: title_mismatch_html_json
- Explanation: HTML title is 'Hillrom Progressa Hospital Bed Troubleshooting'; JSON title is 'Hillrom Progressa Hospital Bed - Bed Won’t Move / Functions Intermittently'.
- Recommended structural correction: Make the HTML and JSON titles identical.

### title_mismatch_html_json: `guides/hologic-selenia-series-detector-calibration-or-flat-panel-artifacts.html`

- Guide: Hologic Selenia Series Mammography System - Detector calibration or flat panel artifacts
- Resource URL: guides/hologic-selenia-series-detector-calibration-or-flat-panel-artifacts.html
- Classification: review candidate
- Cause group: title_mismatch_html_json
- Explanation: HTML title is 'Hologic Selenia Series Mammography System - Detector Calibration or Flat Panel Artifacts'; JSON title is 'Hologic Selenia Series Mammography System - Detector calibration or flat panel artifacts'.
- Recommended structural correction: Make the HTML and JSON titles identical.

### title_mismatch_html_json: `guides/masimo-rad-97-power-issue.html`

- Guide: Masimo Rad-97 Pulse Oximeter Pulse Oximeter - Power / Battery Issues
- Resource URL: guides/masimo-rad-97-power-issue.html
- Classification: review candidate
- Cause group: title_mismatch_html_json
- Explanation: HTML title is 'Masimo Rad-97 Pulse Oximeter - Power / Battery Issues'; JSON title is 'Masimo Rad-97 Pulse Oximeter Pulse Oximeter - Power / Battery Issues'.
- Recommended structural correction: Make the HTML and JSON titles identical.

### title_mismatch_html_json: `guides/medtronic-valleylab-force-fx-no-output.html`

- Guide: Medtronic Valleylab Force FX - Electrosurgical Unit – No Output or Weak Output
- Resource URL: guides/medtronic-valleylab-force-fx-no-output.html
- Classification: review candidate
- Cause group: title_mismatch_html_json
- Explanation: HTML title is 'Medtronic Valleylab Force FX - No Output or Weak Output'; JSON title is 'Medtronic Valleylab Force FX - Electrosurgical Unit – No Output or Weak Output'.
- Recommended structural correction: Make the HTML and JSON titles identical.

### title_mismatch_html_json: `guides/medtronic-valleylab-force-fx-return-electrode-alarm.html`

- Guide: Medtronic Valleylab Force FX – Return Electrode (Pad) Alarm / Won’t Enable Cut or Coag
- Resource URL: guides/medtronic-valleylab-force-fx-return-electrode-alarm.html
- Classification: review candidate
- Cause group: title_mismatch_html_json
- Explanation: HTML title is 'Medtronic Valleylab Force FX - Return Electrode (Pad) Alarm / Won’t Enable Cut or Coag'; JSON title is 'Medtronic Valleylab Force FX – Return Electrode (Pad) Alarm / Won’t Enable Cut or Coag'.
- Recommended structural correction: Make the HTML and JSON titles identical.

### title_mismatch_html_json: `guides/mindray-a7-flowmeter-fault.html`

- Guide: Mindray A7 Anesthesia Machine – Electronic Flowmeter Fault
- Resource URL: guides/mindray-a7-flowmeter-fault.html
- Classification: review candidate
- Cause group: title_mismatch_html_json
- Explanation: HTML title is 'Mindray A7 Anesthesia Machine - Electronic Flowmeter Fault'; JSON title is 'Mindray A7 Anesthesia Machine – Electronic Flowmeter Fault'.
- Recommended structural correction: Make the HTML and JSON titles identical.

### title_mismatch_html_json: `guides/mindray-a7-system-boot-failure.html`

- Guide: Mindray A7 Anesthesia Machine – System Boot Failure
- Resource URL: guides/mindray-a7-system-boot-failure.html
- Classification: review candidate
- Cause group: title_mismatch_html_json
- Explanation: HTML title is 'Mindray A7 Anesthesia Machine - System Boot Failure'; JSON title is 'Mindray A7 Anesthesia Machine – System Boot Failure'.
- Recommended structural correction: Make the HTML and JSON titles identical.

### title_mismatch_html_json: `guides/mindray-sv800-pressure-alarm.html`

- Guide: Mindray SV800 Ventilator Pressure Alarm False Positives
- Resource URL: guides/mindray-sv800-pressure-alarm.html
- Classification: review candidate
- Cause group: title_mismatch_html_json
- Explanation: HTML title is 'Mindray SV800 Ventilator - Pressure Alarm False Positives'; JSON title is 'Mindray SV800 Ventilator Pressure Alarm False Positives'.
- Recommended structural correction: Make the HTML and JSON titles identical.

### title_mismatch_html_json: `guides/mindray-sv800-software-freezes.html`

- Guide: Mindray SV800 Ventilator Software Freezes or Restarts
- Resource URL: guides/mindray-sv800-software-freezes.html
- Classification: review candidate
- Cause group: title_mismatch_html_json
- Explanation: HTML title is 'Mindray SV800 Ventilator - Software Freezes or Restarts'; JSON title is 'Mindray SV800 Ventilator Software Freezes or Restarts'.
- Recommended structural correction: Make the HTML and JSON titles identical.

### title_mismatch_html_json: `guides/mindray-sv800-trigger-sensitivity.html`

- Guide: Mindray SV800 Ventilator Trigger Sensitivity Problems
- Resource URL: guides/mindray-sv800-trigger-sensitivity.html
- Classification: review candidate
- Cause group: title_mismatch_html_json
- Explanation: HTML title is 'Mindray SV800 Ventilator - Trigger Sensitivity Problems'; JSON title is 'Mindray SV800 Ventilator Trigger Sensitivity Problems'.
- Recommended structural correction: Make the HTML and JSON titles identical.

### title_mismatch_html_json: `guides/mindray-te-series-system-freezing.html`

- Guide: Mindray TE Series Ultrasound System - Freezing or Slow Performance
- Resource URL: guides/mindray-te-series-system-freezing.html
- Classification: review candidate
- Cause group: title_mismatch_html_json
- Explanation: HTML title is 'Mindray TE Series Ultrasound System - System Freezing or Slow Performance'; JSON title is 'Mindray TE Series Ultrasound System - Freezing or Slow Performance'.
- Recommended structural correction: Make the HTML and JSON titles identical.

### title_mismatch_html_json: `guides/philips-efficia-cm-series-battery.html`

- Guide: Philips Efficia CM Series Patient Monitor – Battery Not Charging
- Resource URL: guides/philips-efficia-cm-series-battery.html
- Classification: review candidate
- Cause group: title_mismatch_html_json
- Explanation: HTML title is 'Philips Efficia CM Series Patient Monitor - Battery Not Charging'; JSON title is 'Philips Efficia CM Series Patient Monitor – Battery Not Charging'.
- Recommended structural correction: Make the HTML and JSON titles identical.

### title_mismatch_html_json: `guides/philips-efficia-cm-series-network-connectivity-drop.html`

- Guide: Philips Efficia CM Series Patient Monitor – Network Connectivity Drop
- Resource URL: guides/philips-efficia-cm-series-network-connectivity-drop.html
- Classification: review candidate
- Cause group: title_mismatch_html_json
- Explanation: HTML title is 'Philips Efficia CM Series Patient Monitor - Network Connectivity Drop'; JSON title is 'Philips Efficia CM Series Patient Monitor – Network Connectivity Drop'.
- Recommended structural correction: Make the HTML and JSON titles identical.

### title_mismatch_html_json: `guides/philips-efficia-cm-series-touchscreen.html`

- Guide: Philips Efficia CM Series Patient Monitor – Touchscreen Freeze
- Resource URL: guides/philips-efficia-cm-series-touchscreen.html
- Classification: review candidate
- Cause group: title_mismatch_html_json
- Explanation: HTML title is 'Philips Efficia CM Series Patient Monitor - Touchscreen Freeze'; JSON title is 'Philips Efficia CM Series Patient Monitor – Touchscreen Freeze'.
- Recommended structural correction: Make the HTML and JSON titles identical.

### title_mismatch_html_json: `guides/philips-heartstart-mrx-battery.html`

- Guide: Philips HeartStart MRx - Battery Not Holding Charge / Weak Battery
- Resource URL: guides/philips-heartstart-mrx-battery.html
- Classification: review candidate
- Cause group: title_mismatch_html_json
- Explanation: HTML title is 'Philips HeartStart MRx Defibrillator - Battery Not Holding Charge / Weak Battery'; JSON title is 'Philips HeartStart MRx - Battery Not Holding Charge / Weak Battery'.
- Recommended structural correction: Make the HTML and JSON titles identical.

### title_mismatch_html_json: `guides/philips-heartstart-mrx-charging-faults.html`

- Guide: Philips HeartStart MRx - Charging Faults / Slow Charge
- Resource URL: guides/philips-heartstart-mrx-charging-faults.html
- Classification: review candidate
- Cause group: title_mismatch_html_json
- Explanation: HTML title is 'Philips HeartStart MRx Charging Faults / Slow Charge'; JSON title is 'Philips HeartStart MRx - Charging Faults / Slow Charge'.
- Recommended structural correction: Make the HTML and JSON titles identical.

### title_mismatch_html_json: `guides/philips-heartstart-mrx-failed-self-test.html`

- Guide: Philips HeartStart MRx - Failed Self-Tests on Power-Up
- Resource URL: guides/philips-heartstart-mrx-failed-self-test.html
- Classification: review candidate
- Cause group: title_mismatch_html_json
- Explanation: HTML title is 'Philips HeartStart MRx Failed Self-Tests on Power-Up'; JSON title is 'Philips HeartStart MRx - Failed Self-Tests on Power-Up'.
- Recommended structural correction: Make the HTML and JSON titles identical.

### title_mismatch_html_json: `guides/philips-heartstart-mrx-pads-connectivity.html`

- Guide: Philips HeartStart MRx - Defibrillator Pads Connectivity / Pad Failure Alarms
- Resource URL: guides/philips-heartstart-mrx-pads-connectivity.html
- Classification: review candidate
- Cause group: title_mismatch_html_json
- Explanation: HTML title is 'HeartStart MRx Defibrillator Pads Connectivity / Pad Failure Alarms'; JSON title is 'Philips HeartStart MRx - Defibrillator Pads Connectivity / Pad Failure Alarms'.
- Recommended structural correction: Make the HTML and JSON titles identical.

### title_mismatch_html_json: `guides/philips-v60-flow-error.html`

- Guide: Philips V60 Ventilator - Fails Self-Test / Flow Sensor Error
- Resource URL: guides/philips-v60-flow-error.html
- Classification: review candidate
- Cause group: title_mismatch_html_json
- Explanation: HTML title is 'Philips V60 Ventilator - Flow Sensor / Self-Test Troubleshooting'; JSON title is 'Philips V60 Ventilator - Fails Self-Test / Flow Sensor Error'.
- Recommended structural correction: Make the HTML and JSON titles identical.

### title_mismatch_html_json: `guides/physio-control-lifepak-12-alarms-stuck-or-muted.html`

- Guide: Physio-Control LIFEPAK 12 - Alarms Stuck or Muted
- Resource URL: guides/physio-control-lifepak-12-alarms-stuck-or-muted.html
- Classification: review candidate
- Cause group: title_mismatch_html_json
- Explanation: HTML title is 'LIFEPAK 12 Alarms Stuck or Muted'; JSON title is 'Physio-Control LIFEPAK 12 - Alarms Stuck or Muted'.
- Recommended structural correction: Make the HTML and JSON titles identical.

### title_mismatch_html_json: `guides/physio-control-lifepak-12-battery.html`

- Guide: Physio-Control LIFEPAK 12 - Battery Discharge / Poor Runtime
- Resource URL: guides/physio-control-lifepak-12-battery.html
- Classification: review candidate
- Cause group: title_mismatch_html_json
- Explanation: HTML title is 'LIFEPAK 12 Battery Discharge / Poor Runtime'; JSON title is 'Physio-Control LIFEPAK 12 - Battery Discharge / Poor Runtime'.
- Recommended structural correction: Make the HTML and JSON titles identical.

### title_mismatch_html_json: `guides/physio-control-lifepak-12-not-charging-to-energy-level.html`

- Guide: Physio-Control LIFEPAK 12 - Defibrillator Not Charging to Energy Level
- Resource URL: guides/physio-control-lifepak-12-not-charging-to-energy-level.html
- Classification: review candidate
- Cause group: title_mismatch_html_json
- Explanation: HTML title is 'PHYSIO-CONTROL LIFEPAK 12 Defibrillator Not Charging to Energy Level'; JSON title is 'Physio-Control LIFEPAK 12 - Defibrillator Not Charging to Energy Level'.
- Recommended structural correction: Make the HTML and JSON titles identical.

### title_mismatch_html_json: `guides/physio-control-lifepak-12-printer-faults.html`

- Guide: Physio-Control LIFEPAK 12 - Defibrillator Printer / Documentation Faults
- Resource URL: guides/physio-control-lifepak-12-printer-faults.html
- Classification: review candidate
- Cause group: title_mismatch_html_json
- Explanation: HTML title is 'PHYSIO-CONTROL LIFEPAK 12 Defibrillator Printer / Documentation Faults'; JSON title is 'Physio-Control LIFEPAK 12 - Defibrillator Printer / Documentation Faults'.
- Recommended structural correction: Make the HTML and JSON titles identical.

### title_mismatch_html_json: `guides/physio-control-lifepak-15-battery.html`

- Guide: Physio-Control LIFEPAK 15 - Battery Low / Failure to Hold Charge
- Resource URL: guides/physio-control-lifepak-15-battery.html
- Classification: review candidate
- Cause group: title_mismatch_html_json
- Explanation: HTML title is 'Physio-Control LIFEPAK 15 Defibrillator - Battery Low / Failure to Hold Charge'; JSON title is 'Physio-Control LIFEPAK 15 - Battery Low / Failure to Hold Charge'.
- Recommended structural correction: Make the HTML and JSON titles identical.

### title_mismatch_html_json: `guides/physio-control-lifepak-15-charging-faults.html`

- Guide: Physio-Control LIFEPAK 15 - Charging Faults / Slow Charge
- Resource URL: guides/physio-control-lifepak-15-charging-faults.html
- Classification: review candidate
- Cause group: title_mismatch_html_json
- Explanation: HTML title is 'Physio-Control LIFEPAK 15 Defibrillator - Charging Faults / Slow Charge'; JSON title is 'Physio-Control LIFEPAK 15 - Charging Faults / Slow Charge'.
- Recommended structural correction: Make the HTML and JSON titles identical.

### title_mismatch_html_json: `guides/physio-control-lifepak-15-ecg-misreading.html`

- Guide: Physio-Control LIFEPAK 15 - ECG Misreading / Flatline Despite Leads Attached
- Resource URL: guides/physio-control-lifepak-15-ecg-misreading.html
- Classification: review candidate
- Cause group: title_mismatch_html_json
- Explanation: HTML title is 'Physio-Control LIFEPAK 15 ECG Misreading / Flatline Troubleshooting'; JSON title is 'Physio-Control LIFEPAK 15 - ECG Misreading / Flatline Despite Leads Attached'.
- Recommended structural correction: Make the HTML and JSON titles identical.

### title_mismatch_html_json: `guides/physio-control-lifepak-15-failed-self-test.html`

- Guide: Physio-Control LIFEPAK 15 - Failed Self-Test on Power-Up
- Resource URL: guides/physio-control-lifepak-15-failed-self-test.html
- Classification: review candidate
- Cause group: title_mismatch_html_json
- Explanation: HTML title is 'Physio-Control LIFEPAK 15 Failed Self-Test Troubleshooting'; JSON title is 'Physio-Control LIFEPAK 15 - Failed Self-Test on Power-Up'.
- Recommended structural correction: Make the HTML and JSON titles identical.

### title_mismatch_html_json: `guides/physio-control-lifepak-15-touchscreen.html`

- Guide: Physio-Control LIFEPAK 15 - Touchscreen Unresponsiveness / Freezing
- Resource URL: guides/physio-control-lifepak-15-touchscreen.html
- Classification: review candidate
- Cause group: title_mismatch_html_json
- Explanation: HTML title is 'Physio-Control LIFEPAK 15 Touchscreen Unresponsiveness / Freezing'; JSON title is 'Physio-Control LIFEPAK 15 - Touchscreen Unresponsiveness / Freezing'.
- Recommended structural correction: Make the HTML and JSON titles identical.

### title_mismatch_html_json: `guides/siemens-rapidpoint-500-500e-series-sample-aspiration-failure.html`

- Guide: Siemens RAPIDPoint 500 / 500e Series – Sample Aspiration Failure or Clot Detection Errors
- Resource URL: guides/siemens-rapidpoint-500-500e-series-sample-aspiration-failure.html
- Classification: review candidate
- Cause group: title_mismatch_html_json
- Explanation: HTML title is 'Siemens RAPIDPoint 500 / 500e - Sample Aspiration Failure or Clot Detection Error'; JSON title is 'Siemens RAPIDPoint 500 / 500e Series – Sample Aspiration Failure or Clot Detection Errors'.
- Recommended structural correction: Make the HTML and JSON titles identical.

### title_mismatch_html_json: `guides/siemens-rapidpoint-500-500e-series-sample-path-blockage.html`

- Guide: Siemens RAPIDPoint 500 / 500e Series – Sample Path Blockage or Fluidics Pump Failure
- Resource URL: guides/siemens-rapidpoint-500-500e-series-sample-path-blockage.html
- Classification: review candidate
- Cause group: title_mismatch_html_json
- Explanation: HTML title is 'Siemens RAPIDPoint 500 / 500e Series - Sample Path Blockage or Fluidics Pump Failure'; JSON title is 'Siemens RAPIDPoint 500 / 500e Series – Sample Path Blockage or Fluidics Pump Failure'.
- Recommended structural correction: Make the HTML and JSON titles identical.

### title_mismatch_html_json: `guides/siemens-somatom-series-patient-table-will-not-move.html`

- Guide: Siemens Healthineers SOMATOM Series - Patient Table Will Not Move / Position Error
- Resource URL: guides/siemens-somatom-series-patient-table-will-not-move.html
- Classification: review candidate
- Cause group: title_mismatch_html_json
- Explanation: HTML title is 'Siemens SOMATOM CT Scanner Patient Table Will Not Move or Position Error'; JSON title is 'Siemens Healthineers SOMATOM Series - Patient Table Will Not Move / Position Error'.
- Recommended structural correction: Make the HTML and JSON titles identical.

### title_mismatch_html_json: `guides/skytron-6500-series-table-movement-functions-inoperative.html`

- Guide: Skytron 6500 Series - Table Movement Functions Inoperative
- Resource URL: guides/skytron-6500-series-table-movement-functions-inoperative.html
- Classification: review candidate
- Cause group: title_mismatch_html_json
- Explanation: HTML title is 'Skytron 6500 Series Surgical Table - Movement Functions Not Working'; JSON title is 'Skytron 6500 Series - Table Movement Functions Inoperative'.
- Recommended structural correction: Make the HTML and JSON titles identical.

### title_mismatch_html_json: `guides/smiths-medical-medfusion-4000-premature-occlusion-alarm.html`

- Guide: Smiths Medical Medfusion 4000 - Premature Occlusion Alarm
- Resource URL: guides/smiths-medical-medfusion-4000-premature-occlusion-alarm.html
- Classification: review candidate
- Cause group: title_mismatch_html_json
- Explanation: HTML title is 'Smiths Medical Medfusion 4000 - Infusion Pump – Premature Occlusion Alarm'; JSON title is 'Smiths Medical Medfusion 4000 - Premature Occlusion Alarm'.
- Recommended structural correction: Make the HTML and JSON titles identical.

### title_mismatch_html_json: `guides/spacelabs-healthcare-qube-power-on-boot-failure.html`

- Guide: Spacelabs Healthcare Qube - Power-On / Boot Failure
- Resource URL: guides/spacelabs-healthcare-qube-power-on-boot-failure.html
- Classification: review candidate
- Cause group: title_mismatch_html_json
- Explanation: HTML title is 'Spacelabs Healthcare Qube - Power-On / Boot Failure Guide'; JSON title is 'Spacelabs Healthcare Qube - Power-On / Boot Failure'.
- Recommended structural correction: Make the HTML and JSON titles identical.

### title_mismatch_html_json: `guides/spacelabs-healthcare-ultraview-sl-series-power-on-boot-failure.html`

- Guide: Spacelabs Healthcare UltraView SL Series - Power-On / Boot Failure
- Resource URL: guides/spacelabs-healthcare-ultraview-sl-series-power-on-boot-failure.html
- Classification: review candidate
- Cause group: title_mismatch_html_json
- Explanation: HTML title is 'Spacelabs Healthcare UltraView SL Series - Power-On / Boot Failure Troubleshooting Guide'; JSON title is 'Spacelabs Healthcare UltraView SL Series - Power-On / Boot Failure'.
- Recommended structural correction: Make the HTML and JSON titles identical.

### title_mismatch_html_json: `guides/steris-amsco-400-series-drain-trap-faults.html`

- Guide: STERIS AMSCO 400 Series Sterilizer – Drain Temperature or Trap Blockage Faults
- Resource URL: guides/steris-amsco-400-series-drain-trap-faults.html
- Classification: review candidate
- Cause group: title_mismatch_html_json
- Explanation: HTML title is 'STERIS AMSCO 400 Series Sterilizer - Drain Temperature or Trap Blockage Faults'; JSON title is 'STERIS AMSCO 400 Series Sterilizer – Drain Temperature or Trap Blockage Faults'.
- Recommended structural correction: Make the HTML and JSON titles identical.

### title_mismatch_html_json: `guides/steris-amsco-4085-error-charger-def.html`

- Guide: STERIS AMSCO 4085 Surgical Table - Error: CHARGER DEF Charger Failure
- Resource URL: guides/steris-amsco-4085-error-charger-def.html
- Classification: review candidate
- Cause group: title_mismatch_html_json
- Explanation: HTML title is 'STERIS AMSCO 4085 Surgical Table - Error: CHARGER DEF'; JSON title is 'STERIS AMSCO 4085 Surgical Table - Error: CHARGER DEF Charger Failure'.
- Recommended structural correction: Make the HTML and JSON titles identical.

### title_mismatch_html_json: `guides/stryker-s3-bed-exit-alarm.html`

- Guide: Stryker S3 Hospital Bed - Exit Alarm Malfunction
- Resource URL: guides/stryker-s3-bed-exit-alarm.html
- Classification: review candidate
- Cause group: title_mismatch_html_json
- Explanation: HTML title is 'Stryker S3 Hopital Bed Exit Alarm Malfunction'; JSON title is 'Stryker S3 Hospital Bed - Exit Alarm Malfunction'.
- Recommended structural correction: Make the HTML and JSON titles identical.

### title_mismatch_html_json: `guides/stryker-sdc-ultra-image-capture-or-recording-not-initiating.html`

- Guide: Stryker SDC Ultra Endoscopic / OR Camera System - Image Capture or Recording Not Initiating
- Resource URL: guides/stryker-sdc-ultra-image-capture-or-recording-not-initiating.html
- Classification: review candidate
- Cause group: title_mismatch_html_json
- Explanation: HTML title is 'Stryker SDC Ultra Documentation System - Image Capture or Recording Not Initiating'; JSON title is 'Stryker SDC Ultra Endoscopic / OR Camera System - Image Capture or Recording Not Initiating'.
- Recommended structural correction: Make the HTML and JSON titles identical.

### title_mismatch_html_json: `guides/stryker-sdc-ultra-touchscreen-or-soft-key-failure.html`

- Guide: Stryker SDC Ultra Endoscopic / OR Camera System - Touchscreen or Soft Key Failure
- Resource URL: guides/stryker-sdc-ultra-touchscreen-or-soft-key-failure.html
- Classification: review candidate
- Cause group: title_mismatch_html_json
- Explanation: HTML title is 'Stryker SDC Ultra Documentation System - Touchscreen or Soft Key Failure'; JSON title is 'Stryker SDC Ultra Endoscopic / OR Camera System - Touchscreen or Soft Key Failure'.
- Recommended structural correction: Make the HTML and JSON titles identical.

### title_mismatch_html_json: `guides/tuttnauer-3870-door-gasket-wear-cycle-abort.html`

- Guide: Tuttnauer 3870 Autoclave – Door Gasket Wear Causing Cycle Abort
- Resource URL: guides/tuttnauer-3870-door-gasket-wear-cycle-abort.html
- Classification: review candidate
- Cause group: title_mismatch_html_json
- Explanation: HTML title is 'Tuttnauer 3870 Autoclave – Door Gasket Wear Troubleshooting'; JSON title is 'Tuttnauer 3870 Autoclave – Door Gasket Wear Causing Cycle Abort'.
- Recommended structural correction: Make the HTML and JSON titles identical.

### title_mismatch_html_json: `guides/verathon-prime-plus-touchscreen.html`

- Guide: Verathon Prime Plus Bladder Scanner - Touchscreen / Display Issues
- Resource URL: guides/verathon-prime-plus-touchscreen.html
- Classification: review candidate
- Cause group: title_mismatch_html_json
- Explanation: HTML title is 'Verathon Prime Plus Bladder Scanner - Touchscreen/Display Issues'; JSON title is 'Verathon Prime Plus Bladder Scanner - Touchscreen / Display Issues'.
- Recommended structural correction: Make the HTML and JSON titles identical.

### title_mismatch_html_json: `guides/welch-allyn-suretemp-plus-692-stuck-on-lo-hi.html`

- Guide: Welch Allyn SureTemp Plus 692 - Thermometer Won’t Take a Reading / Stuck on 'LO' or 'HI'
- Resource URL: guides/welch-allyn-suretemp-plus-692-stuck-on-lo-hi.html
- Classification: review candidate
- Cause group: title_mismatch_html_json
- Explanation: HTML title is 'Welch Allyn SureTemp Plus 692 - Thermometer Won’t Take a Reading / Stuck on “LO” or “HI”'; JSON title is "Welch Allyn SureTemp Plus 692 - Thermometer Won’t Take a Reading / Stuck on 'LO' or 'HI'".
- Recommended structural correction: Make the HTML and JSON titles identical.

### title_mismatch_html_json: `guides/zoll-aed-3-pad-connection-errors-or-pad-not-detected.html`

- Guide: ZOLL AED 3 Defibrillator - Pad Connection Errors or Pad Not Detected
- Resource URL: guides/zoll-aed-3-pad-connection-errors-or-pad-not-detected.html
- Classification: review candidate
- Cause group: title_mismatch_html_json
- Explanation: HTML title is 'ZOLL AED 3 - Pad Connection Errors or Pad Not Detected'; JSON title is 'ZOLL AED 3 Defibrillator - Pad Connection Errors or Pad Not Detected'.
- Recommended structural correction: Make the HTML and JSON titles identical.

### title_mismatch_html_json: `guides/zoll-aed-3-self-test-failure-or-status-indicator-fault.html`

- Guide: ZOLL AED 3 Defibrillator - Self-Test Failure or Status Indicator Fault
- Resource URL: guides/zoll-aed-3-self-test-failure-or-status-indicator-fault.html
- Classification: review candidate
- Cause group: title_mismatch_html_json
- Explanation: HTML title is 'ZOLL AED 3 - Self-Test Failure or Status Indicator Fault'; JSON title is 'ZOLL AED 3 Defibrillator - Self-Test Failure or Status Indicator Fault'.
- Recommended structural correction: Make the HTML and JSON titles identical.

### title_mismatch_html_json: `guides/zoll-aed-3-touchscreen-or-display-unresponsive.html`

- Guide: ZOLL AED 3 Defibrillator - Touchscreen or Display Unresponsive
- Resource URL: guides/zoll-aed-3-touchscreen-or-display-unresponsive.html
- Classification: review candidate
- Cause group: title_mismatch_html_json
- Explanation: HTML title is 'ZOLL AED 3 - Touchscreen or Display Unresponsive'; JSON title is 'ZOLL AED 3 Defibrillator - Touchscreen or Display Unresponsive'.
- Recommended structural correction: Make the HTML and JSON titles identical.

### title_mismatch_html_json: `guides/zoll-aed-3-wi-fi-connectivity-or-cloud-monitoring-failure.html`

- Guide: ZOLL AED 3 Defibrillator - Wi-Fi / Connectivity or Cloud Monitoring Failure
- Resource URL: guides/zoll-aed-3-wi-fi-connectivity-or-cloud-monitoring-failure.html
- Classification: review candidate
- Cause group: title_mismatch_html_json
- Explanation: HTML title is 'ZOLL AED 3 - Wi-Fi / Connectivity or Cloud Monitoring Failure'; JSON title is 'ZOLL AED 3 Defibrillator - Wi-Fi / Connectivity or Cloud Monitoring Failure'.
- Recommended structural correction: Make the HTML and JSON titles identical.

### title_mismatch_html_json: `guides/zoll-aed-plus-audio-prompt-or-speaker-failure.html`

- Guide: ZOLL AED Plus Defibrillator - Audio Prompt or Speaker Failure
- Resource URL: guides/zoll-aed-plus-audio-prompt-or-speaker-failure.html
- Classification: review candidate
- Cause group: title_mismatch_html_json
- Explanation: HTML title is 'ZOLL AED Plus - Audio Prompt or Speaker Failure'; JSON title is 'ZOLL AED Plus Defibrillator - Audio Prompt or Speaker Failure'.
- Recommended structural correction: Make the HTML and JSON titles identical.

### title_mismatch_html_json: `guides/zoll-aed-plus-rescue-ready-indicator-not-showing-green.html`

- Guide: ZOLL AED Plus Defibrillator - Rescue Ready Indicator Not Showing Green
- Resource URL: guides/zoll-aed-plus-rescue-ready-indicator-not-showing-green.html
- Classification: review candidate
- Cause group: title_mismatch_html_json
- Explanation: HTML title is 'ZOLL AED Plus - Rescue Ready Indicator Not Showing Green'; JSON title is 'ZOLL AED Plus Defibrillator - Rescue Ready Indicator Not Showing Green'.
- Recommended structural correction: Make the HTML and JSON titles identical.

### title_mismatch_html_json: `guides/zoll-aed-plus-self-test-failure-on-power-on.html`

- Guide: ZOLL AED Plus Defibrillator - Self-Test Failure on Power-On
- Resource URL: guides/zoll-aed-plus-self-test-failure-on-power-on.html
- Classification: review candidate
- Cause group: title_mismatch_html_json
- Explanation: HTML title is 'ZOLL AED Plus - Self-Test Failure on Power-On'; JSON title is 'ZOLL AED Plus Defibrillator - Self-Test Failure on Power-On'.
- Recommended structural correction: Make the HTML and JSON titles identical.

### title_mismatch_html_json: `guides/zoll-x-series-battery-wont-charge-or-hold-power.html`

- Guide: ZOLL X Series Defibrillator - Battery Won’t Charge or Hold Power
- Resource URL: guides/zoll-x-series-battery-wont-charge-or-hold-power.html
- Classification: review candidate
- Cause group: title_mismatch_html_json
- Explanation: HTML title is 'ZOLL X Series Defibrillator - Battery Won’t Charge, Drains Fast, or Will Not Hold Power'; JSON title is 'ZOLL X Series Defibrillator - Battery Won’t Charge or Hold Power'.
- Recommended structural correction: Make the HTML and JSON titles identical.

## Medium (37)

### duplicate_section_heading: `guides/medtronic-valleylab-force-fx-no-output.html`

- Guide: Medtronic Valleylab Force FX - Electrosurgical Unit – No Output or Weak Output
- Resource URL: guides/medtronic-valleylab-force-fx-no-output.html
- Classification: confirmed problem
- Cause group: duplicate_section_structure
- Explanation: Heading 'complaint' appears 2 times.
- Recommended structural correction: Keep one structural heading for that section.

### duplicate_section_heading: `guides/medtronic-valleylab-force-fx-no-output.html`

- Guide: Medtronic Valleylab Force FX - Electrosurgical Unit – No Output or Weak Output
- Resource URL: guides/medtronic-valleylab-force-fx-no-output.html
- Classification: confirmed problem
- Cause group: duplicate_section_structure
- Explanation: Heading 'cause' appears 2 times.
- Recommended structural correction: Keep one structural heading for that section.

### duplicate_section_heading: `guides/medtronic-valleylab-force-fx-no-output.html`

- Guide: Medtronic Valleylab Force FX - Electrosurgical Unit – No Output or Weak Output
- Resource URL: guides/medtronic-valleylab-force-fx-no-output.html
- Classification: confirmed problem
- Cause group: duplicate_section_structure
- Explanation: Heading 'resolution' appears 2 times.
- Recommended structural correction: Keep one structural heading for that section.

### duplicate_section_heading: `guides/nonin-onyx-ii-9590-display-or-button-failure.html`

- Guide: Nonin Onyx II 9590 Pulse Oximeter - Display or Button Failure
- Resource URL: guides/nonin-onyx-ii-9590-display-or-button-failure.html
- Classification: confirmed problem
- Cause group: duplicate_section_structure
- Explanation: Heading 'complaint' appears 2 times.
- Recommended structural correction: Keep one structural heading for that section.

### duplicate_section_heading: `guides/nonin-onyx-ii-9590-display-or-button-failure.html`

- Guide: Nonin Onyx II 9590 Pulse Oximeter - Display or Button Failure
- Resource URL: guides/nonin-onyx-ii-9590-display-or-button-failure.html
- Classification: confirmed problem
- Cause group: duplicate_section_structure
- Explanation: Heading 'cause' appears 2 times.
- Recommended structural correction: Keep one structural heading for that section.

### duplicate_section_heading: `guides/nonin-onyx-ii-9590-display-or-button-failure.html`

- Guide: Nonin Onyx II 9590 Pulse Oximeter - Display or Button Failure
- Resource URL: guides/nonin-onyx-ii-9590-display-or-button-failure.html
- Classification: confirmed problem
- Cause group: duplicate_section_structure
- Explanation: Heading 'resolution' appears 2 times.
- Recommended structural correction: Keep one structural heading for that section.

### missing_expected_outcome_statement: `guides/3m-bair-paws-875-control-interface-or-power-switch-failure.html`

- Guide: 3M Bair Paws 875 Series - Control Interface or Power Switch Failure
- Resource URL: guides/3m-bair-paws-875-control-interface-or-power-switch-failure.html
- Classification: review candidate
- Cause group: missing_expected_outcome_statement
- Explanation: No step contains a recognizable expected/verification outcome marker.
- Recommended structural correction: Add an explicit expected-outcome statement without changing technical meaning.

### missing_expected_outcome_statement: `guides/abbott-precision-xceed-pro-display-or-keypad-malfunction.html`

- Guide: Abbott Precision Xceed Pro Blood Glucose Meter - Display or Keypad Malfunction
- Resource URL: guides/abbott-precision-xceed-pro-display-or-keypad-malfunction.html
- Classification: review candidate
- Cause group: missing_expected_outcome_statement
- Explanation: No step contains a recognizable expected/verification outcome marker.
- Recommended structural correction: Add an explicit expected-outcome statement without changing technical meaning.

### missing_expected_outcome_statement: `guides/conmed-system-2450-5000-series-internal-cooling-fan-failure.html`

- Guide: CONMED System 2450 / 5000 Series - Internal Cooling Fan Failure Causing Thermal Shutdown
- Resource URL: guides/conmed-system-2450-5000-series-internal-cooling-fan-failure.html
- Classification: review candidate
- Cause group: missing_expected_outcome_statement
- Explanation: No step contains a recognizable expected/verification outcome marker.
- Recommended structural correction: Add an explicit expected-outcome statement without changing technical meaning.

### missing_expected_outcome_statement: `guides/fujifilm-sonosite-edge-ii-probe-connector-damage-or-not-recognized.html`

- Guide: Fujifilm Sonosite Edge II - Probe Connector Damage or Probe Not Recognized
- Resource URL: guides/fujifilm-sonosite-edge-ii-probe-connector-damage-or-not-recognized.html
- Classification: review candidate
- Cause group: missing_expected_outcome_statement
- Explanation: No step contains a recognizable expected/verification outcome marker.
- Recommended structural correction: Add an explicit expected-outcome statement without changing technical meaning.

### missing_expected_outcome_statement: `guides/ge-logiq-e-series-battery-not-charging.html`

- Guide: GE Healthcare LOGIQ E Series - Battery Not Charging or Short Runtime
- Resource URL: guides/ge-logiq-e-series-battery-not-charging.html
- Classification: review candidate
- Cause group: missing_expected_outcome_statement
- Explanation: No step contains a recognizable expected/verification outcome marker.
- Recommended structural correction: Add an explicit expected-outcome statement without changing technical meaning.

### missing_expected_outcome_statement: `guides/hamilton-c1-battery.html`

- Guide: Hamilton C1 Ventilator - Battery / Power Problems
- Resource URL: guides/hamilton-c1-battery.html
- Classification: review candidate
- Cause group: missing_expected_outcome_statement
- Explanation: No step contains a recognizable expected/verification outcome marker.
- Recommended structural correction: Add an explicit expected-outcome statement without changing technical meaning.

### missing_expected_outcome_statement: `guides/masimo-rad-5-sensor-not-detected-low-perfusion-errors.html`

- Guide: Masimo Rad-5 Pulse Oximeter - Sensor Not Detected or Low Perfusion Errors
- Resource URL: guides/masimo-rad-5-sensor-not-detected-low-perfusion-errors.html
- Classification: review candidate
- Cause group: missing_expected_outcome_statement
- Explanation: No step contains a recognizable expected/verification outcome marker.
- Recommended structural correction: Add an explicit expected-outcome statement without changing technical meaning.

### missing_expected_outcome_statement: `guides/physio-control-lifepak-15-touchscreen.html`

- Guide: Physio-Control LIFEPAK 15 - Touchscreen Unresponsiveness / Freezing
- Resource URL: guides/physio-control-lifepak-15-touchscreen.html
- Classification: review candidate
- Cause group: missing_expected_outcome_statement
- Explanation: No step contains a recognizable expected/verification outcome marker.
- Recommended structural correction: Add an explicit expected-outcome statement without changing technical meaning.

### missing_expected_outcome_statement: `guides/smiths-medical-medfusion-4000-drug-library-or-configuration-corruption.html`

- Guide: Smiths Medical Medfusion 4000 - Drug Library or Configuration Corruption
- Resource URL: guides/smiths-medical-medfusion-4000-drug-library-or-configuration-corruption.html
- Classification: review candidate
- Cause group: missing_expected_outcome_statement
- Explanation: No step contains a recognizable expected/verification outcome marker.
- Recommended structural correction: Add an explicit expected-outcome statement without changing technical meaning.

### missing_expected_outcome_statement: `guides/verathon-prime-plus-probe.html`

- Guide: Verathon Prime Plus Bladder Scanner – Probe / Transducer Error
- Resource URL: guides/verathon-prime-plus-probe.html
- Classification: review candidate
- Cause group: missing_expected_outcome_statement
- Explanation: No step contains a recognizable expected/verification outcome marker.
- Recommended structural correction: Add an explicit expected-outcome statement without changing technical meaning.

### missing_required_section: `guides/ge-b450-pdm-not-recognized.html`

- Guide: GE Healthcare CARESCAPE B450 Patient Monitor – PDM Not Recognized
- Resource URL: guides/ge-b450-pdm-not-recognized.html
- Classification: confirmed problem
- Cause group: missing_required_section
- Explanation: Required heading 'what this guide helps with' is absent.
- Recommended structural correction: Add the missing standard section without changing existing guide content.

### missing_required_section: `guides/ge-b450-pdm-not-recognized.html`

- Guide: GE Healthcare CARESCAPE B450 Patient Monitor – PDM Not Recognized
- Resource URL: guides/ge-b450-pdm-not-recognized.html
- Classification: confirmed problem
- Cause group: missing_required_section
- Explanation: Required heading 'step-by-step troubleshooting' is absent.
- Recommended structural correction: Add the missing standard section without changing existing guide content.

### missing_required_section: `guides/ge-b450-power.html`

- Guide: GE Healthcare CARESCAPE B450 Patient Monitor – Won’t Power On / Random Shutdowns
- Resource URL: guides/ge-b450-power.html
- Classification: confirmed problem
- Cause group: missing_required_section
- Explanation: Required heading 'what this guide helps with' is absent.
- Recommended structural correction: Add the missing standard section without changing existing guide content.

### missing_required_section: `guides/ge-b450-power.html`

- Guide: GE Healthcare CARESCAPE B450 Patient Monitor – Won’t Power On / Random Shutdowns
- Resource URL: guides/ge-b450-power.html
- Classification: confirmed problem
- Cause group: missing_required_section
- Explanation: Required heading 'step-by-step troubleshooting' is absent.
- Recommended structural correction: Add the missing standard section without changing existing guide content.

### missing_required_section: `guides/ge-b450-touchscreen.html`

- Guide: GE Healthcare CARESCAPE B450 Patient Monitor – Touchscreen Not Responding
- Resource URL: guides/ge-b450-touchscreen.html
- Classification: confirmed problem
- Cause group: missing_required_section
- Explanation: Required heading 'what this guide helps with' is absent.
- Recommended structural correction: Add the missing standard section without changing existing guide content.

### missing_required_section: `guides/ge-b450-touchscreen.html`

- Guide: GE Healthcare CARESCAPE B450 Patient Monitor – Touchscreen Not Responding
- Resource URL: guides/ge-b450-touchscreen.html
- Classification: confirmed problem
- Cause group: missing_required_section
- Explanation: Required heading 'step-by-step troubleshooting' is absent.
- Recommended structural correction: Add the missing standard section without changing existing guide content.

### missing_required_section: `guides/kangaroo-omni-pump-occlusion-alarms.html`

- Guide: Kangaroo OMNI Feeding Pump – Occlusion Alarms
- Resource URL: guides/kangaroo-omni-pump-occlusion-alarms.html
- Classification: confirmed problem
- Cause group: missing_required_section
- Explanation: Required heading 'step-by-step troubleshooting' is absent.
- Recommended structural correction: Add the missing standard section without changing existing guide content.

### missing_required_section: `guides/kendall-scd700-display-control.html`

- Guide: Kendall SCD 700 Series - Display / Control Panel Malfunction
- Resource URL: guides/kendall-scd700-display-control.html
- Classification: confirmed problem
- Cause group: missing_required_section
- Explanation: Required heading 'what this guide helps with' is absent.
- Recommended structural correction: Add the missing standard section without changing existing guide content.

### missing_required_section: `guides/kendall-scd700-display-control.html`

- Guide: Kendall SCD 700 Series - Display / Control Panel Malfunction
- Resource URL: guides/kendall-scd700-display-control.html
- Classification: confirmed problem
- Cause group: missing_required_section
- Explanation: Required heading 'step-by-step troubleshooting' is absent.
- Recommended structural correction: Add the missing standard section without changing existing guide content.

### missing_required_section: `guides/philips-v60-flow-error.html`

- Guide: Philips V60 Ventilator - Fails Self-Test / Flow Sensor Error
- Resource URL: guides/philips-v60-flow-error.html
- Classification: confirmed problem
- Cause group: missing_required_section
- Explanation: Required heading 'what this guide helps with' is absent.
- Recommended structural correction: Add the missing standard section without changing existing guide content.

### missing_required_section: `guides/philips-v60-flow-error.html`

- Guide: Philips V60 Ventilator - Fails Self-Test / Flow Sensor Error
- Resource URL: guides/philips-v60-flow-error.html
- Classification: confirmed problem
- Cause group: missing_required_section
- Explanation: Required heading 'step-by-step troubleshooting' is absent.
- Recommended structural correction: Add the missing standard section without changing existing guide content.

### missing_required_section: `guides/philips-v60-leak-fail.html`

- Guide: Philips V60 Ventilator - Fails Self-Test / Leak Detected
- Resource URL: guides/philips-v60-leak-fail.html
- Classification: confirmed problem
- Cause group: missing_required_section
- Explanation: Required heading 'what this guide helps with' is absent.
- Recommended structural correction: Add the missing standard section without changing existing guide content.

### missing_required_section: `guides/philips-v60-leak-fail.html`

- Guide: Philips V60 Ventilator - Fails Self-Test / Leak Detected
- Resource URL: guides/philips-v60-leak-fail.html
- Classification: confirmed problem
- Cause group: missing_required_section
- Explanation: Required heading 'step-by-step troubleshooting' is absent.
- Recommended structural correction: Add the missing standard section without changing existing guide content.

### missing_required_section: `guides/verathon-prime-plus-inaccurate-volume.html`

- Guide: Verathon Prime Plus Bladder Scanner – Inaccurate Bladder Volume Readings
- Resource URL: guides/verathon-prime-plus-inaccurate-volume.html
- Classification: confirmed problem
- Cause group: missing_required_section
- Explanation: Required heading 'what this guide helps with' is absent.
- Recommended structural correction: Add the missing standard section without changing existing guide content.

### missing_required_section: `guides/verathon-prime-plus-inaccurate-volume.html`

- Guide: Verathon Prime Plus Bladder Scanner – Inaccurate Bladder Volume Readings
- Resource URL: guides/verathon-prime-plus-inaccurate-volume.html
- Classification: confirmed problem
- Cause group: missing_required_section
- Explanation: Required heading 'step-by-step troubleshooting' is absent.
- Recommended structural correction: Add the missing standard section without changing existing guide content.

### missing_required_section: `guides/verathon-prime-plus-power.html`

- Guide: Verathon Prime Plus Bladder Scanner – Fails to Power On / Shuts Off
- Resource URL: guides/verathon-prime-plus-power.html
- Classification: confirmed problem
- Cause group: missing_required_section
- Explanation: Required heading 'what this guide helps with' is absent.
- Recommended structural correction: Add the missing standard section without changing existing guide content.

### missing_required_section: `guides/verathon-prime-plus-power.html`

- Guide: Verathon Prime Plus Bladder Scanner – Fails to Power On / Shuts Off
- Resource URL: guides/verathon-prime-plus-power.html
- Classification: confirmed problem
- Cause group: missing_required_section
- Explanation: Required heading 'step-by-step troubleshooting' is absent.
- Recommended structural correction: Add the missing standard section without changing existing guide content.

### missing_required_section: `guides/verathon-prime-plus-probe.html`

- Guide: Verathon Prime Plus Bladder Scanner – Probe / Transducer Error
- Resource URL: guides/verathon-prime-plus-probe.html
- Classification: confirmed problem
- Cause group: missing_required_section
- Explanation: Required heading 'step-by-step troubleshooting' is absent.
- Recommended structural correction: Add the missing standard section without changing existing guide content.

### missing_required_section: `guides/verathon-prime-plus-touchscreen.html`

- Guide: Verathon Prime Plus Bladder Scanner - Touchscreen / Display Issues
- Resource URL: guides/verathon-prime-plus-touchscreen.html
- Classification: confirmed problem
- Cause group: missing_required_section
- Explanation: Required heading 'step-by-step troubleshooting' is absent.
- Recommended structural correction: Add the missing standard section without changing existing guide content.

### missing_required_section: `guides/welch-allyn-connex6000-nibp.html`

- Guide: Welch Allyn Connex 6000 Series Vital Signs Monitor – NIBP Failure / Leaky Hose / Transducer Drift
- Resource URL: guides/welch-allyn-connex6000-nibp.html
- Classification: confirmed problem
- Cause group: missing_required_section
- Explanation: Required heading 'what this guide helps with' is absent.
- Recommended structural correction: Add the missing standard section without changing existing guide content.

### missing_required_section: `guides/welch-allyn-connex6000-nibp.html`

- Guide: Welch Allyn Connex 6000 Series Vital Signs Monitor – NIBP Failure / Leaky Hose / Transducer Drift
- Resource URL: guides/welch-allyn-connex6000-nibp.html
- Classification: confirmed problem
- Cause group: missing_required_section
- Explanation: Required heading 'step-by-step troubleshooting' is absent.
- Recommended structural correction: Add the missing standard section without changing existing guide content.

## Low (0)

No findings.
