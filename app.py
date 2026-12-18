
from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    question = ""
    if request.method == "POST":
        question = request.form.get("question", "")
    return render_template("index.html", question=question)

@app.route("/about")
def about():
    return "<h1>College FAQ Helper</h1><p>kanika.</p>"

@app.route("/contact")
def contact():
    return "<h1>College FAQ Helper</h1><p>Receptionist name: John Doe, Mobile no: 123-456-7890.</p>"

if __name__ == "__main__":
    app.run(debug=True)
