<!-- Old headings. Do not remove or links may break. -->

<a id="turning-our-single-threaded-server-into-a-multithreaded-server"></a>
<a id="from-single-threaded-to-multithreaded-server"></a>

## Dari Server Single-Threaded ke Server Multithreaded

Saat ini, server memproses setiap permintaan secara berurutan, yang berarti ia tidak akan memproses koneksi kedua sampai koneksi pertama selesai diproses. Jika server menerima semakin banyak permintaan, eksekusi serial ini akan semakin tidak optimal. Jika server menerima permintaan yang membutuhkan waktu lama untuk diproses, permintaan-permintaan berikutnya harus menunggu sampai permintaan yang lama itu selesai, bahkan jika permintaan baru tersebut sebenarnya dapat diproses dengan cepat. Kita perlu memperbaikinya, tetapi pertama-tama kita akan melihat masalahnya secara langsung.

<!-- Old headings. Do not remove or links may break. -->

<a id="simulating-a-slow-request-in-the-current-server-implementation"></a>

### Mensimulasikan Permintaan yang Lambat

Kita akan melihat bagaimana permintaan yang diproses dengan lambat dapat memengaruhi permintaan lain yang dibuat ke implementasi server kita saat ini. Daftar Kode 21-10 mengimplementasikan penanganan permintaan ke _/sleep_ dengan respons lambat simulasi yang akan membuat server tidur selama lima detik sebelum merespons.

<figure class="listing" id="listing-21-10">
<span class="file-name">Nama file: src/main.rs</span>


```rust,no_run
{{#rustdoc_include ../listings/ch21-web-server/listing-21-10/src/main.rs:here}}
```


<figcaption>Kode 21-10: Mensimulasikan permintaan lambat dengan tidur selama lima detik</figcaption>
</figure>

Kita beralih dari `if` ke `match` sekarang karena kita memiliki tiga kasus. Kita perlu mencocokkan secara eksplisit sebuah slice dari `request_line` untuk mencocokkan pola dengan nilai literal string; `match` tidak melakukan referensi dan dereferensi otomatis seperti yang dilakukan method kesetaraan.

Cabang pertama sama dengan blok `if` dari Daftar Kode 21-9. Cabang kedua mencocokkan permintaan ke _/sleep_. Ketika permintaan tersebut diterima, server akan tidur selama lima detik sebelum menampilkan halaman HTML yang sukses. Cabang ketiga sama dengan blok `else` dari Daftar Kode 21-9.

Kamu bisa melihat betapa sederhananya server kita: pustaka sungguhan akan menangani pengenalan beberapa permintaan dengan cara yang jauh lebih ringkas!

Jalankan server menggunakan `cargo run`. Lalu, buka dua jendela browser: satu untuk _http://127.0.0.1:7878_ dan yang lain untuk _http://127.0.0.1:7878/sleep_. Jika kamu memasukkan URI _/_ beberapa kali seperti sebelumnya, kamu akan melihatnya merespons dengan cepat. Tetapi jika kamu memasukkan _/sleep_ lalu memuat _/_, kamu akan melihat bahwa _/_ menunggu sampai `sleep` selesai tidur selama lima detik penuh sebelum dimuat.

Ada beberapa teknik yang bisa kita gunakan untuk menghindari permintaan yang menumpuk di belakang permintaan yang lambat, termasuk menggunakan async seperti yang kita lakukan di Bab 17; yang akan kita implementasikan adalah thread pool.

### Meningkatkan Throughput dengan Thread Pool

_Thread pool_ adalah sekelompok thread yang dibuat dan siap menunggu untuk menangani sebuah tugas. Ketika program menerima tugas baru, ia menugaskan salah satu thread di dalam pool ke tugas tersebut, dan thread itu yang akan memproses tugasnya. Thread-thread lain di dalam pool tersedia untuk menangani tugas lain yang masuk selama thread pertama sedang memproses. Ketika thread pertama selesai memproses tugasnya, ia dikembalikan ke pool thread yang menganggur, siap untuk menangani tugas baru. Thread pool memungkinkanmu memproses koneksi secara konkuren, sehingga meningkatkan throughput server-mu.

Kita akan membatasi jumlah thread di dalam pool menjadi angka kecil untuk melindungi kita dari serangan DoS; jika program kita membuat thread baru untuk setiap permintaan yang masuk, seseorang yang membuat 10 juta permintaan ke server kita dapat membuat kekacauan dengan menghabiskan semua sumber daya server kita dan membuat pemrosesan permintaan terhenti total.

Alih-alih membuat thread tanpa batas, kita akan memiliki sejumlah thread tetap yang menunggu di dalam pool. Permintaan yang masuk dikirim ke pool untuk diproses. Pool akan memelihara antrean permintaan yang masuk. Setiap thread di dalam pool akan mengambil satu permintaan dari antrean ini, menangani permintaan tersebut, lalu meminta permintaan lain dari antrean. Dengan desain ini, kita dapat memproses hingga _`N`_ permintaan secara konkuren, di mana _`N`_ adalah jumlah thread. Jika setiap thread sedang merespons permintaan yang berjalan lama, permintaan berikutnya tetap dapat menumpuk di antrean, tetapi kita telah meningkatkan jumlah permintaan yang berjalan lama yang dapat kita tangani sebelum mencapai titik tersebut.

Teknik ini hanyalah salah satu dari banyak cara untuk meningkatkan throughput web server. Opsi lain yang bisa kamu jelajahi adalah model fork/join, model I/O async single-threaded, dan model I/O async multithreaded. Jika kamu tertarik dengan topik ini, kamu bisa membaca lebih lanjut tentang solusi lain dan mencoba mengimplementasikannya; dengan bahasa tingkat rendah seperti Rust, semua opsi ini memungkinkan.

Sebelum kita mulai mengimplementasikan thread pool, mari kita bicarakan seperti apa seharusnya penggunaan pool itu. Ketika kamu mencoba mendesain kode, menulis antarmuka dari sisi client terlebih dahulu dapat membantu memandu desainmu. Tulis API kode sehingga terstruktur sesuai cara yang ingin kamu panggil; lalu, implementasikan fungsionalitas di dalam struktur tersebut, alih-alih mengimplementasikan fungsionalitasnya dulu lalu mendesain API publiknya.

Mirip dengan bagaimana kita menggunakan pengembangan berbasis tes (*test-driven development*) dalam proyek di Bab 12, di sini kita akan menggunakan pengembangan berbasis kompilator (*compiler-driven development*). Kita akan menulis kode yang memanggil fungsi-fungsi yang kita inginkan, lalu kita akan melihat error dari kompilator untuk menentukan apa yang harus kita ubah selanjutnya agar kode berfungsi. Namun sebelum itu, kita akan mengeksplorasi teknik yang tidak akan kita gunakan sebagai titik awal.

<!-- Old headings. Do not remove or links may break. -->

<a id="code-structure-if-we-could-spawn-a-thread-for-each-request"></a>

#### Membuat Thread untuk Setiap Permintaan

Pertama, mari kita eksplorasi seperti apa kode kita jika ia membuat thread baru untuk setiap koneksi. Seperti yang sudah disebutkan sebelumnya, ini bukan rencana akhir kita karena masalah dengan kemungkinan membuat thread dalam jumlah tak terbatas, tetapi ini adalah titik awal untuk mendapatkan server multithreaded yang berfungsi terlebih dahulu. Kemudian, kita akan menambahkan thread pool sebagai perbaikan, dan membandingkan kedua solusi tersebut akan lebih mudah.

Daftar Kode 21-11 menunjukkan perubahan yang perlu dibuat pada `main` untuk membuat thread baru guna menangani setiap stream di dalam loop `for`.

<figure class="listing" id="listing-21-11">
<span class="file-name">Nama file: src/main.rs</span>


```rust,no_run
{{#rustdoc_include ../listings/ch21-web-server/listing-21-11/src/main.rs:here}}
```


<figcaption>Kode 21-11: Membuat thread baru untuk setiap stream</figcaption>
</figure>

Seperti yang kamu pelajari di Bab 16, `thread::spawn` akan membuat thread baru lalu menjalankan kode di dalam closure pada thread baru tersebut. Jika kamu menjalankan kode ini dan memuat _/sleep_ di browser, lalu _/_ di dua tab browser lainnya, kamu memang akan melihat bahwa permintaan ke _/_ tidak perlu menunggu _/sleep_ selesai. Namun, seperti yang sudah kita sebutkan, ini pada akhirnya akan membebani sistem karena kita membuat thread baru tanpa batas.

Kamu mungkin juga ingat dari Bab 17 bahwa ini adalah jenis situasi di mana async dan await benar-benar unggul! Ingatlah hal itu ketika kita membangun thread pool dan pikirkan bagaimana tampilannya akan berbeda atau sama dengan async.

<!-- Old headings. Do not remove or links may break. -->

<a id="creating-a-similar-interface-for-a-finite-number-of-threads"></a>

<a id="creating-a-finite-number-of-threads"></a>

#### Membuat Jumlah Thread yang Terbatas

Kita ingin thread pool kita bekerja dengan cara yang serupa dan familiar sehingga beralih dari thread ke thread pool tidak memerlukan perubahan besar pada kode yang menggunakan API kita. Daftar Kode 21-12 menunjukkan antarmuka hipotetis untuk struct `ThreadPool` yang ingin kita gunakan sebagai pengganti `thread::spawn`.

<figure class="listing" id="listing-21-12">
<span class="file-name">Nama file: src/main.rs</span>


```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch21-web-server/listing-21-12/src/main.rs:here}}
```


<figcaption>Kode 21-12: Antarmuka <code>ThreadPool</code> ideal kita</figcaption>
</figure>

Kita menggunakan `ThreadPool::new` untuk membuat thread pool baru dengan jumlah thread yang dapat dikonfigurasi, dalam kasus ini empat. Lalu, di dalam loop `for`, `pool.execute` memiliki antarmuka yang mirip dengan `thread::spawn` karena menerima closure yang harus dijalankan pool untuk setiap stream. Kita perlu mengimplementasikan `pool.execute` agar menerima closure tersebut dan memberikannya kepada sebuah thread di dalam pool untuk dijalankan. Kode ini belum akan terkompilasi, tetapi kita akan mencobanya agar kompilator dapat memandu kita tentang cara memperbaikinya.

<!-- Old headings. Do not remove or links may break. -->

<a id="building-the-threadpool-struct-using-compiler-driven-development"></a>

#### Membangun `ThreadPool` Menggunakan Pengembangan Berbasis Kompilator

Buat perubahan dari Daftar Kode 21-12 di _src/main.rs_, lalu mari kita gunakan error kompilator dari `cargo check` untuk memandu pengembangan kita. Berikut adalah error pertama yang kita dapatkan:

```console
{{#include ../listings/ch21-web-server/listing-21-12/output.txt}}
```

Bagus! Error ini memberi tahu kita bahwa kita memerlukan tipe atau modul `ThreadPool`, jadi kita akan membuatnya sekarang. Implementasi `ThreadPool` kita akan independen dari jenis pekerjaan yang dilakukan web server kita. Jadi, mari kita ubah crate `hello` dari crate biner menjadi crate pustaka (*library crate*) untuk menampung implementasi `ThreadPool` kita. Setelah kita beralih ke crate pustaka, kita juga bisa menggunakan pustaka thread pool terpisah untuk pekerjaan apa pun yang ingin kita lakukan menggunakan thread pool, tidak hanya untuk melayani permintaan web.

Buat file _src/lib.rs_ yang berisi kode berikut, yang merupakan definisi paling sederhana dari struct `ThreadPool` yang bisa kita miliki untuk saat ini:

<figure class="listing">
<span class="file-name">Nama file: src/lib.rs</span>


```rust,noplayground
{{#rustdoc_include ../listings/ch21-web-server/no-listing-01-define-threadpool-struct/src/lib.rs}}
```


</figure>

Lalu, edit file _main.rs_ untuk membawa `ThreadPool` ke dalam scope dari crate pustaka dengan menambahkan kode berikut di bagian atas _src/main.rs_:

<figure class="listing">
<span class="file-name">Nama file: src/main.rs</span>


```rust,ignore
{{#rustdoc_include ../listings/ch21-web-server/no-listing-01-define-threadpool-struct/src/main.rs:here}}
```


</figure>

Kode ini masih belum akan berfungsi, tetapi mari kita periksa lagi untuk mendapatkan error berikutnya yang perlu kita atasi:

```console
{{#include ../listings/ch21-web-server/no-listing-01-define-threadpool-struct/output.txt}}
```

Error ini menunjukkan bahwa selanjutnya kita perlu membuat fungsi terkait (*associated function*) bernama `new` untuk `ThreadPool`. Kita juga tahu bahwa `new` perlu memiliki satu parameter yang dapat menerima `4` sebagai argumen dan harus mengembalikan instance `ThreadPool`. Mari kita implementasikan fungsi `new` paling sederhana yang memiliki karakteristik tersebut:

<figure class="listing">
<span class="file-name">Nama file: src/lib.rs</span>


```rust,noplayground
{{#rustdoc_include ../listings/ch21-web-server/no-listing-02-impl-threadpool-new/src/lib.rs}}
```


</figure>

Kita memilih `usize` sebagai tipe parameter `size` karena kita tahu bahwa jumlah thread yang negatif tidak masuk akal. Kita juga tahu bahwa `4` ini akan kita gunakan sebagai jumlah elemen dalam koleksi thread, dan itulah fungsi dari tipe `usize`, seperti yang dibahas di bagian [“Tipe Integer”][integer-types]<!-- ignore --> di Bab 3.

Mari kita periksa kode ini lagi:

```console
{{#include ../listings/ch21-web-server/no-listing-02-impl-threadpool-new/output.txt}}
```

Sekarang error muncul karena kita tidak memiliki method `execute` pada `ThreadPool`. Ingat dari bagian [“Membuat Jumlah Thread yang Terbatas”](#creating-a-finite-number-of-threads)<!-- ignore --> bahwa kita memutuskan thread pool kita harus memiliki antarmuka yang mirip dengan `thread::spawn`. Selain itu, kita akan mengimplementasikan fungsi `execute` sehingga ia menerima closure yang diberikan kepadanya dan memberikannya kepada thread yang menganggur di dalam pool untuk dijalankan.

Kita akan mendefinisikan method `execute` pada `ThreadPool` agar menerima closure sebagai parameter. Ingat dari bagian [“Memindahkan Nilai yang Ditangkap Keluar dari Closure”][moving-out-of-closures]<!-- ignore --> di Bab 13 bahwa kita dapat menerima closure sebagai parameter dengan tiga trait yang berbeda: `Fn`, `FnMut`, dan `FnOnce`. Kita perlu memutuskan jenis closure mana yang akan digunakan di sini. Kita tahu bahwa kita akhirnya akan melakukan sesuatu yang mirip dengan implementasi `thread::spawn` di pustaka standar, jadi kita bisa melihat batasan apa yang dimiliki tanda tangan `thread::spawn` pada parameternya. Dokumentasinya menunjukkan hal berikut:

```rust,ignore
pub fn spawn<F, T>(f: F) -> JoinHandle<T>
    where
        F: FnOnce() -> T,
        F: Send + 'static,
        T: Send + 'static,
```

Parameter tipe `F` adalah yang menjadi perhatian kita di sini; parameter tipe `T` terkait dengan nilai kembalian, dan kita tidak memperhatikannya. Kita dapat melihat bahwa `spawn` menggunakan `FnOnce` sebagai batasan trait pada `F`. Ini kemungkinan besar juga yang kita inginkan, karena pada akhirnya kita akan meneruskan argumen yang kita terima di `execute` ke `spawn`. Kita bisa lebih yakin bahwa `FnOnce` adalah trait yang ingin kita gunakan karena thread yang menjalankan sebuah permintaan hanya akan mengeksekusi closure permintaan tersebut satu kali, yang sesuai dengan `Once` dalam `FnOnce`.

Parameter tipe `F` juga memiliki batasan trait `Send` dan batasan lifetime `'static`, yang berguna dalam situasi kita: kita memerlukan `Send` untuk memindahkan closure dari satu thread ke thread lain dan `'static` karena kita tidak tahu berapa lama thread akan menyelesaikan eksekusinya. Mari kita buat method `execute` pada `ThreadPool` yang akan menerima parameter generic bertipe `F` dengan batasan-batasan ini:

<figure class="listing">
<span class="file-name">Nama file: src/lib.rs</span>


```rust,noplayground
{{#rustdoc_include ../listings/ch21-web-server/no-listing-03-define-execute/src/lib.rs:here}}
```


</figure>

Kita tetap menggunakan `()` setelah `FnOnce` karena `FnOnce` ini merepresentasikan closure yang tidak menerima parameter dan mengembalikan tipe unit `()`. Sama seperti definisi fungsi, tipe kembalian dapat dihilangkan dari tanda tangan, tetapi bahkan jika tidak ada parameter, kita tetap memerlukan tanda kurung.

Sekali lagi, ini adalah implementasi paling sederhana dari method `execute`: ia tidak melakukan apa-apa, tetapi kita hanya mencoba membuat kode kita terkompilasi. Mari kita periksa lagi:

```console
{{#include ../listings/ch21-web-server/no-listing-03-define-execute/output.txt}}
```

Kode ini terkompilasi! Tetapi perhatikan bahwa jika kamu mencoba `cargo run` dan membuat permintaan di browser, kamu akan melihat error di browser seperti yang kita lihat di awal bab. Pustaka kita belum benar-benar memanggil closure yang diteruskan ke `execute`!

> Catatan: Sebuah ungkapan yang mungkin kamu dengar tentang bahasa dengan kompilator yang ketat, seperti Haskell dan Rust, adalah “Kalau kodenya terkompilasi, berarti berfungsi.” Namun, ungkapan ini tidak selalu benar. Proyek kita terkompilasi, tetapi sama sekali tidak melakukan apa-apa! Jika kita sedang membangun proyek nyata dan lengkap, ini adalah waktu yang tepat untuk mulai menulis unit test untuk memeriksa bahwa kode tidak hanya terkompilasi, tetapi juga memiliki perilaku yang kita inginkan.

Pertimbangkan: Apa yang akan berbeda di sini jika kita akan mengeksekusi sebuah future alih-alih sebuah closure?

#### Memvalidasi Jumlah Thread di `new`

Kita belum melakukan apa pun dengan parameter `new` dan `execute`. Mari kita implementasikan badan fungsi-fungsi ini dengan perilaku yang kita inginkan. Untuk memulai, mari kita pikirkan tentang `new`. Sebelumnya kita memilih tipe unsigned untuk parameter `size` karena thread pool dengan jumlah thread negatif tidak masuk akal. Namun, thread pool dengan nol thread juga tidak masuk akal, padahal nol adalah `usize` yang sepenuhnya valid. Kita akan menambahkan kode untuk memeriksa bahwa `size` lebih besar dari nol sebelum kita mengembalikan instance `ThreadPool`, dan kita akan membuat program panic jika menerima nol dengan menggunakan makro `assert!`, seperti yang ditunjukkan pada Daftar Kode 21-13.

<figure class="listing" id="listing-21-13">
<span class="file-name">Nama file: src/lib.rs</span>


```rust,noplayground
{{#rustdoc_include ../listings/ch21-web-server/listing-21-13/src/lib.rs:here}}
```


<figcaption>Kode 21-13: Mengimplementasikan <code>ThreadPool::new</code> agar panic jika <code>size</code> bernilai nol</figcaption>
</figure>

Kita juga telah menambahkan beberapa dokumentasi untuk `ThreadPool` dengan komentar dokumentasi. Perhatikan bahwa kita mengikuti praktik dokumentasi yang baik dengan menambahkan bagian yang menyebutkan situasi di mana fungsi kita dapat panic, seperti yang dibahas di Bab 14. Coba jalankan `cargo doc --open` dan klik struct `ThreadPool` untuk melihat seperti apa dokumentasi yang dihasilkan untuk `new`!

Alih-alih menambahkan makro `assert!` seperti yang sudah kita lakukan di sini, kita bisa mengubah `new` menjadi `build` dan mengembalikan `Result` seperti yang kita lakukan dengan `Config::build` dalam proyek I/O di Daftar Kode 12-9. Tetapi kita sudah memutuskan bahwa dalam kasus ini, mencoba membuat thread pool tanpa thread apa pun seharusnya menjadi error yang tidak dapat dipulihkan. Jika kamu merasa ambisius, coba tulis fungsi bernama `build` dengan tanda tangan berikut untuk dibandingkan dengan fungsi `new`:

```rust,ignore
pub fn build(size: usize) -> Result<ThreadPool, PoolCreationError> {
```

#### Membuat Ruang untuk Menyimpan Thread

Sekarang setelah kita memiliki cara untuk memastikan jumlah thread yang valid untuk disimpan di dalam pool, kita dapat membuat thread-thread tersebut dan menyimpannya di dalam struct `ThreadPool` sebelum mengembalikan struct-nya. Tetapi bagaimana kita “menyimpan” sebuah thread? Mari kita lihat sekali lagi tanda tangan `thread::spawn`:

```rust,ignore
pub fn spawn<F, T>(f: F) -> JoinHandle<T>
    where
        F: FnOnce() -> T,
        F: Send + 'static,
        T: Send + 'static,
```

Fungsi `spawn` mengembalikan `JoinHandle<T>`, di mana `T` adalah tipe yang dikembalikan oleh closure. Mari kita coba menggunakan `JoinHandle` juga dan lihat apa yang terjadi. Dalam kasus kita, closure yang kita kirim ke thread pool akan menangani koneksi dan tidak mengembalikan apa pun, jadi `T` akan berupa tipe unit `()`.

Kode di Daftar Kode 21-14 akan terkompilasi, tetapi belum membuat thread apa pun. Kita telah mengubah definisi `ThreadPool` untuk menampung sebuah vector berisi instance `thread::JoinHandle<()>`, menginisialisasi vector dengan kapasitas `size`, menyiapkan loop `for` yang akan menjalankan beberapa kode untuk membuat thread, dan mengembalikan instance `ThreadPool` yang berisi thread-thread tersebut.

<figure class="listing" id="listing-21-14">
<span class="file-name">Nama file: src/lib.rs</span>


```rust,ignore,not_desired_behavior
{{#rustdoc_include ../listings/ch21-web-server/listing-21-14/src/lib.rs:here}}
```


<figcaption>Kode 21-14: Membuat vector untuk <code>ThreadPool</code> agar menampung thread-thread</figcaption>
</figure>

Kita telah membawa `std::thread` ke dalam scope di crate pustaka karena kita menggunakan `thread::JoinHandle` sebagai tipe item dalam vector di `ThreadPool`.

Setelah menerima ukuran yang valid, `ThreadPool` kita membuat vector baru yang dapat menampung `size` item. Fungsi `with_capacity` melakukan tugas yang sama dengan `Vec::new` tetapi dengan perbedaan penting: ia mengalokasikan ruang di muka di dalam vector. Karena kita tahu kita perlu menyimpan `size` elemen di dalam vector, melakukan alokasi di awal ini sedikit lebih efisien daripada menggunakan `Vec::new`, yang mengubah ukurannya sendiri setiap kali elemen dimasukkan.

Ketika kamu menjalankan `cargo check` lagi, seharusnya berhasil.

<!-- Old headings. Do not remove or links may break. -->
<a id ="a-worker-struct-responsible-for-sending-code-from-the-threadpool-to-a-thread"></a>

#### Mengirim Kode dari `ThreadPool` ke Thread

Kita meninggalkan komentar di dalam loop `for` pada Daftar Kode 21-14 mengenai pembuatan thread. Di sini, kita akan melihat bagaimana kita benar-benar membuat thread. Pustaka standar menyediakan `thread::spawn` sebagai cara untuk membuat thread, dan `thread::spawn` mengharapkan untuk menerima kode yang harus dijalankan thread segera setelah thread itu dibuat. Namun, dalam kasus kita, kita ingin membuat thread dan membuat mereka _menunggu_ kode yang akan kita kirim nanti. Implementasi thread di pustaka standar tidak menyertakan cara untuk melakukan itu; kita harus mengimplementasikannya secara manual.

Kita akan mengimplementasikan perilaku ini dengan memperkenalkan struktur data baru di antara `ThreadPool` dan thread-thread yang akan mengelola perilaku baru ini. Kita akan menamai struktur data ini _Worker_, yang merupakan istilah umum dalam implementasi pooling. `Worker` mengambil kode yang perlu dijalankan dan menjalankannya di dalam thread-nya.

Bayangkan orang-orang yang bekerja di dapur sebuah restoran: para pekerja menunggu sampai pesanan datang dari pelanggan, lalu mereka bertanggung jawab untuk mengambil pesanan tersebut dan menyiapkannya.

Alih-alih menyimpan vector berisi instance `JoinHandle<()>` di dalam thread pool, kita akan menyimpan instance struct `Worker`. Setiap `Worker` akan menyimpan satu instance `JoinHandle<()>`. Kemudian, kita akan mengimplementasikan method pada `Worker` yang akan mengambil closure kode yang harus dijalankan dan mengirimkannya ke thread yang sudah berjalan untuk dieksekusi. Kita juga akan memberi setiap `Worker` sebuah `id` agar kita dapat membedakan antara instance `Worker` yang berbeda di dalam pool ketika melakukan logging atau debugging.

Berikut adalah proses baru yang akan terjadi ketika kita membuat `ThreadPool`. Kita akan mengimplementasikan kode yang mengirim closure ke thread setelah kita menyiapkan `Worker` dengan cara ini:

1. Definisikan struct `Worker` yang menyimpan `id` dan sebuah `JoinHandle<()>`.
2. Ubah `ThreadPool` agar menyimpan vector berisi instance `Worker`.
3. Definisikan fungsi `Worker::new` yang menerima nomor `id` dan mengembalikan instance `Worker` yang menyimpan `id` dan sebuah thread yang dibuat dengan closure kosong.
4. Di `ThreadPool::new`, gunakan penghitung loop `for` untuk menghasilkan `id`, membuat `Worker` baru dengan `id` tersebut, dan menyimpan `Worker` di dalam vector.

Jika kamu siap menghadapi tantangan, coba implementasikan perubahan-perubahan ini sendiri sebelum melihat kode di Daftar Kode 21-15.

Siap? Berikut adalah Daftar Kode 21-15 dengan satu cara untuk melakukan modifikasi di atas.

<figure class="listing" id="listing-21-15">
<span class="file-name">Nama file: src/lib.rs</span>


```rust,noplayground
{{#rustdoc_include ../listings/ch21-web-server/listing-21-15/src/lib.rs:here}}
```


<figcaption>Kode 21-15: Memodifikasi <code>ThreadPool</code> agar menyimpan instance <code>Worker</code> alih-alih menyimpan thread secara langsung</figcaption>
</figure>

Kita telah mengubah nama field pada `ThreadPool` dari `threads` menjadi `workers` karena sekarang field tersebut menyimpan instance `Worker` alih-alih instance `JoinHandle<()>`. Kita menggunakan penghitung di loop `for` sebagai argumen untuk `Worker::new`, dan kita menyimpan setiap `Worker` baru di dalam vector bernama `workers`.

Kode eksternal (seperti server kita di _src/main.rs_) tidak perlu mengetahui detail implementasi tentang penggunaan struct `Worker` di dalam `ThreadPool`, sehingga kita membuat struct `Worker` dan fungsi `new`-nya menjadi private. Fungsi `Worker::new` menggunakan `id` yang kita berikan dan menyimpan instance `JoinHandle<()>` yang dibuat dengan men-spawn thread baru menggunakan closure kosong.

> Catatan: Jika sistem operasi tidak dapat membuat thread karena sumber daya sistem tidak cukup, `thread::spawn` akan panic. Hal itu akan membuat seluruh server kita panic, meskipun pembuatan beberapa thread mungkin berhasil. Demi kesederhanaan, perilaku ini tidak masalah, tetapi dalam implementasi thread pool untuk produksi, kamu mungkin ingin menggunakan [`std::thread::Builder`][builder]<!-- ignore --> dan method [`spawn`][builder-spawn]<!-- ignore --> miliknya yang mengembalikan `Result` sebagai gantinya.

Kode ini akan terkompilasi dan akan menyimpan jumlah instance `Worker` yang kita tentukan sebagai argumen untuk `ThreadPool::new`. Tetapi kita _masih_ belum memproses closure yang kita terima di `execute`. Mari kita lihat bagaimana melakukannya selanjutnya.

#### Mengirim Permintaan ke Thread Melalui Channel

Masalah berikutnya yang akan kita atasi adalah bahwa closure yang diberikan ke `thread::spawn` sama sekali tidak melakukan apa pun. Saat ini, kita mendapatkan closure yang ingin kita jalankan di dalam method `execute`. Tetapi kita perlu memberikan `thread::spawn` sebuah closure untuk dijalankan ketika kita membuat setiap `Worker` selama pembuatan `ThreadPool`.

Kita ingin struct `Worker` yang baru saja kita buat mengambil kode yang akan dijalankan dari sebuah antrean yang dimiliki oleh `ThreadPool`, lalu mengirim kode tersebut ke thread-nya untuk dijalankan.

Channel yang sudah kita pelajari di Bab 16—cara sederhana untuk berkomunikasi antara dua thread—sangat cocok untuk kasus penggunaan ini. Kita akan menggunakan channel sebagai antrean job, dan `execute` akan mengirim job dari `ThreadPool` ke instance `Worker`, yang kemudian akan mengirim job tersebut ke thread-nya. Berikut rencananya:

1. `ThreadPool` akan membuat channel dan menyimpan sender-nya.
2. Setiap `Worker` akan menyimpan receiver-nya.
3. Kita akan membuat struct `Job` baru yang akan menyimpan closure yang ingin kita kirim melalui channel.
4. Method `execute` akan mengirim job yang ingin dieksekusi melalui sender.
5. Di dalam thread-nya, `Worker` akan melakukan loop pada receiver-nya dan mengeksekusi closure dari setiap job yang diterimanya.

Mari kita mulai dengan membuat channel di `ThreadPool::new` dan menyimpan sender di dalam instance `ThreadPool`, seperti yang ditunjukkan pada Daftar Kode 21-16. Struct `Job` belum menyimpan apa pun untuk saat ini tetapi akan menjadi tipe item yang kita kirim melalui channel.

<figure class="listing" id="listing-21-16">
<span class="file-name">Nama file: src/lib.rs</span>


```rust,noplayground
{{#rustdoc_include ../listings/ch21-web-server/listing-21-16/src/lib.rs:here}}
```


<figcaption>Kode 21-16: Memodifikasi <code>ThreadPool</code> agar menyimpan sender dari channel yang mengirimkan instance <code>Job</code></figcaption>
</figure>

Di `ThreadPool::new`, kita membuat channel baru dan membuat pool menyimpan sender-nya. Ini akan berhasil terkompilasi.

Mari kita coba meneruskan receiver dari channel ke setiap `Worker` saat thread pool membuat channel tersebut. Kita tahu kita ingin menggunakan receiver di dalam thread yang di-spawn oleh instance `Worker`, sehingga kita akan mereferensikan parameter `receiver` di dalam closure. Kode di Daftar Kode 21-17 belum akan terkompilasi dengan sempurna.

<figure class="listing" id="listing-21-17">
<span class="file-name">Nama file: src/lib.rs</span>


```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch21-web-server/listing-21-17/src/lib.rs:here}}
```


<figcaption>Kode 21-17: Meneruskan receiver ke setiap <code>Worker</code></figcaption>
</figure>

Kita telah membuat beberapa perubahan kecil dan sederhana: kita meneruskan receiver ke `Worker::new`, lalu kita menggunakannya di dalam closure.

Ketika kita mencoba memeriksa kode ini, kita mendapatkan error ini:

```console
{{#include ../listings/ch21-web-server/listing-21-17/output.txt}}
```

Kode tersebut mencoba meneruskan `receiver` ke beberapa instance `Worker`. Ini tidak akan berhasil, seperti yang kamu ingat dari Bab 16: implementasi channel yang disediakan Rust adalah banyak _producer_, satu _consumer_. Ini berarti kita tidak bisa begitu saja meng-clone ujung konsumsi dari channel untuk memperbaiki kode ini. Kita juga tidak ingin mengirim pesan beberapa kali ke beberapa konsumen; kita menginginkan satu daftar pesan dengan beberapa instance `Worker` sedemikian rupa sehingga setiap pesan diproses satu kali.

Selain itu, mengambil job dari antrean channel melibatkan mutasi `receiver`, sehingga thread membutuhkan cara yang aman untuk berbagi dan memodifikasi `receiver`; jika tidak, kita mungkin mengalami race condition (seperti yang dibahas di Bab 16).

Ingat smart pointer thread-safe yang dibahas di Bab 16: untuk berbagi kepemilikan di antara beberapa thread dan membiarkan thread-thread tersebut memutasi nilainya, kita perlu menggunakan `Arc<Mutex<T>>`. Tipe `Arc` akan membiarkan beberapa instance `Worker` memiliki receiver, dan `Mutex` akan memastikan bahwa hanya satu `Worker` yang mendapatkan job dari receiver pada satu waktu. Daftar Kode 21-18 menunjukkan perubahan yang perlu kita buat.

<figure class="listing" id="listing-21-18">
<span class="file-name">Nama file: src/lib.rs</span>


```rust,noplayground
{{#rustdoc_include ../listings/ch21-web-server/listing-21-18/src/lib.rs:here}}
```


<figcaption>Kode 21-18: Berbagi receiver di antara instance <code>Worker</code> menggunakan <code>Arc</code> dan <code>Mutex</code></figcaption>
</figure>

Di `ThreadPool::new`, kita menempatkan receiver di dalam `Arc` dan `Mutex`. Untuk setiap `Worker` baru, kita meng-clone `Arc` untuk menambah jumlah referensi sehingga instance `Worker` dapat berbagi kepemilikan atas receiver.

Dengan perubahan ini, kode terkompilasi! Kita semakin dekat!

#### Mengimplementasikan Method `execute`

Akhirnya, mari kita implementasikan method `execute` pada `ThreadPool`. Kita juga akan mengubah `Job` dari struct menjadi alias tipe untuk trait object yang menyimpan tipe closure yang diterima `execute`. Seperti yang sudah dibahas di bagian [“Type Synonym dan Type Alias”][type-aliases]<!-- ignore --> di Bab 20, alias tipe memungkinkan kita membuat tipe yang panjang menjadi lebih pendek agar lebih mudah digunakan. Perhatikan Daftar Kode 21-19.

<figure class="listing" id="listing-21-19">
<span class="file-name">Nama file: src/lib.rs</span>


```rust,noplayground
{{#rustdoc_include ../listings/ch21-web-server/listing-21-19/src/lib.rs:here}}
```


<figcaption>Kode 21-19: Membuat alias tipe <code>Job</code> untuk <code>Box</code> yang menyimpan setiap closure lalu mengirim job melalui channel</figcaption>
</figure>

Setelah membuat instance `Job` baru menggunakan closure yang kita terima di `execute`, kita mengirim job tersebut melalui ujung pengirim channel. Kita memanggil `unwrap` pada `send` untuk kasus ketika pengiriman gagal. Ini bisa terjadi misalnya jika kita menghentikan semua thread kita dari eksekusi, yang berarti ujung penerima sudah berhenti menerima pesan baru. Saat ini, kita belum bisa menghentikan thread kita dari eksekusi: thread kita terus berjalan selama pool masih ada. Alasan kita menggunakan `unwrap` adalah karena kita tahu kasus kegagalan tidak akan terjadi, tetapi kompilator tidak mengetahui hal itu.

Tetapi kita belum sepenuhnya selesai! Di dalam `Worker`, closure kita yang diteruskan ke `thread::spawn` masih hanya _mereferensikan_ ujung penerima channel. Sebagai gantinya, kita memerlukan closure yang berputar selamanya, meminta job dari ujung penerima channel, dan menjalankan job tersebut ketika menerimanya. Mari kita buat perubahan yang ditunjukkan pada Daftar Kode 21-20 pada `Worker::new`.

<figure class="listing" id="listing-21-20">
<span class="file-name">Nama file: src/lib.rs</span>


```rust,noplayground
{{#rustdoc_include ../listings/ch21-web-server/listing-21-20/src/lib.rs:here}}
```


<figcaption>Kode 21-20: Menerima dan mengeksekusi job di dalam thread instance <code>Worker</code></figcaption>
</figure>

Di sini, pertama kita memanggil `lock` pada `receiver` untuk memperoleh mutex, lalu kita memanggil `unwrap` untuk panic pada error apa pun. Memperoleh lock bisa gagal jika mutex berada dalam keadaan _poisoned_, yang dapat terjadi jika thread lain panic saat memegang lock alih-alih melepaskannya. Dalam situasi ini, memanggil `unwrap` agar thread ini ikut panic adalah tindakan yang tepat. Silakan ubah `unwrap` ini menjadi `expect` dengan pesan error yang bermakna bagimu.

Jika kita mendapatkan lock pada mutex, kita memanggil `recv` untuk menerima `Job` dari channel. `unwrap` terakhir juga menangani error apa pun di sini, yang mungkin terjadi jika thread yang memegang sender sudah berhenti, mirip dengan cara method `send` mengembalikan `Err` jika receiver berhenti.

Pemanggilan `recv` bersifat memblokir, sehingga jika belum ada job, thread saat ini akan menunggu sampai sebuah job tersedia. `Mutex<T>` memastikan bahwa hanya satu thread `Worker` pada satu waktu yang mencoba meminta job.

Thread pool kita sekarang sudah dalam kondisi berfungsi! Jalankan `cargo run` dan buat beberapa permintaan:

<!-- manual-regeneration
cd listings/ch21-web-server/listing-21-20
cargo run
make some requests to 127.0.0.1:7878
Can't automate because the output depends on making requests
-->

```console
$ cargo run
   Compiling hello v0.1.0 (file:///projects/hello)
warning: field `workers` is never read
 --> src/lib.rs:7:5
  |
6 | pub struct ThreadPool {
  |            ---------- field in this struct
7 |     workers: Vec<Worker>,
  |     ^^^^^^^
  |
  = note: `#[warn(dead_code)]` on by default

warning: fields `id` and `thread` are never read
  --> src/lib.rs:48:5
   |
47 | struct Worker {
   |        ------ fields in this struct
48 |     id: usize,
   |     ^^
49 |     thread: thread::JoinHandle<()>,
   |     ^^^^^^

warning: `hello` (lib) generated 2 warnings
    Finished `dev` profile [unoptimized + debuginfo] target(s) in 4.91s
     Running `target/debug/hello`
Worker 0 got a job; executing.
Worker 2 got a job; executing.
Worker 1 got a job; executing.
Worker 3 got a job; executing.
Worker 0 got a job; executing.
Worker 2 got a job; executing.
Worker 1 got a job; executing.
Worker 3 got a job; executing.
Worker 0 got a job; executing.
Worker 2 got a job; executing.
```

Berhasil! Sekarang kita memiliki thread pool yang mengeksekusi koneksi secara asinkron. Tidak pernah ada lebih dari empat thread yang dibuat, sehingga sistem kita tidak akan kewalahan jika server menerima banyak permintaan. Jika kita membuat permintaan ke _/sleep_, server akan dapat melayani permintaan lain dengan membiarkan thread lain menjalankannya.

> Catatan: Jika kamu membuka _/sleep_ di beberapa jendela browser secara bersamaan, mereka mungkin dimuat satu per satu dengan interval lima detik. Beberapa browser web mengeksekusi beberapa instance dari permintaan yang sama secara berurutan karena alasan caching. Batasan ini tidak disebabkan oleh web server kita.

Ini adalah waktu yang baik untuk berhenti sejenak dan mempertimbangkan bagaimana kode di Daftar Kode 21-18, 21-19, dan 21-20 akan berbeda jika kita menggunakan future alih-alih closure untuk pekerjaan yang akan dilakukan. Tipe apa yang akan berubah? Bagaimana tanda tangan method akan berbeda, jika memang berbeda? Bagian kode mana yang akan tetap sama?

Setelah mempelajari loop `while let` di Bab 17 dan Bab 19, kamu mungkin bertanya-tanya mengapa kita tidak menulis kode thread `Worker` seperti yang ditunjukkan pada Daftar Kode 21-21.

<figure class="listing" id="listing-21-21">
<span class="file-name">Nama file: src/lib.rs</span>


```rust,ignore,not_desired_behavior
{{#rustdoc_include ../listings/ch21-web-server/listing-21-21/src/lib.rs:here}}
```


<figcaption>Kode 21-21: Implementasi alternatif dari <code>Worker::new</code> menggunakan <code>while let</code></figcaption>
</figure>

Kode ini terkompilasi dan berjalan, tetapi tidak menghasilkan perilaku thread yang diinginkan: permintaan yang lambat tetap akan menyebabkan permintaan lain menunggu untuk diproses. Alasannya agak halus: struct `Mutex` tidak memiliki method `unlock` publik karena kepemilikan lock didasarkan pada lifetime dari `MutexGuard<T>` di dalam `LockResult<MutexGuard<T>>` yang dikembalikan oleh method `lock`. Pada waktu kompilasi, borrow checker kemudian dapat menerapkan aturan bahwa sebuah resource yang dijaga oleh `Mutex` tidak dapat diakses kecuali kita memegang lock. Namun, implementasi ini juga dapat menghasilkan lock yang dipegang lebih lama dari yang dimaksudkan jika kita tidak memperhatikan lifetime dari `MutexGuard<T>`.

Kode di Daftar Kode 21-20 yang menggunakan `let job = receiver.lock().unwrap().recv().unwrap();` berfungsi karena dengan `let`, nilai sementara yang digunakan dalam ekspresi di sisi kanan tanda sama dengan akan langsung di-drop ketika pernyataan `let` berakhir. Namun, `while let` (dan `if let` serta `match`) tidak men-drop nilai sementara sampai akhir blok yang terkait. Dalam Daftar Kode 21-21, lock tetap dipegang selama pemanggilan `job()`, yang berarti instance `Worker` lain tidak dapat menerima job.

[type-aliases]: ch20-03-advanced-types.html#type-synonyms-and-type-aliases
[integer-types]: ch03-02-data-types.html#integer-types
[moving-out-of-closures]: ch13-01-closures.html#moving-captured-values-out-of-closures
[builder]: ../std/thread/struct.Builder.html
[builder-spawn]: ../std/thread/struct.Builder.html#method.spawn
