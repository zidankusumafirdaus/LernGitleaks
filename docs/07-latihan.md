# 07. Latihan Mandiri

Kerjakan di repo hasil `setup_lab.sh`. Jawaban ada di bawah; coba dulu sebelum
melihat.

> Angka temuan di bawah untuk repo **tanpa** `.gitleaks.toml`.

## Dasar

1. Jalankan `gitleaks dir . -v` dan `gitleaks git . -v`. Berapa temuan
   masing-masing, dan kenapa berbeda?
2. Di commit mana `GITHUB_TOKEN` pertama kali muncul? (Petunjuk: field `Commit`.)
3. Simpan hasil scan ke `hasil.json`, lalu hitung temuan per `RuleID`.
4. Jalankan `--redact=50`. Apa yang berubah?

## Menengah

5. Hapus `config_lama.py` dari riwayat git saja. Berapa temuan tersisa?
6. Pakai `.gitleaksignore` untuk mengabaikan satu temuan `github-pat`. Berapa
   temuan setelahnya?
7. Buat baseline, tambah satu secret palsu baru, lalu scan dengan
   `-b baseline.json`. Apa yang dilaporkan?
8. Tambahkan komentar `# gitleaks:allow` pada sebuah secret palsu. Masih
   terdeteksi?

## Lanjutan

9. Salin `.gitleaks.toml.contoh` jadi `.gitleaks.toml`. Tulis rule baru yang
   menangkap `SECRET_KEY=` berisi 48 karakter heksadesimal.
10. Tulis rule yang sempat salah, lalu perbaiki (seperti kasus `config.py` di
    [bab 04](04-konfigurasi.md)).
11. Lakukan remediasi penuh sesuai [bab 05](05-remediasi.md), lalu buktikan
    `gitleaks git .` menghasilkan **no leaks found**.

## Opsional

12. Pasang pre-commit hook dan GitHub Actions ([bab 06](06-pre-commit-dan-ci.md)).
    Pastikan commit/job berisi token palsu ditolak.

---

## Kunci jawaban singkat

1. `dir` = **4** (hanya `.env`), `git` = **6** (`.env` + `config_lama.py`).
   `git` membaca riwayat, `dir` hanya file yang ada sekarang.
2. Commit kedua, "Tambah konfigurasi .env".
3. Contoh: `jq -r '.[].RuleID' hasil.json | sort | uniq -c`.
4. Sebagian karakter secret diganti `...`, jadi aman dibagikan.
5. `git filter-repo --invert-paths --path config_lama.py`; sisa **4** temuan.
6. Turun satu temuan.
7. Hanya secret baru yang dilaporkan.
8. Tidak terdeteksi lagi.
9. Contoh:

   ```toml
   [[rules]]
   id = "flask-secret-key"
   description = "SECRET_KEY Flask berupa 48 karakter hex"
   regex = '''(?i)SECRET_KEY[ \t]*=[ \t]*['"]?([a-f0-9]{48})\b'''
   secretGroup = 1
   keywords = ["secret_key"]
   ```

10. Bebas. Yang penting rule diuji pada kode asli.
11. Lihat [bab 05](05-remediasi.md).
12. Lihat [bab 06](06-pre-commit-dan-ci.md).
