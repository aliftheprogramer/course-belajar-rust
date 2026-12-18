## Refactoring untuk Meningkatkan Modularitas dan Penanganan Error

Untuk memperbaiki program kita, kita akan membereskan empat masalah yang berkaitan dengan struktur program dan cara program menangani error yang mungkin terjadi. Pertama, fungsi `main` kita sekarang menjalankan dua tugas: ia mengurai argumen dan membaca file. Seiring program bertambah besar, jumlah tugas terpisah yang ditangani `main` akan semakin banyak. Ketika sebuah fungsi memiliki semakin banyak tanggung jawab, fungsi tersebut menjadi lebih sulit dipahami, lebih sulit diuji, dan lebih sulit diubah tanpa merusak salah satu bagiannya. Sebaiknya kita memisahkan fungsionalitas sehingga setiap fungsi bertanggung jawab atas satu tugas.

Masalah ini juga berkaitan dengan masalah kedua: meskipun `query` dan `file_path` adalah variabel konfigurasi bagi program kita, variabel seperti `contents` dipakai untuk menjalankan logika program. Semakin panjang `main`, semakin banyak variabel yang perlu kita bawa ke dalam scope. Semakin banyak variabel dalam scope, semakin sulit melacak tujuan masing-masing. Sebaiknya kita mengelompokkan variabel konfigurasi ke dalam satu struktur agar tujuannya jelas.

Masalah ketiga adalah kita menggunakan `expect` untuk mencetak pesan error ketika membaca file gagal, tetapi pesan error tersebut hanya mencetak `Should have been able to read the file`. Membaca file bisa gagal dengan berbagai cara. Misalnya, file bisa saja tidak ada, atau kita mungkin tidak memiliki izin untuk membukanya. Saat ini, apa pun situasinya, kita akan mencetak pesan error yang sama, dan itu tidak memberikan informasi apa pun kepada pengguna!

Keempat, kita menggunakan `expect` untuk menangani error. Jika pengguna menjalankan program tanpa menentukan cukup argumen, mereka akan mendapatkan error `index out of bounds` dari Rust yang tidak menjelaskan masalahnya dengan jelas. Akan lebih baik jika semua kode penanganan error berada di satu tempat, sehingga para pemelihara kode di masa depan hanya perlu melihat satu tempat jika logika penanganan error perlu diubah. Dengan menyatukan semua kode penanganan error, kita juga memastikan bahwa pesan yang dicetak bermakna bagi pengguna akhir kita.

Mari kita selesaikan keempat masalah ini dengan me-refactor proyek kita.

<!-- Old headings. Do not remove or links may break. -->

<a id="separation-of-concerns-for-binary-projects"></a>

### Memisahkan Tanggung Jawab dalam Proyek Binary

Masalah organisasi berupa pembagian tanggung jawab untuk banyak tugas ke fungsi `main` adalah hal yang umum terjadi pada banyak proyek binary. Akibatnya, banyak programmer Rust menganggap berguna untuk memisahkan berbagai tanggung jawab dalam program binary ketika fungsi `main` mulai membesar. Proses ini memiliki langkah-langkah berikut:

- Pisahkan program kamu menjadi file _main.rs_ dan file _lib.rs_, lalu pindahkan logika program kamu ke _lib.rs_.
- Selama logika penguraian argumen baris perintah masih kecil, logika tersebut boleh tetap berada di dalam fungsi `main`.
- Ketika logika penguraian argumen baris perintah mulai rumit, pindahkan logika tersebut dari fungsi `main` ke fungsi atau tipe lain.

Tanggung jawab yang tersisa di fungsi `main` setelah proses ini sebaiknya terbatas pada hal-hal berikut:

- Memanggil logika penguraian argumen baris perintah dengan nilai argumen
- Menyiapkan konfigurasi lainnya
- Memanggil fungsi `run` di _lib.rs_
- Menangani error jika `run` mengembalikan error

Pola ini adalah tentang pemisahan tanggung jawab: _main.rs_ menangani menjalankan program, dan _lib.rs_ menangani semua logika dari tugas yang sedang dikerjakan. Karena kita tidak bisa menguji fungsi `main` secara langsung, struktur ini memungkinkanmu menguji semua logika program dengan memindahkannya keluar dari fungsi `main`. Kode yang tersisa di fungsi `main` akan cukup kecil sehingga kebenarannya bisa diverifikasi hanya dengan membacanya. Mari kita susun ulang program kita dengan mengikuti proses ini.

#### Mengekstrak Parser Argumen

Kita akan mengekstrak fungsionalitas penguraian argumen ke dalam sebuah fungsi yang akan dipanggil oleh `main`. Kode 12-5 menunjukkan awal baru dari fungsi `main` yang memanggil fungsi baru bernama `parse_config`, yang akan kita definisikan di _src/main.rs_.

<figure class="listing" id="listing-12-5">
<span class="file-name">Nama file: src/main.rs</span>


```rust,ignore
{{#rustdoc_include ../listings/ch12-an-io-project/listing-12-05/src/main.rs:here}}
```


<figcaption>Kode 12-5: Mengekstrak fungsi <code>parse_config</code> dari <code>main</code></figcaption>
</figure>

Kita masih mengumpulkan argumen baris perintah ke dalam sebuah vector, tetapi alih-alih menetapkan nilai argumen di indeks 1 ke variabel `query` dan nilai argumen di indeks 2 ke variabel `file_path` di dalam fungsi `main`, kita meneruskan seluruh vector ke fungsi `parse_config`. Fungsi `parse_config` kemudian berisi logika yang menentukan argumen mana yang masuk ke variabel mana, lalu mengembalikan nilainya ke `main`. Kita tetap membuat variabel `query` dan `file_path` di `main`, tetapi `main` tidak lagi bertanggung jawab untuk menentukan bagaimana argumen baris perintah dan variabel saling berhubungan.

Refactoring ini mungkin terlihat berlebihan untuk program kecil kita, tetapi kita sedang melakukan refactoring dalam langkah-langkah kecil dan bertahap. Setelah membuat perubahan ini, jalankan program lagi untuk memastikan bahwa penguraian argumen masih berfungsi. Sering-seringlah memeriksa kemajuanmu, agar lebih mudah menemukan penyebab masalah ketika masalah muncul.

#### Mengelompokkan Nilai Konfigurasi

Kita bisa mengambil langkah kecil lain untuk lebih memperbaiki fungsi `parse_config`. Saat ini, kita mengembalikan sebuah tuple, lalu langsung memecah tuple tersebut kembali menjadi bagian-bagian individu. Ini adalah tanda bahwa mungkin kita belum memiliki abstraksi yang tepat.

Tanda lain yang menunjukkan ada ruang untuk perbaikan adalah bagian `config` dari `parse_config`, yang menyiratkan bahwa kedua nilai yang kita kembalikan saling berhubungan dan keduanya merupakan bagian dari satu nilai konfigurasi. Saat ini, kita tidak menyampaikan makna ini dalam struktur data selain dengan mengelompokkan kedua nilai ke dalam tuple. Sebagai gantinya, kita akan memasukkan kedua nilai ke dalam satu struct dan memberi setiap field struct nama yang bermakna. Dengan begitu, para pemelihara kode di masa depan akan lebih mudah memahami bagaimana berbagai nilai saling berhubungan dan apa tujuannya.

Kode 12-6 menunjukkan perbaikan pada fungsi `parse_config`.

<figure class="listing" id="listing-12-6">
<span class="file-name">Nama file: src/main.rs</span>


```rust,should_panic,noplayground
{{#rustdoc_include ../listings/ch12-an-io-project/listing-12-06/src/main.rs:here}}
```


<figcaption>Kode 12-6: Me-refactor <code>parse_config</code> agar mengembalikan sebuah instance dari struct <code>Config</code></figcaption>
</figure>

Kita telah menambahkan sebuah struct bernama `Config` yang didefinisikan dengan field bernama `query` dan `file_path`. Signature dari `parse_config` sekarang menunjukkan bahwa ia mengembalikan nilai `Config`. Di dalam body `parse_config`, tempat sebelumnya kita mengembalikan string slice yang mereferensi nilai `String` di dalam `args`, sekarang kita mendefinisikan `Config` untuk berisi nilai `String` yang dimiliki (*owned*). Variabel `args` di `main` adalah pemilik nilai argumen dan hanya membiarkan fungsi `parse_config` meminjamnya (*borrowing*). Artinya, kita akan melanggar aturan peminjaman Rust jika `Config` mencoba mengambil kepemilikan atas nilai di dalam `args`.

Ada beberapa cara untuk mengelola data `String` ini. Cara yang paling mudah, meskipun agak tidak efisien, adalah memanggil method `clone` pada nilai-nilainya. Ini akan membuat salinan penuh dari data agar dimiliki oleh instance `Config`, yang membutuhkan waktu dan memori lebih banyak dibanding menyimpan referensi ke data string. Namun, melakukan clone juga membuat kode kita sangat lurus dan mudah dipahami, karena kita tidak perlu mengelola lifetime dari referensi. Dalam situasi ini, mengorbankan sedikit performa demi kesederhanaan adalah trade-off yang sepadan.

> ### Trade-Off dalam Menggunakan `clone`
>
> Banyak Rustacean cenderung menghindari penggunaan `clone` untuk memperbaiki masalah kepemilikan karena biayanya saat runtime. Di [Bab 13][ch13]<!-- ignore -->, kamu akan mempelajari cara menggunakan metode yang lebih efisien dalam situasi seperti ini. Tetapi untuk sekarang, tidak masalah menyalin beberapa string agar kita bisa terus maju, karena kamu hanya akan melakukan penyalinan ini sekali dan path file serta string query kita sangat kecil. Lebih baik memiliki program yang berfungsi tetapi sedikit tidak efisien daripada mencoba mengoptimalkan kode secara berlebihan pada percobaan pertama. Seiring kamu semakin berpengalaman dengan Rust, akan lebih mudah untuk langsung memulai dengan solusi yang paling efisien. Tetapi untuk sekarang, memanggil `clone` sepenuhnya dapat diterima.

Kita telah memperbarui `main` sehingga ia menempatkan instance `Config` yang dikembalikan oleh `parse_config` ke dalam variabel bernama `config`, dan kita memperbarui kode yang sebelumnya menggunakan variabel `query` dan `file_path` terpisah agar sekarang menggunakan field dari struct `Config`.

Sekarang kode kita lebih jelas menyampaikan bahwa `query` dan `file_path` saling berhubungan dan bahwa tujuannya adalah untuk mengonfigurasi cara kerja program. Kode apa pun yang menggunakan nilai-nilai ini tahu bahwa ia harus mencarinya di instance `config`, pada field yang namanya sesuai dengan tujuannya.

#### Membuat Konstruktor untuk `Config`

Sejauh ini, kita telah mengekstrak logika yang bertanggung jawab untuk mengurai argumen baris perintah dari `main` dan menempatkannya di fungsi `parse_config`. Hal itu membantu kita melihat bahwa nilai `query` dan `file_path` saling berhubungan, dan hubungan tersebut sebaiknya tercermin dalam kode kita. Kita kemudian menambahkan struct `Config` untuk memberi nama pada tujuan yang saling terkait dari `query` dan `file_path`, serta untuk bisa mengembalikan nama nilai-nilai tersebut sebagai nama field struct dari fungsi `parse_config`.

Jadi, sekarang tujuan fungsi `parse_config` adalah membuat instance `Config`, kita bisa mengubah `parse_config` dari fungsi biasa menjadi fungsi bernama `new` yang diasosiasikan dengan struct `Config`. Perubahan ini akan membuat kode lebih idiomatik. Kita bisa membuat instance tipe dari pustaka standar, seperti `String`, dengan memanggil `String::new`. Demikian pula, dengan mengubah `parse_config` menjadi fungsi `new` yang diasosiasikan dengan `Config`, kita bisa membuat instance `Config` dengan memanggil `Config::new`. Kode 12-7 menunjukkan perubahan yang perlu kita buat.

<figure class="listing" id="listing-12-7">
<span class="file-name">Nama file: src/main.rs</span>


```rust,should_panic,noplayground
{{#rustdoc_include ../listings/ch12-an-io-project/listing-12-07/src/main.rs:here}}
```


<figcaption>Kode 12-7: Mengubah <code>parse_config</code> menjadi <code>Config::new</code></figcaption>
</figure>

Kita telah memperbarui `main` di tempat sebelumnya kita memanggil `parse_config` agar sekarang memanggil `Config::new`. Kita telah mengubah nama `parse_config` menjadi `new` dan memindahkannya ke dalam blok `impl`, yang mengasosiasikan fungsi `new` dengan `Config`. Coba kompilasi kode ini lagi untuk memastikan bahwa kodenya berfungsi.

### Memperbaiki Penanganan Error

Sekarang kita akan memperbaiki penanganan error kita. Ingat bahwa mengakses nilai dalam vector `args` di indeks 1 atau indeks 2 akan menyebabkan program *panic* jika vector berisi kurang dari tiga item. Coba jalankan program tanpa argumen apa pun; hasilnya akan terlihat seperti ini:

```console
{{#include ../listings/ch12-an-io-project/listing-12-07/output.txt}}
```

Baris `index out of bounds: the len is 1 but the index is 1` adalah pesan error yang ditujukan untuk programmer. Pesan itu tidak akan membantu pengguna akhir kita memahami apa yang seharusnya mereka lakukan. Mari kita perbaiki sekarang.

#### Memperbaiki Pesan Error

Di Kode 12-8, kita menambahkan pengecekan di fungsi `new` yang memverifikasi bahwa slice cukup panjang sebelum mengakses indeks 1 dan indeks 2. Jika slice tidak cukup panjang, program akan *panic* dan menampilkan pesan error yang lebih baik.

<figure class="listing" id="listing-12-8">
<span class="file-name">Nama file: src/main.rs</span>


```rust,ignore
{{#rustdoc_include ../listings/ch12-an-io-project/listing-12-08/src/main.rs:here}}
```


<figcaption>Kode 12-8: Menambahkan pengecekan jumlah argumen</figcaption>
</figure>

Kode ini mirip dengan [fungsi `Guess::new` yang kita tulis di Kode 9-13][ch9-custom-types]<!-- ignore -->, di mana kita memanggil `panic!` ketika argumen `value` berada di luar rentang nilai yang valid. Alih-alih memeriksa rentang nilai di sini, kita memeriksa bahwa panjang `args` minimal `3`, dan sisa fungsi dapat beroperasi dengan asumsi bahwa kondisi ini telah terpenuhi. Jika `args` memiliki kurang dari tiga item, kondisi ini akan bernilai `true`, dan kita memanggil makro `panic!` untuk segera menghentikan program.

Dengan beberapa baris kode tambahan di `new` ini, mari kita jalankan lagi program tanpa argumen apa pun untuk melihat seperti apa error-nya sekarang:

```console
{{#include ../listings/ch12-an-io-project/listing-12-08/output.txt}}
```

Output ini lebih baik: sekarang kita punya pesan error yang masuk akal. Namun, kita juga punya informasi tambahan yang tidak ingin kita berikan kepada pengguna. Mungkin teknik yang kita gunakan di Kode 9-13 bukan pilihan terbaik di sini: pemanggilan `panic!` lebih tepat untuk masalah pemrograman dibanding masalah penggunaan, [seperti yang dibahas di Bab 9][ch9-error-guidelines]<!-- ignore -->. Sebagai gantinya, kita akan menggunakan teknik lain yang sudah kamu pelajari di Bab 9, yaitu [mengembalikan `Result`][ch9-result]<!-- ignore -->, yang menunjukkan keberhasilan atau error.

<!-- Old headings. Do not remove or links may break. -->

<a id="returning-a-result-from-new-instead-of-calling-panic"></a>

#### Mengembalikan `Result` Alih-alih Memanggil `panic!`

Kita bisa mengembalikan nilai `Result` yang akan berisi instance `Config` dalam kasus berhasil dan akan mendeskripsikan masalahnya dalam kasus error. Kita juga akan mengubah nama fungsi dari `new` menjadi `build`, karena banyak programmer berharap fungsi `new` tidak pernah gagal. Ketika `Config::build` berkomunikasi dengan `main`, kita bisa menggunakan tipe `Result` untuk menandakan adanya masalah. Kemudian, kita bisa mengubah `main` agar mengonversi varian `Err` menjadi error yang lebih praktis bagi pengguna kita, tanpa teks tambahan seputar `thread 'main'` dan `RUST_BACKTRACE` yang dihasilkan oleh pemanggilan `panic!`.

Kode 12-9 menunjukkan perubahan yang perlu kita buat pada nilai kembali dari fungsi yang sekarang kita sebut `Config::build` serta pada body fungsi agar mengembalikan `Result`. Perhatikan bahwa kode ini belum akan terkompilasi sampai kita juga memperbarui `main`, yang akan kita lakukan di kode berikutnya.

<figure class="listing" id="listing-12-9">
<span class="file-name">Nama file: src/main.rs</span>


```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch12-an-io-project/listing-12-09/src/main.rs:here}}
```


<figcaption>Kode 12-9: Mengembalikan <code>Result</code> dari <code>Config::build</code></figcaption>
</figure>

Fungsi `build` kita mengembalikan `Result` dengan instance `Config` dalam kasus berhasil dan sebuah string literal dalam kasus error. Nilai error kita akan selalu berupa string literal yang memiliki lifetime `'static`.

Kita telah membuat dua perubahan di body fungsi: alih-alih memanggil `panic!` ketika pengguna tidak memberikan argumen yang cukup, kita sekarang mengembalikan nilai `Err`, dan kita membungkus nilai kembali `Config` dengan `Ok`. Perubahan ini membuat fungsi sesuai dengan signature tipe barunya.

Mengembalikan nilai `Err` dari `Config::build` memungkinkan fungsi `main` menangani nilai `Result` yang dikembalikan dari fungsi `build` dan keluar dari proses dengan lebih rapi dalam kasus error.

<!-- Old headings. Do not remove or links may break. -->

<a id="calling-confignew-and-handling-errors"></a>

#### Memanggil `Config::build` dan Menangani Error

Untuk menangani kasus error dan mencetak pesan yang ramah bagi pengguna, kita perlu memperbarui `main` agar menangani `Result` yang dikembalikan oleh `Config::build`, seperti yang ditunjukkan di Kode 12-10. Kita juga akan mengambil alih tanggung jawab untuk keluar dari alat baris perintah dengan kode error bukan nol dari `panic!`, dan menerapkannya secara manual. Status keluar yang bukan nol adalah konvensi untuk memberi sinyal kepada proses yang memanggil program kita bahwa program keluar dalam keadaan error.

<figure class="listing" id="listing-12-10">
<span class="file-name">Nama file: src/main.rs</span>


```rust,ignore
{{#rustdoc_include ../listings/ch12-an-io-project/listing-12-10/src/main.rs:here}}
```


<figcaption>Kode 12-10: Keluar dengan kode error jika pembuatan <code>Config</code> gagal</figcaption>
</figure>

Di kode ini, kita menggunakan method yang belum kita bahas secara mendetail: `unwrap_or_else`, yang didefinisikan pada `Result<T, E>` oleh pustaka standar. Dengan `unwrap_or_else`, kita bisa mendefinisikan penanganan error kustom yang tidak menggunakan `panic!`. Jika `Result` berupa nilai `Ok`, perilaku method ini mirip dengan `unwrap`: ia mengembalikan nilai di dalam yang dibungkus `Ok`. Namun, jika nilainya berupa `Err`, method ini memanggil kode di dalam closure, yaitu fungsi anonim yang kita definisikan dan teruskan sebagai argumen ke `unwrap_or_else`. Kita akan membahas closure lebih detail di [Bab 13][ch13]<!-- ignore -->. Untuk sekarang, kamu hanya perlu tahu bahwa `unwrap_or_else` akan meneruskan nilai di dalam `Err`, yang dalam kasus ini adalah string statis `"not enough arguments"` yang kita tambahkan di Kode 12-9, ke closure kita sebagai argumen `err` yang muncul di antara pipa vertikal. Kode di dalam closure kemudian dapat menggunakan nilai `err` saat dijalankan.

Kita telah menambahkan baris `use` baru untuk membawa `process` dari pustaka standar ke dalam scope. Kode di dalam closure yang dijalankan dalam kasus error hanya terdiri dari dua baris: kita mencetak nilai `err` lalu memanggil `process::exit`. Fungsi `process::exit` akan segera menghentikan program dan mengembalikan angka yang diteruskan sebagai kode status keluar. Ini mirip dengan penanganan berbasis `panic!` yang kita gunakan di Kode 12-8, tetapi kita tidak lagi mendapatkan output tambahan yang panjang. Mari kita coba:

```console
{{#include ../listings/ch12-an-io-project/listing-12-10/output.txt}}
```

Bagus! Output ini jauh lebih ramah bagi pengguna kita.

<!-- Old headings. Do not remove or links may break. -->

<a id="extracting-logic-from-the-main-function"></a>

### Mengekstrak Logika dari `main`

Sekarang setelah kita selesai me-refactor penguraian konfigurasi, mari kita beralih ke logika program. Seperti yang kita sebutkan di [“Memisahkan Tanggung Jawab dalam Proyek Binary”](#separation-of-concerns-for-binary-projects)<!-- ignore -->, kita akan mengekstrak sebuah fungsi bernama `run` yang akan menampung semua logika yang saat ini ada di fungsi `main` dan tidak berkaitan dengan pengaturan konfigurasi atau penanganan error. Setelah selesai, fungsi `main` akan ringkas dan mudah diverifikasi dengan inspeksi, dan kita akan bisa menulis tes untuk semua logika lainnya.

Kode 12-11 menunjukkan peningkatan kecil dan bertahap berupa pengekstrakan fungsi `run`.

<figure class="listing" id="listing-12-11">
<span class="file-name">Nama file: src/main.rs</span>


```rust,ignore
{{#rustdoc_include ../listings/ch12-an-io-project/listing-12-11/src/main.rs:here}}
```


<figcaption>Kode 12-11: Mengekstrak fungsi <code>run</code> yang berisi sisa logika program</figcaption>
</figure>

Fungsi `run` sekarang berisi semua sisa logika dari `main`, dimulai dari membaca file. Fungsi `run` menerima instance `Config` sebagai argumen.

<!-- Old headings. Do not remove or links may break. -->

<a id="returning-errors-from-the-run-function"></a>

#### Mengembalikan Error dari `run`

Dengan sisa logika program yang telah dipisahkan ke dalam fungsi `run`, kita bisa memperbaiki penanganan error, sama seperti yang kita lakukan pada `Config::build` di Kode 12-9. Alih-alih membiarkan program *panic* dengan memanggil `expect`, fungsi `run` akan mengembalikan `Result<T, E>` ketika ada yang tidak beres. Ini memungkinkan kita untuk lebih memusatkan logika penanganan error di `main` dengan cara yang ramah bagi pengguna. Kode 12-12 menunjukkan perubahan yang perlu kita buat pada signature dan body dari `run`.

<figure class="listing" id="listing-12-12">
<span class="file-name">Nama file: src/main.rs</span>


```rust,ignore
{{#rustdoc_include ../listings/ch12-an-io-project/listing-12-12/src/main.rs:here}}
```


<figcaption>Kode 12-12: Mengubah fungsi <code>run</code> agar mengembalikan <code>Result</code></figcaption>
</figure>

Ada tiga perubahan signifikan di sini. Pertama, kita mengubah tipe kembali dari fungsi `run` menjadi `Result<(), Box<dyn Error>>`. Fungsi ini sebelumnya mengembalikan tipe unit, `()`, dan kita tetap mempertahankan nilai itu sebagai nilai yang dikembalikan dalam kasus `Ok`.

Untuk tipe error, kita menggunakan trait object `Box<dyn Error>` (dan kita membawa `std::error::Error` ke dalam scope dengan statement `use` di bagian atas). Kita akan membahas trait object di [Bab 18][ch18]<!-- ignore -->. Untuk sekarang, cukup ketahui bahwa `Box<dyn Error>` berarti fungsi akan mengembalikan sebuah tipe yang mengimplementasikan trait `Error`, tetapi kita tidak perlu menentukan tipe spesifik apa yang akan menjadi nilai kembalinya. Ini memberi kita fleksibilitas untuk mengembalikan nilai error yang bisa bertipe berbeda-beda di kasus error yang berbeda. Kata kunci `dyn` adalah singkatan dari *dynamic*.

Kedua, kita menghapus pemanggilan `expect` dan menggantinya dengan operator `?`, seperti yang kita bahas di [Bab 9][ch9-question-mark]<!-- ignore -->. Alih-alih melakukan `panic!` ketika terjadi error, `?` akan mengembalikan nilai error dari fungsi saat ini agar dapat ditangani oleh pemanggilnya.

Ketiga, fungsi `run` sekarang mengembalikan nilai `Ok` dalam kasus berhasil. Kita telah mendeklarasikan tipe keberhasilan fungsi `run` sebagai `()` di signature, yang berarti kita perlu membungkus nilai tipe unit dengan nilai `Ok`. Sintaks `Ok(())` ini mungkin terlihat agak aneh pada awalnya. Namun, menggunakan `()` seperti ini adalah cara idiomatik untuk menunjukkan bahwa kita memanggil `run` hanya demi efek sampingnya; fungsi ini tidak mengembalikan nilai yang kita butuhkan.

Ketika kamu menjalankan kode ini, ia akan terkompilasi tetapi menampilkan peringatan:

```console
{{#include ../listings/ch12-an-io-project/listing-12-12/output.txt}}
```

Rust memberi tahu kita bahwa kode kita mengabaikan nilai `Result`, dan nilai `Result` itu bisa menandakan bahwa terjadi error. Tetapi kita tidak mengecek apakah ada error atau tidak, dan kompilator mengingatkan kita bahwa kemungkinan besar kita memang bermaksud menambahkan kode penanganan error di sini! Mari kita perbaiki masalah itu sekarang.

#### Menangani Error yang Dikembalikan dari `run` di `main`

Kita akan mengecek error dan menanganinya menggunakan teknik yang mirip dengan yang kita gunakan pada `Config::build` di Kode 12-10, tetapi dengan sedikit perbedaan:

<span class="filename">Nama file: src/main.rs</span>

```rust,ignore
{{#rustdoc_include ../listings/ch12-an-io-project/no-listing-01-handling-errors-in-main/src/main.rs:here}}
```

Kita menggunakan `if let` alih-alih `unwrap_or_else` untuk mengecek apakah `run` mengembalikan nilai `Err`, dan memanggil `process::exit(1)` jika memang iya. Fungsi `run` tidak mengembalikan nilai yang ingin kita `unwrap` dengan cara yang sama seperti `Config::build` yang mengembalikan instance `Config`. Karena `run` mengembalikan `()` dalam kasus berhasil, kita hanya peduli untuk mendeteksi error, jadi kita tidak memerlukan `unwrap_or_else` untuk mengembalikan nilai yang di-unwrap, yang hanya akan berupa `()`.

Body dari `if let` dan fungsi `unwrap_or_else` sama di kedua kasus: kita mencetak error lalu keluar.

### Memecah Kode menjadi Library Crate

Proyek `minigrep` kita sudah terlihat bagus sejauh ini! Sekarang kita akan memecah file _src/main.rs_ dan memindahkan sebagian kode ke file _src/lib.rs_. Dengan begitu, kita bisa menguji kode tersebut dan memiliki file _src/main.rs_ dengan tanggung jawab yang lebih sedikit.

Mari kita definisikan kode yang bertanggung jawab untuk mencari teks di _src/lib.rs_, bukan di _src/main.rs_. Dengan begitu, kita (atau siapa pun yang menggunakan pustaka `minigrep` kita) bisa memanggil fungsi pencarian dari lebih banyak konteks dibanding binary `minigrep` saja.

Pertama, mari kita definisikan signature fungsi `search` di _src/lib.rs_ seperti yang ditunjukkan di Kode 12-13, dengan body yang memanggil makro `unimplemented!`. Kita akan menjelaskan signature tersebut lebih detail saat kita mengisi implementasinya.

<figure class="listing" id="listing-12-13">
<span class="file-name">Nama file: src/lib.rs</span>


```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch12-an-io-project/listing-12-13/src/lib.rs}}
```


<figcaption>Kode 12-13: Mendefinisikan fungsi <code>search</code> di <em>src/lib.rs</em></figcaption>
</figure>

Kita menggunakan keyword `pub` pada definisi fungsi untuk menandai `search` sebagai bagian dari API publik library crate kita. Sekarang kita memiliki library crate yang bisa kita gunakan dari binary crate kita dan yang bisa kita uji!

Sekarang kita perlu membawa kode yang didefinisikan di _src/lib.rs_ ke dalam scope binary crate di _src/main.rs_ dan memanggilnya, seperti yang ditunjukkan di Kode 12-14.

<figure class="listing" id="listing-12-14">
<span class="file-name">Nama file: src/main.rs</span>


```rust,ignore
{{#rustdoc_include ../listings/ch12-an-io-project/listing-12-14/src/main.rs:here}}
```


<figcaption>Kode 12-14: Menggunakan fungsi <code>search</code> dari library crate <code>minigrep</code> di <em>src/main.rs</em></figcaption>
</figure>

Kita menambahkan baris `use minigrep::search` untuk membawa fungsi `search` dari library crate ke dalam scope binary crate. Kemudian, di dalam fungsi `run`, alih-alih mencetak isi file, kita memanggil fungsi `search` dan meneruskan nilai `config.query` serta `contents` sebagai argumen. Setelah itu, `run` akan menggunakan loop `for` untuk mencetak setiap baris yang dikembalikan oleh `search` dan cocok dengan query. Ini juga waktu yang tepat untuk menghapus pemanggilan `println!` di fungsi `main` yang sebelumnya menampilkan query dan path file, agar program kita hanya mencetak hasil pencarian (jika tidak ada error yang terjadi).

Perhatikan bahwa fungsi `search` akan mengumpulkan semua hasil ke dalam sebuah vector yang dikembalikannya sebelum proses pencetakan apa pun dilakukan. Implementasi ini bisa jadi lambat dalam menampilkan hasil ketika mencari di file besar, karena hasil tidak dicetak begitu ditemukan. Kita akan membahas satu kemungkinan cara memperbaikinya menggunakan iterator di Bab 13.

Fiuh! Itu banyak sekali pekerjaan, tetapi kita sudah menyiapkan diri untuk kesuksesan di masa depan. Sekarang jauh lebih mudah untuk menangani error, dan kita telah membuat kode lebih modular. Hampir semua pekerjaan kita akan dilakukan di _src/lib.rs_ mulai dari sini.

Mari kita manfaatkan modularitas baru ini dengan melakukan sesuatu yang akan sulit dilakukan dengan kode lama, tetapi mudah dengan kode baru: kita akan menulis beberapa tes!

[ch13]: ch13-00-functional-features.html
[ch9-custom-types]: ch09-03-to-panic-or-not-to-panic.html#creating-custom-types-for-validation
[ch9-error-guidelines]: ch09-03-to-panic-or-not-to-panic.html#guidelines-for-error-handling
[ch9-result]: ch09-02-recoverable-errors-with-result.html
[ch18]: ch18-00-oop.html
[ch9-question-mark]: ch09-02-recoverable-errors-with-result.html#a-shortcut-for-propagating-errors-the--operator
