from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "Welcome to my first Flask website!"

@app.route("/about")
def about():
    return "This website was built using Python Flask."

if __name__ == "__main__":
    app.run(debug=True)
