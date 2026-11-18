
from pathlib import Path
from functools import lru_cache

import pandas as pd
import numpy as np

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.impute import SimpleImputer
from sklearn.linear_model import Ridge
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score


# ==========================================
# 1. DATASET PATH
# ==========================================

ROOT_DIR = Path(__file__).resolve().parents[2]
DATA_DIR = ROOT_DIR / "data"

RATINGS_PATH = DATA_DIR / "ratings.dat"
MOVIES_PATH = DATA_DIR / "movies.dat"
USERS_PATH = DATA_DIR / "users.dat"


# ==========================================
# 2. LOAD MOVIELENS DATASET
# ==========================================

@lru_cache(maxsize=1)
def load_data():
    ratings = pd.read_csv(
        RATINGS_PATH,
        sep="::",
        engine="python",
        names=["UserID", "MovieID", "Rating", "Timestamp"],
        encoding="latin-1"
    )

    movies = pd.read_csv(
        MOVIES_PATH,
        sep="::",
        engine="python",
        names=["MovieID", "Title", "Genres"],
        encoding="latin-1"
    )

    users = pd.read_csv(
        USERS_PATH,
        sep="::",
        engine="python",
        names=[
            "UserID", "Gender", "Age",
            "Occupation", "Zip-code"
        ],
        encoding="latin-1"
    )

    return ratings, movies, users


# ==========================================
# 3. MOVIELENS EXPLORATORY DATA ANALYSIS
# ==========================================

def get_eda_results():
    ratings, movies, users = load_data()

    # Rating distribution
    rating_distribution = (
        ratings["Rating"]
        .value_counts()
        .sort_index()
        .reset_index()
    )

    rating_distribution.columns = ["Rating", "Count"]

    # Top 10 movies with at least 100 ratings
    top_movies = (
        ratings.groupby("MovieID")
        .agg(
            AverageRating=("Rating", "mean"),
            NumberOfRatings=("Rating", "count")
        )
        .reset_index()
    )

    top_movies = top_movies[
        top_movies["NumberOfRatings"] >= 100
    ]

    top_movies = top_movies.sort_values(
        ["AverageRating", "NumberOfRatings"],
        ascending=[False, False]
    ).head(10)

    top_movies = top_movies.merge(
        movies,
        on="MovieID",
        how="left"
    )

    top_movies["AverageRating"] = (
        top_movies["AverageRating"].round(2)
    )

    # Genre distribution
    genre_counts = (
        movies.assign(
            Genres=movies["Genres"].str.split("|")
        )
        .explode("Genres")
        .groupby("Genres")
        .size()
        .reset_index(name="Count")
        .sort_values("Count", ascending=False)
    )

    return {
        "total_movies": int(movies["MovieID"].nunique()),
        "total_ratings": int(len(ratings)),
        "total_users": int(users["UserID"].nunique()),
        "average_rating": round(
            float(ratings["Rating"].mean()), 2
        ),
        "rating_distribution": rating_distribution.to_dict(
            orient="records"
        ),
        "top_movies": top_movies[
            [
                "Title", "Genres",
                "AverageRating", "NumberOfRatings"
            ]
        ].to_dict(orient="records"),
        "genre_counts": genre_counts.to_dict(
            orient="records"
        ),
    }


# ==========================================
# 4. MOVIELENS PREDICTIVE MODELING
# ==========================================

@lru_cache(maxsize=1)
def train_model():
    ratings, movies, users = load_data()

    # Merge datasets
    data = ratings.merge(
        movies[["MovieID", "Genres"]],
        on="MovieID",
        how="left"
    )

    data = data.merge(
        users[["UserID", "Gender", "Age", "Occupation"]],
        on="UserID",
        how="left"
    )

    # Use the first genre as the primary genre
    data["PrimaryGenre"] = (
        data["Genres"]
        .fillna("Unknown")
        .str.split("|")
        .str[0]
    )

    features = [
        "UserID", "MovieID", "Gender",
        "Age", "Occupation", "PrimaryGenre"
    ]

    target = "Rating"

    data = data[features + [target]].dropna()

    # Limit training data to 100,000 samples
    if len(data) > 100000:
        data = data.sample(
            n=100000,
            random_state=42
        )

    X = data[features]
    y = data[target]

    categorical_features = [
        "UserID", "MovieID", "Gender", "PrimaryGenre"
    ]

    numerical_features = ["Age", "Occupation"]

    categorical_pipeline = Pipeline([
        (
            "imputer",
            SimpleImputer(strategy="most_frequent")
        ),
        (
            "encoder",
            OneHotEncoder(handle_unknown="ignore")
        )
    ])

    numerical_pipeline = Pipeline([
        (
            "imputer",
            SimpleImputer(strategy="median")
        ),
        ("scaler", StandardScaler())
    ])

    preprocessor = ColumnTransformer([
        (
            "categorical",
            categorical_pipeline,
            categorical_features
        ),
        (
            "numerical",
            numerical_pipeline,
            numerical_features
        )
    ])

    model = Pipeline([
        ("preprocessor", preprocessor),
        ("regressor", Ridge(alpha=10))
    ])

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42
    )

    model.fit(X_train, y_train)

    predictions = model.predict(X_test)

    rmse = np.sqrt(
        mean_squared_error(y_test, predictions)
    )

    comparison = pd.DataFrame({
        "Actual Rating": y_test.values[:20],
        "Predicted Rating": predictions[:20]
    })

    comparison = comparison.round(2)

    return {
        "model": model,
        "mae": float(mean_absolute_error(y_test, predictions)),
        "rmse": float(rmse),
        "r2": float(r2_score(y_test, predictions)),
        "training_samples": int(len(X_train)),
        "testing_samples": int(len(X_test)),
        "comparison": comparison.to_dict(orient="records")
    }


# ==========================================
# 5. GET MODEL RESULTS
# ==========================================

def get_model_results():
    results = train_model()

    return {
        "model_name": "Ridge Regression",
        "mae": round(results["mae"], 4),
        "rmse": round(results["rmse"], 4),
        "r2": round(results["r2"], 4),
        "training_samples": results["training_samples"],
        "testing_samples": results["testing_samples"],
        "predictions": results["comparison"]
    }