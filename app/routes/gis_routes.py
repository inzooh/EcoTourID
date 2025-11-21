from flask import Blueprint, jsonify, request, abort
from app.models.location_model import Location
from app.extensions import db

gis_bp = Blueprint("gis", __name__)

# CREATE location
@gis_bp.route("/", methods=["POST"])
def create_location():
    data = request.get_json() or {}
    name = data.get("name")
    latitude = data.get("latitude")
    longitude = data.get("longitude")
    description = data.get("description", "")

    if not name or latitude is None or longitude is None:
        return jsonify({"error": "name, latitude and longitude are required"}), 400

    try:
        lat = float(latitude)
        lng = float(longitude)
    except ValueError:
        return jsonify({"error": "latitude and longitude must be numeric"}), 400

    loc = Location(name=name, description=description, latitude=lat, longitude=lng)
    db.session.add(loc)
    db.session.commit()

    return jsonify({"message": "Location created", "data": loc.to_dict()}), 201


# READ all locations (list)
@gis_bp.route("/", methods=["GET"])
def get_locations():
    locations = Location.query.order_by(Location.id.desc()).all()
    return jsonify([l.to_dict() for l in locations]), 200


# READ single location
@gis_bp.route("/<int:loc_id>", methods=["GET"])
def get_location(loc_id):
    loc = Location.query.get_or_404(loc_id)
    return jsonify(loc.to_dict()), 200


# UPDATE location
@gis_bp.route("/<int:loc_id>", methods=["PUT"])
def update_location(loc_id):
    loc = Location.query.get_or_404(loc_id)
    data = request.get_json() or {}

    name = data.get("name", loc.name)
    latitude = data.get("latitude", loc.latitude)
    longitude = data.get("longitude", loc.longitude)
    description = data.get("description", loc.description)

    try:
        lat = float(latitude)
        lng = float(longitude)
    except ValueError:
        return jsonify({"error": "latitude and longitude must be numeric"}), 400

    loc.name = name
    loc.latitude = lat
    loc.longitude = lng
    loc.description = description

    db.session.commit()
    return jsonify({"message": "Location updated", "data": loc.to_dict()}), 200


# DELETE location
@gis_bp.route("/<int:loc_id>", methods=["DELETE"])
def delete_location(loc_id):
    loc = Location.query.get_or_404(loc_id)
    db.session.delete(loc)
    db.session.commit()
    return jsonify({"message": "Location deleted"}), 200


# GEOJSON endpoint (FeatureCollection)
@gis_bp.route("/geojson", methods=["GET"])
def locations_geojson():
    locations = Location.query.all()
    features = [l.to_geojson_feature() for l in locations]
    feature_collection = {
        "type": "FeatureCollection",
        "features": features
    }
    return jsonify(feature_collection), 200
