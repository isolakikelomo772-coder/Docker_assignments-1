from flask import Flask, request, render_template_string
import random
import redis
import os

app = Flask(__name__)

# Connect to Redis using the service name 'cache' on the Docker network
r = redis.Redis(
    host=os.getenv("REDIS_HOST", "cache"),
    port=6379,
    decode_responses=True
)

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>Love Calculator 💖</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            background: #ffe6f0;
            text-align: center;
            padding: 60px 20px;
        }
        .container {
            background: white;
            padding: 35px;
            max-width: 400px;
            margin: auto;
            border-radius: 15px;
            box-shadow: 0 4px 15px rgba(0,0,0,0.1);
        }
        input, button {
            width: 90%;
            padding: 12px;
            margin: 10px 0;
            border-radius: 6px;
            border: 1px solid #ccc;
            box-sizing: border-box;
        }
        button {
            background: #e91e63;
            color: white;
            border: none;
            cursor: pointer;
        }
        hi { color: #e91e63; }
        .result {
            color: #e91e63;
            font-size: 24px;
            font-weight: bold;
            margin-top: 20px;
        }
        .history {
            margin-top: 30px;
            text-align: left;
            font-size: 14px;
            color: #555;
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>💖 Love Calculator 💖</h1>
        <p>Find out your love compatibility!</p>

        <form method="POST">
            <input type="text" name="name1"
                   placeholder="Enter first name" required>

            <input type="text" name="name2"
                   placeholder="Enter second name" required>

            <button type="submit">Calculate Love</button>
        </form>

        {% if result is not none %}
            <div class="result">
                {{ name1 }} + {{ name2 }} = {{ result }}%
            </div>
            <p>That's your love compatibility score! 💘</p>
        {% endif %}

        <div class="history">
            <strong>Recent calculations (saved in Redis):</strong>
            <ul>
                {% for item in history %}
                    <li>{{ item }}</li>
                {% endfor %}
            </ul>
        </div>
    </div>
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def home():
    result = None
    name1 = ""
    name2 = ""

    if request.method == "POST":
        name1 = request.form.get("name1", "").strip()
        name2 = request.form.get("name2", "").strip()

        if name1 and name2:
            result = random.randint(0, 100)
            # Save to Redis (persistent via Docker volume)
            r.lpush("history", f"{name1} + {name2} = {result}%")
            r.ltrim("history", 0, 9)

    history = r.lrange("history", 0, 9)

    return render_template_string(
        HTML,
        result=result,
        name1=name1,
        name2=name2,
        history=history
    )

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
