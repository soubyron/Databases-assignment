from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "My Task Manager is running!"

@app.route("/")
def about():
    return "This is my task manager application"

@app.route("/about")
def contact():
    return "this is the contact page"