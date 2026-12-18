## Komentar

Setiap programmer berusaha membuat kodenya mudah dipahami, tetapi terkadang
penjelasan tambahan diperlukan. Dalam kasus seperti ini, programmer meninggalkan
*komentar* dalam kode sumber mereka yang akan diabaikan oleh kompilator, tetapi
mungkin berguna bagi orang yang membaca kode sumber tersebut.

Berikut adalah contoh komentar sederhana:

```rust
// hello, world
```

Di Rust, gaya komentar yang idiomatik dimulai dengan dua garis miring, dan komentar
berlanjut sampai akhir baris. Untuk komentar yang melebihi satu baris, kamu perlu
menyertakan `//` di setiap baris, seperti ini:

```rust
// Jadi di sini kita melakukan sesuatu yang rumit, cukup panjang sehingga kita
// membutuhkan beberapa baris komentar untuk melakukannya! Wah! Semoga komentar ini
// menjelaskan apa yang sedang terjadi.
```

Komentar juga dapat ditempatkan di akhir baris yang berisi kode:

<span class="filename">Nama berkas: src/main.rs</span>

```rust
{{#rustdoc_include ../listings/ch03-common-programming-concepts/no-listing-24-comments-end-of-line/src/main.rs}}
```

Namun, kamu lebih sering melihatnya digunakan dalam format ini, dengan komentar di
baris terpisah di atas kode yang dijelaskannya:

<span class="filename">Nama berkas: src/main.rs</span>

```rust
{{#rustdoc_include ../listings/ch03-common-programming-concepts/no-listing-25-comments-above-line/src/main.rs}}
```

Rust juga memiliki jenis komentar lain, yaitu komentar dokumentasi, yang akan kita
bahas di bagian [“Mempublikasikan Crate ke Crates.io”][publishing]<!-- ignore -->
pada Bab 14.

[publishing]: ch14-02-publishing-to-crates-io.html
