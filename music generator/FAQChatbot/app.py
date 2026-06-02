from flask import Flask, render_template, request
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

app = Flask(__name__)

faq = pd.read_csv("faq.csv")

vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(faq["question"])

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    user_question = request.form["question"]

    query_vector = vectorizer.transform([user_question])

    similarity = cosine_similarity(query_vector, X)

    best_match = similarity.argmax()

    score = similarity.max()

    if score < 0.3:
        answer = "Sorry, I don't know the answer."
    else:
        answer = faq.iloc[best_match]["answer"]

    return f"""
    <h2>Your Question:</h2>
    <p>{user_question}</p>

    <h2>Bot Answer:</h2>
    <p>{answer}</p>

    <br>
    <a href="/">Ask Another Question</a>
    """

if __name__ == "__main__":
    app.run(debug=True)