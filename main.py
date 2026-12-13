import os

from generate_data import *

from preprocessing import preprocess_data

from anomly_detection import (
    detect_anomalies,
    explain_anomalies
)

from visualization import (
    visualize_anomalies,
    visualize_scores
)


# Create output folders
os.makedirs("output", exist_ok=True)

os.makedirs("graphs", exist_ok=True)


print("=" * 50)

print("NETWORK ANOMALY DETECTION SYSTEM")

print("=" * 50)


# Step 1: Load and preprocess data

df, X = preprocess_data(
    "dataset/network_logs.csv"
)


# Step 2: Detect anomalies

results, X_scaled = detect_anomalies(X)


# Step 3: Save Isolation Forest results

isolation_results = df.copy()

isolation_results["prediction"] = (
    results["isolation_prediction"]
)

isolation_results.to_csv(
    "output/isolation_forest_results.csv",
    index=False
)


# Step 4: Save LOF results

lof_results = df.copy()

lof_results["prediction"] = (
    results["lof_prediction"]
)

lof_results.to_csv(
    "output/lof_results.csv",
    index=False
)


# Step 5: Generate explanations

ranked_anomalies = explain_anomalies(
    df,
    X,
    results
)


ranked_anomalies.to_csv(
    "output/anomaly_report.csv",
    index=False
)


# Step 6: Display top anomalies

print("\nTOP 10 ANOMALOUS NETWORK RECORDS")

print("=" * 50)

print(
    ranked_anomalies[
        [
            "src_ip",
            "dst_ip",
            "total_bytes",
            "byte_rate",
            "combined_score",
            "explanation"
        ]
    ].head(10).to_string(index=False)
)


# Step 7: Visualizations

visualize_anomalies(
    X_scaled,
    results
)

visualize_scores(results)


print("\n" + "=" * 50)

print("ANOMALY DETECTION COMPLETED")

print("=" * 50)

print("\nReports saved in output folder.")

print("Graphs saved in graphs folder.")