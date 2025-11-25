# 📷 Lettucecurity IoT System

This directory contains the firmware for the distributed IoT network used in the **Lettucecurity** project. The system uses a **Gateway + Node** architecture to cover large agricultural areas while maintaining a single connection point to the cloud.

## 🏗️ Architecture

The system consists of three main components:

1.  **IoT #1 (Gateway / Principal)**:
    - Connects to WiFi and sends data to the Backend.
    - Receives data from IoT #2 via **ESP-NOW**.
    - Reads its own local sensors and camera.
2.  **IoT #2 (Remote / Secundario)**:
    - Operates offline (no direct WiFi to internet).
    - Sends sensor data and images to IoT #1 via **ESP-NOW**.
3.  **ESP32-CAM Modules**:
    - Attached to both IoT #1 and IoT #2 via UART.
    - Captures images and handles flash lighting.

```mermaid
graph TD
    subgraph "IoT #2 (Remote)"
        CAM2[ESP32-CAM] -- UART --> ESP2[ESP32 Main]
        SENS2[Sensors] --> ESP2
    end

    subgraph "IoT #1 (Gateway)"
        CAM1[ESP32-CAM] -- UART --> ESP1[ESP32 Main]
        SENS1[Sensors] --> ESP1
    end

    ESP2 -- ESP-NOW (2.4GHz) --> ESP1
    ESP1 -- HTTP/WiFi --> CLOUD[Lettucecurity Backend]
```

## 📂 Directories

- `iot1_principal/`: Firmware for the Gateway unit.
- `iot1_secundario/`: Firmware for the Remote unit.
- `ESP32-CAM/camara/`: Firmware for the camera modules (flashed separately).
- `iot1_principal/esp_now_structs.h`: Shared data structures for ESP-NOW communication.

## 🔌 Hardware Pinout

### ESP32 Main Units (Principal & Secundario)

| Component         | Pin     | Description                   |
| :---------------- | :------ | :---------------------------- |
| **DHT11**         | GPIO 4  | Temperature & Humidity Sensor |
| **PIR**           | GPIO 27 | Motion Sensor                 |
| **Soil Moisture** | GPIO 34 | Analog Soil Sensor            |
| **Buzzer**        | GPIO 18 | Alarm Buzzer                  |
| **Status LED**    | GPIO 2  | Indicator LED                 |
| **Camera RX**     | GPIO 16 | Receives data from ESP32-CAM  |
| **Camera TX**     | GPIO 17 | Sends commands to ESP32-CAM   |

### ESP32-CAM

| Component     | Pin     | Description               |
| :------------ | :------ | :------------------------ |
| **UART TX**   | GPIO 1  | Sends images to Main Unit |
| **Flash LED** | GPIO 4  | Built-in high power LED   |
| **LDR**       | GPIO 13 | Light Dependent Resistor  |

## 🚀 Features

- **ESP-NOW Protocol**: Low-latency, connectionless communication between ESP32s.
- **Image Chunking**: Splits large Base64 images into 240-byte chunks to fit within ESP-NOW limits.
- **Smart Alarm**: PIR motion detection triggers local buzzer and LED.
- **Auto-Discovery**: The Remote unit scans for the Gateway's WiFi channel to ensure connectivity.
- **Resilient Upload**: The Gateway retries HTTP uploads up to 3 times if the network is unstable.

## 🛠️ Setup & Flashing

1.  **Flash the Camera**:
    - Upload `ESP32-CAM/camara/camara.ino` to your AI-Thinker ESP32-CAM modules.
2.  **Flash the Gateway**:
    - Open `iot1_principal/iot1_principal.ino`.
    - Update `WIFI_SSID`, `WIFI_PASSWORD`, and `BEARER_TOKEN`.
    - Upload to the first ESP32.
3.  **Flash the Remote**:
    - Open `iot1_secundario/iot2_secundario.ino`.
    - Update `iot1Address` with the MAC address of your Gateway.
    - Upload to the second ESP32.

> **Note**: Ensure all devices share the `esp_now_structs.h` file for compatible data structures.
