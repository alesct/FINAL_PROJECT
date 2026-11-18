from fastapi import APIRouter, Form, HTTPException
from backend.services import titanic_service
from backend.services import movielens_service

router = APIRouter(prefix="/api", tags=["Data Analysis & ML"])


# ==========================================
# TITANIC MODEL COMPARISON
# ==========================================

@router.get("/titanic/models")
def get_titanic_models():
    try:
        return titanic_service.get_model_results()
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Failed to retrieve Titanic model results: {str(e)}"
        )


# ==========================================
# TITANIC SURVIVAL PREDICTION
# ==========================================

@router.post("/titanic")
def predict_titanic(
    pclass: int = Form(...),
    age: float = Form(...),
    sex: str = Form(...)
):
    try:
        if pclass not in [1, 2, 3]:
            raise HTTPException(
                status_code=400,
                detail="Passenger class must be 1, 2, or 3."
            )

        if age < 0 or age > 100:
            raise HTTPException(
                status_code=400,
                detail="Please enter a valid age."
            )

        if sex.lower() not in ["male", "female"]:
            raise HTTPException(
                status_code=400,
                detail="Sex must be male or female."
            )

        prediction = titanic_service.predict_survival(
            pclass=pclass,
            age=age,
            sex=sex
        )

        return {
            "result": prediction["result"],
            "survived": prediction["survived"],
            "probability": prediction["probability"]
        }

    except HTTPException:
        raise

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Titanic prediction failed: {str(e)}"
        )

# ==========================================
# MOVIELENS EXPLORATORY DATA ANALYSIS
# ==========================================

@router.get("/movielens/eda")
def get_movielens_eda():
    try:
        return movielens_service.get_eda_results()
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Failed to retrieve MovieLens EDA: {str(e)}"
        )


# ==========================================
# MOVIELENS PREDICTIVE MODELING
# ==========================================

@router.get("/movielens/model")
def get_movielens_model():
    try:
        return movielens_service.get_model_results()
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Failed to retrieve MovieLens model results: {str(e)}"
        )
