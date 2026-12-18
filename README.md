# Belajar Rust (Bahasa Indonesia)

Situs belajar Rust berbahasa Indonesia, berisi:

- **Buku**: terjemahan *The Rust Programming Language* (`/buku/`)
- **Kursus**: terjemahan *Comprehensive Rust* dari Google (`/kursus/`)
- **Halaman depan** yang menautkan keduanya (`/`)

Terjemahan tidak resmi, dikerjakan dengan bantuan AI dan belum ditinjau manusia satu per satu.
Sumber asli: [The Rust Programming Language](https://doc.rust-lang.org/book/) (MIT/Apache-2.0) dan
[Comprehensive Rust](https://github.com/google/comprehensive-rust) (Apache-2.0, CC BY 4.0).

## Menyalakan situs (Docker)

Butuh Docker dan plugin Compose (`docker compose version`).

```bash
git clone https://github.com/aliftheprogramer/course-belajar-rust.git
cd course-belajar-rust
docker compose up -d --build
```

Buka http://localhost:8080.

| Perintah | Fungsi |
|---|---|
| `docker compose ps` | Cek status |
| `docker compose logs -f` | Lihat log |
| `docker compose down` | Matikan |
| `git pull && docker compose up -d --build` | Update setelah ada perubahan |

**Port 8080 terpakai?** Ubah angka kiri di `docker-compose.yml`, misalnya `"8088:80"`. Di VPS pakai `"80:80"`.

**Docker di instabox** tidak menyala otomatis setelah sandbox tidur: jalankan `sudo systemctl start docker` dulu.
Agar bisa dibuka dari internet: `instabox-port publish 8080`.

## Mengedit buku

Teks Indonesia ada di `src/` (asli Inggris di `src-en/`, kode contoh di `listings/`).
Aturan dan glosarium: [PANDUAN-TERJEMAHAN.md](PANDUAN-TERJEMAHAN.md).

Butuh `mdbook` 0.5.4 dan Python 3.

```bash
python3 siapkan.py && mdbook serve -p 3001    # pratinjau di http://localhost:3001
```

Sebelum commit `situs/`, bangun bersih supaya skrip livereload tidak ikut:

```bash
python3 siapkan.py && mdbook build && ./rakit.sh
```

`rakit.sh` menyusun folder `situs/` (halaman depan + `buku/` + `kursus/`) dan membutuhkan repo kursus
di folder sebelah bernama `comprehensive-rust` (lihat di bawah).

## Mengedit kursus

Kursus dibangun dari repo terpisah:
[comprehensive-rust-indo](https://github.com/aliftheprogramer/comprehensive-rust-indo) (branch `terjemahan-id`).
Hasil build-nya disalin ke `situs/kursus` di repo ini. Kursus tidak dibangun di Docker.

Salinan terjemahan kursus juga disimpan di [terjemahan/id.po](terjemahan/id.po).
Kalau Anda mengubahnya, ubah di kedua repo agar tidak berbeda.

## Isi repo

| Folder / file | Fungsi |
|---|---|
| `src/` | Buku versi Indonesia (edit di sini) |
| `src-en/` | Buku asli Inggris, pembanding |
| `listings/` | Kode contoh buku |
| `situs/` | Hasil akhir yang disajikan (di-commit karena `situs/kursus` dibutuhkan Docker) |
| `terjemahan/` | `id.po`, terjemahan kursus |
| `halaman-depan/` | Halaman depan |
| `siapkan.py`, `rakit.sh` | Skrip build |
| `Dockerfile`, `nginx.conf`, `docker-compose.yml` | Docker (multi-stage: mdbook lalu nginx) |
