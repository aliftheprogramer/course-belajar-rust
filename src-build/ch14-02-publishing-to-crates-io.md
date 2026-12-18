## Mempublikasikan Crate ke Crates.io

Kita sudah menggunakan package dari [crates.io](https://crates.io/)<!-- ignore --> sebagai dependency proyek kita, tetapi kamu juga bisa membagikan kodemu kepada orang lain dengan mempublikasikan package milikmu sendiri. Registry crate di [crates.io](https://crates.io/)<!-- ignore --> mendistribusikan kode sumber package kamu, jadi situs ini terutama menampung kode yang bersifat *open source*.

Rust dan Cargo memiliki fitur yang membuat package yang kamu publikasikan lebih mudah ditemukan dan digunakan orang lain. Kita akan membahas beberapa fitur tersebut terlebih dahulu, lalu menjelaskan cara mempublikasikan package.

### Membuat Dokumentasi Comment yang Berguna

Mendokumentasikan package kamu dengan akurat akan membantu pengguna lain mengetahui cara dan kapan menggunakannya, jadi menginvestasikan waktu untuk menulis dokumentasi itu sepadan. Di Bab 3, kita sudah membahas cara memberi komentar pada kode Rust menggunakan dua garis miring, `//`. Rust juga memiliki jenis komentar khusus untuk dokumentasi, yang dikenal sebagai *documentation comment*, yang akan menghasilkan dokumentasi HTML. HTML tersebut menampilkan isi documentation comment untuk item API publik yang ditujukan bagi programmer yang ingin tahu cara *menggunakan* crate kamu, bukan bagaimana crate kamu *diimplementasikan*.

Documentation comment menggunakan tiga garis miring, `///`, bukan dua, dan mendukung notasi Markdown untuk memformat teks. Letakkan documentation comment tepat sebelum item yang didokumentasikannya. Kode 14-1 menunjukkan documentation comment untuk fungsi `add_one` di dalam crate bernama `my_crate`.

<figure class="listing" id="listing-14-1">
<span class="file-name">Nama file: src/lib.rs</span>


```rust,ignore
{{#rustdoc_include ../listings/ch14-more-about-cargo/listing-14-01/src/lib.rs}}
```


<figcaption>Kode 14-1: Sebuah documentation comment untuk fungsi</figcaption>
</figure>

Di sini, kita memberikan deskripsi tentang apa yang dilakukan fungsi `add_one`, memulai sebuah bagian dengan heading `Examples`, lalu menyediakan kode yang mendemonstrasikan cara menggunakan fungsi `add_one`. Kita bisa membuat dokumentasi HTML dari documentation comment ini dengan menjalankan `cargo doc`. Perintah ini menjalankan alat `rustdoc` yang didistribusikan bersama Rust dan menyimpan dokumentasi HTML yang dihasilkan di direktori _target/doc_.

Untuk kemudahan, menjalankan `cargo doc --open` akan membangun HTML untuk dokumentasi crate kamu saat ini (beserta dokumentasi semua dependency crate kamu) dan membuka hasilnya di browser web. Buka fungsi `add_one` dan kamu akan melihat bagaimana teks di documentation comment ditampilkan, seperti yang ditunjukkan pada Gambar 14-1.

<img alt="Rendered HTML documentation for the `add_one` function of `my_crate`" src="img/trpl14-01.png" class="center" />

<span class="caption">Gambar 14-1: Dokumentasi HTML untuk fungsi `add_one`</span>

#### Bagian yang Sering Digunakan

Kita menggunakan heading Markdown `# Examples` pada Kode 14-1 untuk membuat sebuah bagian di HTML dengan judul "Examples". Berikut adalah beberapa bagian lain yang biasa digunakan penulis crate dalam dokumentasi mereka:

- **Panics**: Ini adalah skenario di mana fungsi yang didokumentasikan bisa mengalami *panic*. Pemanggil fungsi yang tidak ingin programnya panic sebaiknya memastikan tidak memanggil fungsi tersebut dalam situasi ini.
- **Errors**: Jika fungsi mengembalikan `Result`, menjelaskan jenis-jenis *error* yang mungkin terjadi dan kondisi apa yang dapat menyebabkan error tersebut dikembalikan bisa sangat membantu pemanggil, sehingga mereka dapat menulis kode untuk menangani berbagai jenis error dengan cara yang berbeda.
- **Safety**: Jika fungsi bersifat `unsafe` untuk dipanggil (kita akan membahas *unsafe* di Bab 20), harus ada bagian yang menjelaskan mengapa fungsi tersebut tidak aman dan membahas invariant yang diharapkan fungsi untuk dijaga oleh pemanggilnya.

Sebagian besar documentation comment tidak memerlukan semua bagian ini, tetapi ini adalah daftar periksa yang baik untuk mengingatkan aspek-aspek kode yang kemungkinan diminati pengguna.

#### Documentation Comment sebagai Tes

Menambahkan blok kode contoh di documentation comment dapat membantu mendemonstrasikan cara menggunakan library kamu, dan ada keuntungan tambahan: menjalankan `cargo test` akan menjalankan contoh kode di dokumentasimu sebagai tes! Tidak ada yang lebih baik daripada dokumentasi yang disertai contoh. Tetapi tidak ada yang lebih buruk daripada contoh yang tidak berfungsi karena kodenya sudah berubah sejak dokumentasi ditulis. Jika kita menjalankan `cargo test` dengan dokumentasi untuk fungsi `add_one` dari Kode 14-1, kita akan melihat bagian di hasil tes yang tampak seperti ini:

<!-- manual-regeneration
cd listings/ch14-more-about-cargo/listing-14-01/
cargo test
copy just the doc-tests section below
-->

```text
   Doc-tests my_crate

running 1 test
test src/lib.rs - add_one (line 5) ... ok

test result: ok. 1 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.27s
```

Sekarang, jika kita mengubah fungsi atau contohnya sehingga `assert_eq!` dalam contoh mengalami panic, dan menjalankan `cargo test` lagi, kita akan melihat bahwa doc test mendeteksi bahwa contoh dan kode sudah tidak sinkron satu sama lain!

<!-- Old headings. Do not remove or links may break. -->

<a id="commenting-contained-items"></a>

#### Komentar untuk Item yang Mengandung

Gaya documentation comment `//!` menambahkan dokumentasi ke item yang *mengandung* komentar tersebut, bukan ke item-item yang *mengikuti* komentar. Kita biasanya menggunakan documentation comment ini di dalam file root crate (secara konvensi _src/lib.rs_) atau di dalam modul untuk mendokumentasikan crate atau modul secara keseluruhan.

Misalnya, untuk menambahkan dokumentasi yang menjelaskan tujuan crate `my_crate` yang berisi fungsi `add_one`, kita menambahkan documentation comment yang diawali dengan `//!` di awal file _src/lib.rs_, seperti yang ditunjukkan pada Kode 14-2.

<figure class="listing" id="listing-14-2">
<span class="file-name">Nama file: src/lib.rs</span>


```rust,ignore
{{#rustdoc_include ../listings/ch14-more-about-cargo/listing-14-02/src/lib.rs:here}}
```


<figcaption>Kode 14-2: Dokumentasi untuk crate <code>my_crate</code> secara keseluruhan</figcaption>
</figure>

Perhatikan bahwa tidak ada kode apa pun setelah baris terakhir yang diawali dengan `//!`. Karena kita memulai komentar dengan `//!` alih-alih `///`, kita mendokumentasikan item yang berisi komentar ini, bukan item yang mengikuti komentar ini. Dalam kasus ini, item tersebut adalah file _src/lib.rs_, yaitu root crate. Komentar ini menjelaskan keseluruhan crate.

Ketika kita menjalankan `cargo doc --open`, komentar ini akan ditampilkan di halaman depan dokumentasi `my_crate`, di atas daftar item publik dalam crate, seperti yang ditunjukkan pada Gambar 14-2.

Documentation comment di dalam item sangat berguna terutama untuk mendeskripsikan crate dan modul. Gunakan untuk menjelaskan tujuan keseluruhan dari wadah tersebut agar pengguna bisa memahami organisasi crate.

<img alt="Rendered HTML documentation with a comment for the crate as a whole" src="img/trpl14-02.png" class="center" />

<span class="caption">Gambar 14-2: Dokumentasi `my_crate` yang sudah dirender, termasuk komentar yang menjelaskan crate secara keseluruhan</span>

<!-- Old headings. Do not remove or links may break. -->

<a id="exporting-a-convenient-public-api-with-pub-use"></a>

### Mengekspor API Publik yang Praktis

Struktur API publik adalah pertimbangan utama saat mempublikasikan crate. Orang yang menggunakan crate kamu kurang familiar dengan strukturnya dibandingkan kamu, dan mungkin kesulitan menemukan bagian yang ingin mereka gunakan jika crate kamu memiliki hierarki modul yang besar.

Di Bab 7, kita sudah membahas cara membuat item menjadi publik menggunakan kata kunci `pub`, dan cara membawa item ke dalam scope menggunakan kata kunci `use`. Namun, struktur yang masuk akal bagimu saat mengembangkan crate mungkin tidak terlalu praktis bagi penggunamu. Kamu mungkin ingin mengatur struct-mu dalam hierarki yang terdiri dari beberapa level, tetapi kemudian orang yang ingin menggunakan tipe yang kamu definisikan jauh di dalam hierarki mungkin kesulitan mengetahui bahwa tipe itu ada. Mereka mungkin juga kesal harus menulis `use my_crate::some_module::another_module::UsefulType;` alih-alih `use my_crate::UsefulType;`.

Kabar baiknya, jika struktur tersebut *tidak* praktis digunakan orang lain dari library lain, kamu tidak perlu menata ulang organisasi internalmu. Sebagai gantinya, kamu bisa melakukan *re-export* item untuk membuat struktur publik yang berbeda dari struktur privatmu menggunakan `pub use`. *Re-exporting* mengambil item publik di satu lokasi dan membuatnya juga dapat diakses secara publik di lokasi lain, seolah-olah item itu didefinisikan di lokasi lain tersebut.

Sebagai contoh, misalkan kita membuat library bernama `art` untuk memodelkan konsep artistik. Di dalam library ini ada dua modul: modul `kinds` yang berisi dua enum bernama `PrimaryColor` dan `SecondaryColor`, serta modul `utils` yang berisi fungsi bernama `mix`, seperti yang ditunjukkan pada Kode 14-3.

<figure class="listing" id="listing-14-3">
<span class="file-name">Nama file: src/lib.rs</span>


```rust,noplayground,test_harness
{{#rustdoc_include ../listings/ch14-more-about-cargo/listing-14-03/src/lib.rs:here}}
```


<figcaption>Kode 14-3: Library <code>art</code> dengan item yang diatur ke dalam modul <code>kinds</code> dan <code>utils</code></figcaption>
</figure>

Gambar 14-3 menunjukkan bagaimana tampilan halaman depan dokumentasi crate ini yang dihasilkan oleh `cargo doc`.

<img alt="Rendered documentation for the `art` crate that lists the `kinds` and `utils` modules" src="img/trpl14-03.png" class="center" />

<span class="caption">Gambar 14-3: Halaman depan dokumentasi `art` yang mencantumkan modul `kinds` dan `utils`</span>

Perhatikan bahwa tipe `PrimaryColor` dan `SecondaryColor` tidak tercantum di halaman depan, begitu pula fungsi `mix`. Kita harus mengklik `kinds` dan `utils` untuk melihatnya.

Crate lain yang bergantung pada library ini memerlukan pernyataan `use` yang membawa item dari `art` ke dalam scope, dengan menyebutkan struktur modul yang sudah didefinisikan saat ini. Kode 14-4 menunjukkan contoh crate yang menggunakan item `PrimaryColor` dan `mix` dari crate `art`.

<figure class="listing" id="listing-14-4">
<span class="file-name">Nama file: src/main.rs</span>


```rust,ignore
{{#rustdoc_include ../listings/ch14-more-about-cargo/listing-14-04/src/main.rs}}
```


<figcaption>Kode 14-4: Sebuah crate yang menggunakan item dari crate <code>art</code> dengan struktur internalnya yang diekspor</figcaption>
</figure>

Penulis kode di Kode 14-4, yang menggunakan crate `art`, harus mencari tahu bahwa `PrimaryColor` berada di modul `kinds` dan `mix` berada di modul `utils`. Struktur modul crate `art` lebih relevan bagi developer yang mengerjakan crate `art` dibanding bagi mereka yang menggunakannya. Struktur internal tidak memuat informasi yang berguna bagi seseorang yang ingin memahami cara menggunakan crate `art`, malah menimbulkan kebingungan karena developer yang menggunakannya harus mencari tahu di mana harus mencari, dan harus menyebutkan nama modul dalam pernyataan `use`.

Untuk menghilangkan organisasi internal dari API publik, kita bisa mengubah kode crate `art` di Kode 14-3 dengan menambahkan pernyataan `pub use` untuk me-re-export item di level paling atas, seperti yang ditunjukkan pada Kode 14-5.

<figure class="listing" id="listing-14-5">
<span class="file-name">Nama file: src/lib.rs</span>


```rust,ignore
{{#rustdoc_include ../listings/ch14-more-about-cargo/listing-14-05/src/lib.rs:here}}
```


<figcaption>Kode 14-5: Menambahkan pernyataan <code>pub use</code> untuk me-re-export item</figcaption>
</figure>

Dokumentasi API yang dihasilkan `cargo doc` untuk crate ini sekarang akan mencantumkan dan menautkan re-export di halaman depan, seperti yang ditunjukkan pada Gambar 14-4, sehingga tipe `PrimaryColor` dan `SecondaryColor` serta fungsi `mix` lebih mudah ditemukan.

<img alt="Rendered documentation for the `art` crate with the re-exports on the front page" src="img/trpl14-04.png" class="center" />

<span class="caption">Gambar 14-4: Halaman depan dokumentasi `art` yang mencantumkan re-export</span>

Pengguna crate `art` tetap bisa melihat dan menggunakan struktur internal dari Kode 14-3 seperti yang didemonstrasikan pada Kode 14-4, atau mereka bisa menggunakan struktur yang lebih praktis dari Kode 14-5, seperti yang ditunjukkan pada Kode 14-6.

<figure class="listing" id="listing-14-6">
<span class="file-name">Nama file: src/main.rs</span>


```rust,ignore
{{#rustdoc_include ../listings/ch14-more-about-cargo/listing-14-06/src/main.rs:here}}
```


<figcaption>Kode 14-6: Program yang menggunakan item re-export dari crate <code>art</code></figcaption>
</figure>

Dalam kasus ketika ada banyak modul bersarang, me-re-export tipe di level paling atas dengan `pub use` dapat membuat perbedaan besar bagi pengalaman pengguna crate. Penggunaan `pub use` yang umum lainnya adalah me-re-export definisi dari sebuah dependency di crate saat ini agar definisi crate tersebut menjadi bagian dari API publik crate kamu.

Membuat struktur API publik yang berguna lebih merupakan seni daripada sains, dan kamu bisa melakukan iterasi untuk menemukan API yang paling cocok bagi penggunamu. Memilih `pub use` memberimu fleksibilitas dalam menata struktur crate secara internal dan memisahkan struktur internal tersebut dari apa yang kamu tampilkan kepada penggunamu. Coba lihat sebagian kode dari crate yang sudah kamu instal untuk melihat apakah struktur internalnya berbeda dari API publiknya.

### Mengatur Akun Crates.io

Sebelum kamu bisa mempublikasikan crate apa pun, kamu perlu membuat akun di [crates.io](https://crates.io/)<!-- ignore --> dan mendapatkan API token. Untuk itu, kunjungi halaman utama di [crates.io](https://crates.io/)<!-- ignore --> dan masuk menggunakan akun GitHub. (Akun GitHub saat ini menjadi syarat, tetapi situs ini mungkin akan mendukung cara lain untuk membuat akun di masa depan.) Setelah masuk, kunjungi pengaturan akunmu di [https://crates.io/me/](https://crates.io/me/)<!-- ignore --> dan ambil API key-mu. Kemudian, jalankan perintah `cargo login` dan tempelkan API key-mu ketika diminta, seperti ini:

```console
$ cargo login
abcdefghijklmnopqrstuvwxyz012345
```

Perintah ini akan memberi tahu Cargo tentang API token-mu dan menyimpannya secara lokal di _~/.cargo/credentials.toml_. Perlu diingat bahwa token ini bersifat rahasia: jangan bagikan kepada siapa pun. Jika kamu membagikannya kepada siapa pun karena alasan apa pun, kamu sebaiknya mencabut token tersebut dan membuat token baru di [crates.io](https://crates.io/)<!-- ignore -->.

### Menambahkan Metadata ke Crate Baru

Misalkan kamu memiliki crate yang ingin dipublikasikan. Sebelum mempublikasikannya, kamu perlu menambahkan beberapa metadata di bagian `[package]` file _Cargo.toml_ crate tersebut.

Crate kamu memerlukan nama yang unik. Selama kamu mengerjakan crate secara lokal, kamu bebas memberi nama crate apa pun yang kamu inginkan. Namun, nama crate di [crates.io](https://crates.io/)<!-- ignore --> dialokasikan berdasarkan prinsip siapa cepat dia dapat. Setelah sebuah nama crate sudah dipakai, tidak ada orang lain yang dapat mempublikasikan crate dengan nama tersebut. Sebelum mencoba mempublikasikan crate, cari nama yang ingin kamu gunakan. Jika nama tersebut sudah dipakai, kamu perlu mencari nama lain dan mengedit field `name` di file _Cargo.toml_ pada bagian `[package]` agar menggunakan nama baru untuk publikasi, seperti ini:

<span class="filename">Nama file: Cargo.toml</span>

```toml
[package]
name = "guessing_game"
```

Bahkan jika kamu sudah memilih nama yang unik, ketika kamu menjalankan `cargo publish` untuk mempublikasikan crate pada tahap ini, kamu akan mendapatkan peringatan lalu error:

<!-- manual-regeneration
Create a new package with an unregistered name, making no further modifications
  to the generated package, so it is missing the description and license fields.
cargo publish
copy just the relevant lines below
-->

```console
$ cargo publish
    Updating crates.io index
warning: manifest has no description, license, license-file, documentation, homepage or repository.
See https://doc.rust-lang.org/cargo/reference/manifest.html#package-metadata for more info.
--snip--
error: failed to publish to registry at https://crates.io

Caused by:
  the remote server responded with an error (status 400 Bad Request): missing or empty metadata fields: description, license. Please see https://doc.rust-lang.org/cargo/reference/manifest.html for more information on configuring these fields
```

Hal ini menghasilkan error karena kamu kekurangan informasi penting: deskripsi dan lisensi diperlukan agar orang tahu apa yang dilakukan crate kamu dan dengan ketentuan apa mereka boleh menggunakannya. Di _Cargo.toml_, tambahkan deskripsi yang cukup satu atau dua kalimat, karena deskripsi ini akan muncul bersama crate kamu di hasil pencarian. Untuk field `license`, kamu perlu memberikan *nilai identifier lisensi*. [Software Package Data Exchange (SPDX) dari Linux Foundation][spdx] mencantumkan identifier yang bisa kamu gunakan untuk nilai ini. Misalnya, untuk menyatakan bahwa kamu melisensikan crate dengan Lisensi MIT, tambahkan identifier `MIT`:

<span class="filename">Nama file: Cargo.toml</span>

```toml
[package]
name = "guessing_game"
license = "MIT"
```

Jika kamu ingin menggunakan lisensi yang tidak ada di SPDX, kamu perlu menaruh teks lisensi tersebut di sebuah file, menyertakan file itu di proyekmu, lalu menggunakan `license-file` untuk menyebutkan nama file tersebut sebagai pengganti kunci `license`.

Panduan tentang lisensi mana yang sesuai untuk proyekmu berada di luar cakupan buku ini. Banyak orang di komunitas Rust melisensikan proyek mereka dengan cara yang sama seperti Rust, yaitu dengan lisensi ganda `MIT OR Apache-2.0`. Praktik ini menunjukkan bahwa kamu juga bisa menyebutkan beberapa identifier lisensi yang dipisahkan dengan `OR` agar proyekmu memiliki beberapa lisensi.

Dengan nama yang unik, versi, deskripsi, dan lisensi yang sudah ditambahkan, file _Cargo.toml_ untuk proyek yang siap dipublikasikan mungkin terlihat seperti ini:

<span class="filename">Nama file: Cargo.toml</span>

```toml
[package]
name = "guessing_game"
version = "0.1.0"
edition = "2024"
description = "A fun game where you guess what number the computer has chosen."
license = "MIT OR Apache-2.0"

[dependencies]
```

[Dokumentasi Cargo](https://doc.rust-lang.org/cargo/) menjelaskan metadata lain yang bisa kamu tentukan agar orang lain lebih mudah menemukan dan menggunakan crate kamu.

### Mempublikasikan ke Crates.io

Sekarang setelah kamu membuat akun, menyimpan API token, memilih nama untuk crate, dan menentukan metadata yang diperlukan, kamu siap untuk mempublikasikan! Mempublikasikan crate berarti mengunggah versi tertentu ke [crates.io](https://crates.io/)<!-- ignore --> agar orang lain dapat menggunakannya.

Berhati-hatilah, karena publikasi bersifat *permanen*. Versi tersebut tidak akan pernah bisa ditimpa, dan kodenya tidak dapat dihapus kecuali dalam keadaan tertentu. Salah satu tujuan utama Crates.io adalah berfungsi sebagai arsip permanen kode sehingga build dari semua proyek yang bergantung pada crate dari [crates.io](https://crates.io/)<!-- ignore --> akan terus berfungsi. Mengizinkan penghapusan versi akan membuat tujuan tersebut mustahil dicapai. Namun, tidak ada batasan jumlah versi crate yang bisa kamu publikasikan.

Jalankan perintah `cargo publish` lagi. Kali ini seharusnya berhasil:

<!-- manual-regeneration
go to some valid crate, publish a new version
cargo publish
copy just the relevant lines below
-->

```console
$ cargo publish
    Updating crates.io index
   Packaging guessing_game v0.1.0 (file:///projects/guessing_game)
    Packaged 6 files, 1.2KiB (895.0B compressed)
   Verifying guessing_game v0.1.0 (file:///projects/guessing_game)
   Compiling guessing_game v0.1.0
(file:///projects/guessing_game/target/package/guessing_game-0.1.0)
    Finished `dev` profile [unoptimized + debuginfo] target(s) in 0.19s
   Uploading guessing_game v0.1.0 (file:///projects/guessing_game)
    Uploaded guessing_game v0.1.0 to registry `crates-io`
note: waiting for `guessing_game v0.1.0` to be available at registry
`crates-io`.
You may press ctrl-c to skip waiting; the crate should be available shortly.
   Published guessing_game v0.1.0 at registry `crates-io`
```

Selamat! Kamu sekarang telah membagikan kodemu kepada komunitas Rust, dan siapa pun dapat dengan mudah menambahkan crate kamu sebagai dependency proyek mereka.

### Mempublikasikan Versi Baru dari Crate yang Sudah Ada

Ketika kamu sudah membuat perubahan pada crate dan siap merilis versi baru, ubah nilai `version` yang tertulis di file _Cargo.toml_ lalu publikasikan ulang. Gunakan [aturan Semantic Versioning][semver] untuk menentukan nomor versi berikutnya yang tepat, berdasarkan jenis perubahan yang kamu buat. Kemudian, jalankan `cargo publish` untuk mengunggah versi baru.

<!-- Old headings. Do not remove or links may break. -->

<a id="removing-versions-from-cratesio-with-cargo-yank"></a>
<a id="deprecating-versions-from-cratesio-with-cargo-yank"></a>

### Menghentikan Penggunaan Versi di Crates.io

Meskipun kamu tidak bisa menghapus versi crate sebelumnya, kamu bisa mencegah proyek lain menambahkannya sebagai dependency baru di masa depan. Ini berguna ketika sebuah versi crate rusak karena satu dan lain hal. Dalam situasi seperti itu, Cargo mendukung fitur *yanking* versi crate.

*Yanking* sebuah versi mencegah proyek baru bergantung pada versi tersebut, sekaligus membiarkan semua proyek yang sudah bergantung padanya tetap berjalan. Pada dasarnya, yank berarti bahwa semua proyek yang memiliki _Cargo.lock_ tidak akan rusak, dan file _Cargo.lock_ apa pun yang dibuat di masa depan tidak akan menggunakan versi yang sudah di-yank.

Untuk melakukan yank pada versi crate, di direktori crate yang sudah pernah kamu publikasikan, jalankan `cargo yank` dan sebutkan versi mana yang ingin kamu yank. Misalnya, jika kita sudah mempublikasikan crate bernama `guessing_game` versi 1.0.1 dan ingin meng-yank-nya, maka kita akan menjalankan perintah berikut di direktori proyek `guessing_game`:

<!-- manual-regeneration:
cargo yank carol-test --version 2.1.0
cargo yank carol-test --version 2.1.0 --undo
-->

```console
$ cargo yank --vers 1.0.1
    Updating crates.io index
        Yank guessing_game@1.0.1
```

Dengan menambahkan `--undo` pada perintah, kamu juga bisa membatalkan yank dan mengizinkan proyek mulai bergantung pada versi tersebut lagi:

```console
$ cargo yank --vers 1.0.1 --undo
    Updating crates.io index
      Unyank guessing_game@1.0.1
```

Yank *tidak* menghapus kode apa pun. Misalnya, yank tidak dapat menghapus rahasia yang terunggah secara tidak sengaja. Jika hal itu terjadi, kamu harus segera mengganti rahasia tersebut.

[spdx]: https://spdx.org/licenses/
[semver]: https://semver.org/
