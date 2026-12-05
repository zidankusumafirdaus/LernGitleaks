#!/usr/bin/env bash
# setup_lab.sh - membuat repo git latihan untuk belajar gitleaks.
#
# Isi riwayat (SEMUA secret PALSU):
#   1. kode aplikasi (bersih)
#   2. .env dibuat lalu di-commit -> bocor di file yang masih ada
#   3. config_lama.py berisi key  -> bocor
#   4. config_lama.py dihapus     -> secret tetap ada di HISTORY
#
# Pakai:
#   bash setup_lab.sh
#   Windows: & "C:\Program Files\Git\bin\bash.exe" setup_lab.sh
#
# Kalau folder sudah punya .git (misalnya hasil git clone), skrip akan
# meminta konfirmasi lalu menghapus riwayat lama agar lab mulai dari nol.
set -euo pipefail

cd "$(dirname "$0")"

if [ -d .git ]; then
  echo "Folder ini sudah repo git. Riwayat lama (termasuk remote) akan dihapus"
  echo "agar lab dimulai dari nol."
  read -r -p "Lanjut? [y/N] " jawab || jawab=""
  jawab="${jawab%$'\r'}"
  case "$jawab" in
    y|Y) rm -rf .git ;;
    *) echo "Dibatalkan."; exit 1 ;;
  esac
fi

git init -q -b main
# Identitas lokal (hanya repo ini) agar commit tidak gagal.
git config user.name  "Lab Gitleaks"
git config user.email "lab@example.com"

# Nilai PALSU dirakit dari potongan agar skrip ini tidak ikut terdeteksi.
P_ADMIN="Adm1n-""Bukuku-""2026!"
P_FLASK="8f3a9c1e7b2d4f60""a5c8e1b93d7f2a46""c0e9b8d5f1a37c24"
P_DB="postgresql""://bukuku_user:""Sup3rS3cretDbPass""@db.internal.example.org:5432/bukuku"
P_AWS_ID="AKIA""QWERTYUIOPASDFGH"
P_AWS_SK="wJk8Zq3Lm9Xv2Rt7""Yb4Nc6Hd1Sp5Fg0Ae""UiOwQrTy"
P_GH="ghp_""a1B2c3D4e5F6g7H8i9J0k1L2m3N4o5P6q7R8"

# --- Buat .env (SEMUA PALSU) -----------------------------------------
{
  echo "# ====================================================================="
  echo "# LAB GITLEAKS - SEMUA NILAI DI BAWAH INI PALSU (dibuat untuk latihan)."
  echo "# File ini SENGAJA tidak masuk .gitignore agar ter-commit dan bocor."
  echo "# Di proyek nyata, .env WAJIB di-ignore dan tidak pernah di-commit."
  echo "# ====================================================================="
  echo
  echo "# Login aplikasi (default)"
  echo "ADMIN_USERNAME=admin"
  printf 'ADMIN_PASSWORD=%s\n' "$P_ADMIN"
  echo
  echo "# Kunci sesi Flask"
  printf 'SECRET_KEY=%s\n' "$P_FLASK"
  echo
  echo "# Database"
  echo "DATABASE_PATH=books.db"
  printf 'DATABASE_URL=%s\n' "$P_DB"
  echo
  echo "# Kredensial cloud palsu (pola cocok dengan rule gitleaks)"
  printf 'AWS_ACCESS_KEY_ID=%s\n' "$P_AWS_ID"
  printf 'AWS_SECRET_ACCESS_KEY=%s\n' "$P_AWS_SK"
  echo
  echo "# Token palsu"
  printf 'GITHUB_TOKEN=%s\n' "$P_GH"
} > .env

# --- Commit 1: kode aplikasi, tanpa .env -----------------------------
git add app config.py server.py requirements.txt pytest.ini \
    tests .gitignore README.md docs structure-directory.md \
    setup_lab.sh .gitleaks.toml.contoh
git commit -q -m "Tambah aplikasi CRUD buku (Flask)"

# --- Commit 2: .env ikut ter-commit (kesalahan klasik) ---------------
git add .env
git commit -q -m "Tambah konfigurasi .env"

# --- Commit 3: key ditulis langsung di kode --------------------------
P_STRIPE="sk_te""st_""4eC39HqLyjWDarjtT1zdp7dcXyZ9aBcD"
P_SENDGRID="SG"".""aB3dE5fG7hI9jK1lM3nO5p"".""Qr7StUvWxYz0A1b2C3d4E5f6G7h8I9j0K1l2M3n4O5p"

cat > config_lama.py <<PY
# Konfigurasi lama - PALSU, hanya untuk latihan gitleaks.
STRIPE_API_KEY = "${P_STRIPE}"
SENDGRID_API_KEY = "${P_SENDGRID}"
PY
git add config_lama.py
git commit -q -m "Tambah config lama (integrasi pembayaran dan email)"

# --- Commit 4: file dihapus, secret tetap di commit 3 ----------------
git rm -q config_lama.py
git commit -q -m "Hapus config lama (sudah tidak dipakai)"

echo
echo "Repo latihan siap:"
git log --oneline
echo
echo "Langkah berikut:"
echo "  gitleaks dir . -v      # scan file yang ada sekarang"
echo "  gitleaks git . -v      # scan seluruh riwayat"
