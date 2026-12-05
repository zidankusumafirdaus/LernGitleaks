"""Entry point: python server.py  (atau gunicorn server:app)."""
from app import create_app

app = create_app()

if __name__ == "__main__":
    app.run(debug=True)
