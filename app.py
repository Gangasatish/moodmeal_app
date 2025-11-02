from flask import Flask, render_template, request, jsonify
import random, json, os

app = Flask(__name__)

with open('config.json') as cfg:
    config = json.load(cfg)

MOODS = {
    "happy": ["Pasta Primavera", "Ice Cream Sundae", "Grilled Chicken"],
    "sad": ["Chocolate Cake", "Soup Bowl", "Cheese Pizza"],
    "tired": ["Green Smoothie", "Omelette", "Banana Pancakes"],
    "stressed": ["Fruit Salad", "Veggie Wrap", "Yogurt Bowl"]
}

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/get_recipe", methods=["POST"])
def get_recipe():
    mood = request.form.get("mood", "").lower()
    recipes = MOODS.get(mood, [])
    if not recipes:
        return jsonify({"recipe": "No recipe found for that mood 😅"})
    return jsonify({"recipe": random.choice(recipes)})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
