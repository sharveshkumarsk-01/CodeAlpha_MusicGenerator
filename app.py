from flask import Flask, render_template, send_file
from music_generator import generate_music

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/generate")
def generate():
    generate_music()
    return send_file("generated_music.mid", as_attachment=True)

if __name__ == "__main__":
    app.run(debug=True)