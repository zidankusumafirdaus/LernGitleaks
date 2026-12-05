"""Konfigurasi aplikasi, dibaca dari environment / file .env.

Catatan lab: .env sengaja ikut ter-commit. Semua nilainya PALSU.
"""
import os

from dotenv import load_dotenv

load_dotenv()


class Config:
    SECRET_KEY = os.getenv("SECRET_KEY", "dev-only")
    ADMIN_USERNAME = os.getenv("ADMIN_USERNAME", "admin")
    ADMIN_PASSWORD = os.getenv("ADMIN_PASSWORD", "admin")
    DATABASE_PATH = os.getenv("DATABASE_PATH", "books.db")


class TestingConfig(Config):
    TESTING = True
