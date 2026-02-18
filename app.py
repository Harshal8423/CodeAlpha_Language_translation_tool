from flask import Flask, render_template, request
from utils.translator import translate_text
from gtts import gTTS
import os

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    translated_text = ""
    if request.method == "POST":
        text = request.form["text"]
        src = request.form["source"]
        tgt = request.form["target"]

        translated_text = translate_text(text, src, tgt)

        # Optional Text to Speech
        if translated_text:
            tts = gTTS(translated_text)
            tts.save("static/output.mp3")

    return render_template("index.html", translated=translated_text)

if __name__ == "__main__":
    app.run(debug=True)