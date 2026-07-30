from flask import Flask, render_template, request
from googletrans import Translator

app = Flask(__name__)
translator = Translator()

# Create simple bullet summary
def make_summary(text):
    sentences = text.split('.')
    bullets = []

    for s in sentences:
        s = s.strip()
        if s:
            bullets.append(s)

    return bullets[:5]

@app.route('/', methods=['GET', 'POST'])
def home():
    english_summary = []
    native_summary = []

    if request.method == 'POST':
        text = request.form['text']
        language = request.form['language']

        # English bullet summary
        english_summary = make_summary(text)

        # Translate bullet points into selected language
        for point in english_summary:
            translated = translator.translate(point, dest=language)
            native_summary.append(translated.text)

    return render_template(
        'index.html',
        english_summary=english_summary,
        native_summary=native_summary
    )

if __name__ == '__main__':
    app.run(debug=True)