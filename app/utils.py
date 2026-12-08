import re
from itsdangerous import URLSafeTimedSerializer, BadSignature, SignatureExpired
from flask import current_app

def reset_serializer():
    return URLSafeTimedSerializer(current_app.config["SECRET_KEY"], salt="localguessr-password-reset")

def make_reset_token(user_id):
    return reset_serializer().dumps({"user_id": user_id})

def read_reset_token(token, max_age=1800):
    try:
        data = reset_serializer().loads(token, max_age=max_age)
        return data.get("user_id")
    except (BadSignature, SignatureExpired):
        return None

def valid_email(email):
    return bool(re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email or ""))

def valid_username(username):
    return bool(re.fullmatch(r"[A-Za-z0-9_]{3,32}", username or ""))
