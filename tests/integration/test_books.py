import pytest

pytestmark = pytest.mark.integration

ADMIN = {"username": "admin", "password": "Adm1n-Bukuku-2026!"}


def test_index_ok(client):
    resp = client.get("/")
    assert resp.status_code == 200


def test_create_requires_login(client):
    resp = client.get("/books/new")
    assert resp.status_code == 302
    assert "/login" in resp.headers["Location"]


def test_login_success(client):
    resp = client.post("/login", data=ADMIN, follow_redirects=True)
    assert resp.status_code == 200
    assert "Login berhasil" in resp.get_data(as_text=True)


def test_create_rejects_empty_title(client):
    client.post("/login", data=ADMIN)
    resp = client.post("/books/new", data={"title": "", "author": ""})
    assert "wajib diisi" in resp.get_data(as_text=True)
    assert "Belum ada buku" in client.get("/").get_data(as_text=True)


def test_full_crud_flow(client):
    client.post("/login", data=ADMIN)

    client.post(
        "/books/new",
        data={"title": "Buku A", "author": "Penulis", "year": "2020", "isbn": "123"},
    )
    assert "Buku A" in client.get("/").get_data(as_text=True)

    client.post(
        "/books/1/edit",
        data={"title": "Buku B", "author": "Penulis", "year": "2021", "isbn": ""},
    )
    body = client.get("/").get_data(as_text=True)
    assert "Buku B" in body and "Buku A" not in body

    client.post("/books/1/delete")
    assert "Buku B" not in client.get("/").get_data(as_text=True)
