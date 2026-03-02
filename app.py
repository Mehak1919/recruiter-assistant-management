from flask import Flask
from flask_jwt_extended import JWTManager
from config.db import init_db, db
from controller.user_controller import user_bp, signup, login

app = Flask(__name__)

init_db(app)

app.config["JWT_SECRET_KEY"] = "mysecretkey"

jwt = JWTManager(app)

app.register_blueprint(user_bp)

app.add_url_rule("/signup", view_func=signup, methods=["POST"])

app.add_url_rule("/login", view_func=login, methods=["POST"])



with app.app_context():
    db.create_all()


if __name__ == "__main__":
    app.run(debug=True)