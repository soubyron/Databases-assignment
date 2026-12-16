from flask import Flask, render_template, request, redirect, url_for
from sqlalchemy import create_engine
from sqlalchemy.orm import Session
from models import Base, Trip, ChecklistItem
import os
from dotenv import load_dotenv
from datetime import date
import requests

app = Flask(__name__)

load_dotenv()
unsplash_key = os.getenv("UNSPLASH_ACCESS_KEY")

connection_string = os.getenv("DATABASE_URL")
engine = create_engine(connection_string, echo=True)
Base.metadata.create_all(engine)


with engine.connect() as connection:
    print("Connected to PostgreSQL successfully!")

app.config["SQLALCHEMY_DATABASE_URI"] = os.getenv("DATABASE_URL")

def get_destination_image(destination):
    url = "https://api.unsplash.com/search/photos"

    params = {
        "query": destination + " travel",
        "client_id": unsplash_key,
        "per_page": 1,
        "orientation": "landscape"
    }

    try:
        response = requests.get(url, params=params, timeout=10)

        if response.status_code == 200:
            data = response.json()

            if data["results"]:
                photo = data["results"][0]

                return {
                    "image_url": photo["urls"]["regular"],
                    "photographer": photo["user"]["name"],
                    "photographer_url": photo["user"]["links"]["html"]
                }

    except requests.exceptions.RequestException:
        return None

    return None


@app.route("/")
def home():
    return render_template("index.html", username="Traveller")

@app.route("/about")
def about():
    return render_template("about.html", username="Ariello")

@app.route("/trips")
def trips():
    with Session(engine) as session:
        all_trips = session.query(Trip).all()

    return render_template("trips.html", trips= all_trips)


@app.route("/trips/<int:trip_id>", methods= ["GET", "POST"])
def trip_details(trip_id):
    with Session(engine) as session:
        trip = session.get(Trip, trip_id)

        if trip is None:
          return "Trip cannot be found", 404

        if request.method == "POST":
           item_name = request.form.get("item_name", "").strip()

           if not item_name:
            return "Checklist item cannot be empty", 400

           new_item = ChecklistItem(item_name=item_name)

           trip.checklist_items.append(new_item)

           session.commit()

           return redirect(url_for("trip_details", trip_id=trip_id))

        return render_template("trip_details.html", trip=trip)

@app.route("/checklist/<int:item_id>/complete", methods=["POST"])
def complete_item(item_id):
    with Session(engine) as session:
        item = session.get(ChecklistItem, item_id)

        if item is None:
            return "Checklist item not found", 404

        item.completed = True
        trip_id = item.trip_id

        session.commit()

    return redirect(url_for("trip_details", trip_id=trip_id))


@app.route("/checklist/<int:item_id>/delete", methods=["POST"])
def delete_item(item_id):
    with Session(engine) as session:
        item = session.get(ChecklistItem, item_id)

        if item is None:
            return "Checklist item not found", 404

        trip_id = item.trip_id

        session.delete(item)
        session.commit()

    return redirect(url_for("trip_details", trip_id=trip_id))


@app.route("/trips/<int:trip_id>/edit", methods=["GET", "POST"])
def edit_trip(trip_id):
    with Session(engine) as session:
        trip = session.get(Trip, trip_id)

        if not trip:
            return "Trip not found", 404

        if request.method == "POST":
            destination = request.form.get("destination")

            if trip.destination != destination or not trip.image_url:
                image_data = get_destination_image(destination)

                trip.image_url = image_data["image_url"] if image_data else None
                trip.photographer = image_data["photographer"] if image_data else None
                trip.photographer_url = image_data["photographer_url"] if image_data else None

            trip.destination = destination
            trip.departure_date = date.fromisoformat(request.form.get("departure_date"))
            trip.return_date = date.fromisoformat(request.form.get("return_date"))
            trip.travel_status = request.form.get("travel_status")

            session.commit()

            return redirect(url_for("trip_details", trip_id=trip.id))

        return render_template("edit_trip.html", trip=trip)

@app.route("/trips/<int:trip_id>/delete", methods=["POST"])
def delete_trip(trip_id):
    with Session(engine) as session:
        trip = session.get(Trip, trip_id)

        if trip is None:
            return "Trip not found", 404

        for item in trip.checklist_items:
            session.delete(item)

        session.delete(trip)
        session.commit()

    return redirect(url_for("trips"))



@app.route("/add-trip", methods=["GET", "POST"])
def add_trip():
    if request.method == "POST":
        destination = request.form.get("destination", "").strip()

        if not destination:
         error = "Destination cannot be empty."
         return render_template("add_trip.html", error=error)

        departure_date = request.form.get("departure_date")
        return_date = request.form.get("return_date")
        travel_status = request.form.get("travel_status")

        departure_date = date.fromisoformat(departure_date)
        return_date = date.fromisoformat(return_date)

        if return_date < departure_date:
          error = "Return must be after departure date."
          return render_template("add_trip.html", error=error)


        image_data = get_destination_image(destination)
        new_trip = Trip(
            destination=destination,
            departure_date=departure_date,
            return_date=return_date,
            travel_status=travel_status,
            image_url=image_data["image_url"] if image_data else None,
            photographer=image_data["photographer"] if image_data else None,
            photographer_url=image_data["photographer_url"] if image_data else None
            )

        with Session(engine) as session:
          session.add(new_trip)
          session.commit()


        return redirect(url_for("trips"))

    return render_template("add_trip.html")


if __name__ == "__main__":
    app.run(debug=True, port= 5001)