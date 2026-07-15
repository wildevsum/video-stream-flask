-  Video Streaming Website

Website Streaming Video adalah aplikasi web sederhana yang dikembangkan menggunakan Flask sebagai backend dan SQLite sebagai basis data. Aplikasi ini memungkinkan pengguna untuk melakukan registrasi akun dengan verifikasi OTP melalui email, login, mengunggah video, menonton video, serta memberikan komentar pada video.





- Fitur

- Registrasi pengguna
- Verifikasi akun menggunakan OTP melalui email (SMTP)
- Login dan Logout
- Upload video
- Streaming video
- Komentar pada video
- Penyimpanan data menggunakan SQLite
- Tampilan menggunakan Bootstrap 5

---

- Teknologi yang Digunakan

- Python 3.x
- Flask
- Flask-Mail
- SQLite
- Bootstrap 5
- HTML5
- CSS3
---
- Struktur Project

video-streaming/
│
├── app.py
├── auth.py
├── comment.py
├── config.py
├── database.py
├── email_service.py
├── extensions.py
├── video.py
├── requirements.txt
├── database.db
│
├── uploads/
│
├── static/
│   └── style.css
│
└── templates/
    ├── base.html
    ├── index.html
    ├── login.html
    ├── register.html
    ├── verify.html
    ├── upload.html
    └── watch.html
```

---

- Instalasi

Clone repository

```bash
git clone https://github.com/wildevsum/video-stream-flask.git
```

Masuk ke folder project

```bash
cd video-stream-flask
```

Install seluruh dependency

```bash
pip install -r requirements.txt
```

---

- Konfigurasi

Buka file config.py kemudian sesuaikan konfigurasi berikut.

```python
SECRET_KEY = "your_secret_key"

MAIL_SERVER = "smtp.gmail.com"
MAIL_PORT = 587
MAIL_USE_TLS = True

MAIL_USERNAME = "your_email@gmail.com"
MAIL_PASSWORD = "your_app_password"

UPLOAD_FOLDER = "uploads"
```

Gunakan **Google App Password** sebagai `MAIL_PASSWORD`.

---

- Menjalankan Aplikasi

Jalankan aplikasi menggunakan perintah berikut.

```bash
python app.py
```

Kemudian buka browser.

```
http://127.0.0.1:5000
```

---

- Akun Pengguna

Pengguna harus melakukan registrasi terlebih dahulu.

Alur registrasi:

1. Mengisi Username, Email, dan Password.
2. Sistem mengirimkan kode OTP melalui email.
3. Memasukkan kode OTP.
4. Akun berhasil dibuat.
5. Login ke aplikasi.

---
