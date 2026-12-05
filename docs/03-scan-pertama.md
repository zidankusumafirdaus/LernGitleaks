# 03. Scan Pertama

## Siapkan repo latihan

Jalankan dari folder proyek.

Windows (PowerShell) — pakai Git Bash, bukan `bash` bawaan yang mengarah ke WSL:

```powershell
& "C:\Program Files\Git\bin\bash.exe" setup_lab.sh
```

Linux / macOS / Git Bash:

```bash
bash setup_lab.sh
```

> Kalau folder punya `.git` (misalnya hasil `git clone`), skrip akan minta
> konfirmasi lalu menghapus riwayat lama. Remote git ikut terhapus.

Skrip membuat repo git baru dengan 4 commit:

| # | Pesan commit                      | Yang terjadi                                    |
|---|-----------------------------------|-------------------------------------------------|
| 1 | Tambah aplikasi CRUD buku (Flask) | kode bersih                                     |
| 2 | Tambah konfigurasi .env           | `.env` ikut ter-commit (**bocor**)              |
| 3 | Tambah config lama ...            | `config_lama.py` berisi key hardcoded (**bocor**)|
| 4 | Hapus config lama ...             | file dihapus, secret **masih ada di history**   |

Semua secret palsu.

## Scan 1: folder saat ini (`dir`)

```bash
gitleaks dir . -v
```

Perintah ini membaca file yang ada **sekarang**, tanpa melihat git.

Hasil yang diharapkan: **4 temuan**, semuanya di `.env`.

| Rule               | File   | Baris | Isi                 |
|--------------------|--------|-------|---------------------|
| `generic-api-key`  | `.env` | 12    | `SECRET_KEY` Flask  |
| `aws-access-token` | `.env` | 19    | `AWS_ACCESS_KEY_ID` |
| `generic-api-key`  | `.env` | 20    | `AWS_SECRET_ACCESS_KEY` |
| `github-pat`       | `.env` | 23    | `GITHUB_TOKEN`      |

> Angka ini untuk repo tanpa `.gitleaks.toml`. Kalau file konfigurasi itu ada,
> hasilnya berubah (lihat [bab 04](04-konfigurasi.md)).

## Scan 2: riwayat git (`git`)

```bash
gitleaks git . -v
```

Hasil yang diharapkan: **6 temuan** — 4 dari `.env` (commit 2) dan 2 dari
`config_lama.py` (commit 3):

| Rule                  | File             |
|-----------------------|------------------|
| `stripe-access-token` | `config_lama.py` |
| `sendgrid-api-token`  | `config_lama.py` |
| `generic-api-key` (x2)| `.env`           |
| `github-pat`          | `.env`           |
| `aws-access-token`    | `.env`           |

**Pelajaran:** file sudah dihapus, tetapi `gitleaks git` tetap menemukannya.
Menghapus file bukan cara membersihkan secret.

## Membaca satu temuan

```
Finding:     sk_test_4eC39Hq...
Secret:      sk_test_4eC39Hq...
RuleID:      stripe-access-token
Entropy:     4.703056
File:        config_lama.py
Line:        2
Commit:      <hash commit>
Author:      Lab Gitleaks
Date:        2026-12-04T11:15:13Z
Fingerprint: <hash commit>:config_lama.py:stripe-access-token:2
```

| Field         | Arti                                                    |
|---------------|---------------------------------------------------------|
| `Secret`      | nilai yang terdeteksi                                   |
| `RuleID`      | rule yang cocok; berguna untuk allowlist                |
| `Entropy`     | keacakan string; makin tinggi makin mirip kunci         |
| `File`, `Line`| lokasi temuan                                           |
| `Commit`      | commit tempat secret **pertama kali muncul**            |
| `Fingerprint` | ID unik temuan; dipakai di `.gitleaksignore`            |

## Menyembunyikan secret (`--redact`)

```bash
gitleaks git . -v --redact        # tutup 100%
gitleaks git . -v --redact=60     # tutup sebagian
```

## Menyimpan laporan

```bash
gitleaks git . -r gitleaks-report.json -f json
gitleaks git . -r gitleaks-report.sarif -f sarif
```

Format: `json`, `csv`, `junit`, `sarif`, `template`.

`gitleaks-report.*` sudah masuk `.gitignore`, tetapi `gitleaks dir` **tidak**
membaca `.gitignore`. Jadi simpan laporan di luar repo
(`-r ../gitleaks-report.json`) atau allowlist di [bab 04](04-konfigurasi.md).

## Exit code

| Kode | Arti                                              |
|------|---------------------------------------------------|
| `0`  | tidak ada kebocoran                               |
| `1`  | ada kebocoran (bisa diubah dengan `--exit-code`)  |

Inilah yang membuat gitleaks bisa menggagalkan build di CI:

```bash
gitleaks git . ; echo "exit code: $?"
```

## Opsi lain

```bash
gitleaks git . --log-opts="-n 5"     # 5 commit terakhir
gitleaks dir ./config.py             # satu file
echo "teks..." | gitleaks stdin      # dari pipe
```

Lanjut: [04-konfigurasi.md](04-konfigurasi.md)
