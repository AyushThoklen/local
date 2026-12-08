from flask import Blueprint, request, jsonify, render_template, current_app
from .extensions import db
from .models import User
from .utils import valid_email, make_reset_token, read_reset_token

bp = Blueprint("password", __name__)

@bp.get("/forgot")
def forgot_page():
    return render_template("forgot_password.html")

@bp.post("/forgot")
def forgot():
    data = request.get_json(silent=True) or request.form
    email = (data.get("email") or "").strip().lower()
    if not valid_email(email):
        return jsonify({"ok": False, "message": "Enter a valid email address."}), 400
    user = User.query.filter_by(email=email).first()
    # Avoid revealing whether an account exists. Token is returned only for local development.
    response = {"ok": True, "message": "If the account exists, recovery instructions will be sent."}
    if user and current_app.config.get("TESTING"):
        response["development_token"] = make_reset_token(user.id)
    elif user and current_app.config.get("EXPOSE_RESET_TOKEN", False):
        response["development_token"] = make_reset_token(user.id)
    return jsonify(response)

@bp.route("/reset/<token>", methods=["GET", "POST"])
def reset(token):
    user_id = read_reset_token(token)
    user = db.session.get(User, user_id) if user_id else None
    if not user:
        return jsonify({"ok": False, "message": "Reset link is invalid or expired."}), 400
    if request.method == "GET":
        return render_template("reset_password.html", token=token)
    data = request.get_json(silent=True) or request.form
    password = data.get("password") or ""
    if len(password) < 8:
        return jsonify({"ok": False, "message": "Password must contain at least 8 characters."}), 400
    user.set_password(password)
    db.session.commit()
    return jsonify({"ok": True, "message": "Password updated. You can now log in."})
