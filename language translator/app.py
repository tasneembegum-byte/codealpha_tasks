from flask import Flask, render_template, request
from deep_translator import GoogleTranslator

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/translate", methods=["POST"])
def translate():
    text = request.form["text"]

    translated = GoogleTranslator(
        source="auto",
        target="hi"
    ).translate(text)

    return f"""
    <h2>Original Text:</h2>
    <p>{text}</p>

    <h2>Translated Text:</h2>
    <p>{translated}</p>

    <br>
    <a href="/">Go Back</a>
    """

if __name__ == "__main__":
    app.run(debug=True)