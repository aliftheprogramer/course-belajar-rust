## Bekerja dengan Environment Variable

Kita akan meningkatkan binary `minigrep` dengan menambahkan fitur ekstra: sebuah opsi untuk pencarian yang tidak peka huruf besar-kecil (*case-insensitive*), yang bisa diaktifkan pengguna melalui environment variable. Kita bisa saja menjadikan fitur ini sebagai opsi baris perintah dan mengharuskan pengguna memasukkannya setiap kali ingin menggunakannya. Tetapi dengan menjadikannya environment variable, pengguna cukup mengatur variabel tersebut sekali, dan semua pencarian mereka di sesi terminal itu akan bersifat tidak peka huruf besar-kecil.

<!-- Old headings. Do not remove or links may break. -->
<a id="writing-a-failing-test-for-the-case-insensitive-search-function"></a>

### Menulis Tes yang Gagal untuk Pencarian Tidak Peka Huruf Besar-Kecil

Pertama, kita menambahkan fungsi baru `search_case_insensitive` ke library `minigrep` yang akan dipanggil ketika environment variable memiliki sebuah nilai. Kita akan tetap mengikuti proses TDD, jadi langkah pertama adalah menulis tes yang gagal. Kita akan menambahkan tes baru untuk fungsi `search_case_insensitive` yang baru dan mengganti nama tes lama dari `one_result` menjadi `case_sensitive` agar perbedaan antara kedua tes lebih jelas, seperti yang ditunjukkan di Kode 12-20.

<figure class="listing" id="listing-12-20">
<span class="file-name">Nama file: src/lib.rs</span>


```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch12-an-io-project/listing-12-20/src/lib.rs:here}}
```


<figcaption>Kode 12-20: Menambahkan tes baru yang gagal untuk fungsi tidak peka huruf besar-kecil yang akan kita tambahkan</figcaption>
</figure>

Perhatikan bahwa kita juga mengubah `contents` pada tes lama. Kita menambahkan baris baru dengan teks `"Duct tape."` yang memakai huruf _D_ kapital, dan teks ini seharusnya tidak cocok dengan query `"duct"` ketika kita mencari secara peka huruf besar-kecil. Mengubah tes lama dengan cara ini membantu memastikan bahwa kita tidak secara tidak sengaja merusak fungsionalitas pencarian peka huruf besar-kecil yang sudah kita implementasikan. Tes ini seharusnya lolos sekarang dan akan terus lolos saat kita mengerjakan pencarian tidak peka huruf besar-kecil.

Tes baru untuk pencarian *tidak peka huruf besar-kecil* menggunakan `"rUsT"` sebagai query-nya. Di fungsi `search_case_insensitive` yang akan kita tambahkan, query `"rUsT"` seharusnya cocok dengan baris yang mengandung `"Rust:"` dengan huruf _R_ kapital, dan juga cocok dengan baris `"Trust me."`, meskipun keduanya memiliki kapitalisasi yang berbeda dari query. Inilah tes gagal kita, dan tes ini tidak akan terkompilasi karena kita belum mendefinisikan fungsi `search_case_insensitive`. Silakan tambahkan implementasi kerangka yang selalu mengembalikan vector kosong, mirip dengan cara kita melakukannya untuk fungsi `search` di Kode 12-16, agar kamu bisa melihat tes terkompilasi dan gagal.

### Mengimplementasikan Fungsi `search_case_insensitive`

Fungsi `search_case_insensitive`, yang ditunjukkan di Kode 12-21, akan hampir sama dengan fungsi `search`. Satu-satunya perbedaan adalah kita akan mengubah `query` dan setiap `line` menjadi huruf kecil sehingga, apa pun kapitalisasi argumen input, keduanya akan memiliki kapitalisasi yang sama ketika kita memeriksa apakah baris mengandung query.

<figure class="listing" id="listing-12-21">
<span class="file-name">Nama file: src/lib.rs</span>


```rust,noplayground
{{#rustdoc_include ../listings/ch12-an-io-project/listing-12-21/src/lib.rs:here}}
```


<figcaption>Kode 12-21: Mendefinisikan fungsi <code>search_case_insensitive</code> untuk mengubah query dan baris menjadi huruf kecil sebelum membandingkannya</figcaption>
</figure>

Pertama, kita mengubah string `query` menjadi huruf kecil dan menyimpannya ke dalam variabel baru dengan nama yang sama, sehingga menutupi (*shadowing*) `query` yang asli. Memanggil `to_lowercase` pada query diperlukan agar, apa pun query pengguna, apakah `"rust"`, `"RUST"`, `"Rust"`, atau `"rUsT"`, kita akan memperlakukannya seolah-olah itu `"rust"` dan tidak peka terhadap kapitalisasi. Meskipun `to_lowercase` menangani Unicode dasar, hasilnya tidak 100 persen akurat. Jika kita sedang menulis aplikasi sungguhan, kita perlu melakukan sedikit lebih banyak pekerjaan di sini, tetapi bagian ini membahas tentang environment variable, bukan Unicode, jadi kita cukupkan sampai di sini.

Perhatikan bahwa `query` sekarang berupa `String`, bukan string slice, karena memanggil `to_lowercase` membuat data baru alih-alih mereferensi data yang sudah ada. Misalnya, jika query-nya `"rUsT"`: string slice itu tidak mengandung huruf `u` atau `t` kecil untuk kita gunakan, sehingga kita harus mengalokasikan `String` baru yang berisi `"rust"`. Saat kita meneruskan `query` sebagai argumen ke method `contains` sekarang, kita perlu menambahkan tanda ampersand karena signature `contains` didefinisikan untuk menerima string slice.

Selanjutnya, kita menambahkan pemanggilan `to_lowercase` pada setiap `line` untuk mengubah semua karakter menjadi huruf kecil. Sekarang setelah kita mengonversi `line` dan `query` menjadi huruf kecil, kita akan menemukan kecocokan terlepas dari kapitalisasi query.

Mari kita lihat apakah implementasi ini lolos tes:

```console
{{#include ../listings/ch12-an-io-project/listing-12-21/output.txt}}
```

Bagus! Tes-tesnya lolos. Sekarang mari kita panggil fungsi baru `search_case_insensitive` dari fungsi `run`. Pertama, kita akan menambahkan opsi konfigurasi ke struct `Config` untuk beralih antara pencarian peka dan tidak peka huruf besar-kecil. Menambahkan field ini akan menyebabkan error kompilator karena kita belum menginisialisasi field ini di mana pun:

<span class="filename">Nama file: src/main.rs</span>

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch12-an-io-project/listing-12-22/src/main.rs:here}}
```

Kita menambahkan field `ignore_case` yang berisi nilai Boolean. Selanjutnya, kita perlu fungsi `run` untuk memeriksa nilai field `ignore_case` dan menggunakannya untuk memutuskan apakah akan memanggil fungsi `search` atau fungsi `search_case_insensitive`, seperti yang ditunjukkan di Kode 12-22. Kode ini masih belum akan terkompilasi.

<figure class="listing" id="listing-12-22">
<span class="file-name">Nama file: src/main.rs</span>


```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch12-an-io-project/listing-12-22/src/main.rs:there}}
```


<figcaption>Kode 12-22: Memanggil <code>search</code> atau <code>search_case_insensitive</code> berdasarkan nilai di <code>config.ignore_case</code></figcaption>
</figure>

Terakhir, kita perlu memeriksa environment variable. Fungsi untuk bekerja dengan environment variable berada di modul `env` pada pustaka standar, dan modul ini sudah berada dalam scope di bagian atas _src/main.rs_. Kita akan menggunakan fungsi `var` dari modul `env` untuk memeriksa apakah ada nilai yang diatur untuk environment variable bernama `IGNORE_CASE`, seperti yang ditunjukkan di Kode 12-23.

<figure class="listing" id="listing-12-23">
<span class="file-name">Nama file: src/main.rs</span>


```rust,ignore,noplayground
{{#rustdoc_include ../listings/ch12-an-io-project/listing-12-23/src/main.rs:here}}
```


<figcaption>Kode 12-23: Memeriksa keberadaan nilai apa pun pada environment variable bernama <code>IGNORE_CASE</code></figcaption>
</figure>

Di sini, kita membuat variabel baru, `ignore_case`. Untuk menetapkan nilainya, kita memanggil fungsi `env::var` dan meneruskan nama environment variable `IGNORE_CASE`. Fungsi `env::var` mengembalikan `Result` yang akan berupa varian `Ok` yang berisi nilai environment variable jika variabel tersebut diatur ke nilai apa pun. Fungsi ini akan mengembalikan varian `Err` jika environment variable tidak diatur.

Kita menggunakan method `is_ok` pada `Result` untuk memeriksa apakah environment variable diatur, yang berarti program harus melakukan pencarian tidak peka huruf besar-kecil. Jika environment variable `IGNORE_CASE` tidak diatur ke apa pun, `is_ok` akan mengembalikan `false` dan program akan melakukan pencarian peka huruf besar-kecil. Kita tidak peduli dengan *nilai* dari environment variable, hanya apakah variabel itu diatur atau tidak, jadi kita memeriksa `is_ok` alih-alih menggunakan `unwrap`, `expect`, atau method lain pada `Result` yang sudah kita lihat.

Kita meneruskan nilai di variabel `ignore_case` ke instance `Config` agar fungsi `run` bisa membaca nilai itu dan memutuskan apakah akan memanggil `search_case_insensitive` atau `search`, seperti yang sudah kita implementasikan di Kode 12-22.

Mari kita coba! Pertama, kita jalankan program tanpa environment variable diatur dan dengan query `to`, yang seharusnya cocok dengan baris apa pun yang mengandung kata _to_ dalam huruf kecil semua:

```console
{{#include ../listings/ch12-an-io-project/listing-12-23/output.txt}}
```

Sepertinya itu masih berfungsi! Sekarang mari kita jalankan program dengan `IGNORE_CASE` diatur ke `1` tetapi dengan query yang sama, `to`:

```console
$ IGNORE_CASE=1 cargo run -- to poem.txt
```

Jika kamu menggunakan PowerShell, kamu perlu mengatur environment variable dan menjalankan program sebagai dua perintah terpisah:

```console
PS> $Env:IGNORE_CASE=1; cargo run -- to poem.txt
```

Ini akan membuat `IGNORE_CASE` tetap berlaku sampai sisa sesi shell kamu. Variabel ini bisa dihapus dengan cmdlet `Remove-Item`:

```console
PS> Remove-Item Env:IGNORE_CASE
```

Kita seharusnya mendapatkan baris yang mengandung _to_, yang mungkin memiliki huruf besar:

<!-- manual-regeneration
cd listings/ch12-an-io-project/listing-12-23
IGNORE_CASE=1 cargo run -- to poem.txt
can't extract because of the environment variable
-->

```console
Are you nobody, too?
How dreary to be somebody!
To tell your name the livelong day
To an admiring bog!
```

Bagus, kita juga mendapatkan baris yang mengandung _To_! Program `minigrep` kita sekarang bisa melakukan pencarian tidak peka huruf besar-kecil yang dikendalikan oleh environment variable. Sekarang kamu tahu cara mengelola opsi yang diatur menggunakan argumen baris perintah maupun environment variable.

Beberapa program memungkinkan argumen *dan* environment variable untuk konfigurasi yang sama. Dalam kasus seperti itu, program memutuskan mana yang lebih diutamakan. Sebagai latihan mandiri, cobalah mengontrol sensitivitas huruf besar-kecil melalui argumen baris perintah atau environment variable. Tentukan apakah argumen baris perintah atau environment variable yang sebaiknya diutamakan jika program dijalankan dengan salah satunya diatur ke peka huruf besar-kecil dan yang lain diatur ke tidak peka.

Modul `std::env` berisi banyak fitur berguna lainnya untuk menangani environment variable. Lihat dokumentasinya untuk mengetahui apa saja yang tersedia.
