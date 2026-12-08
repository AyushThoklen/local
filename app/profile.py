from flask import Blueprint, request, jsonify, render_template
from flask_login import login_required, current_user
from .extensions import db
from .models import User
from .utils import valid_username

bp = Blueprint("profile", __name__)

@bp.get("/")
@login_required
def page():
    return render_template("profile.html", user=current_user)

@bp.route("/api", methods=["GET", "PUT"])
@login_required
def profile_api():
    if request.method == "GET":
        return jsonify({"ok": True, "user": current_user.public_dict()})
    data = request.get_json(silent=True) or {}
    username = (data.get("username", current_user.username) or "").strip()
    if not valid_username(username):
        return jsonify({"ok": False, "message": "Username must be 3–32 letters, numbers or underscores."}), 400
    other = User.query.filter(User.username == username, User.id != current_user.id).first()
    if other:
        return jsonify({"ok": False, "message": "Username is already taken."}), 409
    display_name = (data.get("display_name", current_user.display_name) or "").strip()
    bio = (data.get("bio", current_user.bio) or "").strip()
    avatar_url = (data.get("avatar_url", current_user.avatar_url) or "").strip()
    if len(display_name) > 80 or len(bio) > 300 or len(avatar_url) > 500:
        return jsonify({"ok": False, "message": "One or more profile fields are too long."}), 400
    current_user.username = username
    current_user.display_name = display_name
    current_user.bio = bio
    current_user.avatar_url = avatar_url
    db.session.commit()
    return jsonify({"ok": True, "user": current_user.public_dict()})
