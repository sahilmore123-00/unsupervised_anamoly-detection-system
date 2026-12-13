import pandas as pd
import numpy as np
import os

np.random.seed(42)

os.makedirs("dataset", exist_ok=True)

n = 2000

timestamps = pd.date_range(
    start="2026-01-01",
    periods=n,
    freq="min"
)

src_ips = [
    f"192.168.1.{np.random.randint(1, 50)}"
    for _ in range(n)
]

dst_ips = [
    f"10.0.0.{np.random.randint(1, 100)}"
    for _ in range(n)
]

protocols = np.random.choice(
    ["TCP", "UDP", "HTTP", "DNS"],
    n
)

bytes_sent = np.random.normal(1000, 300, n)
bytes_received = np.random.normal(2000, 500, n)

duration_ms = np.random.normal(500, 100, n)

packets = np.random.randint(5, 50, n)

# Introduce unusual network activities
anomaly_indices = np.random.choice(
    n, 100, replace=False
)

bytes_sent[anomaly_indices] *= 15
bytes_received[anomaly_indices] *= 10

duration_ms[anomaly_indices] *= 5
packets[anomaly_indices] *= 8

data = pd.DataFrame({

    "timestamp": timestamps,

    "src_ip": src_ips,

    "dst_ip": dst_ips,

    "protocol": protocols,

    "bytes_sent": np.maximum(bytes_sent, 1),

    "bytes_received": np.maximum(bytes_received, 1),

    "duration_ms": np.maximum(duration_ms, 1),

    "packets": packets

})

data.to_csv(
    "dataset/network_logs.csv",
    index=False
)

print("Network dataset generated successfully!")

print(data.head())

print("\nDataset Shape:", data.shape)