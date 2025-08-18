from flask import Flask, Response
import random

app = Flask(__name__)

jokes = [
    "Why don’t skeletons fight each other? They don’t have the guts!",
    "What do you call fake spaghetti? An impasta!",
    "Why was the math book sad? Because it had too many problems.",
    "I used to be a baker, then I couldn't make enough dough.",
    "Parallel lines have so much in common… it’s a shame they’ll never meet."
]

@app.route("/")
def joke():
    joke_text = random.choice(jokes)
    html = f"""
    <html>
        <head>
            <title>Random Joke</title>
            <style>
                body {{
                    display: flex;
                    justify-content: center;
                    align-items: center;
                    height: 100vh;
                    background-color: #f0f8ff;
                    font-family: Arial, sans-serif;
                }}
                h1 {{
                    font-size: 2.5em;
                    color: #333;
                    text-align: center;
                }}
            </style>
        </head>
        <body>
            <h1>{joke_text}</h1>
        </body>
    </html>
    """
    return Response(html, mimetype="text/html")   # 👈 Force HTML rendering

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
