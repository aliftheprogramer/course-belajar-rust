# Terjemahan Comprehensive Rust (Indonesia)

`id.po` adalah terjemahan bahasa Indonesia untuk kursus [Comprehensive Rust](https://github.com/google/comprehensive-rust) (Google, Apache-2.0 / CC BY 4.0). Terjemahan tidak resmi.

- 6925 pesan, semuanya terisi (diterjemahkan dengan bantuan AI, belum ditinjau manusia satu per satu).
- Dibuat terhadap commit `a0f1ff85` dari repo comprehensive-rust. Kalau sumbernya berubah, jalankan `msgmerge` agar pesan baru ikut.

## Memakai ulang

```bash
cp terjemahan/id.po ../comprehensive-rust/po/id.po
cd ../comprehensive-rust
MDBOOK_BOOK__LANGUAGE=id mdbook build -d book/id   # hasil di book/id/html
cd ../web-belajar-rust && ./rakit.sh                # rakit ke situs/
```
