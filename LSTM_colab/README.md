# 🧠 LSTM & Neural Network Training (Colab)

This directory contains the Jupyter Notebooks used to design, train, and validate the machine learning models used in the **Lettucecurity** project.

## 📂 Notebooks

### 1. `NeuronasLecttuceImagenes.ipynb`

- **Purpose**: Image Classification.
- **Model Type**: Convolutional Neural Network (CNN) / Transfer Learning.
- **Function**: Trains the model responsible for detecting diseases in lettuce plants based on images captured by the ESP32-CAM.
- **Output**: A `.h5` or SavedModel file used by the `imageModel` service.

### 2. `neuronaPredicciones.ipynb`

- **Purpose**: Time Series Prediction.
- **Model Type**: LSTM (Long Short-Term Memory).
- **Function**: Analyzes historical sensor data (temperature, humidity) to predict future environmental conditions.
- **Output**: A `.h5` model and scaler files used by the `prediccionModel` service.

## 🔄 Workflow

1.  **Data Collection**: Data is gathered from the IoT devices and stored in the backend.
2.  **Training**: These notebooks are run (typically in Google Colab for GPU acceleration) to train the models on the collected datasets.
3.  **Export**: The trained models are exported and moved to the `../LTSM_services/models/` directory for production deployment.
