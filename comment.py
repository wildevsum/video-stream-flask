from flask import (
    Blueprint,
    request,
    redirect,
    url_for,
    flash,
    session
)

from database import get_db

comment_bp = Blueprint("comment", __name__)


# ==========================
# TAMBAH KOMENTAR
# ==========================
@comment_bp.route("/comment/<int:video_id>", methods=["POST"])
def add_comment(video_id):

    if "user_id" not in session:
        flash("Silakan login terlebih dahulu.", "warning")
        return redirect(url_for("auth.login"))

    comment = request.form.get("comment", "").strip()

    if comment == "":
        flash("Komentar tidak boleh kosong.", "danger")
        return redirect(url_for("video.watch", video_id=video_id))

    conn = get_db()
    cur = conn.cursor()

    # Pastikan video ada
    cur.execute(
        "SELECT id FROM videos WHERE id=?",
        (video_id,)
    )

    if cur.fetchone() is None:
        conn.close()
        flash("Video tidak ditemukan.", "danger")
        return redirect(url_for("video.home"))

    cur.execute(
        """
        INSERT INTO comments(
            video_id,
            user_id,
            comment
        )
        VALUES(?,?,?)
        """,
        (
            video_id,
            session["user_id"],
            comment
        )
    )

    conn.commit()
    conn.close()

    flash("Komentar berhasil ditambahkan.", "success")

    return redirect(url_for("video.watch", video_id=video_id))