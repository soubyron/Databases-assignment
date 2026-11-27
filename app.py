from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html", username="Ariello")

@app.route("/about")
def about():
    return render_template("about.html", username="Ariello")

@app.route("/contact")
def contact():
    return "this is the contact page"

@app.route("/trips")
def trips():
    return render_template("trips.html")