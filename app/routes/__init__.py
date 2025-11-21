from .user_routes import user_bp
from .gis_routes import gis_bp

def register_routes(app):
    app.register_blueprint(user_bp, url_prefix="/api/users")
    app.register_blueprint(gis_bp, url_prefix="/api/locations")
