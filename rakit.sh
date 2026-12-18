#!/usr/bin/env bash
# Rakit situs gabungan: / (halaman depan), /buku/ (Rust Book id), /kursus/ (Comprehensive Rust id)
set -euo pipefail
cd "$(dirname "$0")"
rm -rf situs && mkdir -p situs
cp halaman-depan/index.html situs/index.html
cp -r book situs/buku
cp -r ../comprehensive-rust/book/id/html situs/kursus
du -sh situs
