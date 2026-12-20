# SWYNEX Task 4 — Document Prototype

## Overview

This project documents a conceptual embedded sensor-monitoring prototype using an ESP32 microcontroller.

The prototype demonstrates how sensor readings can be monitored, evaluated against predefined thresholds, and reported through the Serial Monitor.

This task focuses on virtual architecture, interface documentation, validation, and reproducibility. No physical hardware deployment was performed.

## Proposed Hardware Architecture

| Component | Purpose |
|---|---|
| ESP32 DevKit | Main controller |
| INA219 | Voltage and current monitoring |
| DS18B20 | Temperature monitoring |
| 4.7 kΩ resistor | DS18B20 data-line pull-up |
| Serial Monitor | Monitoring output and alert indication |

### Proposed ESP32 Connections

| Component | ESP32 Pin |
|---|---|
| INA219 SDA | GPIO 21 |
| INA219 SCL | GPIO 22 |
| DS18B20 DATA | GPIO 4 |
| Sensor power | 3.3V, subject to module compatibility |
| Ground | Common GND |

The wiring arrangement is conceptual and documented in `documentation/virtual-wiring-diagram.md`.

## Monitoring Logic

The monitoring logic uses the following threshold condition:

- `value > threshold` → ALERT
- `value <= threshold` → NORMAL

The original dataset's `status` field is preserved separately from the generated `threshold_state` field.

## Project Structure

```text
SWYNEX_Task_04/
├── input/
│   ├── practice-data.csv
│   ├── simulated-output.csv
│   ├── data-dictionary.csv
│   ├── mock-input.json
│   └── validation-template.csv
├── output/
│   ├── test-results.csv
│   └── test-summary.txt
├── src/
│   └── validate_prototype.py
├── documentation/
│   ├── prototype-documentation.md
│   └── virtual-wiring-diagram.md
├── evidence/
│   ├── 01-validation-terminal.png
│   ├── 02-validation-results.png
│   ├── 03-validation-summary.png
│   ├── 04-virtual-wiring.png
│   └── 05-project-structure.png
├── reference/
│   ├── task-brief.pdf
│   ├── learning-guide.pdf
│   └── submission-checklist.pdf
└── README.md
```

## Validation

The prototype documentation was supported by three validation tests.

| Test | Description | Result |
|---|---|---|
| T01 | Normal input and monitoring-state verification | PASS |
| T02 | Missing and empty input handling | PASS |
| T03 | Synthetic threshold violation | PASS |

**Validation summary: 3 passed, 0 failed.**

The detailed results are available in:

- `output/test-results.csv`
- `output/test-summary.txt`

The validation script is located at `src/validate_prototype.py`.

## Reproducing the Validation

### Requirements

- Python 3.x
- No additional third-party Python packages required.

### Run

From the project root directory:

```bash
python src/validate_prototype.py
```

The script checks the supplied practice data and simulated output, performs the validation cases, and generates the validation reports in the `output/` directory.

## Assumptions and Limitations

- The supplied dataset contains fictional practice values.
- The proposed hardware components and GPIO assignments are conceptual design choices.
- Dataset values are not claimed to be calibrated physical sensor measurements.
- The prototype was not physically assembled or deployed.
- No actual sensor measurements or hardware execution results are claimed.
- Hardware compatibility, electrical ratings, and connections must be verified before any physical implementation.
- The design is intended for educational and prototype documentation purposes only.

## Evidence

Screenshots demonstrating validation results, generated reports, virtual wiring, and project structure are available in the `evidence/` directory.

## Conclusion

This task documents a conceptual ESP32-based sensor-monitoring prototype, its proposed interfaces, threshold-monitoring logic, validation process, and limitations.

The deliverable provides a reproducible software validation workflow and clear documentation of the proposed embedded system architecture.