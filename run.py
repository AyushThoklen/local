from app import create_app
from app.extensions import db

app = create_app()

@app.cli.command("init-db")
def init_db():
    db.create_all()
    print("Database tables created.")
