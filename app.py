
from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")


@app.route("/assessment", methods=["POST"])
def assessment():

    age = request.form.get("age")
    sex = request.form.get("sex")
    bp = request.form.get("bp")
    cholesterol = request.form.get("cholesterol")
    heart_rate = request.form.get("heart_rate")
    activity = request.form.get("activity")

    return render_template(
        "result.html",
        age=age,
        sex=sex,
        bp=bp,
        cholesterol=cholesterol,
        heart_rate=heart_rate,
        activity=activity
    )


if __name__ == "__main__":
    app.run(debug=True)

from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")


@app.route("/assessment", methods=["POST"])
def assessment():

    age = request.form.get("age")
    sex = request.form.get("sex")
    bp = request.form.get("bp")
    cholesterol = request.form.get("cholesterol")
    heart_rate = request.form.get("heart_rate")
    activity = request.form.get("activity")

    return render_template(
        "result.html",
        age=age,
        sex=sex,
        bp=bp,
        cholesterol=cholesterol,
        heart_rate=heart_rate,
        activity=activity
    )


if __name__ == "__main__":
    app.run(debug=True)
