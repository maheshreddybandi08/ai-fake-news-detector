from flask import Flask, render_template, request
from transformers import pipeline

app = Flask(__name__)

# Load BERT fake news model
classifier = pipeline(
    "text-classification",
    model="jy46604790/Fake-News-Bert-Detect"
)

@app.route("/", methods=["GET", "POST"])
def home():

    prediction = ""
    confidence = ""

    if request.method == "POST":

        news = request.form["news"]

        # AI prediction
        result = classifier(news)

        label = result[0]["label"]
        score = result[0]["score"] * 100

        # Convert labels
        if label == "LABEL_0":
            prediction = "FAKE NEWS"
        else:
            prediction = "REAL NEWS"

        confidence = f"{score:.2f}%"

    return render_template(
        "index.html",
        prediction=prediction,
        confidence=confidence
    )

if __name__ == "__main__":
    app.run(debug=True)