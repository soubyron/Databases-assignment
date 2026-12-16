from sqlalchemy.orm import declarative_base, relationship
from sqlalchemy import Column, Integer, String, Date, Boolean, ForeignKey

Base = declarative_base()

class Trip(Base):
    __tablename__ = "trips"

    id = Column(Integer, primary_key=True)
    destination = Column(String(100), nullable=False)
    departure_date = Column(Date, nullable=False)
    return_date = Column(Date, nullable=False)
    travel_status = Column(String(20), nullable=False)

    image_url = Column(String(1000), nullable=True)
    photographer = Column(String(200), nullable=True)
    photographer_url = Column(String(500), nullable=True)

    checklist_items = relationship("ChecklistItem", back_populates="trip")

    def __repr__(self) -> str:
          return f"<Trip id={self.id} destination={self.destination!r}>"


class ChecklistItem(Base):
    __tablename__ = "checklist_items"

    id = Column(Integer, primary_key=True)
    item_name = Column(String(100), nullable=False)
    completed = Column(Boolean, default=False, nullable=False)
    trip_id = Column(Integer, ForeignKey("trips.id"), nullable=False)

    trip = relationship("Trip", back_populates="checklist_items")

    def __repr__(self) -> str:
      return f"<ChecklistItem id={self.id} item_name={self.item_name!r}>"