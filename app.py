from flask import Flask, render_template, request
from deep_translator import GoogleTranslator

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    translated_text = ""

    if request.method == "POST":
        text = request.form["text"]
        source = request.form["source"]
        target = request.form["target"]

        try:
            translated_text = GoogleTranslator(
                source=source,
                target=target
            ).translate(text)
        except Exception:
            translated_text = "Translation failed. Please check the language codes."

    return render_template("index.html", translated_text=translated_text)

if __name__ == "__main__":
    app.run(debug=True)