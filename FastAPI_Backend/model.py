import pandas as pd
def recommend(dataset: pd.DataFrame, nutrition_input: list, ingredients: list):
    """
    Simple recommender:
    - Filters recipes that contain all the required ingredients
    - Sorts by similarity to nutrition_input (basic sum of differences)
    """
    # Filter by ingredients if provided
    if ingredients:
        mask = dataset['RecipeIngredientParts'].apply(lambda x: all(ing.lower() in x.lower() for ing in ingredients))
        filtered = dataset[mask]
    else:
        filtered = dataset.copy()
    
    # Simple nutrition matching
    def nutrition_score(row):
        # Assuming nutrition_input = [Calories, Protein, Fat, Carbs, Fiber, Sugar, Sodium, Cholesterol, SaturatedFat]
        cols = ["Calories", "Protein", "Fat", "Carbs", "Fiber", "Sugar", "Sodium", "Cholesterol", "SaturatedFat"]
        score = sum(abs(row[c] - n) for c, n in zip(cols, nutrition_input) if c in row)
        return score
    
    filtered["score"] = filtered.apply(nutrition_score, axis=1)
    
    # Sort by score (lower is better)
    recommended = filtered.sort_values("score").head(5)
    
    return recommended
