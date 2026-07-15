from flask import Flask
from config import Config
from auth import auth_bp
from video import video_bp
from comment import comment_bp
from database import init_db
from extensions import mail

app = Flask(__name__)

# Memuat semua konfigurasi dari config.py
app.config.from_object(Config)
mail.init_app(app)

# Secret Key
app.secret_key = app.config["SECRET_KEY"]

# Membuat database
init_db()

# Register Blueprint
app.register_blueprint(auth_bp)
app.register_blueprint(video_bp)
app.register_blueprint(comment_bp)

if __name__ == "__main__":
    app.run(debug=True)