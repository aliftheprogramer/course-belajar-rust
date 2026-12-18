## Membawa Path ke dalam Scope dengan Kata Kunci `use`

Harus menulis path lengkap setiap kali memanggil fungsi bisa terasa merepotkan dan berulang. Di Kode 7-7, baik kita memilih absolute maupun relative path ke fungsi `add_to_waitlist`, setiap kali kita ingin memanggil `add_to_waitlist` kita juga harus menyebutkan `front_of_house` dan `hosting`. Untungnya, ada cara untuk menyederhanakan proses ini: Kita dapat membuat jalan pintas ke sebuah path dengan kata kunci `use` sekali saja, lalu menggunakan nama yang lebih pendek di mana pun lagi dalam scope tersebut.

Di Kode 7-11, kita membawa modul `crate::front_of_house::hosting` ke dalam scope fungsi `eat_at_restaurant` sehingga kita hanya perlu menulis `hosting::add_to_waitlist` untuk memanggil fungsi `add_to_waitlist` di `eat_at_restaurant`.

<figure class="listing" id="listing-7-11">
<span class="file-name">Nama file: src/lib.rs</span>


```rust,noplayground,test_harness
{{#rustdoc_include ../listings/ch07-managing-growing-projects/listing-07-11/src/lib.rs}}
```


<figcaption>Kode 7-11: Membawa modul ke dalam scope dengan <code>use</code></figcaption>
</figure>

Menambahkan `use` dan sebuah path di dalam scope mirip dengan membuat symbolic link di sistem berkas. Dengan menambahkan `use crate::front_of_house::hosting` di crate root, `hosting` sekarang menjadi nama yang valid di scope tersebut, seolah-olah modul `hosting` didefinisikan di crate root. Path yang dibawa ke dalam scope dengan `use` juga memeriksa privasi, sama seperti path lainnya.

Perhatikan bahwa `use` hanya membuat jalan pintas untuk scope tertentu tempat `use` berada. Kode 7-12 memindahkan fungsi `eat_at_restaurant` ke dalam modul anak baru bernama `customer`, yang kemudian menjadi scope yang berbeda dari pernyataan `use`, sehingga badan fungsinya tidak akan bisa dikompilasi.

<figure class="listing" id="listing-7-12">
<span class="file-name">Nama file: src/lib.rs</span>


```rust,noplayground,test_harness,does_not_compile,ignore
{{#rustdoc_include ../listings/ch07-managing-growing-projects/listing-07-12/src/lib.rs}}
```


<figcaption>Kode 7-12: Pernyataan <code>use</code> hanya berlaku di scope tempat ia berada.</figcaption>
</figure>

Error kompilator menunjukkan bahwa jalan pintas tersebut tidak lagi berlaku di dalam modul `customer`:

```console
{{#include ../listings/ch07-managing-growing-projects/listing-07-12/output.txt}}
```

Perhatikan juga bahwa ada peringatan bahwa `use` tidak lagi digunakan di scope-nya! Untuk memperbaiki masalah ini, pindahkan juga `use` ke dalam modul `customer`, atau rujuk jalan pintas di modul induk dengan `super::hosting` di dalam modul anak `customer`.

### Membuat Path `use` yang Idiomatik

Di Kode 7-11, kamu mungkin bertanya-tanya mengapa kita menulis `use crate::front_of_house::hosting` lalu memanggil `hosting::add_to_waitlist` di `eat_at_restaurant`, alih-alih menulis path `use` sampai ke fungsi `add_to_waitlist` untuk mencapai hasil yang sama, seperti di Kode 7-13.

<figure class="listing" id="listing-7-13">
<span class="file-name">Nama file: src/lib.rs</span>


```rust,noplayground,test_harness
{{#rustdoc_include ../listings/ch07-managing-growing-projects/listing-07-13/src/lib.rs}}
```


<figcaption>Kode 7-13: Membawa fungsi <code>add_to_waitlist</code> ke dalam scope dengan <code>use</code>, yang tidak idiomatik</figcaption>
</figure>

Meskipun Kode 7-11 dan Kode 7-13 sama-sama menyelesaikan tugas yang sama, Kode 7-11 adalah cara yang idiomatik untuk membawa fungsi ke dalam scope dengan `use`. Membawa modul induk dari fungsi ke dalam scope dengan `use` berarti kita harus menyebutkan modul induk saat memanggil fungsi. Menyebutkan modul induk saat memanggil fungsi membuatnya jelas bahwa fungsi tersebut tidak didefinisikan secara lokal, sambil tetap meminimalkan pengulangan path lengkap. Kode di Kode 7-13 tidak jelas di mana `add_to_waitlist` didefinisikan.

Di sisi lain, saat membawa struct, enum, dan item lainnya dengan `use`, adalah idiomatik untuk menyebutkan path lengkapnya. Kode 7-14 menunjukkan cara idiomatik untuk membawa struct `HashMap` dari pustaka standar ke dalam scope sebuah binary crate.

<figure class="listing" id="listing-7-14">
<span class="file-name">Nama file: src/main.rs</span>


```rust
{{#rustdoc_include ../listings/ch07-managing-growing-projects/listing-07-14/src/main.rs}}
```


<figcaption>Kode 7-14: Membawa <code>HashMap</code> ke dalam scope dengan cara yang idiomatik</figcaption>
</figure>

Tidak ada alasan kuat di balik idiom ini: Ini hanyalah konvensi yang sudah terbentuk, dan orang-orang sudah terbiasa membaca dan menulis kode Rust dengan cara ini.

Pengecualian dari idiom ini adalah jika kita membawa dua item dengan nama yang sama ke dalam scope dengan pernyataan `use`, karena Rust tidak mengizinkan hal itu. Kode 7-15 menunjukkan cara membawa dua tipe `Result` yang memiliki nama sama tetapi modul induk berbeda ke dalam scope, dan cara merujuk keduanya.

<figure class="listing" id="listing-7-15">
<span class="file-name">Nama file: src/lib.rs</span>


```rust,noplayground
{{#rustdoc_include ../listings/ch07-managing-growing-projects/listing-07-15/src/lib.rs:here}}
```


<figcaption>Kode 7-15: Membawa dua tipe dengan nama yang sama ke dalam scope yang sama memerlukan penggunaan modul induknya.</figcaption>
</figure>

Seperti yang kamu lihat, menggunakan modul induk membedakan kedua tipe `Result` tersebut. Jika sebagai gantinya kita menulis `use std::fmt::Result` dan `use std::io::Result`, kita akan memiliki dua tipe `Result` di scope yang sama, dan Rust tidak akan tahu yang mana yang kita maksud ketika kita menggunakan `Result`.

### Memberikan Nama Baru dengan Kata Kunci `as`

Ada solusi lain untuk masalah membawa dua tipe dengan nama yang sama ke dalam scope yang sama dengan `use`: Setelah path, kita dapat menentukan `as` dan nama lokal baru, atau *alias*, untuk tipe tersebut. Kode 7-16 menunjukkan cara lain untuk menulis kode di Kode 7-15 dengan mengganti nama salah satu dari kedua tipe `Result` menggunakan `as`.

<figure class="listing" id="listing-7-16">
<span class="file-name">Nama file: src/lib.rs</span>


```rust,noplayground
{{#rustdoc_include ../listings/ch07-managing-growing-projects/listing-07-16/src/lib.rs:here}}
```


<figcaption>Kode 7-16: Mengganti nama tipe saat dibawa ke dalam scope dengan kata kunci <code>as</code></figcaption>
</figure>

Di pernyataan `use` kedua, kita memilih nama baru `IoResult` untuk tipe `std::io::Result`, yang tidak akan bertabrakan dengan `Result` dari `std::fmt` yang juga telah kita bawa ke dalam scope. Kode 7-15 dan Kode 7-16 sama-sama dianggap idiomatik, jadi pilihannya terserah kamu!

### Mengekspor Ulang Nama dengan `pub use`

Ketika kita membawa sebuah nama ke dalam scope dengan kata kunci `use`, nama tersebut bersifat privat terhadap scope tempat kita mengimpornya. Untuk memungkinkan kode di luar scope tersebut merujuk nama itu seolah-olah didefinisikan di scope tersebut, kita dapat menggabungkan `pub` dan `use`. Teknik ini disebut *re-exporting* karena kita membawa sebuah item ke dalam scope tetapi juga membuat item tersebut tersedia bagi orang lain untuk dibawa ke dalam scope mereka.

Kode 7-17 menunjukkan kode di Kode 7-11 dengan `use` di modul root diubah menjadi `pub use`.

<figure class="listing" id="listing-7-17">
<span class="file-name">Nama file: src/lib.rs</span>


```rust,noplayground,test_harness
{{#rustdoc_include ../listings/ch07-managing-growing-projects/listing-07-17/src/lib.rs}}
```


<figcaption>Kode 7-17: Membuat sebuah nama tersedia untuk digunakan oleh kode apa pun dari scope baru dengan <code>pub use</code></figcaption>
</figure>

Sebelum perubahan ini, kode eksternal harus memanggil fungsi `add_to_waitlist` dengan menggunakan path `restaurant::front_of_house::hosting::add_to_waitlist()`, yang juga mengharuskan modul `front_of_house` ditandai sebagai `pub`. Sekarang setelah `pub use` ini mengekspor ulang modul `hosting` dari modul root, kode eksternal dapat menggunakan path `restaurant::hosting::add_to_waitlist()` sebagai gantinya.

Re-exporting berguna ketika struktur internal kode kamu berbeda dari cara programmer yang memanggil kodemu memikirkan domain tersebut. Misalnya, dalam metafora restoran ini, orang yang menjalankan restoran memikirkan “front of house” dan “back of house.” Tetapi pelanggan yang mengunjungi restoran kemungkinan besar tidak akan memikirkan bagian-bagian restoran dengan istilah tersebut. Dengan `pub use`, kita dapat menulis kode kita dengan satu struktur tetapi mengekspos struktur yang berbeda. Melakukan hal itu membuat library kita terorganisir dengan baik bagi programmer yang mengerjakan library tersebut maupun programmer yang memanggil library tersebut. Kita akan melihat contoh lain dari `pub use` dan bagaimana pengaruhnya terhadap dokumentasi crate kamu di [“Mengekspor API Publik yang Praktis”][ch14-pub-use]<!-- ignore --> di Bab 14.

### Menggunakan Package Eksternal

Di Bab 2, kita memprogram proyek game tebak-tebakan yang menggunakan package eksternal bernama `rand` untuk mendapatkan angka acak. Untuk menggunakan `rand` di proyek kita, kita menambahkan baris ini ke _Cargo.toml_:

<!-- When updating the version of `rand` used, also update the version of
`rand` used in these files so they all match:

* ch01-01-installation.md
* ch02-00-guessing-game-tutorial.md
* ch14-03-cargo-workspaces.md
-->

<figure class="listing">
<span class="file-name">Nama file: Cargo.toml</span>


```toml
{{#include ../listings/ch02-guessing-game-tutorial/listing-02-02/Cargo.toml:9:}}
```


</figure>

Menambahkan `rand` sebagai dependensi di _Cargo.toml_ memberi tahu Cargo untuk mengunduh package `rand` beserta dependensinya dari [crates.io](https://crates.io/) dan membuat `rand` tersedia untuk proyek kita.

Kemudian, untuk membawa definisi dari `rand` ke dalam scope package kita, kita menambahkan baris `use` yang diawali dengan nama crate, `rand`, dan mencantumkan item yang ingin kita bawa ke dalam scope. Ingat bahwa di [“Menghasilkan Angka Acak”][rand]<!-- ignore --> di Bab 2, kita membawa item dari modul `rand::prelude` ke dalam scope dan memanggil fungsi `rand::rng`:

```rust,ignore
{{#rustdoc_include ../listings/ch02-guessing-game-tutorial/listing-02-03/src/main.rs:ch07-04}}
```

Anggota komunitas Rust telah menyediakan banyak package di [crates.io](https://crates.io/), dan menarik salah satu dari mereka ke dalam package kamu melibatkan langkah-langkah yang sama: mencantumkannya di file _Cargo.toml_ package kamu dan menggunakan `use` untuk membawa item dari crate mereka ke dalam scope.

Perhatikan bahwa pustaka standar `std` juga merupakan crate yang berada di luar package kita. Karena pustaka standar sudah disertakan dengan bahasa Rust, kita tidak perlu mengubah _Cargo.toml_ untuk menyertakan `std`. Tetapi kita perlu tetap merujuknya dengan `use` untuk membawa item dari sana ke dalam scope package kita. Misalnya, dengan `HashMap` kita akan menggunakan baris ini:

```rust
use std::collections::HashMap;
```

Ini adalah absolute path yang diawali dengan `std`, nama crate pustaka standar.

<!-- Old headings. Do not remove or links may break. -->

<a id="using-nested-paths-to-clean-up-large-use-lists"></a>

### Menggunakan Nested Path untuk Merapikan Daftar `use` yang Panjang

Jika kita menggunakan beberapa item yang didefinisikan di crate atau modul yang sama, mencantumkan setiap item di baris sendiri dapat memakan banyak ruang vertikal di file kita. Misalnya, dua pernyataan `use` ini yang kita miliki di game tebak-tebakan di Kode 2-4 membawa item dari `std` ke dalam scope:

<figure class="listing">
<span class="file-name">Nama file: src/main.rs</span>


```rust,ignore
{{#rustdoc_include ../listings/ch07-managing-growing-projects/no-listing-01-use-std-unnested/src/main.rs:here}}
```


</figure>

Sebagai gantinya, kita dapat menggunakan nested path untuk membawa item yang sama ke dalam scope dalam satu baris. Kita melakukannya dengan menentukan bagian umum dari path, diikuti dua titik dua, lalu kurung kurawal yang berisi daftar bagian path yang berbeda, seperti ditunjukkan di Kode 7-18.

<figure class="listing" id="listing-7-18">
<span class="file-name">Nama file: src/main.rs</span>


```rust,ignore
{{#rustdoc_include ../listings/ch07-managing-growing-projects/listing-07-18/src/main.rs:here}}
```


<figcaption>Kode 7-18: Menentukan nested path untuk membawa beberapa item dengan prefiks yang sama ke dalam scope</figcaption>
</figure>

Di program yang lebih besar, membawa banyak item ke dalam scope dari crate atau modul yang sama dengan nested path dapat sangat mengurangi jumlah pernyataan `use` yang terpisah!

Kita dapat menggunakan nested path di level mana pun dalam sebuah path, yang berguna ketika menggabungkan dua pernyataan `use` yang berbagi subpath yang sama. Misalnya, Kode 7-19 menunjukkan dua pernyataan `use`: satu yang membawa `std::io` ke dalam scope dan satu yang membawa `std::io::Write` ke dalam scope.

<figure class="listing" id="listing-7-19">
<span class="file-name">Nama file: src/lib.rs</span>


```rust,noplayground
{{#rustdoc_include ../listings/ch07-managing-growing-projects/listing-07-19/src/lib.rs}}
```


<figcaption>Kode 7-19: Dua pernyataan <code>use</code> di mana salah satunya adalah subpath dari yang lain</figcaption>
</figure>

Bagian yang sama dari kedua path ini adalah `std::io`, dan itu adalah path pertama yang lengkap. Untuk menggabungkan kedua path ini menjadi satu pernyataan `use`, kita dapat menggunakan `self` di dalam nested path, seperti ditunjukkan di Kode 7-20.

<figure class="listing" id="listing-7-20">
<span class="file-name">Nama file: src/lib.rs</span>


```rust,noplayground
{{#rustdoc_include ../listings/ch07-managing-growing-projects/listing-07-20/src/lib.rs}}
```


<figcaption>Kode 7-20: Menggabungkan path di Kode 7-19 menjadi satu pernyataan <code>use</code></figcaption>
</figure>

Baris ini membawa `std::io` dan `std::io::Write` ke dalam scope.

<!-- Old headings. Do not remove or links may break. -->

<a id="the-glob-operator"></a>

### Mengimpor Item dengan Operator Glob

Jika kita ingin membawa *semua* item publik yang didefinisikan di sebuah path ke dalam scope, kita dapat menentukan path tersebut diikuti dengan operator glob `*`:

```rust
use std::collections::*;
```

Pernyataan `use` ini membawa semua item publik yang didefinisikan di `std::collections` ke dalam scope saat ini. Berhati-hatilah saat menggunakan operator glob! Glob dapat membuat lebih sulit untuk mengetahui nama apa saja yang ada di dalam scope dan di mana sebuah nama yang digunakan dalam program kamu didefinisikan. Selain itu, jika dependensi mengubah definisinya, item yang kamu impor juga ikut berubah, yang dapat menyebabkan error kompilator saat kamu memperbarui dependensi tersebut, misalnya jika dependensi menambahkan definisi dengan nama yang sama dengan definisimu di scope yang sama.

Operator glob sering digunakan saat pengujian untuk membawa semua hal yang diuji ke dalam modul `tests`; kita akan membahas itu di [“Cara Menulis Pengujian”][writing-tests]<!-- ignore --> di Bab 11. Operator glob juga kadang digunakan sebagai bagian dari pola prelude: Lihat [dokumentasi pustaka standar](../std/prelude/index.html#other-preludes)<!-- ignore --> untuk informasi lebih lanjut tentang pola tersebut.

[ch14-pub-use]: ch14-02-publishing-to-crates-io.html#exporting-a-convenient-public-api
[rand]: ch02-00-guessing-game-tutorial.html#generating-a-random-number
[writing-tests]: ch11-01-writing-tests.html#how-to-write-tests
