# 04. Konfigurasi: `.gitleaks.toml`, Allowlist, Baseline

Gitleaks sudah berguna tanpa konfigurasi. Di proyek nyata kamu biasanya butuh
**rule tambahan**, **pengecualian**, dan cara menangani **temuan lama**.

## Urutan pencarian konfigurasi

1. Flag `--config` / `-c`
2. Env `GITLEAKS_CONFIG` (path) atau `GITLEAKS_CONFIG_TOML` (isi file)
3. File `.gitleaks.toml` di akar folder yang dipindai
4. Konfigurasi bawaan

## Latihan: pakai konfigurasi contoh

Coba dulu tanpa mengubah pengaturan default:

```bash
gitleaks dir . -v --config .gitleaks.toml.contoh
```

Hasil: **6 temuan** di `.env` — 4 dari rule bawaan + 2 dari rule kustom.

Untuk riwayat git:

```bash
gitleaks git . -v --config .gitleaks.toml.contoh
```

Hasil: **8 temuan** (6 di `.env` + 2 di `config_lama.py`).

| Rule kustom                  | Menangkap                          |
|------------------------------|------------------------------------|
| `bukuku-admin-password`      | `ADMIN_PASSWORD=...` di `.env`     |
| `database-url-with-password` | password di dalam `DATABASE_URL`   |
| `bukuku-abogoboga`           | `ABOGOBOGA=...` (nama tak umum)    |

`bukuku-abogoboga` adalah contoh: rule bawaan tidak mengenali nama variabel
yang tidak umum, jadi kita tambahkan sendiri. Rule ini hanya muncul kalau ada
variabel bernama `ABOGOBOGA`; repositori ini tidak memuatnya.

> Kalau file disalin ke `.gitleaks.toml` di akar repo, gitleaks memakainya
> otomatis tanpa `--config`. Allowlist di contoh juga mengecualikan `tests/`
> dan `gitleaks-report.*` supaya nilai contoh tidak ikut dilaporkan.

## Struktur dasar

```toml
title = "Nama konfigurasi"

[extend]
useDefault = true            # pakai rule bawaan, lalu tambah milik kita

[[rules]]
id = "nama-rule"
description = "Penjelasan singkat"
regex = '''pola-regex'''
secretGroup = 1              # grup regex yang berisi nilai secret
keywords = ["kata", "kunci"]  # penyaring cepat sebelum regex jalan
# entropy = 3.5              # opsional: minimal keacakan

[[allowlists]]
description = "Alasan pengecualian"
paths = ['''docs/.*\.md''']
```

Tips menulis rule:

- Pakai string literal tiga kutip `'''...'''` agar backslash tidak di-escape dua kali.
- Isi `keywords` dengan huruf kecil; rule hanya dicek jika kata kunci muncul.
- `secretGroup` membuat yang dilaporkan hanya nilainya, bukan seluruh baris.
- Gitleaks memakai regex Go (RE2): **tidak ada lookahead/lookbehind**.

## Contoh false positive dan perbaikannya

Versi pertama rule password admin:

```toml
regex = '''(?i)ADMIN_PASSWORD\s*=\s*['"]?([^\s'"]{6,})'''
```

Rule ini ikut menandai baris di `config.py`:

```python
ADMIN_PASSWORD = os.getenv("ADMIN_PASSWORD", "admin")
```

`os.getenv(` dianggap nilai. Perbaikannya: nilai harus berakhir di akhir baris.

```toml
regex = '''(?im)ADMIN_PASSWORD[ \t]*=[ \t]*['"]?([^\s'"(]{6,})['"]?[ \t]*$'''
```

Pakai `[ \t]`, bukan `\s`: `\s` termasuk newline, sehingga nilai kosong bisa
cocok dengan baris berikutnya (false positive).

Pelajaran: uji rule pada kode asli, bukan hanya pada contoh yang ingin ditangkap.

## Cara mengabaikan temuan

Pilih yang paling sempit cakupannya.

### 1. Komentar `gitleaks:allow` (satu baris)

```python
CONTOH = "nilai-bukan-secret"  # gitleaks:allow
```

### 2. `.gitleaksignore` (satu temuan via fingerprint)

Salin `Fingerprint` dari laporan ke `.gitleaksignore`, satu per baris:

```
<hash commit>:.env:github-pat:23
```

### 3. Allowlist di konfigurasi (pola umum)

```toml
[[allowlists]]
description = "File uji dan dokumentasi"
paths = ['''tests/fixtures/.*''', '''docs/.*\.md''']
# regexes = ['''EXAMPLE_KEY_[A-Z0-9]+''']
# stopwords = ["placeholder"]
```

### 4. Baseline (temuan lama sekaligus)

Untuk repo lama yang sudah penuh temuan dan kamu hanya ingin melihat yang baru:

```bash
gitleaks git . -r baseline.json -f json     # simpan kondisi sekarang
gitleaks git . -b baseline.json             # laporkan yang bukan baseline
```

> Baseline **menyembunyikan** temuan lama, bukan memperbaikinya. Secret tetap
> harus dirotasi ([bab 05](05-remediasi.md)).

## Membatasi rule bawaan

```bash
gitleaks dir . --enable-rule github-pat --enable-rule aws-access-token
```

Daftar rule: <https://github.com/gitleaks/gitleaks/tree/master/cmd/generate/config/rules>.

## Perilaku yang perlu diketahui

- `gitleaks dir` **tidak mengikuti `.gitignore`**.
- `gitleaks git` hanya melihat apa yang pernah masuk ke git.
- Karena itu hasil `dir` dan `git` bisa berbeda; keduanya berguna.

Lanjut: [05-remediasi.md](05-remediasi.md)
