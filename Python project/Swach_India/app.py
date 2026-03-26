from flask import Flask
from config import Config
from models import db
from routes import main
import os


app = Flask(__name__)

app.config["SECRET_KEY"] = "secret123"
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///database.db"
app.config["UPLOAD_FOLDER"] = "uploads"
app.config.from_object(Config)


db.init_app(app)

app.register_blueprint(main)


if __name__ == "__main__":

    with app.app_context():
        db.create_all()

    if not os.path.exists("uploads"):
        os.makedirs("uploads")

    app.run(debug=True, port = 5003)