import matplotlib.pyplot as plt

from sklearn.decomposition import PCA


def visualize_anomalies(X_scaled, results):

    # PCA dimensionality reduction
    pca = PCA(n_components=2)

    reduced_data = pca.fit_transform(X_scaled)

    plt.figure(figsize=(10, 6))

    normal = results["anomaly"] == 0

    anomaly = results["anomaly"] == 1

    # Normal records
    plt.scatter(
        reduced_data[normal, 0],
        reduced_data[normal, 1],
        label="Normal",
        alpha=0.5
    )

    # Anomalous records
    plt.scatter(
        reduced_data[anomaly, 0],
        reduced_data[anomaly, 1],
        label="Anomaly",
        marker="x"
    )

    plt.title("Network Anomaly Detection using PCA")

    plt.xlabel("Principal Component 1")

    plt.ylabel("Principal Component 2")

    plt.legend()

    plt.grid(True)

    plt.tight_layout()

    plt.savefig(
        "graphs/pca_visualization.png"
    )

    plt.show()


def visualize_scores(results):

    plt.figure(figsize=(10, 5))

    plt.hist(
        results["combined_score"],
        bins=30
    )

    plt.title("Distribution of Anomaly Scores")

    plt.xlabel("Combined Anomaly Score")

    plt.ylabel("Number of Records")

    plt.tight_layout()

    plt.savefig(
        "graphs/anomaly_visualization.png"
    )

    plt.show()