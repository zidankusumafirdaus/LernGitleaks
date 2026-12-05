# 06. Pre-commit Hook dan CI (Opsional)

> Bab ini opsional. Lewati dulu kalau kamu baru belajar dasar-dasarnya.

Tujuan: secret **ditolak sebelum masuk** dan **tertangkap otomatis jika lolos**.

```
commit ──► [pre-commit hook] ──► push ──► [CI] ──► merge
             lapis 1 (lokal)              lapis 2 (server)
```

Lapis 1 bisa dilewati (`git commit --no-verify`), jadi lapis 2 tetap wajib.

## Lapis 1: pre-commit hook

### Opsi A: framework `pre-commit`

Buat `.pre-commit-config.yaml`:

```yaml
repos:
  - repo: https://github.com/gitleaks/gitleaks
    rev: v8.28.0          # ganti dengan versi terbaru
    hooks:
      - id: gitleaks
```

Aktifkan:

```bash
pip install pre-commit
pre-commit install
```

Setiap `git commit` akan memindai perubahan yang di-stage.

### Opsi B: hook manual

Buat `.git/hooks/pre-commit`:

```bash
#!/usr/bin/env bash
gitleaks git --pre-commit --staged --redact --no-banner -v
```

```bash
chmod +x .git/hooks/pre-commit
```

`--pre-commit --staged` memindai hanya perubahan yang akan di-commit.
`--redact` menyembunyikan secret di terminal.

### Coba sendiri

```bash
echo 'GH_TOKEN = "ghp_..."' > coba.py
git add coba.py
git commit -m "coba"          # ditolak, exit code 1
```

Hook hanya melihat file yang di-**stage**, jadi jangan lupa `git add`.

## Lapis 2: CI

### GitHub Actions (Action resmi)

`.github/workflows/gitleaks.yml`:

```yaml
name: gitleaks
on:
  pull_request:
  push:
    branches: [main]

jobs:
  scan:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
        with:
          fetch-depth: 0          # WAJIB: ambil seluruh riwayat
      - uses: gitleaks/gitleaks-action@v2
        env:
          GITHUB_TOKEN: ${{ secrets.GITHUB_TOKEN }}
```

> Repo di **organisasi** butuh `GITLEAKS_LICENSE` (ada skema gratis). Repo
> pribadi tidak butuh.

### Alternatif: binary langsung

```yaml
      - uses: actions/checkout@v4
        with:
          fetch-depth: 0
      - name: Pasang gitleaks
        run: |
          VERSI=8.28.0
          curl -sSfL "https://github.com/gitleaks/gitleaks/releases/download/v${VERSI}/gitleaks_${VERSI}_linux_x64.tar.gz" \
            | tar xz gitleaks
      - name: Scan
        run: ./gitleaks git . --redact --no-banner -v
```

Pola ini juga bisa dipakai di GitLab CI, Jenkins, dan lainnya.

## Praktik baik

- Selalu pakai `--redact` di CI.
- Pakai `fetch-depth: 0` agar seluruh riwayat ikut dipindai.
- Simpan `.gitleaks.toml` di repo agar lokal dan CI memakai aturan sama.
- Perlakukan temuan gitleaks seperti tes gagal: jangan di-merge.

Lanjut: [07-latihan.md](07-latihan.md)
