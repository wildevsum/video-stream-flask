from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from werkzeug.security import generate_password_hash, check_password_hash
from database import get_db
from email_service import generate_otp, send_otp

auth_bp = Blueprint("auth", __name__)


# ==========================
# REGISTER
# ==========================
@auth_bp.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        username = request.form["username"].strip()
        email = request.form["email"].strip()
        password = request.form["password"]

        if username == "" or email == "" or password == "":
            flash("Semua data wajib diisi.", "danger")
            return redirect(url_for("auth.register"))

        conn = get_db()
        cur = conn.cursor()

        # Cek username
        cur.execute(
            "SELECT id FROM users WHERE username=?",
            (username,)
        )

        if cur.fetchone():
            conn.close()
            flash("Username sudah digunakan.", "warning")
            return redirect(url_for("auth.register"))

        # Cek email
        cur.execute(
            "SELECT id FROM users WHERE email=?",
            (email,)
        )

        if cur.fetchone():
            conn.close()
            flash("Email sudah terdaftar.", "warning")
            return redirect(url_for("auth.register"))

        conn.close()

        password_hash = generate_password_hash(password)

        otp = generate_otp()

        # Simpan sementara di session
        session["register_data"] = {
            "username": username,
            "email": email,
            "password": password_hash,
            "otp": otp
        }

        # Kirim OTP ke email
        send_otp(email, otp)

        flash("Kode OTP telah dikirim ke email Anda.", "success")

        return redirect(url_for("auth.verify"))

    return render_template("register.html")

# ==========================
# VERIFY OTP
# ==========================
@auth_bp.route("/verify", methods=["GET", "POST"])
def verify():

    if "register_data" not in session:
        return redirect(url_for("auth.register"))

    if request.method == "POST":

        otp_input = request.form["otp"].strip()

        data = session["register_data"]

        if otp_input == data["otp"]:

            conn = get_db()
            cur = conn.cursor()

            cur.execute(
                """
                INSERT INTO users(
                    username,
                    email,
                    password,
                    verified
                )
                VALUES(?,?,?,?)
                """,
                (
                    data["username"],
                    data["email"],
                    data["password"],
                    1
                )
            )

            conn.commit()
            conn.close()

            session.pop("register_data", None)

            flash("Registrasi berhasil. Silakan login.", "success")

            return redirect(url_for("auth.login"))

        flash("Kode OTP salah.", "danger")

    return render_template("verify.html")

# ==========================
# LOGIN
# ==========================
@auth_bp.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email = request.form["email"].strip()
        password = request.form["password"]

        conn = get_db()
        cur = conn.cursor()

        cur.execute(
            "SELECT * FROM users WHERE email=? AND verified=1",
            (email,)
        )

        user = cur.fetchone()

        conn.close()

        if user:

            if check_password_hash(user["password"], password):

                session["user_id"] = user["id"]
                session["username"] = user["username"]

                flash("Login berhasil.", "success")

                return redirect(url_for("video.home"))

        flash("Email atau password salah.", "danger")

    return render_template("login.html")


# ==========================
# LOGOUT
# ==========================
@auth_bp.route("/logout")
def logout():

    session.clear()

    flash("Berhasil logout.", "info")

    return redirect(url_for("auth.login"))

# ==========================
# RESEND OTP
# ==========================
@auth_bp.route("/resend_otp")
def resend_otp():

    if "register_data" not in session:

        flash("Silakan lakukan registrasi terlebih dahulu.", "warning")

        return redirect(url_for("auth.register"))

    data = session["register_data"]

    otp = generate_otp()

    data["otp"] = otp

    session["register_data"] = data

    send_otp(data["email"], otp)

    flash("Kode OTP baru telah dikirim.", "success")

    return redirect(url_for("auth.verify"))