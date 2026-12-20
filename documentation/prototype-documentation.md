# ESP32-Based Multi-Sensor Monitoring Prototype

## 1. Project Overview

This document describes a conceptual ESP32-based multi-sensor monitoring prototype developed as part of SWYNEX Embedded Systems Internship – Task 04.

The proposed system monitors voltage, current and temperature using dedicated sensor modules. The ESP32 acts as the central controller, processes sensor measurements against configured thresholds and reports monitoring states through the Serial Monitor.

This is a virtual prototype documentation exercise. No physical circuit assembly or hardware deployment is claimed.

## 2. Objectives

- Design a conceptual multi-sensor monitoring system.
- Document the proposed hardware components and their connections.
- Explain the communication interfaces between the sensors and ESP32.
- Describe threshold-based monitoring logic.
- Define the expected Serial Monitor output.
- Document validation cases, assumptions and limitations.

## 3. Proposed Hardware Components

| Component | Function |
|---|---|
| ESP32 DevKit | Main processing and control unit |
| INA219 | Voltage and current measurement |
| DS18B20 | Digital temperature measurement |
| 4.7 kΩ resistor | DS18B20 data-line pull-up |
| USB power supply | ESP32 power |
| Low-voltage DC supply and load | Conceptual voltage/current measurement circuit |

The selected components are proposed design choices and are not specified by the supplied SWYNEX dataset.

## 4. System Architecture

The prototype consists of three main layers:

### 4.1 Sensor Layer

- INA219 measures voltage and current through an appropriately configured low-voltage DC circuit.
- DS18B20 provides digital temperature measurements.

### 4.2 Controller Layer

The ESP32:
- Acquires measurements from the sensor modules.
- Processes the received readings.
- Compares readings with their configured thresholds.
- Determines the monitoring state.

### 4.3 Output Layer

The Serial Monitor displays:
- Sensor identification.
- Measurement value.
- Configured threshold.
- Monitoring state (NORMAL or ALERT).

No external display or physical alarm device is included in this design.

## 5. Virtual Wiring Configuration

| Component | Pin | ESP32 Connection |
|---|---|---|
| INA219 | SDA | GPIO 21 |
| INA219 | SCL | GPIO 22 |
| INA219 | VCC | 3.3V, if supported by module |
| INA219 | GND | GND |
| DS18B20 | DATA | GPIO 4 |
| DS18B20 | VDD | 3.3V |
| DS18B20 | GND | GND |

A 4.7 kΩ pull-up resistor is connected between the DS18B20 data line and 3.3V.

The INA219 is conceptually placed in series with the positive supply line of a suitable low-voltage DC load. The ESP32 and sensor circuit use an appropriate common ground.

These connections describe a proposed virtual wiring arrangement. They have not been physically assembled or verified.

## 6. Communication Interfaces

### 6.1 I²C Interface

The INA219 communicates with the ESP32 using I²C.

- SDA: GPIO 21
- SCL: GPIO 22

The I²C interface transfers measurement information between the sensor module and controller.

### 6.2 One-Wire Interface

The DS18B20 communicates using the One-Wire protocol.

- Data: GPIO 4
- Pull-up resistor: 4.7 kΩ

This interface allows the ESP32 to retrieve digital temperature readings.

## 7. Monitoring Logic

The proposed controller compares each measurement with its configured threshold.

The monitoring rule is:

- If value > threshold: ALERT.
- If value <= threshold: NORMAL.

This rule is carried forward from the preceding sensor simulation task.

The original `status` field in the supplied practice data is retained separately and is not treated as the monitoring state.

## 8. Serial Monitor Output

The proposed output format is:

```text
ESP32 MULTI-SENSOR MONITOR
------------------------------
Sensor      : Voltage
Value       : 42
Threshold   : 60
State       : NORMAL

Sensor      : Current
Value       : 72
Threshold   : 51
State       : ALERT
------------------------------
```

The readings above are illustrative examples, not physical measurements.

## 9. Input-to-Output Workflow

1. Read the original practice-data.csv file.
2. Preserve the original six input fields.
3. Identify the sensor type and corresponding measurement.
4. Compare the value with its configured threshold.
5. Determine the monitoring state.
6. Generate the processed output while retaining the original information.
7. Present the monitoring result through the proposed Serial Monitor interface.

The supplied practice data is fictional. Its numerical values are not calibrated physical sensor measurements.

## 10. Validation Plan

| Test ID | Test case | Expected result |
|---|---|---|
| T01 | Normal input | All valid input records are processed and classified correctly. |
| T02 | Missing or empty input | Empty or missing input is identified safely without an uncontrolled failure. |
| T03 | Constraint violation | A reading above its configured threshold is classified as ALERT. |


## Validation Results

Validation was performed using the supplied practice dataset and the previous task's simulated output.

| Test ID | Test Case | Expected Result | Observed Result | Status |
|---|---|---|---|---|
| T01 | Normal input | Verify 24 records and correct monitoring states | 24 records verified; 13 ALERT and 11 NORMAL. Original fields preserved. | PASS |
| T02 | Missing or empty input | Detect missing and empty files safely | Missing file and empty CSV both detected safely. | PASS |
| T03 | Synthetic threshold violation | Value above threshold should trigger ALERT | Synthetic value 61.0 exceeded threshold 60 and generated ALERT. | PASS |

**Validation summary:** 3 tests executed, 3 passed, 0 failed.

T03 used a synthetic test record. The original practice dataset and simulated output were not modified.

The validation script and generated reports are available in the `src/` and `output/` folders.


## 11. Assumptions

- ESP32 DevKit is the proposed controller.
- INA219 is used for voltage and current measurement.
- DS18B20 is used for temperature measurement.
- GPIO 21 and GPIO 22 are used for I²C communication.
- GPIO 4 is used for the DS18B20 data connection.
- The threshold comparison rule follows the preceding simulation.
- Proposed physical measurement units are voltage in volts, current in amperes or milliamperes, and temperature in degrees Celsius.
- The supplied dataset does not define physical units, so its original values remain unit-unspecified.

## 12. Limitations

- The prototype is conceptual and has not been physically deployed.
- No physical sensor readings have been collected.
- Sensor accuracy, calibration and electrical performance have not been verified.
- INA219 operation depends on the module specification and appropriate circuit configuration.
- The design is intended for suitable low-voltage DC monitoring, not direct mains measurement.
- The Serial Monitor interface is proposed; no firmware execution is claimed as part of this documentation.
- The supplied practice dataset represents fictional sensor information.

## 13. Conclusion

This document presents a conceptual ESP32-based multi-sensor monitoring prototype using INA219 and DS18B20 sensor modules.

It describes the system architecture, virtual wiring, communication interfaces, monitoring logic, expected serial output, validation approach and design limitations.

The documentation provides a reproducible reference for understanding the proposed embedded monitoring system without claiming physical hardware implementation.