## Struktur Direktori

```
gitleaks-lab/
├── app/
│   ├── __init__.py            # create_app() factory, register blueprint
│   ├── extensions.py          # lifecycle SQLite: get_db, close_db, init_db
│   ├── Routes/
│   │   ├── auth_routes.py     # /login, /logout
│   │   └── book_routes.py     # /, /books/new, .../edit, .../delete
│   ├── Controllers/
│   │   ├── auth_controller.py
│   │   └── book_controller.py
│   ├── Services/
│   │   ├── auth_service.py
│   │   └── book_service.py
│   ├── Validators/
│   │   └── book_validator.py
│   ├── Helpers/
│   │   └── auth_helpers.py     # login_required, safe_next_url
│   └── templates/              # base, index, form, login
├── tests/
│   ├── conftest.py             # fixture app (DB sementara) + client
│   └── integration/
│       └── test_books.py       # smoke test login + CRUD
├── docs/                       # materi belajar gitleaks 01–07
├── config.py                   # Config + TestingConfig (baca .env)
├── server.py                   # entry point: python server.py
├── pytest.ini                  # markers unit/integration
├── requirements.txt            # Flask, dotenv, pytest
├── .env                        # dibuat setup_lab.sh (PALSU, bocor)
├── .gitleaks.toml.contoh
├── .gitignore                  # sengaja TIDAK mengabaikan .env
├── setup_lab.sh                # membuat repo git dengan riwayat bocor
├── README.md                   # pintu masuk utama
└── structure-directory.md      # file ini
```

> `Models/`, `Middlewares/`, dan `Schedulers/` belum dibuat karena lab ini
> belum membutuhkannya. Tambahkan hanya saat ada isinya.

---

## Tanggung Jawab Layer

| Layer | Boleh | Tidak Boleh |
| ----- | ----- | ----------- |
| **Routes** | Daftarkan URL, tunjuk ke Controller | Logika bisnis, akses DB |
| **Controllers** | Ambil request, panggil Service/Validator, return response | Logika bisnis, akses DB langsung |
| **Services** | Logika bisnis, akses SQLite lewat `extensions` | Return HTTP response |
| **Validators** | Parse + validasi input form | Panggil Service, akses DB |
| **Helpers** | Fungsi kecil stateless (decorator login, safe redirect) | Akses DB, state global |
| **extensions.py** | Lifecycle koneksi SQLite + init tabel | Route, response |
| **config.py** | Baca konfigurasi dari env | Logika aplikasi |

Alur request: **Routes → Controllers → Services → extensions (SQLite)**.
Validasi input lewat **Validators**, fungsi kecil lewat **Helpers**.
