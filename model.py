def predict_hate_speech(text):
    bad_words = ["hate", "kill", "stupid", "idiot"]
    for word in bad_words:
        if word in text.lower():
            return "Hate Speech"
    return "Clean"
