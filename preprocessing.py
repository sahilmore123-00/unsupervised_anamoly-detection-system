import pandas as pd
import numpy as np


def preprocess_data(file_path):

    df = pd.read_csv(file_path)

    # Convert timestamp
    df["timestamp"] = pd.to_datetime(
        df["timestamp"]
    )

    # Sort records
    df = df.sort_values("timestamp").reset_index(drop=True)

    # Total bytes
    df["total_bytes"] = (
        df["bytes_sent"] +
        df["bytes_received"]
    )

    # Duration in seconds
    df["duration_sec"] = (
        df["duration_ms"] / 1000
    )

    # Avoid division by zero
    safe_duration = df["duration_sec"].clip(lower=0.001)

    # Byte transmission rate
    df["byte_rate"] = (
        df["total_bytes"] / safe_duration
    )

    # Packet transmission rate
    df["packet_rate"] = (
        df["packets"] / safe_duration
    )

    # Bytes per packet
    df["bytes_per_packet"] = (
        df["total_bytes"] /
        df["packets"].clip(lower=1)
    )

    # Time-based features
    df["hour"] = df["timestamp"].dt.hour

    df["minute"] = df["timestamp"].dt.minute

    # Five-minute aggregation
    df["time_bucket"] = (
        df["timestamp"].dt.floor("5min")
    )

    df["request_rate"] = (
        df.groupby(["src_ip", "time_bucket"])["src_ip"]
        .transform("count") / 5
    )

    # Encode protocol
    protocol_mapping = {
        "TCP": 0,
        "UDP": 1,
        "HTTP": 2,
        "DNS": 3
    }

    df["protocol_encoded"] = (
        df["protocol"].map(protocol_mapping)
    )

    # Select ML features
    features = [
        "bytes_sent",
        "bytes_received",
        "total_bytes",
        "duration_sec",
        "packets",
        "byte_rate",
        "packet_rate",
        "bytes_per_packet",
        "request_rate",
        "hour",
        "minute",
        "protocol_encoded"
    ]

    X = df[features]

    # Handle missing/infinite values
    X = X.replace(
        [np.inf, -np.inf],
        np.nan
    )

    X = X.fillna(X.median())

    print("Preprocessing completed!")

    print("Features:", features)

    return df, X