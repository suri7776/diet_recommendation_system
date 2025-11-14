from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import pandas as pd

app = FastAPI()

# Allow frontend access
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Load dataset
dataset = pd.read_csv("dataset.csv")

class InputData(BaseModel):
    calories: float
    protein: float
    ingredients: list[str] = []

@app.post("/predict/")
def predict(data: InputData):
    try:
        # Filter dataset based on calories and protein range
        filtered = dataset[
            (dataset["Calories"] <= data.calories + 100) &
            (dataset["Calories"] >= data.calories - 100) &
            (dataset["ProteinContent"] <= data.protein + 5) &
            (dataset["ProteinContent"] >= data.protein - 5)
        ]

        # Further filter based on ingredient matches (if given)
        if data.ingredients:
            filtered = filtered[
                filtered["RecipeIngredientParts"].apply(
                    lambda x: any(ing.lower() in x.lower() for ing in data.ingredients)
                )
            ]

        if filtered.empty:
            return {"output": "No matching recipes found."}

        # Return top 3 recommendations
        result = filtered[["Name", "Calories", "ProteinContent", "RecipeIngredientParts"]].head(3)
        return {"output": result.to_dict(orient="records")}
    
    except Exception as e:
        return {"error": str(e)}
