document.addEventListener("DOMContentLoaded", () => {
  const form = document.getElementById("dietForm");
  const resultDiv = document.getElementById("result");

  form.addEventListener("submit", async (event) => {
    event.preventDefault();
    resultDiv.textContent = "Loading...";

    const calories = parseFloat(document.getElementById("calories").value);
    const protein = parseFloat(document.getElementById("protein").value);
    const ingredient = document.getElementById("ingredient").value;

    try {
      const response = await fetch("http://127.0.0.1:8000/predict/", {
  method: "POST",
  headers: {
    "Content-Type": "application/json",
  },
  body: JSON.stringify({
    calories: calories,
    protein: protein,
    ingredients: ingredients
  }),
});

   
      if (!response.ok) throw new Error("Network response not ok");

      const data = await response.json();
      console.log("Response from backend:", data);

      if (data.output && data.output.length > 0) {
        const meal = data.output[0];
        resultDiv.innerHTML = `
          <h3>Recommended Meal:</h3>
          <p><b>${meal.Name}</b></p>
          <p>Calories: ${meal.Calories}</p>
          <p>Protein: ${meal.ProteinContent}</p>
          <p>Ingredients: ${meal.RecipeIngredientParts.join(", ")}</p>
        `;
      } else {
        resultDiv.textContent = "No suitable meal found.";
      }
    } catch (error) {
      console.error("Error:", error);
      resultDiv.textContent = "Error connecting to server. Make sure FastAPI backend is running!";
    }
  });
});
