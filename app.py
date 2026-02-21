from flask import Flask #creates web server
from flask_cors import CORS #react - flask communication 

# Import Blueprints
from routes.user_routes import user_bp #route seperation
from routes.scholarship_routes import scholarship_bp #route seperation
from routes.eligibility_routes import eligibility_bp #route seperation

def create_app():
    app = Flask(__name__)
    CORS(app, origins=["http://localhost:3000"])
    app.secret_key = "super-secret-key"

    @app.route("/")
    def home():
        return {
    "status": "success",
    "message": "Integration remains"
}
        
    #keeps routes orgamnised , REST API STYLE
    app.register_blueprint(user_bp, url_prefix="/api/users") #handles users
    app.register_blueprint(scholarship_bp, url_prefix="/api/scholarships") #handles scholarships
    app.register_blueprint(eligibility_bp, url_prefix="/api/eligibility") #handles eligibility 

    return app



app = create_app()

if __name__ == "__main__":
    app.run(debug=True, port=5000)
