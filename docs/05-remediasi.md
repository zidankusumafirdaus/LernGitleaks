# 05. Remediasi: Memperbaiki Kebocoran

Kamu sudah menemukan kebocoran. Sekarang apa?

> **Aturan utama:** secret yang pernah ter-commit dan ter-push dianggap
> **sudah bocor**. Membersihkan git saja tidak cukup.

## 1. Rotate secret — lakukan pertama

Sebelum menyentuh git, matikan nilai lama dan buat yang baru:

| Jenis secret       | Tindakan                                              |
|--------------------|-------------------------------------------------------|
| AWS access key     | nonaktifkan di IAM, buat key baru                      |
| GitHub token       | revoke di Developer settings, buat token baru          |
| Password database  | ganti di server database                               |
| `SECRET_KEY` Flask | buat nilai acak baru (sesi lama otomatis tidak valid)  |
| Password admin app | ganti dengan yang tidak pernah ada di repo             |

Kenapa dulu? Karena siapa pun yang sempat menyalin repo sudah punya nilainya.
Setelah kunci dicabut, nilai lama tidak berguna lagi.

> Di lab ini semua secret palsu, jadi langkah ini hanya latihan berpikir.

## 2. Hentikan pelacakan dan cegah terulang

```bash
git rm --cached .env                 # berhenti melacak, file di disk tetap ada
echo ".env" >> .gitignore
```

Buat `.env.example` berisi nama variabel tanpa nilai, lalu commit keduanya.
Hapus juga catatan "LAB: .env SENGAJA tidak ditulis" di `.gitignore`.

Setelah ini, scan riwayat **masih menemukan 6 temuan**. Itu wajar: commit lama
tetap menyimpan secret.

## 3. Bersihkan riwayat (opsional tapi disarankan)

Kalau repo belum dibagikan, tulis ulang history dengan `git filter-repo`:

```bash
pip install git-filter-repo
git filter-repo --invert-paths --path .env --path config_lama.py

gitleaks git . --no-banner           # no leaks found
```

Yang perlu diketahui:

- Semua hash commit berubah; kolaborator harus **clone ulang**, bukan `git pull`.
- `git filter-repo` menghapus remote. Pasang lagi lalu
  `git push --force --all` dan `git push --force --tags`.
- Backup repo sebelum menulis ulang history.
- Kalau hanya nilainya yang bocor, pakai `--replace-text`.

Kalau sudah ter-push, salinan lama bisa tetap ada di fork, cache, atau PR.
Karena itu **rotate tetap pertahanan utama**; membersihkan history hanya merapikan.

## 4. Verifikasi

```bash
gitleaks git . --no-banner     # riwayat bersih?
gitleaks dir . --no-banner     # folder kerja bersih?
```

`gitleaks dir` masih menemukan `.env` lokal selama file itu ada di disk. Itu
wajar dan bukan kebocoran git.

## 5. Cegah terulang

- Pasang gitleaks di pre-commit dan CI ([bab 06, opsional](06-pre-commit-dan-ci.md)).
- Simpan secret di env platform, secret manager, atau CI secrets — jangan di file repo.
- Beri hak akses minimum dan pakai kunci berumur pendek bila bisa.

## Ringkasan urutan

1. Rotate secret
2. Hentikan pelacakan + `.gitignore` + `.env.example`
3. Bersihkan riwayat
4. Verifikasi dengan gitleaks
5. Pasang pencegahan

Lanjut: [06-pre-commit-dan-ci.md](06-pre-commit-dan-ci.md) (opsional)
