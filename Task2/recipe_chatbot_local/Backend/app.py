from fastapi import FastAPI
from pydantic import BaseModel
import json
import os
from sentence_transformers import SentenceTransformer, util

app = FastAPI(title="🍳 Local LLM Recipe Chatbot")

# Load recipe data dynamically
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_PATH = os.path.join(BASE_DIR, "Data", "recipes.json")

with open(DATA_PATH, "r", encoding="utf-8") as f:
    recipes = json.load(f)

# Load model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Request body
class RecipeRequest(BaseModel):
    ingredients: str

@app.get("/")
def home():
    return {"message": "Recipe Chatbot API is running successfully!"}

@app.post("/get_recipe")
def get_recipe(request: RecipeRequest):
    user_query = request.ingredients.lower()
    query_emb = model.encode(user_query, convert_to_tensor=True)

    best_match = None
    best_score = -1

    for recipe in recipes:
        ingredients_text = ", ".join(recipe["ingredients"])
        recipe_emb = model.encode(ingredients_text, convert_to_tensor=True)
        score = util.pytorch_cos_sim(query_emb, recipe_emb).item()

        if score > best_score:
            best_score = score
            best_match = recipe

    return {
        "input": request.ingredients,
        "best_match": best_match,
        "similarity_score": round(best_score, 3)
    }
