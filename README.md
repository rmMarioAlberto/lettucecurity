# 🥬 Lettucecurity

**Lettucecurity** is a comprehensive surveillance and agricultural monitoring system designed to protect and optimize crop management. This project integrates a modern web frontend, a robust backend, advanced AI services for disease prediction, and IoT hardware for real-time monitoring.

## 📂 Project Structure

This repository is organized into four main components, each serving a specific role in the ecosystem.

### 1. 🛡️ Backend (`/backend`)

The core of the application, handling business logic, data persistence, and device management.

- **Framework**: [NestJS](https://nestjs.com/) (Node.js)
- **Database**: Prisma ORM connecting to MongoDB and PostgreSQL.
- **Key Features**:
  - **Authentication**: Secure user access using JWT and Bcrypt.
  - **IoT Management**: Modules for `Sensors`, `Iot`, and `IotControl` to manage ESP32 devices.
  - **Agricultural Data**: `Parcela` and `Cultivo` modules for tracking crop cycles and land usage.
  - **Chatbot**: Integrated chatbot service for user interaction.
  - **Media**: Cloudinary integration for image storage.

### 2. 🥬 Frontend (`/frontend`)

The user interface for farmers and administrators to interact with the system.

- **Framework**: [React](https://react.dev/) with [Vite](https://vitejs.dev/).
- **Styling**: [Tailwind CSS](https://tailwindcss.com/) for a modern, responsive design.
- **Key Libraries**:
  - `recharts` & `chart.js`: For visualizing sensor data and trends.
  - `react-router-dom`: For navigation.
  - `lucide-react`: For iconography.
- **Functionality**: Real-time dashboard, device control, historical data viewing, and alert management.

### 3. 🧠 LSTM Services (`/LTSM_services`)

A specialized microservice layer for Artificial Intelligence and Machine Learning operations.

- **Framework**: Python [Flask](https://flask.palletsprojects.com/).
- **Core Tech**: TensorFlow / Keras.
- **Purpose**:
  - **Disease Prediction**: Uses LSTM (Long Short-Term Memory) neural networks to predict plant diseases based on environmental data.
  - **Model Management**: A `ModelManager` service to load and serve trained models (generated in `LSTM_colab`).
  - **Integration**: Exposes REST endpoints consumed by the main NestJS backend.

### 4. 📷 IoT (`/iot`)

Hardware implementation for the surveillance and monitoring units.

- **Hardware**: ESP32-CAM.
- **Status**: In development.
- **Functionality**: Captures images and environmental data, sending them to the backend for processing and storage.

---

## 🔗 System Architecture

1.  **IoT Devices** collect data (images, temperature, humidity) and send it to the **Backend**.
2.  The **Backend** stores this data and may request analysis from the **LSTM Services**.
3.  The **LSTM Services** process the data using trained neural networks and return predictions (e.g., disease risk) to the **Backend**.
4.  The **Frontend** queries the **Backend** to display real-time status, alerts, and historical analytics to the user.

## 🚀 Getting Started

Please refer to the `README.md` file within each specific directory for detailed installation and running instructions.

- [Backend README](./backend/README.md)
- [Frontend README](./frontend/README.md)
- [LSTM Services README](./LTSM_services/README.md)
