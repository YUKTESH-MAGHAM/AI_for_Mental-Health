from transformers import pipeline

print("Loading model... please wait ⏳")
emotion_analyzer = pipeline("text-classification", 
                            model="bhadresh-savani/bert-base-uncased-emotion")
print("Model loaded successfully ✅\n")

texts = [
    "I feel really happy today!",
    "I'm anxious about my exams.",
    "I’m feeling so lonely and lost.",
    "That was such a wonderful surprise!"
]

for text in texts:
    result = emotion_analyzer(text)
    print(f"\nText: {text}")
    print("Predicted Emotion:", result[0]['label'], "| Confidence:", round(result[0]['score'], 3))

