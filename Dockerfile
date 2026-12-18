# Situs Belajar Rust (id): buku dibangun dari sumber, kursus disalin dari hasil build.
#
#   docker build -t belajar-rust-id .
#   docker run -p 8080:80 belajar-rust-id

# ---- Tahap 1: bangun buku dari src/ ----
FROM python:3.13-alpine AS buku
ARG MDBOOK_VERSION=0.5.4
RUN apk add --no-cache curl tar \
 && curl -fsSL "https://github.com/rust-lang/mdBook/releases/download/v${MDBOOK_VERSION}/mdbook-v${MDBOOK_VERSION}-x86_64-unknown-linux-musl.tar.gz" \
    | tar xz -C /usr/local/bin
WORKDIR /w
COPY book.toml ferris.css ferris.js siapkan.py ./
COPY theme ./theme
COPY listings ./listings
COPY src ./src
RUN python3 siapkan.py && mdbook build

# ---- Tahap 2: sajikan dengan nginx ----
FROM nginx:1.27-alpine
COPY nginx.conf /etc/nginx/conf.d/default.conf
COPY halaman-depan/index.html /usr/share/nginx/html/index.html
COPY --from=buku /w/book /usr/share/nginx/html/buku
# Kursus Comprehensive Rust (id): hasil build dari ../comprehensive-rust, lihat rakit.sh
COPY situs/kursus /usr/share/nginx/html/kursus

EXPOSE 80
HEALTHCHECK --interval=30s --timeout=3s CMD wget -q -O /dev/null http://127.0.0.1/ || exit 1
