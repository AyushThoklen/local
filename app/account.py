from flask import Blueprint, request, jsonify
from flask_login import login_required, current_user, logout_user
from .extensions import db

bp = Blueprint("account", __name__)

@bp.delete("/api")
@login_required
def delete_account():
    data = request.get_json(silent=True) or {}
    password = data.get("password") or ""
    confirmation = data.get("confirmation") or ""
    if confirmation != "DELETE":
        return jsonify({"ok": False, "message": "Type DELETE to confirm account removal."}), 400
    if not current_user.check_password(password):
        return jsonify({"ok": False, "message": "Password is incorrect."}), 403
    user = current_user
    logout_user()
    db.session.delete(user)
    db.session.commit()
    return jsonify({"ok": True, "message": "Your Localguessr account has been deleted."})
