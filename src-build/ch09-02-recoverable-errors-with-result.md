## Error yang Dapat Dipulihkan dengan `Result`

Sebagian besar error tidak cukup serius untuk mengharuskan program berhenti sepenuhnya. Kadang ketika sebuah fungsi gagal, itu karena alasan yang bisa dengan mudah kamu pahami dan tanggapi. Misalnya, jika kamu mencoba membuka sebuah file dan operasi itu gagal karena file tersebut tidak ada, kamu mungkin ingin membuat file itu alih-alih menghentikan proses.

Ingat dari [“Menangani Potensi Kegagalan dengan `Result`”][handle_failure]<!-- ignore --> di Bab 2 bahwa enum `Result` didefinisikan memiliki dua varian, `Ok` dan `Err`, sebagai berikut:

```rust
enum Result<T, E> {
    Ok(T),
    Err(E),
}
```

`T` dan `E` adalah parameter tipe generic: Kita akan membahas generic lebih detail di Bab 10. Yang perlu kamu ketahui sekarang adalah `T` merepresentasikan tipe nilai yang akan dikembalikan dalam kasus sukses di dalam varian `Ok`, dan `E` merepresentasikan tipe error yang akan dikembalikan dalam kasus gagal di dalam varian `Err`. Karena `Result` memiliki parameter tipe generic ini, kita dapat menggunakan tipe `Result` dan fungsi-fungsi yang didefinisikan padanya dalam banyak situasi berbeda di mana nilai sukses dan nilai error yang ingin kita kembalikan mungkin berbeda.

Mari kita panggil sebuah fungsi yang mengembalikan nilai `Result` karena fungsi tersebut bisa gagal. Di Kode 9-3, kita mencoba membuka sebuah file.

<figure class="listing" id="listing-9-3">
<span class="file-name">Nama file: src/main.rs</span>


```rust
{{#rustdoc_include ../listings/ch09-error-handling/listing-09-03/src/main.rs}}
```


<figcaption>Kode 9-3: Membuka sebuah file</figcaption>
</figure>

Tipe kembalian dari `File::open` adalah `Result<T, E>`. Parameter generic `T` telah diisi oleh implementasi `File::open` dengan tipe nilai sukses, yaitu `std::fs::File`, yang merupakan handle file. Tipe `E` yang digunakan dalam nilai error adalah `std::io::Error`. Tipe kembalian ini berarti pemanggilan `File::open` mungkin berhasil dan mengembalikan handle file yang dapat kita baca atau tulis. Pemanggilan fungsi tersebut juga mungkin gagal: Misalnya, file mungkin tidak ada, atau kita mungkin tidak memiliki izin untuk mengakses file tersebut. Fungsi `File::open` perlu memiliki cara untuk memberi tahu kita apakah ia berhasil atau gagal sambil sekaligus memberikan kita handle file atau informasi error. Informasi inilah yang persis disampaikan oleh enum `Result`.

Dalam kasus di mana `File::open` berhasil, nilai di dalam variabel `greeting_file_result` akan menjadi instance dari `Ok` yang berisi handle file. Dalam kasus di mana gagal, nilai di `greeting_file_result` akan menjadi instance dari `Err` yang berisi informasi lebih lanjut tentang jenis error yang terjadi.

Kita perlu menambahkan kode di Kode 9-3 untuk mengambil tindakan yang berbeda bergantung pada nilai yang dikembalikan `File::open`. Kode 9-4 menunjukkan salah satu cara untuk menangani `Result` menggunakan alat dasar, yaitu ekspresi `match` yang telah kita bahas di Bab 6.

<figure class="listing" id="listing-9-4">
<span class="file-name">Nama file: src/main.rs</span>


```rust,should_panic
{{#rustdoc_include ../listings/ch09-error-handling/listing-09-04/src/main.rs}}
```


<figcaption>Kode 9-4: Menggunakan ekspresi <code>match</code> untuk menangani varian <code>Result</code> yang mungkin dikembalikan</figcaption>
</figure>

Perhatikan bahwa, seperti enum `Option`, enum `Result` dan varian-variannya telah dibawa ke dalam scope oleh prelude, sehingga kita tidak perlu menulis `Result::` sebelum varian `Ok` dan `Err` di cabang-cabang `match`.

Ketika hasilnya `Ok`, kode ini akan mengembalikan nilai `file` di dalam varian `Ok`, dan kemudian kita menetapkan nilai handle file tersebut ke variabel `greeting_file`. Setelah `match`, kita dapat menggunakan handle file untuk membaca atau menulis.

Cabang `match` yang lain menangani kasus ketika kita mendapatkan nilai `Err` dari `File::open`. Dalam contoh ini, kita memilih untuk memanggil makro `panic!`. Jika tidak ada file bernama _hello.txt_ di direktori saat ini dan kita menjalankan kode ini, kita akan melihat keluaran berikut dari makro `panic!`:

```console
{{#include ../listings/ch09-error-handling/listing-09-04/output.txt}}
```

Seperti biasa, keluaran ini memberi tahu kita dengan tepat apa yang salah.

### Mencocokkan pada Error yang Berbeda

Kode di Kode 9-4 akan `panic!` apa pun alasan mengapa `File::open` gagal. Namun, kita ingin mengambil tindakan yang berbeda untuk alasan kegagalan yang berbeda. Jika `File::open` gagal karena file tidak ada, kita ingin membuat file tersebut dan mengembalikan handle ke file baru. Jika `File::open` gagal karena alasan lain—misalnya, karena kita tidak memiliki izin untuk membuka file—kita tetap ingin kode ini `panic!` dengan cara yang sama seperti pada Kode 9-4. Untuk itu, kita menambahkan ekspresi `match` bersarang, yang ditunjukkan di Kode 9-5.

<figure class="listing" id="listing-9-5">
<span class="file-name">Nama file: src/main.rs</span>


<!-- ignore this test because otherwise it creates hello.txt which causes other
tests to fail lol -->

```rust,ignore
{{#rustdoc_include ../listings/ch09-error-handling/listing-09-05/src/main.rs}}
```


<figcaption>Kode 9-5: Menangani berbagai jenis error dengan cara yang berbeda</figcaption>
</figure>

Tipe nilai yang dikembalikan `File::open` di dalam varian `Err` adalah `io::Error`, yaitu sebuah struct yang disediakan oleh pustaka standar. Struct ini memiliki method, `kind`, yang dapat kita panggil untuk mendapatkan nilai `io::ErrorKind`. Enum `io::ErrorKind` disediakan oleh pustaka standar dan memiliki varian yang merepresentasikan berbagai jenis error yang mungkin dihasilkan dari operasi `io`. Varian yang ingin kita gunakan adalah `ErrorKind::NotFound`, yang menunjukkan bahwa file yang ingin kita buka belum ada. Jadi, kita melakukan match pada `greeting_file_result`, tetapi kita juga memiliki match bersarang pada `error.kind()`.

Kondisi yang ingin kita periksa di match bersarang adalah apakah nilai yang dikembalikan oleh `error.kind()` adalah varian `NotFound` dari enum `ErrorKind`. Jika iya, kita mencoba membuat file dengan `File::create`. Namun, karena `File::create` juga bisa gagal, kita memerlukan cabang kedua di dalam ekspresi `match` bersarang. Ketika file tidak dapat dibuat, pesan error yang berbeda dicetak. Cabang kedua dari `match` luar tetap sama, sehingga program akan panic pada error apa pun selain error file tidak ditemukan.

> #### Alternatif Selain Menggunakan `match` dengan `Result<T, E>`
>
> Itu banyak sekali `match`! Ekspresi `match` sangat berguna tetapi juga sangat primitif. Di Bab 13, kamu akan mempelajari tentang *closure*, yang digunakan dengan banyak method yang didefinisikan pada `Result<T, E>`. Method-method ini bisa lebih ringkas daripada menggunakan `match` ketika menangani nilai `Result<T, E>` dalam kodemu.
>
> Misalnya, berikut cara lain untuk menulis logika yang sama seperti yang ditunjukkan di Kode 9-5, kali ini menggunakan closure dan method `unwrap_or_else`:
>
> <!-- CAN'T EXTRACT SEE https://github.com/rust-lang/mdBook/issues/1127 -->
>
> ```rust,ignore
> use std::fs::File;
> use std::io::ErrorKind;
>
> fn main() {
>     let greeting_file = File::open("hello.txt").unwrap_or_else(|error| {
>         if error.kind() == ErrorKind::NotFound {
>             File::create("hello.txt").unwrap_or_else(|error| {
>                 panic!("Problem creating the file: {error:?}");
>             })
>         } else {
>             panic!("Problem opening the file: {error:?}");
>         }
>     });
> }
> ```
>
> Meskipun kode ini memiliki perilaku yang sama dengan Kode 9-5, kode ini tidak mengandung ekspresi `match` apa pun dan lebih bersih untuk dibaca. Kembalilah ke contoh ini setelah kamu membaca Bab 13 dan lihat method `unwrap_or_else` di dokumentasi pustaka standar. Banyak method lain seperti ini dapat merapikan ekspresi `match` bersarang yang besar ketika kamu menangani error.

<!-- Old headings. Do not remove or links may break. -->

<a id="shortcuts-for-panic-on-error-unwrap-and-expect"></a>

#### Jalan Pintas untuk Panic pada Error: `unwrap` dan `expect`

Menggunakan `match` sudah cukup baik, tetapi bisa agak bertele-tele dan tidak selalu mengomunikasikan maksud dengan baik. Tipe `Result<T, E>` memiliki banyak method pembantu yang didefinisikan padanya untuk melakukan berbagai tugas yang lebih spesifik. Method `unwrap` adalah method jalan pintas yang diimplementasikan persis seperti ekspresi `match` yang kita tulis di Kode 9-4. Jika nilai `Result` adalah varian `Ok`, `unwrap` akan mengembalikan nilai di dalam `Ok`. Jika `Result` adalah varian `Err`, `unwrap` akan memanggil makro `panic!` untuk kita. Berikut adalah contoh `unwrap` dalam aksi:

<figure class="listing">
<span class="file-name">Nama file: src/main.rs</span>


```rust,should_panic
{{#rustdoc_include ../listings/ch09-error-handling/no-listing-04-unwrap/src/main.rs}}
```


</figure>

Jika kita menjalankan kode ini tanpa file _hello.txt_, kita akan melihat pesan error dari pemanggilan `panic!` yang dibuat oleh method `unwrap`:

<!-- manual-regeneration
cd listings/ch09-error-handling/no-listing-04-unwrap
cargo run
copy and paste relevant text
-->

```text
thread 'main' panicked at src/main.rs:4:49:
called `Result::unwrap()` on an `Err` value: Os { code: 2, kind: NotFound, message: "No such file or directory" }
```

Demikian pula, method `expect` memungkinkan kita juga memilih pesan error untuk `panic!`. Menggunakan `expect` alih-alih `unwrap` dan memberikan pesan error yang baik dapat menyampaikan maksudmu dan membuat pelacakan sumber panic lebih mudah. Sintaks `expect` terlihat seperti ini:

<figure class="listing">
<span class="file-name">Nama file: src/main.rs</span>


```rust,should_panic
{{#rustdoc_include ../listings/ch09-error-handling/no-listing-05-expect/src/main.rs}}
```


</figure>

Kita menggunakan `expect` dengan cara yang sama seperti `unwrap`: untuk mengembalikan handle file atau memanggil makro `panic!`. Pesan error yang digunakan `expect` dalam pemanggilan `panic!`-nya adalah parameter yang kita berikan ke `expect`, bukan pesan `panic!` default yang digunakan `unwrap`. Berikut tampilannya:

<!-- manual-regeneration
cd listings/ch09-error-handling/no-listing-05-expect
cargo run
copy and paste relevant text
-->

```text
thread 'main' panicked at src/main.rs:5:10:
hello.txt should be included in this project: Os { code: 2, kind: NotFound, message: "No such file or directory" }
```

Dalam kode dengan kualitas produksi, sebagian besar Rustacean memilih `expect` alih-alih `unwrap` dan memberikan konteks lebih banyak tentang mengapa operasi tersebut diharapkan selalu berhasil. Dengan begitu, jika asumsimu suatu saat terbukti salah, kamu memiliki lebih banyak informasi untuk digunakan dalam proses debugging.

### Melempar Error ke Atas (*Propagating*)

Ketika implementasi sebuah fungsi memanggil sesuatu yang mungkin gagal, alih-alih menangani error di dalam fungsi itu sendiri, kamu dapat mengembalikan error tersebut ke kode pemanggil agar ia dapat memutuskan apa yang harus dilakukan. Ini dikenal sebagai *propagating* error dan memberikan kontrol lebih besar kepada kode pemanggil, di mana mungkin ada lebih banyak informasi atau logika yang menentukan bagaimana error seharusnya ditangani daripada yang tersedia dalam konteks kodemu.

Misalnya, Kode 9-6 menunjukkan sebuah fungsi yang membaca nama pengguna dari sebuah file. Jika file tidak ada atau tidak dapat dibaca, fungsi ini akan mengembalikan error tersebut ke kode yang memanggil fungsi.

<figure class="listing" id="listing-9-6">
<span class="file-name">Nama file: src/main.rs</span>


<!-- Deliberately not using rustdoc_include here; the `main` function in the
file panics. We do want to include it for reader experimentation purposes, but
don't want to include it for rustdoc testing purposes. -->

```rust
{{#include ../listings/ch09-error-handling/listing-09-06/src/main.rs:here}}
```


<figcaption>Kode 9-6: Sebuah fungsi yang mengembalikan error ke kode pemanggil menggunakan <code>match</code></figcaption>
</figure>

Fungsi ini bisa ditulis dengan cara yang jauh lebih singkat, tetapi kita akan mulai dengan melakukan banyak hal secara manual untuk mengeksplorasi penanganan error; di akhir, kita akan menunjukkan cara yang lebih singkat. Mari kita lihat tipe kembalian fungsi ini terlebih dahulu: `Result<String, io::Error>`. Ini berarti fungsi tersebut mengembalikan nilai bertipe `Result<T, E>`, di mana parameter generic `T` telah diisi dengan tipe konkret `String` dan tipe generic `E` telah diisi dengan tipe konkret `io::Error`.

Jika fungsi ini berhasil tanpa masalah, kode yang memanggil fungsi ini akan menerima nilai `Ok` yang berisi `String`—yaitu `username` yang dibaca fungsi ini dari file. Jika fungsi ini menemui masalah apa pun, kode pemanggil akan menerima nilai `Err` yang berisi instance dari `io::Error` yang memuat informasi lebih lanjut tentang masalah tersebut. Kita memilih `io::Error` sebagai tipe kembalian fungsi ini karena kebetulan itu adalah tipe nilai error yang dikembalikan dari kedua operasi yang kita panggil di badan fungsi ini yang mungkin gagal: fungsi `File::open` dan method `read_to_string`.

Badan fungsi dimulai dengan memanggil fungsi `File::open`. Kemudian, kita menangani nilai `Result` dengan `match` yang mirip dengan `match` di Kode 9-4. Jika `File::open` berhasil, handle file di variabel pola `file` menjadi nilai di variabel `username_file` yang bersifat mutable dan fungsi terus berjalan. Dalam kasus `Err`, alih-alih memanggil `panic!`, kita menggunakan kata kunci `return` untuk keluar lebih awal dari fungsi secara keseluruhan dan melewatkan nilai error dari `File::open`, yang sekarang berada di variabel pola `e`, kembali ke kode pemanggil sebagai nilai error fungsi ini.

Jadi, jika kita memiliki handle file di `username_file`, fungsi kemudian membuat `String` baru di variabel `username` dan memanggil method `read_to_string` pada handle file di `username_file` untuk membaca isi file ke dalam `username`. Method `read_to_string` juga mengembalikan `Result` karena bisa gagal, meskipun `File::open` berhasil. Jadi, kita memerlukan `match` lain untuk menangani `Result` tersebut: Jika `read_to_string` berhasil, maka fungsi kita telah berhasil, dan kita mengembalikan nama pengguna dari file yang sekarang ada di `username` yang dibungkus dalam `Ok`. Jika `read_to_string` gagal, kita mengembalikan nilai error dengan cara yang sama seperti kita mengembalikan nilai error di `match` yang menangani nilai kembalian dari `File::open`. Namun, kita tidak perlu secara eksplisit menulis `return`, karena ini adalah ekspresi terakhir dalam fungsi.

Kode yang memanggil kode ini kemudian akan menangani baik nilai `Ok` yang berisi nama pengguna maupun nilai `Err` yang berisi `io::Error`. Terserah kode pemanggil untuk memutuskan apa yang harus dilakukan dengan nilai-nilai tersebut. Jika kode pemanggil menerima nilai `Err`, ia bisa memanggil `panic!` dan membuat program crash, menggunakan nama pengguna default, atau mencari nama pengguna dari tempat lain selain file, misalnya. Kita tidak memiliki cukup informasi tentang apa yang sebenarnya ingin dilakukan kode pemanggil, jadi kita melempar semua informasi sukses atau error ke atas agar ditangani dengan tepat olehnya.

Pola melempar error ke atas ini sangat umum di Rust sehingga Rust menyediakan operator tanda tanya `?` untuk mempermudahnya.

<!-- Old headings. Do not remove or links may break. -->

<a id="a-shortcut-for-propagating-errors-the--operator"></a>

#### Jalan Pintas Melempar Error: Operator `?`

Kode 9-7 menunjukkan implementasi `read_username_from_file` yang memiliki fungsionalitas sama seperti di Kode 9-6, tetapi implementasi ini menggunakan operator `?`.

<figure class="listing" id="listing-9-7">
<span class="file-name">Nama file: src/main.rs</span>


<!-- Deliberately not using rustdoc_include here; the `main` function in the
file panics. We do want to include it for reader experimentation purposes, but
don't want to include it for rustdoc testing purposes. -->

```rust
{{#include ../listings/ch09-error-handling/listing-09-07/src/main.rs:here}}
```


<figcaption>Kode 9-7: Sebuah fungsi yang mengembalikan error ke kode pemanggil menggunakan operator <code>?</code></figcaption>
</figure>

`?` yang diletakkan setelah nilai `Result` didefinisikan untuk bekerja hampir sama seperti ekspresi `match` yang kita definisikan untuk menangani nilai `Result` di Kode 9-6. Jika nilai `Result` adalah `Ok`, nilai di dalam `Ok` akan dikembalikan dari ekspresi ini, dan program akan terus berjalan. Jika nilainya `Err`, `Err` akan dikembalikan dari seluruh fungsi seolah-olah kita menggunakan kata kunci `return`, sehingga nilai error diteruskan ke kode pemanggil.

Ada perbedaan antara apa yang dilakukan ekspresi `match` dari Kode 9-6 dan apa yang dilakukan operator `?`: Nilai error yang dipanggil dengan operator `?` akan melewati fungsi `from`, yang didefinisikan dalam trait `From` di pustaka standar, yang digunakan untuk mengonversi nilai dari satu tipe ke tipe lain. Ketika operator `?` memanggil fungsi `from`, tipe error yang diterima dikonversi ke tipe error yang didefinisikan dalam tipe kembalian fungsi saat ini. Ini berguna ketika sebuah fungsi mengembalikan satu tipe error untuk merepresentasikan semua cara fungsi tersebut bisa gagal, meskipun bagian-bagiannya bisa gagal karena banyak alasan berbeda.

Misalnya, kita bisa mengubah fungsi `read_username_from_file` di Kode 9-7 agar mengembalikan tipe error kustom bernama `OurError` yang kita definisikan. Jika kita juga mendefinisikan `impl From<io::Error> for OurError` untuk membuat instance `OurError` dari `io::Error`, maka pemanggilan operator `?` di badan `read_username_from_file` akan memanggil `from` dan mengonversi tipe error tanpa perlu menambahkan kode lagi ke fungsi tersebut.

Dalam konteks Kode 9-7, `?` di akhir pemanggilan `File::open` akan mengembalikan nilai di dalam `Ok` ke variabel `username_file`. Jika terjadi error, operator `?` akan keluar lebih awal dari seluruh fungsi dan memberikan nilai `Err` apa pun ke kode pemanggil. Hal yang sama berlaku untuk `?` di akhir pemanggilan `read_to_string`.

Operator `?` menghilangkan banyak kode berulang (*boilerplate*) dan membuat implementasi fungsi ini lebih sederhana. Kita bahkan bisa memperpendek kode ini lebih jauh dengan merangkai pemanggilan method tepat setelah `?`, seperti ditunjukkan di Kode 9-8.

<figure class="listing" id="listing-9-8">
<span class="file-name">Nama file: src/main.rs</span>


<!-- Deliberately not using rustdoc_include here; the `main` function in the
file panics. We do want to include it for reader experimentation purposes, but
don't want to include it for rustdoc testing purposes. -->

```rust
{{#include ../listings/ch09-error-handling/listing-09-08/src/main.rs:here}}
```


<figcaption>Kode 9-8: Merangkai pemanggilan method setelah operator <code>?</code></figcaption>
</figure>

Kita telah memindahkan pembuatan `String` baru di `username` ke awal fungsi; bagian itu tidak berubah. Alih-alih membuat variabel `username_file`, kita telah merangkai pemanggilan `read_to_string` langsung pada hasil dari `File::open("hello.txt")?`. Kita masih memiliki `?` di akhir pemanggilan `read_to_string`, dan kita tetap mengembalikan nilai `Ok` yang berisi `username` ketika `File::open` dan `read_to_string` berhasil, bukan mengembalikan error. Fungsionalitasnya kembali sama seperti di Kode 9-6 dan Kode 9-7; ini hanya cara penulisan yang berbeda dan lebih ergonomis.

Kode 9-9 menunjukkan cara untuk membuatnya lebih pendek lagi menggunakan `fs::read_to_string`.

<figure class="listing" id="listing-9-9">
<span class="file-name">Nama file: src/main.rs</span>


<!-- Deliberately not using rustdoc_include here; the `main` function in the
file panics. We do want to include it for reader experimentation purposes, but
don't want to include it for rustdoc testing purposes. -->

```rust
{{#include ../listings/ch09-error-handling/listing-09-09/src/main.rs:here}}
```


<figcaption>Kode 9-9: Menggunakan <code>fs::read_to_string</code> alih-alih membuka lalu membaca file</figcaption>
</figure>

Membaca file ke dalam string adalah operasi yang cukup umum, sehingga pustaka standar menyediakan fungsi praktis `fs::read_to_string` yang membuka file, membuat `String` baru, membaca isi file, memasukkan isi tersebut ke dalam `String` itu, dan mengembalikannya. Tentu saja, menggunakan `fs::read_to_string` tidak memberi kita kesempatan untuk menjelaskan semua penanganan error, sehingga kita membahasnya dengan cara yang lebih panjang terlebih dahulu.

<!-- Old headings. Do not remove or links may break. -->

<a id="where-the--operator-can-be-used"></a>

#### Di Mana Operator `?` Dapat Digunakan

Operator `?` hanya dapat digunakan dalam fungsi yang tipe kembaliannya kompatibel dengan nilai tempat `?` digunakan. Ini karena operator `?` didefinisikan untuk melakukan pengembalian lebih awal dari fungsi, dengan cara yang sama seperti ekspresi `match` yang kita definisikan di Kode 9-6. Di Kode 9-6, `match` menggunakan nilai `Result`, dan cabang pengembalian lebih awal mengembalikan nilai `Err(e)`. Tipe kembalian fungsi harus berupa `Result` agar kompatibel dengan `return` ini.

Di Kode 9-10, mari kita lihat error yang akan kita dapatkan jika menggunakan operator `?` dalam fungsi `main` dengan tipe kembalian yang tidak kompatibel dengan tipe nilai tempat kita menggunakan `?`.

<figure class="listing" id="listing-9-10">
<span class="file-name">Nama file: src/main.rs</span>


```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch09-error-handling/listing-09-10/src/main.rs}}
```


<figcaption>Kode 9-10: Mencoba menggunakan <code>?</code> dalam fungsi <code>main</code> yang mengembalikan <code>()</code> tidak akan dapat dikompilasi.</figcaption>
</figure>

Kode ini membuka sebuah file, yang mungkin gagal. Operator `?` mengikuti nilai `Result` yang dikembalikan oleh `File::open`, tetapi fungsi `main` ini memiliki tipe kembalian `()`, bukan `Result`. Ketika kita mengompilasi kode ini, kita mendapatkan pesan error berikut:

```console
{{#include ../listings/ch09-error-handling/listing-09-10/output.txt}}
```

Error ini menunjukkan bahwa kita hanya diizinkan menggunakan operator `?` dalam fungsi yang mengembalikan `Result`, `Option`, atau tipe lain yang mengimplementasikan `FromResidual`.

Untuk memperbaiki error ini, kamu memiliki dua pilihan. Pilihan pertama adalah mengubah tipe kembalian fungsimu agar kompatibel dengan nilai yang kamu gunakan operator `?` padanya, selama tidak ada batasan yang mencegah hal itu. Pilihan lainnya adalah menggunakan `match` atau salah satu method `Result<T, E>` untuk menangani `Result<T, E>` dengan cara apa pun yang sesuai.

Pesan error tersebut juga menyebutkan bahwa `?` dapat digunakan dengan nilai `Option<T>`. Seperti halnya menggunakan `?` pada `Result`, kamu hanya dapat menggunakan `?` pada `Option` dalam fungsi yang mengembalikan `Option`. Perilaku operator `?` ketika dipanggil pada `Option<T>` mirip dengan perilakunya ketika dipanggil pada `Result<T, E>`: Jika nilainya `None`, `None` akan dikembalikan lebih awal dari fungsi pada titik itu. Jika nilainya `Some`, nilai di dalam `Some` adalah hasil dari ekspresi tersebut, dan fungsi terus berjalan. Kode 9-11 berisi contoh fungsi yang mencari karakter terakhir dari baris pertama dalam teks yang diberikan.

<figure class="listing" id="listing-9-11">


```rust
{{#rustdoc_include ../listings/ch09-error-handling/listing-09-11/src/main.rs:here}}
```


<figcaption>Kode 9-11: Menggunakan operator <code>?</code> pada nilai <code>Option&lt;T&gt;</code></figcaption>
</figure>

Fungsi ini mengembalikan `Option<char>` karena mungkin ada karakter di sana, tetapi juga mungkin tidak ada. Kode ini mengambil argumen slice string `text` dan memanggil method `lines` padanya, yang mengembalikan iterator atas baris-baris dalam string. Karena fungsi ini ingin memeriksa baris pertama, ia memanggil `next` pada iterator untuk mendapatkan nilai pertama dari iterator tersebut. Jika `text` adalah string kosong, pemanggilan `next` ini akan mengembalikan `None`, dalam hal ini kita menggunakan `?` untuk berhenti dan mengembalikan `None` dari `last_char_of_first_line`. Jika `text` bukan string kosong, `next` akan mengembalikan nilai `Some` yang berisi string slice dari baris pertama dalam `text`.

`?` mengekstrak string slice tersebut, dan kita dapat memanggil `chars` pada string slice itu untuk mendapatkan iterator atas karakter-karakternya. Kita tertarik pada karakter terakhir di baris pertama ini, jadi kita memanggil `last` untuk mengembalikan item terakhir dari iterator. Ini adalah `Option` karena mungkin saja baris pertama adalah string kosong; misalnya, jika `text` dimulai dengan baris kosong tetapi memiliki karakter di baris lain, seperti pada `"\nhi"`. Namun, jika ada karakter terakhir di baris pertama, ia akan dikembalikan dalam varian `Some`. Operator `?` di tengah memberi kita cara ringkas untuk mengekspresikan logika ini, sehingga memungkinkan kita mengimplementasikan fungsi dalam satu baris. Jika kita tidak bisa menggunakan operator `?` pada `Option`, kita harus mengimplementasikan logika ini menggunakan lebih banyak pemanggilan method atau ekspresi `match`.

Perhatikan bahwa kamu dapat menggunakan operator `?` pada `Result` dalam fungsi yang mengembalikan `Result`, dan kamu dapat menggunakan operator `?` pada `Option` dalam fungsi yang mengembalikan `Option`, tetapi kamu tidak dapat mencampurnya. Operator `?` tidak akan secara otomatis mengonversi `Result` menjadi `Option` atau sebaliknya; dalam kasus tersebut, kamu dapat menggunakan method seperti method `ok` pada `Result` atau method `ok_or` pada `Option` untuk melakukan konversi secara eksplisit.

Sejauh ini, semua fungsi `main` yang kita gunakan mengembalikan `()`. Fungsi `main` itu istimewa karena merupakan titik masuk dan titik keluar dari program executable, dan ada batasan pada apa yang bisa menjadi tipe kembaliannya agar program berperilaku seperti yang diharapkan.

Untungnya, `main` juga dapat mengembalikan `Result<(), E>`. Kode 9-12 berisi kode dari Kode 9-10, tetapi kita telah mengubah tipe kembalian `main` menjadi `Result<(), Box<dyn Error>>` dan menambahkan nilai kembalian `Ok(())` di akhir. Kode ini sekarang akan dapat dikompilasi.

<figure class="listing" id="listing-9-12">
<span class="file-name">Nama file: src/main.rs</span>


```rust,ignore
{{#rustdoc_include ../listings/ch09-error-handling/listing-09-12/src/main.rs}}
```


<figcaption>Kode 9-12: Mengubah <code>main</code> agar mengembalikan <code>Result&lt;(), E&gt;</code> memungkinkan penggunaan operator <code>?</code> pada nilai <code>Result</code>.</figcaption>
</figure>

Tipe `Box<dyn Error>` adalah trait object, yang akan kita bahas di bagian [“Menggunakan Trait Object untuk Mengabstraksi Perilaku Bersama”][trait-objects]<!-- ignore --> di Bab 18. Untuk saat ini, kamu dapat membaca `Box<dyn Error>` sebagai “segala jenis error.” Menggunakan `?` pada nilai `Result` dalam fungsi `main` dengan tipe error `Box<dyn Error>` diizinkan karena memungkinkan nilai `Err` apa pun dikembalikan lebih awal. Meskipun badan fungsi `main` ini hanya akan pernah mengembalikan error bertipe `std::io::Error`, dengan menentukan `Box<dyn Error>`, signature ini akan tetap benar bahkan jika lebih banyak kode yang mengembalikan error lain ditambahkan ke badan `main`.

Ketika fungsi `main` mengembalikan `Result<(), E>`, executable akan keluar dengan nilai `0` jika `main` mengembalikan `Ok(())` dan akan keluar dengan nilai bukan nol jika `main` mengembalikan nilai `Err`. Executable yang ditulis dalam C mengembalikan integer ketika keluar: Program yang keluar dengan sukses mengembalikan integer `0`, dan program yang mengalami error mengembalikan integer selain `0`. Rust juga mengembalikan integer dari executable agar kompatibel dengan konvensi ini.

Fungsi `main` dapat mengembalikan tipe apa pun yang mengimplementasikan [trait `std::process::Termination`][termination]<!-- ignore -->, yang berisi fungsi `report` yang mengembalikan `ExitCode`. Konsultasikan dokumentasi pustaka standar untuk informasi lebih lanjut tentang mengimplementasikan trait `Termination` untuk tipe-tipe kamu sendiri.

Sekarang setelah kita membahas detail tentang memanggil `panic!` atau mengembalikan `Result`, mari kembali ke topik tentang cara memutuskan mana yang sesuai digunakan dalam kasus apa.

[handle_failure]: ch02-00-guessing-game-tutorial.html#handling-potential-failure-with-result
[trait-objects]: ch18-02-trait-objects.html#using-trait-objects-to-abstract-over-shared-behavior
[termination]: ../std/process/trait.Termination.html
