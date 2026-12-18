<!-- Old headings. Do not remove or links may break. -->
<a id="developing-the-librarys-functionality-with-test-driven-development"></a>

## Menambahkan Fungsionalitas dengan Test-Driven Development

Sekarang setelah logika pencarian di _src/lib.rs_ terpisah dari fungsi `main`, jauh lebih mudah untuk menulis tes bagi fungsionalitas inti kode kita. Kita bisa memanggil fungsi secara langsung dengan berbagai argumen dan memeriksa nilai kembaliannya, tanpa harus memanggil binary kita dari baris perintah.

Di bagian ini, kita akan menambahkan logika pencarian ke program `minigrep` menggunakan proses *test-driven development* (TDD) dengan langkah-langkah berikut:

1. Tulis tes yang gagal dan jalankan untuk memastikan bahwa tes tersebut gagal karena alasan yang kamu harapkan.
2. Tulis atau ubah kode seperlunya saja agar tes baru itu lolos.
3. Refactor kode yang baru saja kamu tambahkan atau ubah, dan pastikan tes tetap lolos.
4. Ulangi dari langkah 1!

Meskipun hanya salah satu dari banyak cara menulis perangkat lunak, TDD dapat membantu mengarahkan desain kode. Menulis tes sebelum menulis kode yang membuat tes itu lolos membantu menjaga cakupan tes (*test coverage*) tetap tinggi sepanjang proses.

Kita akan menerapkan fungsionalitas pencarian yang sebenarnya dengan TDD, yaitu fungsionalitas yang mencari string query di dalam isi file dan menghasilkan daftar baris yang cocok dengan query. Kita akan menambahkan fungsionalitas ini dalam sebuah fungsi bernama `search`.

### Menulis Tes yang Gagal

Di _src/lib.rs_, kita akan menambahkan modul `tests` dengan sebuah fungsi tes, seperti yang kita lakukan di [Bab 11][ch11-anatomy]<!-- ignore -->. Fungsi tes menentukan perilaku yang kita inginkan dari fungsi `search`: ia akan menerima query dan teks yang akan dicari, dan hanya akan mengembalikan baris dari teks yang mengandung query. Kode 12-15 menunjukkan tes ini.

<figure class="listing" id="listing-12-15">
<span class="file-name">Nama file: src/lib.rs</span>


```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch12-an-io-project/listing-12-15/src/lib.rs:here}}
```


<figcaption>Kode 12-15: Membuat tes yang gagal untuk fungsi <code>search</code> sesuai fungsionalitas yang kita harapkan</figcaption>
</figure>

Tes ini mencari string `"duct"`. Teks yang kita cari terdiri dari tiga baris, dan hanya satu di antaranya yang mengandung `"duct"` (perhatikan bahwa tanda garis miring terbalik setelah tanda kutip ganda pembuka memberi tahu Rust agar tidak menaruh karakter newline di awal isi string literal ini). Kita melakukan assert bahwa nilai yang dikembalikan dari fungsi `search` hanya berisi baris yang kita harapkan.

Jika kita menjalankan tes ini, tes saat ini akan gagal karena makro `unimplemented!` akan *panic* dengan pesan "not implemented". Sesuai prinsip TDD, kita akan mengambil langkah kecil dengan menambahkan kode seperlunya saja agar tes tidak lagi *panic* ketika memanggil fungsi tersebut, yaitu dengan mendefinisikan fungsi `search` agar selalu mengembalikan vector kosong, seperti yang ditunjukkan di Kode 12-16. Dengan begitu, tes akan terkompilasi dan gagal karena vector kosong tidak sama dengan vector yang berisi baris `"safe, fast, productive."`.

<figure class="listing" id="listing-12-16">
<span class="file-name">Nama file: src/lib.rs</span>


```rust,noplayground
{{#rustdoc_include ../listings/ch12-an-io-project/listing-12-16/src/lib.rs:here}}
```


<figcaption>Kode 12-16: Mendefinisikan fungsi <code>search</code> secukupnya agar pemanggilannya tidak <em>panic</em></figcaption>
</figure>

Sekarang mari kita bahas mengapa kita perlu mendefinisikan lifetime eksplisit `'a` di signature `search` dan menggunakan lifetime tersebut dengan argumen `contents` serta nilai kembalian. Ingat di [Bab 10][ch10-lifetimes]<!-- ignore --> bahwa parameter lifetime menentukan argumen mana yang lifetime-nya terhubung dengan lifetime nilai kembalian. Dalam kasus ini, kita menyatakan bahwa vector yang dikembalikan harus berisi string slice yang mereferensi bagian dari argumen `contents` (bukan argumen `query`).

Dengan kata lain, kita memberi tahu Rust bahwa data yang dikembalikan oleh fungsi `search` akan hidup selama data yang diteruskan ke fungsi `search` melalui argumen `contents`. Ini penting! Data yang direferensikan *oleh* sebuah slice harus valid agar referensi tersebut valid. Jika kompilator mengira kita membuat string slice dari `query` alih-alih dari `contents`, ia akan melakukan pemeriksaan keamanan dengan keliru.

Jika kita lupa memberi anotasi lifetime dan mencoba mengompilasi fungsi ini, kita akan mendapatkan error berikut:

```console
{{#include ../listings/ch12-an-io-project/output-only-02-missing-lifetimes/output.txt}}
```

Rust tidak bisa mengetahui parameter mana dari kedua parameter yang kita butuhkan untuk output, jadi kita perlu memberitahunya secara eksplisit. Perhatikan bahwa teks bantuan menyarankan untuk menentukan parameter lifetime yang sama untuk semua parameter dan tipe output, dan itu tidak tepat! Karena `contents` adalah parameter yang berisi seluruh teks kita dan kita ingin mengembalikan bagian dari teks tersebut yang cocok, kita tahu bahwa `contents` adalah satu-satunya parameter yang seharusnya dihubungkan dengan nilai kembalian menggunakan sintaks lifetime.

Bahasa pemrograman lain tidak mewajibkan kamu menghubungkan argumen dengan nilai kembalian di signature, tetapi praktik ini akan semakin mudah seiring waktu. Kamu mungkin ingin membandingkan contoh ini dengan contoh di bagian [“Memvalidasi Referensi dengan Lifetime”][validating-references-with-lifetimes]<!-- ignore --> di Bab 10.

### Menulis Kode untuk Melewati Tes

Saat ini, tes kita gagal karena kita selalu mengembalikan vector kosong. Untuk memperbaikinya dan mengimplementasikan `search`, program kita perlu mengikuti langkah-langkah berikut:

1. Iterasi melalui setiap baris dari isi.
2. Periksa apakah baris tersebut mengandung string query kita.
3. Jika ya, tambahkan ke daftar nilai yang akan kita kembalikan.
4. Jika tidak, jangan lakukan apa pun.
5. Kembalikan daftar hasil yang cocok.

Mari kita kerjakan setiap langkah, dimulai dari iterasi melalui baris.

#### Iterasi Melalui Baris dengan Method `lines`

Rust memiliki method yang membantu untuk menangani iterasi baris per baris pada string, dan namanya memang `lines`. Cara kerjanya ditunjukkan di Kode 12-17. Perhatikan bahwa kode ini belum akan terkompilasi.

<figure class="listing" id="listing-12-17">
<span class="file-name">Nama file: src/lib.rs</span>


```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch12-an-io-project/listing-12-17/src/lib.rs:here}}
```


<figcaption>Kode 12-17: Iterasi melalui setiap baris di <code>contents</code></figcaption>
</figure>

Method `lines` mengembalikan sebuah iterator. Kita akan membahas iterator secara mendalam di [Bab 13][ch13-iterators]<!-- ignore -->. Tetapi ingat bahwa kamu sudah pernah melihat cara menggunakan iterator seperti ini di [Kode 3-5][ch3-iter]<!-- ignore -->, di mana kita menggunakan loop `for` dengan iterator untuk menjalankan kode pada setiap item dalam sebuah koleksi.

#### Mencari Setiap Baris untuk Query

Selanjutnya, kita akan memeriksa apakah baris saat ini mengandung string query kita. Untungnya, string memiliki method yang berguna bernama `contains` yang melakukan ini untuk kita! Tambahkan pemanggilan method `contains` di fungsi `search`, seperti yang ditunjukkan di Kode 12-18. Perhatikan bahwa kode ini juga belum akan terkompilasi.

<figure class="listing" id="listing-12-18">
<span class="file-name">Nama file: src/lib.rs</span>


```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch12-an-io-project/listing-12-18/src/lib.rs:here}}
```


<figcaption>Kode 12-18: Menambahkan fungsionalitas untuk memeriksa apakah baris mengandung string di <code>query</code></figcaption>
</figure>

Saat ini, kita sedang membangun fungsionalitas secara bertahap. Agar kode bisa terkompilasi, kita perlu mengembalikan sebuah nilai dari body seperti yang sudah kita nyatakan di signature fungsi.

#### Menyimpan Baris yang Cocok

Untuk menyelesaikan fungsi ini, kita memerlukan cara untuk menyimpan baris-baris yang cocok dan ingin kita kembalikan. Untuk itu, kita bisa membuat vector yang *mutable* sebelum loop `for`, lalu memanggil method `push` untuk menyimpan `line` ke dalam vector. Setelah loop `for`, kita mengembalikan vector tersebut, seperti yang ditunjukkan di Kode 12-19.

<figure class="listing" id="listing-12-19">
<span class="file-name">Nama file: src/lib.rs</span>


```rust,ignore
{{#rustdoc_include ../listings/ch12-an-io-project/listing-12-19/src/lib.rs:here}}
```


<figcaption>Kode 12-19: Menyimpan baris yang cocok agar bisa dikembalikan</figcaption>
</figure>

Sekarang fungsi `search` hanya mengembalikan baris yang mengandung `query`, dan tes kita seharusnya lolos. Mari kita jalankan tesnya:

```console
{{#include ../listings/ch12-an-io-project/listing-12-19/output.txt}}
```

Tes kita lolos, jadi kita tahu bahwa kodenya berfungsi!

Pada titik ini, kita bisa mempertimbangkan peluang untuk me-refactor implementasi fungsi `search` sambil tetap menjaga tes tetap lolos agar fungsionalitasnya tetap sama. Kode di dalam fungsi `search` sebenarnya tidak terlalu buruk, tetapi kode itu belum memanfaatkan beberapa fitur berguna dari iterator. Kita akan kembali ke contoh ini di [Bab 13][ch13-iterators]<!-- ignore -->, tempat kita akan mengeksplorasi iterator secara mendetail, dan melihat cara meningkatkannya.

Sekarang seluruh program seharusnya sudah berfungsi! Mari kita coba, pertama dengan sebuah kata yang seharusnya hanya menghasilkan tepat satu baris dari puisi Emily Dickinson: _frog_.

```console
{{#include ../listings/ch12-an-io-project/no-listing-02-using-search-in-run/output.txt}}
```

Keren! Sekarang mari kita coba kata yang cocok dengan beberapa baris, seperti _body_:

```console
{{#include ../listings/ch12-an-io-project/output-only-03-multiple-matches/output.txt}}
```

Dan terakhir, mari pastikan kita tidak mendapatkan baris apa pun ketika mencari kata yang tidak ada di mana pun dalam puisi, seperti _monomorphization_:

```console
{{#include ../listings/ch12-an-io-project/output-only-04-no-matches/output.txt}}
```

Luar biasa! Kita telah membuat versi mini kita sendiri dari alat klasik dan banyak belajar tentang cara menyusun aplikasi. Kita juga sudah belajar sedikit tentang input dan output file, lifetime, pengujian, serta penguraian argumen baris perintah.

Untuk melengkapi proyek ini, kita akan secara singkat mendemonstrasikan cara bekerja dengan environment variable dan cara mencetak ke standard error, keduanya berguna saat kamu menulis program baris perintah.

[validating-references-with-lifetimes]: ch10-03-lifetime-syntax.html#validating-references-with-lifetimes
[ch11-anatomy]: ch11-01-writing-tests.html#the-anatomy-of-a-test-function
[ch10-lifetimes]: ch10-03-lifetime-syntax.html
[ch3-iter]: ch03-05-control-flow.html#looping-through-a-collection-with-for
[ch13-iterators]: ch13-02-iterators.html
