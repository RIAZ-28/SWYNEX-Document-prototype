# ESP32 Multi-Sensor Prototype – Virtual Wiring Diagram

## 1. Diagram Overview

This diagram describes the proposed electrical connections between the ESP32 DevKit, INA219 voltage/current sensor and DS18B20 temperature sensor.

**Diagram status:** Conceptual / Virtual wiring only. No physical assembly has been performed.

## 2. Virtual Wiring Diagram

```mermaid
flowchart TB
    subgraph POWER["Power and Ground"]
        USB["USB 5V Supply"]
        ESP["ESP32 DevKit"]
        VCC["ESP32 3.3V"]
        GND["Common Ground"]
        USB --> ESP
        ESP --> VCC
    end

    subgraph INA["INA219 Voltage and Current Sensor"]
        SDA["SDA"]
        SCL["SCL"]
        IVCC["VCC"]
        IGND["GND"]
        VINP["VIN+"]
        VINM["VIN-"]
    end

    subgraph TEMP["DS18B20 Temperature Sensor"]
        DATA["DATA"]
        TVDD["VDD"]
        TGND["GND"]
        PULL["4.7kΩ Pull-up"]
    end

    ESP -->|"GPIO 21"| SDA
    ESP -->|"GPIO 22"| SCL
    VCC --> IVCC
    GND --> IGND

    ESP -->|"GPIO 4"| DATA
    VCC --> TVDD
    GND --> TGND
    VCC --- PULL
    PULL --- DATA

    SUPPLY["Low-voltage DC supply (+)"] --> VINP
    VINM --> LOAD["DC Load (+)"]
    LOAD --> NEG["DC Supply (-)"]
    NEG --- GND
```

## 3. Connection Reference

| Component | Pin | Connection |
|---|---|---|
| INA219 | SDA | ESP32 GPIO 21 |
| INA219 | SCL | ESP32 GPIO 22 |
| INA219 | VCC | ESP32 3.3V, if module supports it |
| INA219 | GND | Common GND |
| INA219 | VIN+ | DC supply positive |
| INA219 | VIN- | Load positive |
| DS18B20 | DATA | ESP32 GPIO 4 |
| DS18B20 | VDD | ESP32 3.3V |
| DS18B20 | GND | Common GND |
| Pull-up resistor | One end | DS18B20 DATA |
| Pull-up resistor | Other end | 3.3V |

## 4. Electrical and Interface Notes

### INA219

- Uses the I²C communication protocol.
- GPIO 21 is assigned as SDA.
- GPIO 22 is assigned as SCL.
- The sensor is connected in series with the positive supply line of the DC load.
- Confirm the breakout board's supply requirements and maximum bus-voltage rating before implementation.

### DS18B20

- Uses the One-Wire communication protocol.
- GPIO 4 is assigned as the data pin.
- A 4.7 kΩ pull-up resistor connects the data line to 3.3V.

### Power and Safety

- The ESP32 is conceptually powered through USB.
- Sensors use the ESP32 3.3V supply where module specifications permit.
- A common ground reference is required.
- The INA219 arrangement is intended for suitable low-voltage DC applications only.
- Direct mains-voltage connections are not part of this design.

## 5. Implementation Status

The wiring shown is a proposed conceptual configuration.

No physical wiring, sensor calibration, electrical measurements or hardware testing have been performed for this task.