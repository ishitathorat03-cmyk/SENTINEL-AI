from flask import Flask, render_template, request
from analyzer import analyze_claim

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/analyze", methods=["POST"])
def analyze():
    claim = request.form.get("claim", "")
    result = analyze_claim(claim)
    return render_template("index.html", result=result)


if __name__ == "__main__":
    app.run(debug=True)