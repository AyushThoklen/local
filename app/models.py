from datetime import datetime, timezone
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash
from .extensions import db

class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(32), unique=True, nullable=False, index=True)
    email = db.Column(db.String(254), unique=True, nullable=False, index=True)
    password_hash = db.Column(db.String(255), nullable=True)
    display_name = db.Column(db.String(80), nullable=False, default="")
    bio = db.Column(db.String(300), nullable=False, default="")
    avatar_url = db.Column(db.String(500), nullable=False, default="")
    oauth_provider = db.Column(db.String(30), nullable=True)
    created_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc), nullable=False)

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return bool(self.password_hash) and check_password_hash(self.password_hash, password)

    def public_dict(self):
        return {
            "id": self.id, "username": self.username, "email": self.email,
            "display_name": self.display_name, "bio": self.bio, "avatar_url": self.avatar_url,
        }
