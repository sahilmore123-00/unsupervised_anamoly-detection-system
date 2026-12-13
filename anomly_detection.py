import pandas as pd

from sklearn.ensemble import IsolationForest

from sklearn.neighbors import LocalOutlierFactor

from sklearn.preprocessing import StandardScaler

from sklearn.impute import SimpleImputer


def detect_anomalies(X):

    # Handle missing values
    imputer = SimpleImputer(strategy="median")

    X_imputed = imputer.fit_transform(X)

    # Feature scaling
    scaler = StandardScaler()

    X_scaled = scaler.fit_transform(X_imputed)

    # -----------------------------
    # 1. Isolation Forest
    # -----------------------------

    isolation_model = IsolationForest(
        n_estimators=150,
        contamination=0.05,
        random_state=42
    )

    isolation_predictions = (
        isolation_model.fit_predict(X_scaled)
    )

    isolation_scores = (
        -isolation_model.decision_function(X_scaled)
    )

    # -----------------------------
    # 2. Local Outlier Factor
    # -----------------------------

    lof_model = LocalOutlierFactor(
        n_neighbors=20,
        contamination=0.05
    )

    lof_predictions = (
        lof_model.fit_predict(X_scaled)
    )

    lof_scores = -lof_model.negative_outlier_factor_

    # Convert predictions
    # -1 = Anomaly
    #  1 = Normal

    results = pd.DataFrame(index=X.index)

    results["isolation_prediction"] = (
        isolation_predictions
    )

    results["lof_prediction"] = (
        lof_predictions
    )

    results["isolation_score"] = (
        isolation_scores
    )

    results["lof_score"] = (
        lof_scores
    )

    # Combined anomaly score
    results["combined_score"] = (
        results["isolation_score"].rank(pct=True) +
        results["lof_score"].rank(pct=True)
    ) / 2

    # Combined classification
    results["anomaly"] = (
        (results["isolation_prediction"] == -1) |
        (results["lof_prediction"] == -1)
    ).astype(int)

    print("\nIsolation Forest Anomalies:",
          (isolation_predictions == -1).sum())

    print("LOF Anomalies:",
          (lof_predictions == -1).sum())

    print("Combined Anomalies:",
          results["anomaly"].sum())

    return results, X_scaled

   
def explain_anomalies(df, X, results):

    output = df.copy()

    output["anomaly"] = results["anomaly"]

    output["combined_score"] = results["combined_score"]

    # Calculate feature deviations
    median = X.median()

    mad = (X - median).abs().median()

    # Robust deviation score
    deviation = (
        (X - median) /
        (1.4826 * mad.replace(0, 1))
    ).abs()

    explanations = []

    for index in X.index:

        if results.loc[index, "anomaly"] == 1:

            feature_deviation = deviation.loc[index]

            top_features = (
                feature_deviation
                .nlargest(3)
                .index.tolist()
            )

            explanation = ", ".join(
                [
                    f"{feature}: {X.loc[index, feature]:.2f}"
                    for feature in top_features
                ]
            )

        else:

            explanation = "Normal network behaviour"

        explanations.append(explanation)

    output["explanation"] = explanations

    # Rank anomalies
    ranked = (
        output[output["anomaly"] == 1]
        .sort_values(
            "combined_score",
            ascending=False
        )
    )

    return ranked
