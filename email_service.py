import random

from flask_mail import Message

from extensions import mail


def generate_otp():

    return str(random.randint(100000, 999999))


def send_otp(receiver_email, otp):

    msg = Message(

        subject="Kode OTP",

        recipients=[receiver_email]

    )

    msg.body = f"""
Halo,

Kode OTP Anda adalah

{otp}

Kode ini berlaku selama proses registrasi.

Jangan berikan kode ini kepada siapa pun.
"""

    mail.send(msg)