from flask import Blueprint, request, jsonify
from app import db
from models.location import Location

location_bp = Blueprint('location_bp', __name__)

@location_bp.get("/api/locations")
def get_locations():
    locations = Location.query.order_by(Location.created_at.desc()).all()
    return jsonify([{
        "id": loc.id,
        "name": loc.name,
        "description": loc.description,
        "latitude": loc.latitude,
        "longitude": loc.longitude
    } for loc in locations])

@location_bp.post("/api/locations")
def create_location():
    data = request.json
    loc = Location(
        name=data["name"],
        description=data.get("description"),
        latitude=data["latitude"],
        longitude=data["longitude"]
    )
    db.session.add(loc)
    db.session.commit()
    return jsonify({"message": "Location created"})
