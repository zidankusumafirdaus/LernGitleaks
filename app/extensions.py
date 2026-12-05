"""Lifecycle koneksi SQLite (satu-satunya tempat akses koneksi)."""
import sqlite3

from flask import current_app, g


def get_db():
    if "db" not in g:
        g.db = sqlite3.connect(current_app.config["DATABASE_PATH"])
        g.db.row_factory = sqlite3.Row
    return g.db


def close_db(_exc=None):
    db = g.pop("db", None)
    if db is not None:
        db.close()


def init_db(path):
    db = sqlite3.connect(path)
    db.execute(
        """CREATE TABLE IF NOT EXISTS books (
               id INTEGER PRIMARY KEY AUTOINCREMENT,
               title TEXT NOT NULL,
               author TEXT NOT NULL,
               year INTEGER,
               isbn TEXT
           )"""
    )
    db.commit()
    db.close()


def init_app(app):
    app.teardown_appcontext(close_db)
    init_db(app.config["DATABASE_PATH"])
