# Gitleaks Lab: CRUD Buku (Flask)

Proyek latihan untuk belajar gitleaks. Aplikasinya CRUD buku sederhana
(Flask + SQLite). Skrip `setup_lab.sh` sengaja meng-commit `.env` agar
gitleaks punya sesuatu untuk dideteksi.

> Peringatan: semua secret di proyek ini PALSU. Jangan tiru praktik ini di
> proyek nyata, dan jangan masukkan kredensial asli ke repo ini.

## Isi proyek

```
app/                Aplikasi Flask berlapis (Routes -> Controllers -> Services)
  templates/        Halaman HTML (Jinja2)
config.py           Konfigurasi dari .env
server.py           Entry point aplikasi
tests/              Smoke test pytest (login + CRUD)
.env                Dibuat setup_lab.sh; PALSU, sengaja bocor
.gitignore          Sengaja TIDAK mengabaikan .env
setup_lab.sh        Membuat repo git latihan dengan riwayat bocor
docs/               Materi belajar gitleaks (baca berurutan)
structure-directory.md  Rincian struktur dan tanggung jawab layer
```

## Menjalankan aplikasi

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python server.py                 # buka http://127.0.0.1:5000
```

Login memakai kredensial dari `.env` (dibuat oleh `setup_lab.sh`):

| Field    | Nilai                |
|----------|----------------------|
| Username | `admin`              |
| Password | `Adm1n-Bukuku-2026!` |

Tanpa `.env`, aplikasi memakai default `admin`/`admin` dari `config.py`.
Tanpa login, pengunjung hanya bisa melihat dan mencari buku. Tambah, ubah,
dan hapus butuh login.

> `debug=True` di `server.py` hanya untuk lab lokal. Jangan dipakai di produksi.

## Menjalankan test

```bash
pip install -r requirements.txt
python -m pytest -q
```

## Menyiapkan lab gitleaks

Windows (PowerShell), pakai Git Bash, bukan `bash` WSL:

```powershell
& "C:\Program Files\Git\bin\bash.exe" setup_lab.sh
```

Linux, macOS, atau Git Bash:

```bash
bash setup_lab.sh        # repo git + 4 commit bocor
```

Kalau folder hasil `git clone` (sudah ada `.git`), skrip akan minta konfirmasi
lalu menghapus riwayat lama agar lab mulai dari nol. Remote git ikut terhapus.

Lalu pindai riwayatnya:

```bash
gitleaks git . -v
```

## Materi belajar

Baca berurutan:

1. [01-pengenalan.md](docs/01-pengenalan.md): apa itu gitleaks dan cara kerjanya
2. [02-instalasi.md](docs/02-instalasi.md): memasang gitleaks
3. [03-scan-pertama.md](docs/03-scan-pertama.md): scan lab ini dan baca laporan
4. [04-konfigurasi.md](docs/04-konfigurasi.md): `.gitleaks.toml`, allowlist, baseline
5. [05-remediasi.md](docs/05-remediasi.md): memperbaiki kebocoran dengan benar
6. [06-pre-commit-dan-ci.md](docs/06-pre-commit-dan-ci.md): opsional, cegah bocor otomatis
7. [07-latihan.md](docs/07-latihan.md): soal latihan mandiri

## Etika

Gitleaks aman dipakai pada repo milik sendiri atau yang kamu punya izin
memeriksanya. Memakai kredensial orang lain tanpa izin adalah tindakan ilegal.
Kalau menemukan kebocoran di repo publik, laporkan ke pemiliknya.
