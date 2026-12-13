# Network Anomaly Detection System using Machine Learning

## Project Overview

The Network Anomaly Detection System is a Python-based cybersecurity project that uses Unsupervised Machine Learning techniques to identify unusual patterns in network traffic logs.

The system analyses network traffic data and detects suspicious activities without requiring labelled training data.

It implements two Machine Learning algorithms:

- Isolation Forest
- Local Outlier Factor (LOF)

The system also performs feature engineering, anomaly scoring, PCA visualization, and generates ranked reports explaining suspicious network records.

## Objectives

- Detect unusual patterns in network traffic.
- Implement Isolation Forest and Local Outlier Factor algorithms.
- Perform feature engineering on raw network logs.
- Compare the results of two unsupervised learning algorithms.
- Visualize anomalies using Principal Component Analysis (PCA).
- Generate ranked anomaly reports with explanations.
- Develop a foundation for automated network security monitoring.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Pandas | Data processing |
| NumPy | Numerical operations |
| Scikit-learn | Machine Learning |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| PCA | Dimensionality reduction |

## Machine Learning Algorithms

### 1. Isolation Forest

Isolation Forest is an unsupervised anomaly detection algorithm that identifies unusual observations by isolating them through random feature selection and splitting.

### 2. Local Outlier Factor (LOF)

Local Outlier Factor identifies anomalies by comparing the local density of a data point with the density of its neighbouring points.

### 3. Combined Anomaly Detection

The system combines the predictions of both algorithms. A network record is flagged as an anomaly if either algorithm identifies it as unusual.

## Feature Engineering

The following features are extracted from raw network logs:

- Bytes Sent
- Bytes Received
- Total Bytes
- Duration in Seconds
- Packet Count
- Byte Transmission Rate
- Packet Transmission Rate
- Bytes Per Packet
- Request Rate
- Hour of Activity
- Minute of Activity
- Encoded Network Protocol

These features help the machine learning algorithms identify unusual network behaviour.

## Project Structure

```text
network_anamoly_detection/
│
├── dataset/
│   └── network_logs.csv
│
├── output/
│   ├── anomaly_report.csv
│   ├── isolation_forest_results.csv
│   └── lof_results.csv
│
├── graphs/
│   ├── anomaly_visualization.png
│   └── pca_visualization.png
│
├── generate_data.py
├── preprocessing.py
├── anomly_detection.py
├── visualization.py
├── main.py
├── requirements.txt
└── README.md
```

## Installation and Setup

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 2: Navigate to the Project Folder

```bash
cd network_anamoly_detection
```

### Step 3: Create Virtual Environment

```bash
python -m venv venv
```

### Step 4: Activate Virtual Environment

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate
```

### Step 5: Install Dependencies

```bash
pip install -r requirements.txt
```

## How to Run the Project

### Step 1: Generate Network Dataset

```bash
python generate_data.py
```

This generates a sample network traffic dataset containing 2,000 records.

### Step 2: Run the Complete System

```bash
python main.py
```

The system automatically performs:

1. Network data preprocessing.
2. Feature engineering.
3. Feature scaling.
4. Isolation Forest anomaly detection.
5. Local Outlier Factor anomaly detection.
6. Combined anomaly scoring.
7. Anomaly explanation and ranking.
8. PCA visualization.
9. CSV report generation.

## Output and Results

The system generates the following outputs:

### 1. Isolation Forest Results

Contains network records classified by the Isolation Forest algorithm.

### 2. LOF Results

Contains network records classified by the Local Outlier Factor algorithm.

### 3. Anomaly Report

Contains ranked suspicious network records, anomaly scores, network information, and explanations of unusual features.

### 4. PCA Visualization

Displays normal and anomalous network records in a two-dimensional graph.

### 5. Anomaly Score Distribution

Displays the distribution of combined anomaly scores.

## Sample Execution Results

Dataset Size: 2,000 network records.

| Algorithm | Detected Anomalies |
|---|---:|
| Isolation Forest | 100 |
| Local Outlier Factor | 100 |
| Combined Detection | 194 |

Note: These are results from the generated sample dataset. Actual results may vary with different datasets and model parameters.

## Applications

- Network Security Monitoring
- Intrusion Detection
- Unusual Traffic Identification
- Cybersecurity Analysis
- Network Performance Monitoring
- Suspicious Data Transfer Detection

## Limitations

- The initial dataset is synthetically generated.
- Detected anomalies are not necessarily confirmed cyberattacks.
- Model performance depends on feature quality and parameter selection.
- Real-world network deployment requires testing on actual network traffic.

## Future Enhancements

- Integration with real-world network traffic datasets.
- Development of an interactive Streamlit dashboard.
- Real-time network traffic monitoring.
- Advanced anomaly explanation techniques.
- Alert notifications for suspicious network activities.
- Performance evaluation using labelled cybersecurity datasets.

## Author

**Sahil Kishor More**

M.Sc. Computer Science

## Project Type

Academic Project – Unsupervised Machine Learning and Cybersecurity

---

**Disclaimer:** This project is developed for educational and research purposes. The generated network traffic is simulated and does not represent actual cyberattacks.
