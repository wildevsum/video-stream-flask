import os

class Config:

    SECRET_KEY = "kampus123"

    DATABASE = "database.db"

    UPLOAD_FOLDER = "uploads"

    MAX_CONTENT_LENGTH = 500 * 1024 * 1024

    ALLOWED_EXTENSIONS = {
        "mp4",
        "mov",
        "avi",
        "mkv"
    }

    MAIL_SERVER = "smtp.gmail.com"

    MAIL_PORT = 587

    MAIL_USE_TLS = True

    MAIL_USE_SSL = False

    MAIL_USERNAME = "williamdevonsumitro@gmail.com"

    MAIL_PASSWORD = "yyks isrs adrx ykaa"

    MAIL_DEFAULT_SENDER = MAIL_USERNAME