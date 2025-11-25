# 🛡️ Lettucecurity Backend API

The **Lettucecurity Backend** is the central nervous system of the project, built with [NestJS](https://nestjs.com/). It orchestrates communication between IoT devices, the frontend dashboard, and AI services.

## 🚀 Key Features

*   **Device Management**: Handles registration and data ingestion from ESP32-CAM units via the `Iot` and `Sensors` modules.
*   **Agricultural Logic**: Manages crop cycles (`Cultivo`) and land plots (`Parcela`).
*   **Security**: Robust authentication and authorization using JWT and Bcrypt (`Auth`, `User` modules).
*   **AI Integration**: Bridges the gap between raw sensor data and the Python LSTM prediction services.
*   **Chatbot**: Provides an interactive interface for users to query system status.
*   **Media Storage**: Integrates with Cloudinary for storing surveillance images.

## 🛠️ Tech Stack

*   **Framework**: NestJS (Node.js)
*   **Database ORM**: Prisma (supporting MongoDB and PostgreSQL)
*   **Language**: TypeScript

## ⚙️ Setup & Installation

1.  **Install dependencies**:
    ```bash
    npm install
    ```

2.  **Environment Configuration**:
    Create a `.env` file in this directory. You will need to configure:
    *   Database URLs (MongoDB/PostgreSQL)
    *   JWT Secret
    *   Cloudinary Credentials
    *   LSTM Service URL

3.  **Run the application**:
    ```bash
    # development
    npm run start

    # watch mode
    npm run start:dev
    ```

4.  **Run Tests**:
    ```bash
    npm run test
    ```

## 📂 Module Structure

*   `src/sensors`: Sensor data processing.
*   `src/iot` & `src/iotControl`: Device management and remote control.
*   `src/parcela` & `src/cultivo`: Agricultural domain logic.
*   `src/users` & `src/access`: User management and security.
*   `src/chatbot`: User interaction service.
