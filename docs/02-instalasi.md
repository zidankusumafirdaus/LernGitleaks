# 02. Instalasi Gitleaks

Setelah terpasang, cek dengan:

```bash
gitleaks version
```

## Windows (winget — disarankan)

```powershell
winget install --id Gitleaks.Gitleaks -e --accept-package-agreements --accept-source-agreements
```

Buka terminal baru agar `PATH` ter-refresh, lalu cek versinya.

Jika `winget` tidak tersedia:

- **Scoop** (pasang dulu): `irm get.scoop.sh | iex` lalu `scoop install gitleaks`.
- **Binary manual**: unduh dari
  <https://github.com/gitleaks/gitleaks/releases>, ekstrak, lalu taruh folder
  binary di `PATH`.

## macOS / Linux (Homebrew)

```bash
brew install gitleaks
```

## Docker (opsional)

```bash
docker run --rm -v "$(pwd):/repo" zricethezav/gitleaks:latest git /repo -v
```

## Tips

- Perintah dan flag bisa berubah antarversi; cek `gitleaks --help`.
- Tambahkan `--no-banner` agar keluaran lebih bersih.

Lanjut: [03-scan-pertama.md](03-scan-pertama.md)
