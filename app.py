from flask import Flask, render_template
from sqlalchemy import create_engine
from sqlalchemy.orm import Session
from models import Base, Trip, ChecklistItem
import os
from dotenv import load_dotenv
from datetime import date

app = Flask(__name__)

load_dotenv()

connection_string = os.getenv("DATABASE_URL")
engine = create_engine(connection_string, echo=True)
Base.metadata.create_all(engine)


with engine.connect() as connection:
    print("Connected to PostgreSQL successfully!")

app.config["SQLALCHEMY_DATABASE_URI"] = os.getenv("DATABASE_URL")

@app.route("/")
def home():
    return render_template("index.html", username="Ariello")

@app.route("/about")
def about():
    return render_template("about.html", username="Ariello")

@app.route("/trips")
def trips():
    return render_template("trips.html")


if __name__ == "__main__":
    app.run(debug=True)