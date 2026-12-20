import random

from flask import Flask, jsonify, render_template, request

app = Flask(__name__)

jokes = [
    "Why don’t skeletons fight each other? They don’t have the guts!",
    "What do you call fake spaghetti? An impasta!",
    "Why was the math book sad? Because it had too many problems.",
    "I used to be a baker, then I couldn't make enough dough.",
    "Parallel lines have so much in common… it’s a shame they’ll never meet."
]


def choose_joke(exclude=None):
    choices = [i for i in range(len(jokes)) if i != exclude]
    index = random.choice(choices) if choices else 0
    return {"id": index, "joke": jokes[index]}


@app.get("/")
def joke():
    return render_template("index.html", **choose_joke())


@app.get("/api/joke")
def random_joke():
    response = jsonify(choose_joke(request.args.get("exclude", type=int)))
    response.cache_control.no_store = True
    return response


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
