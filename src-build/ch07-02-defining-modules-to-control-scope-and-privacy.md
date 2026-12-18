<!-- Old headings. Do not remove or links may break. -->

<a id="defining-modules-to-control-scope-and-privacy"></a>

## Mengontrol Scope dan Privasi dengan Modul

Di bagian ini, kita akan membahas modul dan bagian lain dari sistem modul, yaitu *path*, yang memungkinkan kamu memberi nama pada item; kata kunci `use` yang membawa path ke dalam scope; dan kata kunci `pub` untuk membuat item bersifat publik. Kita juga akan membahas kata kunci `as`, package eksternal, dan operator glob.

### Lembar Contekan Modul

Sebelum kita masuk ke detail modul dan path, di sini kita sediakan referensi cepat tentang cara kerja modul, path, kata kunci `use`, dan kata kunci `pub` di dalam kompilator, dan bagaimana kebanyakan developer mengatur kode mereka. Kita akan membahas contoh untuk setiap aturan ini sepanjang bab ini, tetapi ini adalah tempat yang bagus untuk dijadikan rujukan sebagai pengingat tentang cara kerja modul.

- **Mulai dari crate root**: Saat mengompilasi sebuah crate, kompilator pertama-tama mencari kode untuk dikompilasi di file crate root (biasanya _src/lib.rs_ untuk library crate dan _src/main.rs_ untuk binary crate).
- **Mendeklarasikan modul**: Di file crate root, kamu dapat mendeklarasikan modul baru; misalnya kamu mendeklarasikan modul “garden” dengan `mod garden;`. Kompilator akan mencari kode modul tersebut di tempat-tempat berikut:
  - Sebaris, di dalam kurung kurawal yang menggantikan titik koma setelah `mod garden`
  - Di file _src/garden.rs_
  - Di file _src/garden/mod.rs_
- **Mendeklarasikan submodul**: Di file mana pun selain crate root, kamu dapat mendeklarasikan submodul. Misalnya, kamu mungkin mendeklarasikan `mod vegetables;` di _src/garden.rs_. Kompilator akan mencari kode submodul tersebut di dalam direktori yang dinamai sesuai modul induk, di tempat-tempat berikut:
  - Sebaris, langsung setelah `mod vegetables`, di dalam kurung kurawal alih-alih titik koma
  - Di file _src/garden/vegetables.rs_
  - Di file _src/garden/vegetables/mod.rs_
- **Path ke kode di dalam modul**: Setelah sebuah modul menjadi bagian dari crate kamu, kamu dapat merujuk kode di modul tersebut dari mana saja di dalam crate yang sama, selama aturan privasi mengizinkan, dengan menggunakan path ke kode tersebut. Misalnya, tipe `Asparagus` di modul sayuran (vegetables) dalam garden akan ditemukan di `crate::garden::vegetables::Asparagus`.
- **Privat vs. publik**: Kode di dalam modul bersifat privat dari modul induknya secara default. Untuk membuat modul bersifat publik, deklarasikan dengan `pub mod` alih-alih `mod`. Untuk membuat item di dalam modul publik juga bersifat publik, gunakan `pub` sebelum deklarasinya.
- **Kata kunci `use`**: Di dalam sebuah scope, kata kunci `use` membuat jalan pintas ke item untuk mengurangi pengulangan path yang panjang. Di scope mana pun yang dapat merujuk ke `crate::garden::vegetables::Asparagus`, kamu dapat membuat jalan pintas dengan `use crate::garden::vegetables::Asparagus;`, dan sejak saat itu kamu hanya perlu menulis `Asparagus` untuk menggunakan tipe tersebut di dalam scope.

Di sini, kita membuat binary crate bernama `backyard` yang mengilustrasikan aturan-aturan ini. Direktori crate, yang juga bernama _backyard_, berisi file dan direktori berikut:

```text
backyard
├── Cargo.lock
├── Cargo.toml
└── src
    ├── garden
    │   └── vegetables.rs
    ├── garden.rs
    └── main.rs
```

File crate root dalam kasus ini adalah _src/main.rs_, dan isinya:

<figure class="listing">
<span class="file-name">Nama file: src/main.rs</span>


```rust,noplayground,ignore
{{#rustdoc_include ../listings/ch07-managing-growing-projects/quick-reference-example/src/main.rs}}
```


</figure>

Baris `pub mod garden;` memberi tahu kompilator untuk menyertakan kode yang ditemukannya di _src/garden.rs_, yaitu:

<figure class="listing">
<span class="file-name">Nama file: src/garden.rs</span>


```rust,noplayground,ignore
{{#rustdoc_include ../listings/ch07-managing-growing-projects/quick-reference-example/src/garden.rs}}
```


</figure>

Di sini, `pub mod vegetables;` berarti kode di _src/garden/vegetables.rs_ juga ikut disertakan. Kode tersebut adalah:

```rust,noplayground,ignore
{{#rustdoc_include ../listings/ch07-managing-growing-projects/quick-reference-example/src/garden/vegetables.rs}}
```

Sekarang mari kita masuk ke detail aturan-aturan ini dan mendemonstrasikannya dalam praktik!

### Mengelompokkan Kode Terkait dalam Modul

*Modul* memungkinkan kita mengatur kode di dalam crate agar mudah dibaca dan mudah digunakan kembali. Modul juga memungkinkan kita mengontrol *privasi* dari item, karena kode di dalam modul bersifat privat secara default. Item privat adalah detail implementasi internal yang tidak tersedia untuk digunakan dari luar. Kita dapat memilih untuk membuat modul dan item di dalamnya bersifat publik, yang akan mengeksposnya agar kode eksternal dapat menggunakan dan bergantung padanya.

Sebagai contoh, mari kita tulis sebuah library crate yang menyediakan fungsionalitas sebuah restoran. Kita akan mendefinisikan signature fungsi tetapi membiarkan body-nya kosong agar fokus kita pada organisasi kode, bukan pada implementasi restoran.

Dalam industri restoran, beberapa bagian dari restoran disebut sebagai *front of house* dan yang lain sebagai *back of house*. *Front of house* adalah tempat pelanggan berada; ini mencakup tempat host mendudukkan pelanggan, pelayan mengambil pesanan dan pembayaran, dan bartender membuat minuman. *Back of house* adalah tempat koki dan juru masak bekerja di dapur, tukang cuci piring membersihkan, dan manajer mengerjakan urusan administrasi.

Untuk menyusun crate kita dengan cara ini, kita dapat mengatur fungsi-fungsinya ke dalam modul bersarang. Buat library baru bernama `restaurant` dengan menjalankan `cargo new restaurant --lib`. Kemudian, masukkan kode di Kode 7-1 ke dalam _src/lib.rs_ untuk mendefinisikan beberapa modul dan signature fungsi; kode ini adalah bagian front of house.

<figure class="listing" id="listing-7-1">
<span class="file-name">Nama file: src/lib.rs</span>


```rust,noplayground
{{#rustdoc_include ../listings/ch07-managing-growing-projects/listing-07-01/src/lib.rs}}
```


<figcaption>Kode 7-1: Modul <code>front_of_house</code> yang berisi modul-modul lain, yang kemudian berisi fungsi-fungsi</figcaption>
</figure>

Kita mendefinisikan modul dengan kata kunci `mod` diikuti nama modul (dalam kasus ini, `front_of_house`). Isi modul kemudian ditempatkan di dalam kurung kurawal. Di dalam modul, kita dapat menempatkan modul lain, seperti dalam kasus ini dengan modul `hosting` dan `serving`. Modul juga dapat menampung definisi item lain, seperti struct, enum, konstanta, trait, dan, seperti di Kode 7-1, fungsi.

Dengan menggunakan modul, kita dapat mengelompokkan definisi yang terkait dan memberi nama mengapa keduanya berkaitan. Programmer yang menggunakan kode ini dapat menelusuri kode berdasarkan kelompoknya alih-alih harus membaca semua definisi, sehingga lebih mudah menemukan definisi yang relevan bagi mereka. Programmer yang menambahkan fungsionalitas baru ke kode ini akan tahu di mana harus menempatkan kode agar program tetap terorganisir.

Sebelumnya, kita menyebutkan bahwa _src/main.rs_ dan _src/lib.rs_ disebut *crate root*. Alasan namanya adalah isi dari salah satu dari dua file ini membentuk modul bernama `crate` di root struktur modul crate, yang dikenal sebagai *module tree*.

Kode 7-2 menunjukkan module tree untuk struktur di Kode 7-1.

<figure class="listing" id="listing-7-2">


```text
crate
 └── front_of_house
     ├── hosting
     │   ├── add_to_waitlist
     │   └── seat_at_table
     └── serving
         ├── take_order
         ├── serve_order
         └── take_payment
```


<figcaption>Kode 7-2: Module tree untuk kode di Kode 7-1</figcaption>
</figure>

Pohon ini menunjukkan bagaimana beberapa modul bersarang di dalam modul lain; misalnya, `hosting` bersarang di dalam `front_of_house`. Pohon ini juga menunjukkan bahwa beberapa modul merupakan *saudara* (sibling), artinya keduanya didefinisikan di modul yang sama; `hosting` dan `serving` adalah saudara yang didefinisikan di dalam `front_of_house`. Jika modul A berada di dalam modul B, kita katakan bahwa modul A adalah *anak* (child) dari modul B dan modul B adalah *induk* (parent) dari modul A. Perhatikan bahwa seluruh module tree berakar di bawah modul implisit bernama `crate`.

Module tree mungkin mengingatkanmu pada pohon direktori sistem berkas di komputermu; ini perbandingan yang sangat tepat! Sama seperti direktori dalam sistem berkas, kamu menggunakan modul untuk mengatur kodemu. Dan sama seperti file dalam direktori, kita membutuhkan cara untuk menemukan modul-modul kita.
