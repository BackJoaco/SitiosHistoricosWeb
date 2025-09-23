from flask import Flask
from flask import render_template
from src.web.controllers.users import bp as users_bp

def create_app(env= "development", static_folder="../../static"):
    app = Flask(__name__, static_folder=static_folder)
    
    @app.route('/')
    def home():
        return render_template('home.html')
    
    @app.errorhandler(404)
    def not_found(error):
        return render_template("error.html", error_code=404, message="Página no encontrada"), 404

    @app.errorhandler(401)
    def unauthorized(error):
        return render_template("error.html", error_code=401, message="No autorizado"), 401

    @app.errorhandler(500)
    def internal_error(error):
        return render_template("error.html", error_code=500, message="Error interno del servidor"), 500

    # Register BLueprint
    app.register_blueprint(users_bp)

    return app 