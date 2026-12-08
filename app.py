from flask import Flask, render_template, request, redirect, url_for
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
    with Session(engine) as session:
        all_trips = session.query(Trip).all()

    return render_template("trips.html", trips= all_trips)

@app.route("/add-trip", methods=["GET", "POST"])
def add_trip():
    if request.method == "POST":
        destination = request.form.get("destination")
        departure_date = request.form.get("departure_date")
        return_date = request.form.get("return_date")
        travel_status = request.form.get("travel_status")

        departure_date = date.fromisoformat(departure_date)
        return_date = date.fromisoformat(return_date)

        new_trip = Trip(
            destination=destination,
            departure_date=departure_date,
            return_date=return_date,
            travel_status=travel_status
            )

        with Session(engine) as session:
          session.add(new_trip)
          session.commit()


        return redirect(url_for("trips"))

    return render_template("add_trip.html")


if __name__ == "__main__":
    app.run(debug=True)