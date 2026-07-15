import os
from uuid import uuid4
from flask import abort

from flask import (
    Blueprint,
    render_template,
    request,
    redirect,
    url_for,
    flash,
    session,
    current_app,
    send_from_directory
)

from werkzeug.utils import secure_filename

from database import get_db

video_bp = Blueprint("video", __name__)


# ==========================
# CEK EXTENSION
# ==========================
def allowed_file(filename):

    return (
        "." in filename and
        filename.rsplit(".", 1)[1].lower() in current_app.config["ALLOWED_EXTENSIONS"]
    )


# ==========================
# HOME
# ==========================
@video_bp.route("/")
def home():

    conn = get_db()
    cur = conn.cursor()

    cur.execute("""

        SELECT videos.*,
               users.username

        FROM videos

        JOIN users
        ON videos.uploader = users.id

        ORDER BY videos.id DESC

    """)

    videos = cur.fetchall()

    conn.close()

    return render_template(
        "index.html",
        videos=videos
    )


# ==========================
# UPLOAD VIDEO
# ==========================
@video_bp.route("/upload", methods=["GET", "POST"])
def upload():

    if "user_id" not in session:
        flash("Silakan login terlebih dahulu.", "warning")
        return redirect(url_for("auth.login"))

    if request.method == "POST":

        title = request.form["title"]

        if title.strip() == "":
            flash("Judul video wajib diisi.", "danger")
            return redirect(url_for("video.upload"))

        if "video" not in request.files:
            flash("Pilih file video.", "danger")
            return redirect(url_for("video.upload"))

        file = request.files["video"]
        
        if file is None:
            flash("Pilih file video.", "danger")
            return redirect(url_for("video.upload"))

        if file.filename == "":
            flash("Pilih file video.", "danger")
            return redirect(url_for("video.upload"))

        if not allowed_file(file.filename):
            flash("Format video tidak didukung.", "danger")
            return redirect(url_for("video.upload"))

        filename = secure_filename(file.filename)

        ext = filename.rsplit(".", 1)[1]

        new_filename = f"{uuid4().hex}.{ext}"

        upload_folder = current_app.config["UPLOAD_FOLDER"]

        os.makedirs(upload_folder, exist_ok=True)

        file.save(
            os.path.join(upload_folder, new_filename)
        )

        conn = get_db()
        cur = conn.cursor()

        cur.execute("""

            INSERT INTO videos(
                title,
                filename,
                uploader
            )

            VALUES(?,?,?)

        """, (

            title,
            new_filename,
            session["user_id"]

        ))

        conn.commit()
        conn.close()

        flash("Video berhasil diupload.", "success")

        return redirect(url_for("video.home"))

    return render_template("upload.html")


# ==========================
# WATCH VIDEO
# ==========================
@video_bp.route("/watch/<int:video_id>")
def watch(video_id):

    conn = get_db()
    cur = conn.cursor()

    cur.execute("""

        SELECT videos.*,
               users.username

        FROM videos

        JOIN users
        ON users.id = videos.uploader

        WHERE videos.id = ?

    """, (

        video_id,

    ))

    video = cur.fetchone()

    if video is None:

        conn.close()

        flash("Video tidak ditemukan.", "danger")

        return redirect(url_for("video.home"))

    cur.execute("""

        SELECT comments.*,
               users.username

        FROM comments

        JOIN users
        ON comments.user_id = users.id

        WHERE comments.video_id = ?

        ORDER BY comments.id DESC

    """, (

        video_id,

    ))

    comments = cur.fetchall()

    conn.close()

    return render_template(

        "watch.html",

        video=video,

        comments=comments

    )


# STREAM VIDEO
@video_bp.route("/video/<path:filename>")
def stream_video(filename):

    upload_folder = current_app.config["UPLOAD_FOLDER"]

    file_path = os.path.join(upload_folder, filename)

    if not os.path.exists(file_path):
        abort(404)

    return send_from_directory(
        upload_folder,
        filename,
        as_attachment=False
    )