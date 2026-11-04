import pandas as pd

from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    roc_auc_score
)
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler


def train_churn_prediction_model(df):
    data = df.copy()

    target = "Churn"
    if target not in data.columns:
        raise ValueError("Churn column is required.")

    data[target] = data[target].astype(str).str.strip().str.lower()
    data = data[data[target].isin(["yes", "no"])]

    y = data[target].map({"yes": 1, "no": 0})

    X = data.drop(columns=[target, "customerID"], errors="ignore")

    # Remove columns with no usable information.
    X = X.dropna(axis=1, how="all")

    if X.empty or y.nunique() < 2:
        raise ValueError("Insufficient data or target classes for modelling.")

    numeric_columns = X.select_dtypes(include=["number"]).columns.tolist()
    categorical_columns = X.select_dtypes(
        include=["object", "category", "bool"]
    ).columns.tolist()

    transformers = []

    if numeric_columns:
        numeric_pipeline = Pipeline([
            ("imputer", SimpleImputer(strategy="median")),
            ("scaler", StandardScaler())
        ])
        transformers.append(("numeric", numeric_pipeline, numeric_columns))

    if categorical_columns:
        categorical_pipeline = Pipeline([
            ("imputer", SimpleImputer(strategy="most_frequent")),
            ("encoder", OneHotEncoder(handle_unknown="ignore"))
        ])
        transformers.append(
            ("categorical", categorical_pipeline, categorical_columns)
        )

    if not transformers:
        raise ValueError("No usable numeric or categorical features found.")

    preprocessing = ColumnTransformer(transformers)

    model = Pipeline([
        ("preprocessing", preprocessing),
        ("classifier", LogisticRegression(max_iter=1000))
    ])

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.20,
        random_state=42,
        stratify=y
    )

    model.fit(X_train, y_train)

    predictions = model.predict(X_test)
    probabilities = model.predict_proba(X_test)[:, 1]

    metrics = {
        "accuracy_pct": round(accuracy_score(y_test, predictions) * 100, 2),
        "precision_pct": round(
            precision_score(y_test, predictions, zero_division=0) * 100, 2
        ),
        "recall_pct": round(
            recall_score(y_test, predictions, zero_division=0) * 100, 2
        ),
        "roc_auc": round(roc_auc_score(y_test, probabilities), 4)
    }

    return {
        "model": model,
        "metrics": metrics,
        "training_rows": len(X_train),
        "testing_rows": len(X_test),
        "target": target,
        "positive_class": "Yes",
        "limitations": [
            "Performance is measured on a held-out test sample.",
            "Results depend on the quality and representativeness of the dataset.",
            "Predicted probabilities are estimates, not certainty.",
            "Model performance should be compared with a simple baseline."
        ]
    }
