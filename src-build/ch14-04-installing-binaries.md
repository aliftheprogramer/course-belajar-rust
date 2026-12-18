<!-- Old headings. Do not remove or links may break. -->

<a id="installing-binaries-from-cratesio-with-cargo-install"></a>

## Menginstal Binary dengan `cargo install`

Perintah `cargo install` memungkinkan kamu menginstal dan menggunakan crate binary secara lokal. Ini tidak dimaksudkan untuk menggantikan paket sistem; ini adalah cara praktis bagi developer Rust untuk menginstal alat yang dibagikan orang lain di [crates.io](https://crates.io/)<!-- ignore -->. Perlu diketahui bahwa kamu hanya dapat menginstal paket yang memiliki target binary. *Target binary* adalah program yang dapat dijalankan yang dibuat jika crate memiliki file _src/main.rs_ atau file lain yang ditentukan sebagai binary, berbeda dengan target library yang tidak bisa dijalankan sendiri tetapi cocok untuk disertakan di dalam program lain. Biasanya, crate memiliki informasi di file README yang menyebutkan apakah crate tersebut adalah library, memiliki target binary, atau keduanya.

Semua binary yang diinstal dengan `cargo install` disimpan di folder _bin_ pada root instalasi. Jika kamu menginstal Rust menggunakan _rustup.rs_ dan tidak memiliki konfigurasi kustom apa pun, direktori ini adalah *$HOME/.cargo/bin*. Pastikan direktori ini ada di `$PATH` kamu agar bisa menjalankan program yang kamu instal dengan `cargo install`.

Misalnya, di Bab 12 kita menyebutkan bahwa ada implementasi alat `grep` dalam Rust yang bernama `ripgrep` untuk mencari file. Untuk menginstal `ripgrep`, kita bisa menjalankan perintah berikut:

<!-- manual-regeneration
cargo install something you don't have, copy relevant output below
-->

```console
$ cargo install ripgrep
    Updating crates.io index
  Downloaded ripgrep v14.1.1
  Downloaded 1 crate (213.6 KB) in 0.40s
  Installing ripgrep v14.1.1
--snip--
   Compiling grep v0.3.2
    Finished `release` profile [optimized + debuginfo] target(s) in 6.73s
  Installing ~/.cargo/bin/rg
   Installed package `ripgrep v14.1.1` (executable `rg`)
```

Baris kedua dari bawah pada output menunjukkan lokasi dan nama binary yang terinstal, yang dalam kasus `ripgrep` adalah `rg`. Selama direktori instalasi ada di `$PATH`, seperti yang disebutkan sebelumnya, kamu kemudian bisa menjalankan `rg --help` dan mulai menggunakan alat pencari file yang lebih cepat dan lebih *Rusty*!
