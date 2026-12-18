## Lampiran D: Perkakas Pengembangan yang Berguna

Di lampiran ini, kita membahas beberapa perkakas pengembangan yang berguna dan disediakan oleh proyek Rust. Kita akan melihat pemformatan otomatis, cara cepat menerapkan perbaikan peringatan, linter, dan integrasi dengan IDE.

### Pemformatan Otomatis dengan `rustfmt`

Perkakas `rustfmt` memformat ulang kodemu sesuai dengan gaya kode komunitas. Banyak proyek kolaboratif menggunakan `rustfmt` untuk mencegah perdebatan tentang gaya mana yang harus dipakai saat menulis Rust: semua orang memformat kodenya menggunakan perkakas tersebut.

Instalasi Rust sudah menyertakan `rustfmt` secara default, jadi kamu seharusnya sudah memiliki program `rustfmt` dan `cargo-fmt` di sistemmu. Kedua perintah ini analog dengan `rustc` dan `cargo`: `rustfmt` memungkinkan kontrol yang lebih rinci, sedangkan `cargo-fmt` memahami konvensi proyek yang menggunakan Cargo. Untuk memformat proyek Cargo apa pun, masukkan perintah berikut:

```console
$ cargo fmt
```

Menjalankan perintah ini akan memformat ulang semua kode Rust di crate saat ini. Ini seharusnya hanya mengubah gaya kode, bukan semantik kodenya. Untuk informasi lebih lanjut tentang `rustfmt`, lihat [dokumentasinya][rustfmt].

### Perbaiki Kodemu dengan `rustfix`

Perkakas `rustfix` disertakan dalam instalasi Rust dan dapat secara otomatis memperbaiki peringatan kompilator yang memiliki cara koreksi yang jelas dan kemungkinan besar memang yang kamu inginkan. Kamu mungkin sudah pernah melihat peringatan kompilator sebelumnya. Misalnya, perhatikan kode ini:

<span class="filename">Filename: src/main.rs</span>

```rust
fn main() {
    let mut x = 42;
    println!("{x}");
}
```

Di sini, kita mendefinisikan variabel `x` sebagai mutable, tetapi kita tidak pernah benar-benar mengubahnya. Rust memperingatkan kita tentang hal itu:

```console
$ cargo build
   Compiling myprogram v0.1.0 (file:///projects/myprogram)
warning: variable does not need to be mutable
 --> src/main.rs:2:9
  |
2 |     let mut x = 0;
  |         ----^
  |         |
  |         help: remove this `mut`
  |
  = note: `#[warn(unused_mut)]` on by default
```

Peringatan tersebut menyarankan agar kita menghapus kata kunci `mut`. Kita dapat menerapkan saran itu secara otomatis menggunakan perkakas `rustfix` dengan menjalankan perintah `cargo fix`:

```console
$ cargo fix
    Checking myprogram v0.1.0 (file:///projects/myprogram)
      Fixing src/main.rs (1 fix)
    Finished dev [unoptimized + debuginfo] target(s) in 0.59s
```

Ketika kita melihat _src/main.rs_ lagi, kita akan melihat bahwa `cargo fix` telah mengubah kodenya:

<span class="filename">Filename: src/main.rs</span>

```rust
fn main() {
    let x = 42;
    println!("{x}");
}
```

Variabel `x` sekarang bersifat immutable, dan peringatan tidak lagi muncul.

Kamu juga dapat menggunakan perintah `cargo fix` untuk memindahkan kodemu di antara edisi Rust yang berbeda. Edisi dibahas di [Lampiran E][editions]<!-- ignore -->.

### Lebih Banyak Lint dengan Clippy

Perkakas Clippy adalah kumpulan lint untuk menganalisis kodemu sehingga kamu bisa menangkap kesalahan umum dan meningkatkan kode Rust-mu. Clippy sudah disertakan dalam instalasi Rust standar.

Untuk menjalankan lint Clippy pada proyek Cargo apa pun, masukkan perintah berikut:

```console
$ cargo clippy
```

Misalnya, katakanlah kamu menulis program yang menggunakan perkiraan dari konstanta matematika, seperti pi, seperti program ini:

<figure class="listing">
<span class="file-name">Nama file: src/main.rs</span>


```rust
fn main() {
    let x = 3.1415;
    let r = 8.0;
    println!("the area of the circle is {}", x * r * r);
}
```


</figure>

Menjalankan `cargo clippy` pada proyek ini menghasilkan error berikut:

```text
error: approximate value of `f{32, 64}::consts::PI` found
 --> src/main.rs:2:13
  |
2 |     let x = 3.1415;
  |             ^^^^^^
  |
  = note: `#[deny(clippy::approx_constant)]` on by default
  = help: consider using the constant directly
  = help: for further information visit https://rust-lang.github.io/rust-clippy/master/index.html#approx_constant
```

Error ini memberitahumu bahwa Rust sudah mendefinisikan konstanta `PI` yang lebih presisi, dan programmu akan lebih benar jika kamu menggunakan konstanta tersebut. Kamu kemudian dapat mengubah kodemu untuk memakai konstanta `PI`.

Kode berikut tidak menghasilkan error atau peringatan apa pun dari Clippy:

<figure class="listing">
<span class="file-name">Nama file: src/main.rs</span>


```rust
fn main() {
    let x = std::f64::consts::PI;
    let r = 8.0;
    println!("the area of the circle is {}", x * r * r);
}
```


</figure>

Untuk informasi lebih lanjut tentang Clippy, lihat [dokumentasinya][clippy].

### Integrasi IDE Menggunakan `rust-analyzer`

Untuk membantu integrasi IDE, komunitas Rust merekomendasikan penggunaan [`rust-analyzer`][rust-analyzer]<!-- ignore -->. Perkakas ini adalah kumpulan utilitas yang berpusat pada kompilator dan berbicara menggunakan [Language Server Protocol][lsp]<!-- ignore -->, yaitu spesifikasi agar IDE dan bahasa pemrograman dapat saling berkomunikasi. Berbagai klien dapat menggunakan `rust-analyzer`, seperti [plug-in Rust analyzer untuk Visual Studio Code][vscode].

Kunjungi [halaman utama][rust-analyzer]<!-- ignore --> proyek `rust-analyzer` untuk petunjuk instalasi, lalu pasang dukungan language server di IDE yang kamu gunakan. IDE-mu akan mendapatkan kemampuan seperti autocompletion, lompat ke definisi, dan error inline.

[rustfmt]: https://github.com/rust-lang/rustfmt
[editions]: appendix-05-editions.md
[clippy]: https://github.com/rust-lang/rust-clippy
[rust-analyzer]: https://rust-analyzer.github.io
[lsp]: http://langserver.org/
[vscode]: https://marketplace.visualstudio.com/items?itemName=rust-lang.rust-analyzer
