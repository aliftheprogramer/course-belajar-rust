<!-- Old headings. Do not remove or links may break. -->

## Menggunakan Thread untuk Menjalankan Kode Secara Bersamaan

Pada sebagian besar sistem operasi saat ini, kode dari sebuah program yang dieksekusi dijalankan dalam sebuah _process_, dan sistem operasi akan mengelola banyak process sekaligus. Di dalam sebuah program, kamu juga dapat memiliki bagian-bagian independen yang berjalan secara bersamaan. Fitur yang menjalankan bagian-bagian independen ini disebut _thread_. Misalnya, sebuah web server dapat memiliki beberapa *thread* sehingga ia dapat merespons lebih dari satu permintaan pada waktu yang sama.

Membagi komputasi dalam programmu ke beberapa *thread* untuk menjalankan beberapa tugas pada waktu yang sama dapat meningkatkan performa, tetapi juga menambah kompleksitas. Karena *thread* dapat berjalan secara bersamaan, tidak ada jaminan bawaan tentang urutan bagian-bagian kode di *thread* yang berbeda akan dijalankan. Hal ini dapat menyebabkan masalah, seperti:

- *Race condition*, di mana *thread* mengakses data atau sumber daya dalam urutan yang tidak konsisten
- *Deadlock*, di mana dua *thread* saling menunggu, sehingga mencegah keduanya untuk melanjutkan
- Bug yang hanya terjadi dalam situasi tertentu dan sulit untuk direproduksi serta diperbaiki secara andal

Rust berusaha untuk memitigasi efek negatif dari penggunaan *thread*, tetapi memprogram dalam konteks multi-*thread* tetap membutuhkan pemikiran yang cermat dan struktur kode yang berbeda dari program yang berjalan di satu *thread*.

Bahasa pemrograman mengimplementasikan *thread* dengan beberapa cara yang berbeda, dan banyak sistem operasi menyediakan API yang dapat dipanggil oleh bahasa pemrograman untuk membuat *thread* baru. *Standard library* Rust menggunakan model implementasi *thread* _1:1_, yaitu program menggunakan satu *thread* sistem operasi untuk setiap satu *thread* bahasa. Ada *crate* yang mengimplementasikan model *threading* lain yang membuat *trade-off* berbeda dibandingkan model 1:1. (Sistem async Rust, yang akan kita lihat di bab berikutnya, juga menyediakan pendekatan lain untuk konkurensi.)

### Membuat Thread Baru dengan `spawn`

Untuk membuat *thread* baru, kita memanggil fungsi `thread::spawn` dan memberinya sebuah *closure* (kita sudah membahas *closure* di Bab 13) yang berisi kode yang ingin kita jalankan di *thread* baru. Contoh di Kode 16-1 mencetak beberapa teks dari *thread* utama dan teks lain dari *thread* baru.

<figure class="listing" id="listing-16-1">
<span class="file-name">Nama file: src/main.rs</span>


```rust
{{#rustdoc_include ../listings/ch16-fearless-concurrency/listing-16-01/src/main.rs}}
```


<figcaption>Kode 16-1: Membuat thread baru untuk mencetak satu hal sementara thread utama mencetak sesuatu yang lain</figcaption>
</figure>

Perhatikan bahwa ketika *thread* utama dari sebuah program Rust selesai, semua *thread* yang di-*spawn* akan dihentikan, terlepas dari apakah mereka sudah selesai berjalan atau belum. Keluaran dari program ini mungkin sedikit berbeda setiap kali dijalankan, tetapi akan terlihat mirip dengan berikut ini:

<!-- Not extracting output because changes to this output aren't significant;
the changes are likely to be due to the threads running differently rather than
changes in the compiler -->

```text
hi number 1 from the main thread!
hi number 1 from the spawned thread!
hi number 2 from the main thread!
hi number 2 from the spawned thread!
hi number 3 from the main thread!
hi number 3 from the spawned thread!
hi number 4 from the main thread!
hi number 4 from the spawned thread!
hi number 5 from the spawned thread!
```

Pemanggilan `thread::sleep` memaksa sebuah *thread* untuk menghentikan eksekusinya selama durasi yang singkat, sehingga memungkinkan *thread* lain untuk berjalan. *Thread*-*thread* kemungkinan akan bergantian, tetapi itu tidak dijamin: hal itu bergantung pada bagaimana sistem operasimu menjadwalkan *thread*-*thread* tersebut. Dalam eksekusi ini, *thread* utama mencetak lebih dulu, meskipun pernyataan cetak dari *thread* yang di-*spawn* muncul lebih dulu di kode. Dan meskipun kita menyuruh *thread* yang di-*spawn* untuk mencetak sampai `i` bernilai `9`, ia hanya sampai ke `5` sebelum *thread* utama berhenti.

Jika kamu menjalankan kode ini dan hanya melihat keluaran dari *thread* utama, atau tidak melihat adanya tumpang tindih, cobalah tingkatkan angka-angka dalam *range* untuk menciptakan lebih banyak kesempatan bagi sistem operasi untuk berganti antar-*thread*.

<!-- Old headings. Do not remove or links may break. -->

<a id="waiting-for-all-threads-to-finish-using-join-handles"></a>

### Menunggu Semua Thread Selesai

Kode di Kode 16-1 bukan hanya menghentikan *thread* yang di-*spawn* sebelum waktunya sebagian besar waktu karena *thread* utama berakhir, tetapi karena tidak ada jaminan tentang urutan *thread* berjalan, kita juga tidak dapat menjamin bahwa *thread* yang di-*spawn* akan sempat berjalan sama sekali!

Kita dapat memperbaiki masalah *thread* yang di-*spawn* tidak berjalan atau berakhir sebelum waktunya dengan menyimpan nilai kembalian dari `thread::spawn` ke dalam sebuah variabel. Tipe kembalian dari `thread::spawn` adalah `JoinHandle<T>`. `JoinHandle<T>` adalah nilai yang dimiliki (*owned value*) yang, ketika kita memanggil metode `join` padanya, akan menunggu *thread*-nya selesai. Kode 16-2 menunjukkan cara menggunakan `JoinHandle<T>` dari *thread* yang kita buat di Kode 16-1 dan cara memanggil `join` untuk memastikan *thread* yang di-*spawn* selesai sebelum `main` berakhir.

<figure class="listing" id="listing-16-2">
<span class="file-name">Nama file: src/main.rs</span>


```rust
{{#rustdoc_include ../listings/ch16-fearless-concurrency/listing-16-02/src/main.rs}}
```


<figcaption>Kode 16-2: Menyimpan <code>JoinHandle&lt;T&gt;</code> dari <code>thread::spawn</code> untuk menjamin thread dijalankan sampai selesai</figcaption>
</figure>

Memanggil `join` pada *handle* akan memblokir *thread* yang sedang berjalan sampai *thread* yang diwakili oleh *handle* tersebut berakhir. _Memblokir_ sebuah *thread* berarti *thread* itu dicegah untuk melakukan pekerjaan atau keluar. Karena kita menempatkan pemanggilan `join` setelah perulangan `for` di *thread* utama, menjalankan Kode 16-2 seharusnya menghasilkan keluaran yang mirip dengan ini:

<!-- Not extracting output because changes to this output aren't significant;
the changes are likely to be due to the threads running differently rather than
changes in the compiler -->

```text
hi number 1 from the main thread!
hi number 2 from the main thread!
hi number 1 from the spawned thread!
hi number 3 from the main thread!
hi number 2 from the spawned thread!
hi number 4 from the main thread!
hi number 3 from the spawned thread!
hi number 4 from the spawned thread!
hi number 5 from the spawned thread!
hi number 6 from the spawned thread!
hi number 7 from the spawned thread!
hi number 8 from the spawned thread!
hi number 9 from the spawned thread!
```

Kedua *thread* terus bergantian, tetapi *thread* utama menunggu karena pemanggilan `handle.join()` dan tidak berakhir sampai *thread* yang di-*spawn* selesai.

Tetapi mari kita lihat apa yang terjadi jika kita memindahkan `handle.join()` ke sebelum perulangan `for` di `main`, seperti ini:

<figure class="listing">
<span class="file-name">Nama file: src/main.rs</span>


```rust
{{#rustdoc_include ../listings/ch16-fearless-concurrency/no-listing-01-join-too-early/src/main.rs}}
```


</figure>

*Thread* utama akan menunggu *thread* yang di-*spawn* selesai dan kemudian menjalankan perulangan `for`-nya, sehingga keluarannya tidak lagi saling bercampur, seperti yang ditunjukkan di sini:

<!-- Not extracting output because changes to this output aren't significant;
the changes are likely to be due to the threads running differently rather than
changes in the compiler -->

```text
hi number 1 from the spawned thread!
hi number 2 from the spawned thread!
hi number 3 from the spawned thread!
hi number 4 from the spawned thread!
hi number 5 from the spawned thread!
hi number 6 from the spawned thread!
hi number 7 from the spawned thread!
hi number 8 from the spawned thread!
hi number 9 from the spawned thread!
hi number 1 from the main thread!
hi number 2 from the main thread!
hi number 3 from the main thread!
hi number 4 from the main thread!
```

Detail-detail kecil, seperti di mana `join` dipanggil, dapat memengaruhi apakah *thread*-*thread*-mu berjalan pada waktu yang sama atau tidak.

### Menggunakan *Closure* `move` dengan Thread

Kita sering menggunakan kata kunci `move` dengan *closure* yang diberikan ke `thread::spawn` karena *closure* tersebut kemudian akan mengambil _ownership_ dari nilai-nilai yang ia gunakan dari lingkungannya, sehingga memindahkan _ownership_ nilai-nilai itu dari satu *thread* ke *thread* lain. Di [“Menangkap Referensi atau Memindahkan Ownership”][capture]<!-- ignore
--> di Bab 13, kita membahas `move` dalam konteks *closure*. Sekarang kita akan lebih berfokus pada interaksi antara `move` dan `thread::spawn`.

Perhatikan di Kode 16-1 bahwa *closure* yang kita berikan ke `thread::spawn` tidak menerima argumen apa pun: kita tidak menggunakan data apa pun dari *thread* utama di kode *thread* yang di-*spawn*. Untuk menggunakan data dari *thread* utama di *thread* yang di-*spawn*, *closure* dari *thread* yang di-*spawn* harus menangkap nilai-nilai yang dibutuhkannya. Kode 16-3 menunjukkan upaya untuk membuat sebuah *vector* di *thread* utama dan menggunakannya di *thread* yang di-*spawn*. Namun, ini belum akan berhasil, seperti yang akan kamu lihat sebentar lagi.

<figure class="listing" id="listing-16-3">
<span class="file-name">Nama file: src/main.rs</span>


```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch16-fearless-concurrency/listing-16-03/src/main.rs}}
```


<figcaption>Kode 16-3: Mencoba menggunakan vector yang dibuat oleh thread utama di thread lain</figcaption>
</figure>

*Closure* menggunakan `v`, sehingga ia akan menangkap `v` dan menjadikannya bagian dari lingkungan *closure*. Karena `thread::spawn` menjalankan *closure* ini di *thread* baru, kita seharusnya dapat mengakses `v` di dalam *thread* baru tersebut. Tetapi ketika kita mengompilasi contoh ini, kita mendapatkan error berikut:

```console
{{#include ../listings/ch16-fearless-concurrency/listing-16-03/output.txt}}
```

Rust _menyimpulkan_ cara menangkap `v`, dan karena `println!` hanya membutuhkan referensi ke `v`, *closure* mencoba untuk *meminjam* `v`. Namun, ada masalah: Rust tidak dapat memastikan berapa lama *thread* yang di-*spawn* akan berjalan, sehingga ia tidak tahu apakah referensi ke `v` akan selalu valid.

Kode 16-4 menyediakan skenario yang lebih mungkin memiliki referensi ke `v` yang tidak valid.

<figure class="listing" id="listing-16-4">
<span class="file-name">Nama file: src/main.rs</span>


```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch16-fearless-concurrency/listing-16-04/src/main.rs}}
```


<figcaption>Kode 16-4: Sebuah thread dengan closure yang mencoba menangkap referensi ke v dari thread utama yang men-drop v</figcaption>
</figure>

Jika Rust mengizinkan kita menjalankan kode ini, ada kemungkinan *thread* yang di-*spawn* langsung dipindahkan ke latar belakang tanpa sempat berjalan sama sekali. *Thread* yang di-*spawn* memiliki referensi ke `v` di dalamnya, tetapi *thread* utama langsung men-*drop* `v`, menggunakan fungsi `drop` yang sudah kita bahas di Bab 15. Kemudian, ketika *thread* yang di-*spawn* mulai dieksekusi, `v` sudah tidak valid lagi, sehingga referensi ke sana juga tidak valid. Aduh!

Untuk memperbaiki error kompilator di Kode 16-3, kita dapat mengikuti saran dari pesan error:

<!-- manual-regeneration
after automatic regeneration, look at listings/ch16-fearless-concurrency/listing-16-03/output.txt and copy the relevant part
-->

```text
help: to force the closure to take ownership of `v` (and any other referenced variables), use the `move` keyword
  |
6 |     let handle = thread::spawn(move || {
  |                                ++++
```

Dengan menambahkan kata kunci `move` sebelum *closure*, kita memaksa *closure* untuk mengambil _ownership_ dari nilai-nilai yang digunakannya, alih-alih membiarkan Rust menyimpulkan bahwa ia seharusnya meminjam nilai-nilai tersebut. Modifikasi pada Kode 16-3 yang ditunjukkan di Kode 16-5 akan dapat dikompilasi dan berjalan sebagaimana yang kita inginkan.

<figure class="listing" id="listing-16-5">
<span class="file-name">Nama file: src/main.rs</span>


```rust
{{#rustdoc_include ../listings/ch16-fearless-concurrency/listing-16-05/src/main.rs}}
```


<figcaption>Kode 16-5: Menggunakan kata kunci move untuk memaksa sebuah closure mengambil ownership dari nilai-nilai yang ia gunakan</figcaption>
</figure>

Kita mungkin tergoda untuk mencoba hal yang sama untuk memperbaiki kode di Kode 16-4, di mana *thread* utama memanggil `drop` dengan menggunakan *closure* `move`. Namun, perbaikan ini tidak akan berhasil karena apa yang dicoba oleh Kode 16-4 tidak diizinkan karena alasan yang berbeda. Jika kita menambahkan `move` ke *closure*, kita akan memindahkan `v` ke dalam lingkungan *closure*, dan kita tidak bisa lagi memanggil `drop` padanya di *thread* utama. Kita akan mendapatkan error kompilator ini sebagai gantinya:

```console
{{#include ../listings/ch16-fearless-concurrency/output-only-01-move-drop/output.txt}}
```

Aturan *ownership* Rust sekali lagi telah menyelamatkan kita! Kita mendapatkan error dari kode di Kode 16-3 karena Rust bersikap konservatif dan hanya meminjam `v` untuk *thread* tersebut, yang berarti *thread* utama secara teoretis dapat membuat referensi *thread* yang di-*spawn* menjadi tidak valid. Dengan memberi tahu Rust untuk memindahkan _ownership_ `v` ke *thread* yang di-*spawn*, kita menjamin kepada Rust bahwa *thread* utama tidak akan menggunakan `v` lagi. Jika kita mengubah Kode 16-4 dengan cara yang sama, kita justru melanggar aturan *ownership* ketika mencoba menggunakan `v` di *thread* utama. Kata kunci `move` menimpa perilaku default konservatif Rust yang meminjam; ia tidak membiarkan kita melanggar aturan *ownership*.

Sekarang setelah kita membahas apa itu *thread* dan metode yang disediakan oleh API *thread*, mari kita lihat beberapa situasi di mana kita dapat menggunakan *thread*.

[capture]: ch13-01-closures.html#capturing-references-or-moving-ownership
