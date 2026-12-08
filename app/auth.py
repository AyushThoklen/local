import secrets
from flask import Blueprint, request, jsonify, render_template, redirect, url_for, flash, current_app
from flask_login import login_user, logout_user, login_required, current_user
from .extensions import db, oauth
from .models import User
from .utils import valid_email, valid_username

bp = Blueprint("auth", __name__)

@bp.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "GET":
        return render_template("register.html")
    data = request.get_json(silent=True) or request.form
    username = (data.get("username") or "").strip()
    email = (data.get("email") or "").strip().lower()
    password = data.get("password") or ""
    display_name = (data.get("display_name") or username).strip()
    errors = {}
    if not valid_username(username):
        errors["username"] = "Use 3–32 letters, numbers or underscores."
    if not valid_email(email):
        errors["email"] = "Enter a valid email address."
    if len(password) < 8:
        errors["password"] = "Password must contain at least 8 characters."
    if User.query.filter_by(username=username).first():
        errors["username"] = "Username is already taken."
    if User.query.filter_by(email=email).first():
        errors["email"] = "Email is already registered."
    if errors:
        return jsonify({"ok": False, "errors": errors}), 400
    user = User(username=username, email=email, display_name=display_name)
    user.set_password(password)
    db.session.add(user)
    db.session.commit()
    login_user(user)
    return jsonify({"ok": True, "message": "Account created.", "user": user.public_dict()}), 201

@bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "GET":
        return render_template("login.html")
    data = request.get_json(silent=True) or request.form
    identity = (data.get("identity") or "").strip().lower()
    password = data.get("password") or ""
    user = User.query.filter((User.email == identity) | (User.username == identity)).first()
    if not user or not user.check_password(password):
        return jsonify({"ok": False, "message": "Invalid username/email or password."}), 401
    login_user(user)
    return jsonify({"ok": True, "user": user.public_dict()})

@bp.post("/logout")
@login_required
def logout():
    logout_user()
    return jsonify({"ok": True, "message": "Logged out."})

@bp.get("/google")
def google_login():
    client = oauth.create_client("google")
    if not client:
        return jsonify({"ok": False, "message": "Google OAuth is not configured. Add credentials to .env."}), 503
    return client.authorize_redirect(url_for("auth.google_callback", _external=True))

@bp.get("/google/callback")
def google_callback():
    client = oauth.create_client("google")
    if not client:
        return jsonify({"ok": False, "message": "Google OAuth is not configured."}), 503
    token = client.authorize_access_token()
    info = token.get("userinfo") or client.userinfo()
    email = (info.get("email") or "").lower()
    if not email:
        return jsonify({"ok": False, "message": "Google did not provide an email address."}), 400
    user = User.query.filter_by(email=email).first()
    if not user:
        base = (info.get("given_name") or email.split("@")[0]).lower()
        username = "".join(c for c in base if c.isalnum() or c == "_")[:24] or "player"
        candidate = username
        while User.query.filter_by(username=candidate).first():
            candidate = f"{username}{secrets.randbelow(9999)}"
        user = User(username=candidate, email=email,
                    display_name=info.get("name") or candidate,
                    oauth_provider="google")
        user.set_password(secrets.token_urlsafe(48))
        db.session.add(user)
        db.session.commit()
    login_user(user)
    return redirect(url_for("main.index"))
