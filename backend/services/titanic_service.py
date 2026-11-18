
from pathlib import Path

import numpy as np
import pandas as pd

from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.impute import SimpleImputer

from sklearn.model_selection import train_test_split
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    roc_auc_score,
    average_precision_score,
    confusion_matrix,
)

from sklearn.linear_model import LogisticRegression
from sklearn.neighbors import KNeighborsClassifier
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier


# ==========================================
# 1. DATASET PATH
# ==========================================

ROOT_DIR = Path(__file__).resolve().parents[2]
DATA_DIR = ROOT_DIR / "data"

TRAIN_PATH = DATA_DIR / "titanic.csv"
TEST_PATH = DATA_DIR / "test.csv"


# ==========================================
# 2. LOAD DATASET
# ==========================================

def load_data():
    if not TRAIN_PATH.exists():
        raise FileNotFoundError(f"Training dataset not found: {TRAIN_PATH}")

    if not TEST_PATH.exists():
        raise FileNotFoundError(f"Test dataset not found: {TEST_PATH}")

    train_df = pd.read_csv(TRAIN_PATH)
    test_df = pd.read_csv(TEST_PATH)

    return train_df, test_df


# ==========================================
# 3. PREPROCESSING
# ==========================================

NUMERIC_FEATURES = ["Pclass", "Age", "SibSp", "Parch", "Fare"]
CATEGORICAL_FEATURES = ["Sex", "Embarked"]

FEATURES = NUMERIC_FEATURES + CATEGORICAL_FEATURES
TARGET = "Survived"


def create_preprocessor():
    numeric_pipeline = Pipeline([
        ("imputer", SimpleImputer(strategy="median")),
        ("scaler", StandardScaler()),
    ])

    categorical_pipeline = Pipeline([
        ("imputer", SimpleImputer(strategy="most_frequent")),
        ("encoder", OneHotEncoder(handle_unknown="ignore")),
    ])

    preprocessor = ColumnTransformer([
        ("numeric", numeric_pipeline, NUMERIC_FEATURES),
        ("categorical", categorical_pipeline, CATEGORICAL_FEATURES),
    ])

    return preprocessor


# ==========================================
# 4. MACHINE LEARNING MODELS
# ==========================================

def create_models():
    return {
        "Logistic Regression": LogisticRegression(max_iter=1000),
        "K-Nearest Neighbors": KNeighborsClassifier(n_neighbors=5),
        "Decision Tree": DecisionTreeClassifier(
            max_depth=5,
            random_state=42
        ),
        "Random Forest": RandomForestClassifier(
            n_estimators=100,
            max_depth=5,
            random_state=42
        ),
        "Gradient Boosting": GradientBoostingClassifier(
            random_state=42
        ),
    }


# ==========================================
# 5. TRAIN AND EVALUATE MODELS
# ==========================================

def train_models():
    train_df, test_df = load_data()

    X = train_df[FEATURES]
    y = train_df[TARGET]

    X_train, X_val, y_train, y_val = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42,
        stratify=y,
    )

    model_results = []
    trained_models = {}

    for model_name, model in create_models().items():
        pipeline = Pipeline([
            ("preprocessor", create_preprocessor()),
            ("model", model),
        ])

        pipeline.fit(X_train, y_train)

        predictions = pipeline.predict(X_val)
        probabilities = pipeline.predict_proba(X_val)[:, 1]

        result = {
            "Model": model_name,
            "Accuracy": round(accuracy_score(y_val, predictions), 4),
            "Precision": round(
                precision_score(y_val, predictions, zero_division=0), 4
            ),
            "Recall": round(
                recall_score(y_val, predictions, zero_division=0), 4
            ),
            "F1-score": round(
                f1_score(y_val, predictions, zero_division=0), 4
            ),
            "AUROC": round(roc_auc_score(y_val, probabilities), 4),
            "PR-AUC": round(
                average_precision_score(y_val, probabilities), 4
            ),
        }

        model_results.append(result)
        trained_models[model_name] = pipeline

    results_df = pd.DataFrame(model_results)
    results_df = results_df.sort_values(
        by="F1-score",
        ascending=False
    ).reset_index(drop=True)

    best_model_name = results_df.iloc[0]["Model"]
    best_model = trained_models[best_model_name]

    best_predictions = best_model.predict(X_val)

    confusion = confusion_matrix(
        y_val,
        best_predictions
    ).tolist()

    # Retrain the selected model using all training data
    best_model.fit(X, y)

    # Predict the separate Titanic test dataset
    test_predictions = best_model.predict(test_df[FEATURES])

    prediction_df = pd.DataFrame({
        "PassengerId": test_df["PassengerId"],
        "Predicted_Survived": test_predictions,
    })

    return {
        "models": trained_models,
        "best_model": best_model,
        "results": results_df.to_dict(orient="records"),
        "best_model_name": best_model_name,
        "confusion_matrix": confusion,
        "test_predictions": prediction_df,
    }


# ==========================================
# 6. INITIALIZE MODEL RESULTS
# ==========================================

MODEL_DATA = train_models()


# ==========================================
# 7. GET MODEL COMPARISON RESULTS
# ==========================================

def get_model_results():
    return {
        "model_comparison": MODEL_DATA["results"],
        "best_model": MODEL_DATA["best_model_name"],
        "evaluation": {
            key: value
            for key, value in MODEL_DATA["results"][0].items()
            if key != "Model"
        },
        "confusion_matrix": MODEL_DATA["confusion_matrix"],
        "test_predictions": MODEL_DATA["test_predictions"].to_dict(
            orient="records"
        ),
    }


# ==========================================
# 8. SURVIVAL PREDICTION
# ==========================================

def predict_survival(pclass: int, age: float, sex: str):
    input_data = pd.DataFrame([{
        "Pclass": pclass,
        "Age": age,
        "SibSp": 0,
        "Parch": 0,
        "Fare": np.nan,
        "Sex": sex.lower(),
        "Embarked": "S",
    }])

    model = MODEL_DATA["best_model"]

    prediction = int(model.predict(input_data)[0])
    probability = float(
        model.predict_proba(input_data)[0][prediction]
    )

    return {
        "survived": prediction == 1,
        "probability": round(probability * 100, 2),
        "result": (
            f"Survived ({probability * 100:.2f}%)"
            if prediction == 1
            else f"Did not survive ({probability * 100:.2f}%)"
        ),
    }