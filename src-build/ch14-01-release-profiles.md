## Menyesuaikan Build dengan Release Profile

Di Rust, _release profile_ adalah profil yang sudah ditentukan sebelumnya dan dapat disesuaikan, dengan konfigurasi berbeda-beda yang memungkinkan programmer memiliki kendali lebih besar atas berbagai opsi kompilasi kode. Setiap profil dikonfigurasi secara independen dari profil lainnya.

Cargo memiliki dua profil utama: profil `dev` yang digunakan Cargo saat kamu menjalankan `cargo build`, dan profil `release` yang digunakan Cargo saat kamu menjalankan `cargo build --release`. Profil `dev` didefinisikan dengan default yang baik untuk pengembangan, dan profil `release` memiliki default yang baik untuk build rilis.

Nama profil ini mungkin sudah familiar dari output build kamu:

<!-- manual-regeneration
anywhere, run:
cargo build
cargo build --release
and ensure output below is accurate
-->

```console
$ cargo build
    Finished `dev` profile [unoptimized + debuginfo] target(s) in 0.00s
$ cargo build --release
    Finished `release` profile [optimized] target(s) in 0.32s
```

`dev` dan `release` adalah dua profil berbeda yang digunakan oleh kompilator.

Cargo memiliki pengaturan default untuk setiap profil yang berlaku ketika kamu tidak secara eksplisit menambahkan bagian `[profile.*]` apa pun di file _Cargo.toml_ proyek. Dengan menambahkan bagian `[profile.*]` untuk profil mana pun yang ingin kamu sesuaikan, kamu dapat menimpa sebagian atau seluruh pengaturan default. Misalnya, berikut adalah nilai default untuk pengaturan `opt-level` pada profil `dev` dan `release`:

<span class="filename">Nama file: Cargo.toml</span>

```toml
[profile.dev]
opt-level = 0

[profile.release]
opt-level = 3
```

Pengaturan `opt-level` mengontrol jumlah optimisasi yang diterapkan Rust pada kode kamu, dengan rentang 0 sampai 3. Menerapkan lebih banyak optimisasi memperpanjang waktu kompilasi, jadi jika kamu sedang mengembangkan dan sering mengompilasi kode, kamu ingin optimisasi yang lebih sedikit agar kompilasi lebih cepat, meskipun kode hasilnya berjalan lebih lambat. Oleh karena itu, `opt-level` default untuk `dev` adalah `0`. Ketika kamu siap merilis kode, sebaiknya kamu menghabiskan lebih banyak waktu untuk kompilasi. Kamu hanya akan mengompilasi dalam mode rilis sekali, tetapi kamu akan menjalankan program hasil kompilasi itu berkali-kali, jadi mode rilis menukar waktu kompilasi yang lebih lama dengan kode yang berjalan lebih cepat. Itulah mengapa `opt-level` default untuk profil `release` adalah `3`.

Kamu bisa menimpa pengaturan default dengan menambahkan nilai lain untuk pengaturan tersebut di _Cargo.toml_. Misalnya, jika kita ingin menggunakan level optimisasi 1 pada profil development, kita bisa menambahkan dua baris ini ke file _Cargo.toml_ proyek kita:

<span class="filename">Nama file: Cargo.toml</span>

```toml
[profile.dev]
opt-level = 1
```

Kode ini menimpa pengaturan default `0`. Sekarang ketika kita menjalankan `cargo build`, Cargo akan menggunakan default untuk profil `dev` ditambah kustomisasi kita pada `opt-level`. Karena kita mengatur `opt-level` ke `1`, Cargo akan menerapkan lebih banyak optimisasi dibanding default, tetapi tidak sebanyak pada build rilis.

Untuk daftar lengkap opsi konfigurasi dan default untuk setiap profil, lihat [dokumentasi Cargo](https://doc.rust-lang.org/cargo/reference/profiles.html).
