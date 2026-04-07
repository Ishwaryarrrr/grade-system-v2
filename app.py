from flask import Flask, request, render_template_string

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>Grade System V2</title>
</head>
<body>
    <h2>Grade System - V2</h2>
    <h3>Enter Marks</h3>

    <form method="post">
        <label>Subject 1 Marks:</label>
        <input type="number" name="sub1" required><br><br>

        <label>Subject 2 Marks:</label>
        <input type="number" name="sub2" required><br><br>

        <label>Subject 3 Marks:</label>
        <input type="number" name="sub3" required><br><br>

        <button type="submit">Calculate</button>
    </form>

    {% if total is not none %}
        <h3>Result</h3>
        <p>Total: {{ total }}</p>
        <p>Average: {{ average }}</p>
    {% endif %}
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def home():
    total = None
    average = None

    if request.method == "POST":
        sub1 = int(request.form["sub1"])
        sub2 = int(request.form["sub2"])
        sub3 = int(request.form["sub3"])

        total = sub1 + sub2 + sub3
        average = total / 3

    return render_template_string(HTML, total=total, average=average)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)