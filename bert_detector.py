from transformers import pipeline

# Load AI model
classifier = pipeline(
    "text-classification",
    model="jy46604790/Fake-News-Bert-Detect"
)

print("AI Fake News Detector Ready!")

while True:

    news = input("\nEnter News Text: ")

    result = classifier(news)

    label = result[0]['label']
    score = result[0]['score'] * 100

    # Convert labels
    if label == "LABEL_0":
        final_result = "FAKE NEWS"
    else:
        final_result = "REAL NEWS"

    print("\nPrediction:", final_result)
    print(f"Confidence: {score:.2f}%")