from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class Trip(db.Model):
    id = db.Column(db.Integer, primary_key= True)
    destination = db.Column(db.String(100), nullable= False)
    departure_date = db.Column(db.Date, nullable= False)
    return_date = db.Column(db.Date, nullable= False)
    travel_status = db.Column(db.String(20), nullable= False)
    checklist_items = db.relationship("ChecklistItem", backref="trip", lazy=True)


class ChecklistItem(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    item_name = db.Column(db.String(100), nullable= False)
    completed = db.Column(db.Boolean, default= False, nullable= False)
    trip_id = db.Column(db.Integer, db.ForeignKey("trip.id"), nullable= False)