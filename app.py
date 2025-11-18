from flask import Flask, render_template


app = Flask(__name__)

@app.route("/")
def index():
    flashcard_data = {
        'question': 'What is the capital of France?',
        'answer': 'Paris'
    }
    return render_template("index.html", card=flashcard_data)

@app.route("/login/", methods=[ "GET"])
def login():
    return render_template("login.html")

if __name__ == '__main__':
   app.run(debug=True, host='0.0.0.0', port=5000)