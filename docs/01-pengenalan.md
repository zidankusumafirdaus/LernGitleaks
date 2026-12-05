# 01. Pengenalan Gitleaks

## Apa itu gitleaks?

Gitleaks adalah tool open source untuk mencari **secret yang tidak sengaja masuk
ke kode**: API key, password, token, private key, dan connection string database.

## Tiga cara scan

| Perintah         | Yang dipindai              | Dipakai untuk                          |
|------------------|----------------------------|----------------------------------------|
| `gitleaks git`   | seluruh riwayat commit     | audit repo, mencari kebocoran lama     |
| `gitleaks dir`   | file dan folder (tanpa git)| memeriksa folder kerja saat ini        |
| `gitleaks stdin` | teks dari pipe             | memeriksa potongan teks                |

## Cara kerja

Gitleaks mencocokkan teks dengan **rule**. Satu rule berisi:

- **`regex`**: pola yang dicari (misalnya `ghp_` untuk token GitHub).
- **`keywords`**: kata kunci untuk menyaring sebelum regex jalan (lebih cepat).
- **`entropy`** (opsional): tingkat keacakan; string acak lebih mirip kunci.
- **`allowlist`** (opsional): pengecualian untuk contoh atau data uji.

Gitleaks sudah punya ratusan rule bawaan (AWS, GitHub, Stripe, Slack, SendGrid,
private key, dan lainnya), plus `generic-api-key` yang menebak dari nama
variabel dan entropy.

## Kenapa riwayat git penting?

Git menyimpan semua versi file. Secret yang pernah di-commit lalu dihapus
**tetap ada** di commit lama dan bisa dibaca siapa pun yang punya salinan repo.

Karena itu `gitleaks dir` dan `gitleaks git` bisa beda hasil. Di lab ini,
`config_lama.py` sudah dihapus, tetapi `gitleaks git` masih menemukannya.

## Keterbatasan

Gitleaks adalah alat bantu, bukan jaminan:

- **False negative**: ada secret yang lolos. Rule bawaan tidak menangkap
  `ADMIN_PASSWORD` maupun password di `DATABASE_URL`; kamu akan membuat rule
  kustom di [bab 04](04-konfigurasi.md).
- **False positive**: ada teks bukan secret yang ikut dilaporkan.
- Hanya melihat teks di repo. Secret di wiki, chat, log, atau gambar tidak
  terjangkau.

## Etika

Pakai gitleaks untuk repo milik sendiri atau yang kamu punya izin. Kalau
menemukan kebocoran di repo orang lain, **laporkan ke pemiliknya**; jangan
dipakai.

Lanjut: [02-instalasi.md](02-instalasi.md)
