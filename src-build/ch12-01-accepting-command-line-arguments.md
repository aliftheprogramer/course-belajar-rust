## Menerima Argumen Baris Perintah

Mari kita buat proyek baru dengan `cargo new`, seperti biasa. Kita akan menamai proyek ini `minigrep` agar berbeda dari alat `grep` yang mungkin sudah ada di sistemmu:

```console
$ cargo new minigrep
     Created binary (application) `minigrep` project
$ cd minigrep
```

Tugas pertama adalah membuat `minigrep` menerima dua argumen baris perintahnya: path file dan string yang akan dicari. Artinya, kita ingin bisa menjalankan program kita dengan `cargo run`, diikuti dua tanda hubung yang menandakan bahwa argumen setelahnya untuk program kita, bukan untuk `cargo`, lalu sebuah string yang dicari, dan path ke file tempat pencarian dilakukan, seperti ini:

```console
$ cargo run -- searchstring example-filename.txt
```

Saat ini, program yang dihasilkan `cargo new` belum bisa memproses argumen yang kita berikan. Ada beberapa pustaka di [crates.io](https://crates.io/) yang bisa membantu menulis program yang menerima argumen baris perintah. Tetapi karena kamu baru mempelajari konsep ini, mari kita implementasikan kemampuan tersebut sendiri.

### Membaca Nilai Argumen

Agar `minigrep` bisa membaca nilai argumen baris perintah yang kita berikan, kita memerlukan fungsi `std::env::args` yang disediakan pustaka standar Rust. Fungsi ini mengembalikan sebuah *iterator* yang berisi argumen baris perintah yang diberikan kepada `minigrep`. Kita akan membahas iterator secara lengkap di [Bab 13][ch13]<!-- ignore -->. Untuk sekarang, kamu hanya perlu tahu dua hal tentang iterator: iterator menghasilkan serangkaian nilai, dan kita bisa memanggil method `collect` pada iterator untuk mengubahnya menjadi koleksi, seperti vector, yang berisi semua elemen yang dihasilkan iterator.

Kode di Kode 12-1 memungkinkan program `minigrep` membaca setiap argumen baris perintah yang diberikan lalu mengumpulkan nilainya ke dalam sebuah vector.

<figure class="listing" id="listing-12-1">
<span class="file-name">Nama file: src/main.rs</span>


```rust
{{#rustdoc_include ../listings/ch12-an-io-project/listing-12-01/src/main.rs}}
```


<figcaption>Kode 12-1: Mengumpulkan argumen baris perintah ke dalam vector lalu mencetaknya</figcaption>
</figure>

Pertama, kita membawa modul `std::env` ke dalam scope dengan statement `use` agar bisa menggunakan fungsi `args`-nya. Perhatikan bahwa fungsi `std::env::args` berada di dalam dua tingkat modul. Seperti yang kita bahas di [Bab 7][ch7-idiomatic-use]<!-- ignore -->, dalam kasus ketika fungsi yang diinginkan berada di dalam lebih dari satu modul, kita memilih untuk membawa modul induknya ke dalam scope, bukan fungsinya. Dengan begitu, kita bisa dengan mudah memakai fungsi lain dari `std::env`. Cara ini juga lebih jelas dibanding menulis `use std::env::args` lalu memanggil fungsinya hanya dengan `args`, karena `args` mudah disalahartikan sebagai fungsi yang didefinisikan di modul saat ini.

> ### Fungsi `args` dan Unicode yang Tidak Valid
>
> Perhatikan bahwa `std::env::args` akan *panic* jika ada argumen yang mengandung Unicode yang tidak valid. Jika program kamu perlu menerima argumen yang mengandung Unicode tidak valid, gunakan `std::env::args_os` sebagai gantinya. Fungsi itu mengembalikan iterator yang menghasilkan nilai `OsString`, bukan nilai `String`. Di sini kita memilih menggunakan `std::env::args` demi kesederhanaan, karena nilai `OsString` berbeda-beda di tiap platform dan lebih rumit untuk dikerjakan dibanding nilai `String`.

Di baris pertama `main`, kita memanggil `env::args`, lalu langsung memakai `collect` untuk mengubah iterator menjadi vector yang berisi semua nilai yang dihasilkan iterator. Kita bisa memakai fungsi `collect` untuk membuat banyak jenis koleksi, jadi kita secara eksplisit memberi anotasi tipe pada `args` untuk menyatakan bahwa kita menginginkan vector berisi string. Meskipun di Rust kamu sangat jarang perlu menulis anotasi tipe, `collect` adalah salah satu fungsi yang sering memerlukannya, karena Rust tidak bisa menebak jenis koleksi yang kamu inginkan.

Terakhir, kita mencetak vector tersebut menggunakan makro debug. Mari kita coba jalankan kode ini terlebih dahulu tanpa argumen, lalu dengan dua argumen:

```console
{{#include ../listings/ch12-an-io-project/listing-12-01/output.txt}}
```

```console
{{#include ../listings/ch12-an-io-project/output-only-01-with-args/output.txt}}
```

Perhatikan bahwa nilai pertama dalam vector adalah `"target/debug/minigrep"`, yaitu nama binary kita. Ini sesuai dengan perilaku daftar argumen dalam C, yang membiarkan program menggunakan nama yang dipakai untuk menjalankannya. Sering kali berguna untuk mengakses nama program, misalnya jika kamu ingin mencetaknya dalam pesan atau mengubah perilaku program berdasarkan alias baris perintah yang dipakai untuk menjalankannya. Namun, untuk keperluan bab ini, kita akan mengabaikannya dan hanya menyimpan dua argumen yang kita butuhkan.

### Menyimpan Nilai Argumen ke dalam Variabel

Program saat ini sudah bisa mengakses nilai yang ditentukan sebagai argumen baris perintah. Sekarang kita perlu menyimpan nilai kedua argumen tersebut ke dalam variabel agar nilainya bisa dipakai di sepanjang sisa program. Kita melakukannya di Kode 12-2.

<figure class="listing" id="listing-12-2">
<span class="file-name">Nama file: src/main.rs</span>


```rust,should_panic,noplayground
{{#rustdoc_include ../listings/ch12-an-io-project/listing-12-02/src/main.rs}}
```


<figcaption>Kode 12-2: Membuat variabel untuk menampung argumen query dan argumen path file</figcaption>
</figure>

Seperti yang kita lihat saat mencetak vector, nama program menempati nilai pertama dalam vector di `args[0]`, jadi kita mulai membaca argumen dari indeks 1. Argumen pertama yang diterima `minigrep` adalah string yang dicari, jadi kita menaruh referensi ke argumen pertama ke dalam variabel `query`. Argumen kedua adalah path file, jadi kita menaruh referensi ke argumen kedua ke dalam variabel `file_path`.

Kita mencetak sementara nilai variabel-variabel ini untuk membuktikan bahwa kode berjalan sesuai rencana. Mari kita jalankan lagi program ini dengan argumen `test` dan `sample.txt`:

```console
{{#include ../listings/ch12-an-io-project/listing-12-02/output.txt}}
```

Bagus, programnya berjalan dengan baik! Nilai argumen yang kita butuhkan tersimpan di variabel yang tepat. Nanti kita akan menambahkan penanganan error untuk menangani situasi tertentu yang berpotensi bermasalah, misalnya ketika pengguna tidak memberikan argumen sama sekali. Untuk sekarang, kita abaikan situasi itu dan lanjut menambahkan kemampuan membaca file.

[ch13]: ch13-00-functional-features.html
[ch7-idiomatic-use]: ch07-04-bringing-paths-into-scope-with-the-use-keyword.html#creating-idiomatic-use-paths
