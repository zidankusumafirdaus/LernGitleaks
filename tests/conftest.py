import pytest

from app import create_app
from config import TestingConfig


@pytest.fixture
def app(tmp_path):
    class TestConfig(TestingConfig):
        DATABASE_PATH = str(tmp_path / "test.db")
        SECRET_KEY = "test-secret"
        ADMIN_USERNAME = "admin"
        ADMIN_PASSWORD = "Adm1n-Bukuku-2026!"

    return create_app(TestConfig)


@pytest.fixture
def client(app):
    return app.test_client()
