# 🥬 Lettucecurity Web Dashboard

The **Lettucecurity Frontend** is a modern, responsive web application built with [React](https://react.dev/) and [Vite](https://vitejs.dev/). It provides farmers and administrators with real-time insights and control over their agricultural security system.

## 🌟 Features

- **Real-time Dashboard**: Visualize temperature, humidity, and soil data using interactive charts (`recharts`, `chart.js`).
- **Surveillance Feed**: View live or captured images from ESP32-CAM devices.
- **Device Control**: Remotely manage IoT devices (lights, pumps, etc.).
- **Alerts & Notifications**: Visual indicators for system anomalies or disease predictions.
- **Responsive Design**: Built with [Tailwind CSS](https://tailwindcss.com/) for a seamless experience on desktop and mobile.

## 🛠️ Tech Stack

- **Core**: React 19, Vite
- **Styling**: Tailwind CSS
- **Routing**: React Router DOM
- **Icons**: Lucide React, React Icons
- **Data Visualization**: Recharts, Chart.js

## 🚀 Getting Started

1.  **Install dependencies**:

    ```bash
    npm install
    ```

2.  **Run Development Server**:

    ```bash
    npm run dev
    ```

3.  **Build for Production**:
    ```bash
    npm run build
    ```

## 📁 Project Structure

- `src/components`: Reusable UI components.
- `src/pages`: Main application views/routes.
- `src/context`: Global state management.
- `src/services`: API integration with the NestJS backend.
