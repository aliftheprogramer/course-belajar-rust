## Meningkatkan Proyek I/O Kita

Dengan pengetahuan baru tentang iterator ini, kita bisa meningkatkan proyek I/O di Bab 12 dengan menggunakan iterator agar bagian-bagian kode menjadi lebih jelas dan ringkas. Mari kita lihat bagaimana iterator dapat meningkatkan implementasi fungsi `Config::build` dan fungsi `search` kita.

### Menghapus `clone` dengan Menggunakan Iterator

Di Kode 12-6, kita menambahkan kode yang mengambil sebuah slice dari nilai `String`, lalu membuat instance struct `Config` dengan mengindeks ke dalam slice tersebut dan melakukan clone pada nilai-nilainya, agar struct `Config` bisa memiliki nilai-nilai tersebut. Di Kode 13-17, kita menampilkan kembali implementasi fungsi `Config::build` seperti yang ada di Kode 12-23.

<figure class="listing" id="listing-13-17">
<span class="file-name">Nama file: src/main.rs</span>


```rust,ignore
{{#rustdoc_include ../listings/ch13-functional-features/listing-12-23-reproduced/src/main.rs:ch13}}
```


<figcaption>Kode 13-17: Reproduksi fungsi <code>Config::build</code> dari Kode 12-23</figcaption>
</figure>

Saat itu, kita mengatakan untuk tidak khawatir tentang pemanggilan `clone` yang tidak efisien karena kita akan menghapusnya di masa depan. Nah, saat itu sudah tiba!

Kita membutuhkan `clone` di sini karena kita memiliki slice dengan elemen `String` di parameter `args`, tetapi fungsi `build` tidak memiliki `args`. Untuk mengembalikan kepemilikan atas instance `Config`, kita harus melakukan clone pada nilai dari field `query` dan `file_path` milik `Config` agar instance `Config` dapat memiliki nilai-nilainya sendiri.

Dengan pengetahuan baru kita tentang iterator, kita bisa mengubah fungsi `build` agar mengambil kepemilikan atas sebuah iterator sebagai argumennya, alih-alih meminjam sebuah slice. Kita akan menggunakan fungsionalitas iterator sebagai pengganti kode yang memeriksa panjang slice dan mengindeks ke lokasi tertentu. Ini akan memperjelas apa yang dilakukan fungsi `Config::build`, karena iterator akan mengakses nilai-nilainya.

Setelah `Config::build` mengambil kepemilikan atas iterator dan berhenti menggunakan operasi indeks yang meminjam, kita bisa memindahkan nilai `String` dari iterator ke dalam `Config` alih-alih memanggil `clone` dan membuat alokasi baru.

#### Menggunakan Iterator yang Dikembalikan Secara Langsung

Buka file _src/main.rs_ dari proyek I/O kamu, yang seharusnya terlihat seperti ini:

<span class="filename">Nama file: src/main.rs</span>

```rust,ignore
{{#rustdoc_include ../listings/ch13-functional-features/listing-12-24-reproduced/src/main.rs:ch13}}
```

Pertama, kita akan mengubah awal dari fungsi `main` yang kita miliki di Kode 12-24 menjadi kode di Kode 13-18, yang kali ini menggunakan iterator. Kode ini belum akan terkompilasi sampai kita juga memperbarui `Config::build`.

<figure class="listing" id="listing-13-18">
<span class="file-name">Nama file: src/main.rs</span>


```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch13-functional-features/listing-13-18/src/main.rs:here}}
```


<figcaption>Kode 13-18: Meneruskan nilai kembalian dari <code>env::args</code> ke <code>Config::build</code></figcaption>
</figure>

Fungsi `env::args` mengembalikan sebuah iterator! Alih-alih mengumpulkan nilai-nilai iterator ke dalam vector lalu meneruskan slice ke `Config::build`, sekarang kita langsung meneruskan kepemilikan iterator yang dikembalikan oleh `env::args` ke `Config::build`.

Selanjutnya, kita perlu memperbarui definisi `Config::build`. Mari kita ubah signature dari `Config::build` agar terlihat seperti Kode 13-19. Kode ini masih belum akan terkompilasi, karena kita perlu memperbarui body fungsinya.

<figure class="listing" id="listing-13-19">
<span class="file-name">Nama file: src/main.rs</span>


```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch13-functional-features/listing-13-19/src/main.rs:here}}
```


<figcaption>Kode 13-19: Memperbarui signature <code>Config::build</code> agar menerima iterator</figcaption>
</figure>

Dokumentasi pustaka standar untuk fungsi `env::args` menunjukkan bahwa tipe iterator yang dikembalikannya adalah `std::env::Args`, dan tipe tersebut mengimplementasikan trait `Iterator` serta mengembalikan nilai `String`.

Kita telah memperbarui signature fungsi `Config::build` sehingga parameter `args` memiliki tipe generik dengan trait bound `impl Iterator<Item = String>`, alih-alih `&[String]`. Penggunaan sintaks `impl Trait` ini yang sudah kita bahas di bagian [“Menggunakan Trait sebagai Parameter”][impl-trait]<!-- ignore --> di Bab 10 berarti `args` bisa berupa tipe apa pun yang mengimplementasikan trait `Iterator` dan mengembalikan item `String`.

Karena kita mengambil kepemilikan atas `args` dan kita akan mengubah `args` dengan melakukan iterasi di atasnya, kita bisa menambahkan kata kunci `mut` ke dalam spesifikasi parameter `args` agar parameter tersebut bisa diubah (*mutable*).

<!-- Old headings. Do not remove or links may break. -->

<a id="using-iterator-trait-methods-instead-of-indexing"></a>

#### Menggunakan Method dari Trait `Iterator`

Selanjutnya, kita akan memperbaiki body dari `Config::build`. Karena `args` mengimplementasikan trait `Iterator`, kita tahu bahwa kita bisa memanggil method `next` padanya! Kode 13-20 memperbarui kode dari Kode 12-23 agar menggunakan method `next`.

<figure class="listing" id="listing-13-20">
<span class="file-name">Nama file: src/main.rs</span>


```rust,ignore,noplayground
{{#rustdoc_include ../listings/ch13-functional-features/listing-13-20/src/main.rs:here}}
```


<figcaption>Kode 13-20: Mengubah body <code>Config::build</code> agar menggunakan method iterator</figcaption>
</figure>

Ingat bahwa nilai pertama dari nilai kembalian `env::args` adalah nama program. Kita ingin mengabaikannya dan langsung ke nilai berikutnya, jadi pertama-tama kita memanggil `next` dan tidak melakukan apa pun dengan nilai kembaliannya. Kemudian, kita memanggil `next` untuk mendapatkan nilai yang ingin kita masukkan ke field `query` dari `Config`. Jika `next` mengembalikan `Some`, kita menggunakan `match` untuk mengekstrak nilainya. Jika mengembalikan `None`, itu berarti argumen yang diberikan tidak cukup, dan kita mengembalikan lebih awal dengan nilai `Err`. Kita melakukan hal yang sama untuk nilai `file_path`.

<!-- Old headings. Do not remove or links may break. -->

<a id="making-code-clearer-with-iterator-adapters"></a>

### Memperjelas Kode dengan Iterator Adapter

Kita juga bisa memanfaatkan iterator di fungsi `search` dalam proyek I/O kita, yang ditampilkan kembali di Kode 13-21 seperti yang ada di Kode 12-19.

<figure class="listing" id="listing-13-21">
<span class="file-name">Nama file: src/lib.rs</span>


```rust,ignore
{{#rustdoc_include ../listings/ch12-an-io-project/listing-12-19/src/lib.rs:ch13}}
```


<figcaption>Kode 13-21: Implementasi fungsi <code>search</code> dari Kode 12-19</figcaption>
</figure>

Kita bisa menulis kode ini dengan cara yang lebih ringkas menggunakan method iterator adapter. Dengan begitu, kita juga bisa menghindari vector perantara `results` yang bersifat *mutable*. Gaya pemrograman fungsional lebih menyukai pengurangan jumlah state yang *mutable* agar kode lebih jelas. Menghilangkan state yang *mutable* juga bisa memungkinkan peningkatan di masa depan untuk menjalankan pencarian secara paralel, karena kita tidak perlu mengelola akses konkuren ke vector `results`. Kode 13-22 menunjukkan perubahan ini.

<figure class="listing" id="listing-13-22">
<span class="file-name">Nama file: src/lib.rs</span>


```rust,ignore
{{#rustdoc_include ../listings/ch13-functional-features/listing-13-22/src/lib.rs:here}}
```


<figcaption>Kode 13-22: Menggunakan method iterator adapter dalam implementasi fungsi <code>search</code></figcaption>
</figure>

Ingat bahwa tujuan fungsi `search` adalah mengembalikan semua baris dalam `contents` yang mengandung `query`. Mirip dengan contoh `filter` di Kode 13-16, kode ini menggunakan adapter `filter` untuk hanya menyimpan baris-baris yang `line.contains(query)`-nya mengembalikan `true`. Kemudian, kita mengumpulkan baris-baris yang cocok ke vector lain dengan `collect`. Jauh lebih sederhana! Silakan lakukan perubahan yang sama untuk menggunakan method iterator di fungsi `search_case_insensitive` juga.

Untuk peningkatan lebih lanjut, kembalikan sebuah iterator dari fungsi `search` dengan menghapus pemanggilan `collect` dan mengubah tipe kembaliannya menjadi `impl Iterator<Item = &'a str>` sehingga fungsi tersebut menjadi iterator adapter. Perhatikan bahwa kamu juga perlu memperbarui tes-tesnya! Cari di file besar menggunakan alat `minigrep` kamu sebelum dan sesudah perubahan ini untuk melihat perbedaan perilakunya. Sebelum perubahan ini, program tidak akan menampilkan hasil apa pun sampai semua hasil terkumpul. Tetapi setelah perubahan, hasil akan ditampilkan setiap kali baris yang cocok ditemukan, karena loop `for` di fungsi `run` dapat memanfaatkan sifat *lazy* dari iterator.

<!-- Old headings. Do not remove or links may break. -->

<a id="choosing-between-loops-or-iterators"></a>

### Memilih antara Loop dan Iterator

Pertanyaan logis berikutnya adalah gaya mana yang sebaiknya kamu pilih dalam kode kamu sendiri dan mengapa: implementasi asli di Kode 13-21 atau versi yang menggunakan iterator di Kode 13-22 (dengan asumsi kita mengumpulkan semua hasil sebelum mengembalikannya, bukan mengembalikan iterator). Sebagian besar programmer Rust lebih suka menggunakan gaya iterator. Pada awalnya memang sedikit sulit dipahami, tetapi setelah kamu terbiasa dengan berbagai iterator adapter dan fungsinya masing-masing, iterator bisa menjadi lebih mudah dipahami. Alih-alih sibuk mengurus berbagai hal seputar loop dan membangun vector baru, kode berfokus pada tujuan tingkat tinggi dari loop. Ini mengabstraksikan kode yang lazim sehingga lebih mudah melihat konsep yang unik untuk kode ini, seperti kondisi filter yang harus dilewati oleh setiap elemen dalam iterator.

Tetapi apakah kedua implementasi ini benar-benar setara? Anggapan intuitifnya mungkin bahwa loop tingkat rendah akan lebih cepat. Mari kita bahas tentang performa.

[impl-trait]: ch10-02-traits.html#traits-as-parameters
