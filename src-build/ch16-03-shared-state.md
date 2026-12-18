## Konkurensi Berbagi State

Pengiriman pesan adalah cara yang baik untuk menangani konkurensi, tetapi bukan satu-satunya. Metode lain adalah agar banyak *thread* mengakses data bersama yang sama. Coba pikirkan lagi bagian dari slogan dokumentasi bahasa Go ini: “Jangan berkomunikasi dengan berbagi memori.”

Seperti apa berkomunikasi dengan berbagi memori itu? Selain itu, mengapa para penggemar pengiriman pesan memperingatkan agar tidak menggunakan berbagi memori?

Dalam arti tertentu, *channel* di bahasa pemrograman apa pun mirip dengan _ownership_ tunggal karena setelah kamu mentransfer nilai melalui *channel*, kamu seharusnya tidak lagi menggunakan nilai tersebut. Konkurensi berbagi memori seperti _ownership_ majemuk: banyak *thread* dapat mengakses lokasi memori yang sama pada waktu yang sama. Seperti yang kamu lihat di Bab 15, di mana *smart pointer* membuat _ownership_ majemuk menjadi mungkin, _ownership_ majemuk dapat menambah kompleksitas karena para pemilik yang berbeda ini perlu dikelola. Sistem tipe dan aturan *ownership* Rust sangat membantu dalam memastikan pengelolaan ini benar. Sebagai contoh, mari kita lihat *mutex*, salah satu primitif konkurensi yang lebih umum untuk memori bersama.

<!-- Old headings. Do not remove or links may break. -->

<a id="using-mutexes-to-allow-access-to-data-from-one-thread-at-a-time"></a>

### Mengontrol Akses dengan Mutex

_Mutex_ adalah singkatan dari _mutual exclusion_ (eksklusi timbal balik), artinya *mutex* hanya mengizinkan satu *thread* untuk mengakses suatu data pada waktu tertentu. Untuk mengakses data di dalam *mutex*, sebuah *thread* harus terlebih dahulu memberi sinyal bahwa ia ingin mengakses dengan meminta untuk memperoleh *lock* dari *mutex* tersebut. _Lock_ adalah struktur data yang menjadi bagian dari *mutex* dan melacak siapa yang saat ini memiliki akses eksklusif ke data tersebut. Oleh karena itu, *mutex* digambarkan sebagai _menjaga_ (*guarding*) data yang dikandungnya melalui sistem *locking*.

*Mutex* memiliki reputasi sulit digunakan karena kamu harus mengingat dua aturan:

1. Kamu harus mencoba memperoleh *lock* sebelum menggunakan data.
2. Ketika kamu selesai dengan data yang dijaga oleh *mutex*, kamu harus membuka *lock* pada data tersebut agar *thread* lain dapat memperoleh *lock*-nya.

Sebagai metafora dunia nyata untuk *mutex*, bayangkan sebuah diskusi panel di konferensi dengan hanya satu mikrofon. Sebelum seorang panelis dapat berbicara, mereka harus bertanya atau memberi isyarat bahwa mereka ingin menggunakan mikrofon. Ketika mereka mendapatkan mikrofon, mereka boleh berbicara selama yang mereka mau dan kemudian menyerahkan mikrofon kepada panelis berikutnya yang meminta untuk berbicara. Jika seorang panelis lupa menyerahkan mikrofon ketika sudah selesai, tidak ada orang lain yang dapat berbicara. Jika pengelolaan mikrofon bersama itu kacau, panel tidak akan berjalan sesuai rencana!

Mengelola *mutex* bisa sangat rumit untuk dilakukan dengan benar, itulah sebabnya banyak orang antusias dengan *channel*. Namun, berkat sistem tipe dan aturan *ownership* Rust, kamu tidak bisa salah dalam mengunci dan membuka kunci.

#### API dari `Mutex<T>`

Sebagai contoh cara menggunakan *mutex*, mari kita mulai dengan menggunakan *mutex* dalam konteks satu *thread*, seperti yang ditunjukkan di Kode 16-12.

<figure class="listing" id="listing-16-12">
<span class="file-name">Nama file: src/main.rs</span>


```rust
{{#rustdoc_include ../listings/ch16-fearless-concurrency/listing-16-12/src/main.rs}}
```


<figcaption>Kode 16-12: Menjelajahi API dari Mutex&lt;T&gt; dalam konteks satu thread demi kesederhanaan</figcaption>
</figure>

Seperti banyak tipe lainnya, kita membuat `Mutex<T>` menggunakan fungsi asosiasi `new`. Untuk mengakses data di dalam *mutex*, kita menggunakan metode `lock` untuk memperoleh *lock*. Pemanggilan ini akan memblokir *thread* saat ini sehingga ia tidak dapat melakukan pekerjaan apa pun sampai tiba giliran kita untuk memegang *lock*.

Pemanggilan `lock` akan gagal jika *thread* lain yang memegang *lock* mengalami *panic*. Dalam kasus itu, tidak ada yang akan pernah bisa mendapatkan *lock*, sehingga kita memilih untuk menggunakan `unwrap` dan membuat *thread* ini *panic* jika kita berada dalam situasi tersebut.

Setelah kita memperoleh *lock*, kita dapat memperlakukan nilai kembalian, yang dalam kasus ini bernama `num`, sebagai referensi *mutable* ke data di dalamnya. Sistem tipe memastikan bahwa kita memperoleh *lock* sebelum menggunakan nilai di `m`. Tipe dari `m` adalah `Mutex<i32>`, bukan `i32`, sehingga kita _harus_ memanggil `lock` untuk dapat menggunakan nilai `i32`. Kita tidak bisa lupa; sistem tipe tidak akan membiarkan kita mengakses `i32` di dalamnya jika tidak.

Pemanggilan `lock` mengembalikan tipe yang disebut `MutexGuard`, yang dibungkus dalam `LockResult` yang kita tangani dengan pemanggilan `unwrap`. Tipe `MutexGuard` mengimplementasikan `Deref` untuk menunjuk ke data internal kita; tipe ini juga memiliki implementasi `Drop` yang membuka *lock* secara otomatis ketika `MutexGuard` keluar dari lingkup, yang terjadi di akhir lingkup dalam. Akibatnya, kita tidak berisiko lupa membuka *lock* dan memblokir *mutex* agar tidak dapat digunakan oleh *thread* lain, karena pembukaan *lock* terjadi secara otomatis.

Setelah men-*drop* *lock*, kita dapat mencetak nilai *mutex* dan melihat bahwa kita berhasil mengubah `i32` di dalamnya menjadi `6`.

<!-- Old headings. Do not remove or links may break. -->

<a id="sharing-a-mutext-between-multiple-threads"></a>

#### Akses Bersama ke `Mutex<T>`

Sekarang mari kita coba membagikan sebuah nilai di antara banyak *thread* menggunakan `Mutex<T>`. Kita akan menjalankan 10 *thread* dan meminta masing-masing untuk menambah nilai penghitung sebesar 1, sehingga penghitung bergerak dari 0 ke 10. Contoh di Kode 16-13 akan menghasilkan error kompilator, dan kita akan menggunakan error tersebut untuk mempelajari lebih lanjut tentang penggunaan `Mutex<T>` dan bagaimana Rust membantu kita menggunakannya dengan benar.

<figure class="listing" id="listing-16-13">
<span class="file-name">Nama file: src/main.rs</span>


```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch16-fearless-concurrency/listing-16-13/src/main.rs}}
```


<figcaption>Kode 16-13: Sepuluh thread, masing-masing menambah sebuah penghitung yang dijaga oleh Mutex&lt;T&gt;</figcaption>
</figure>

Kita membuat variabel `counter` untuk menampung sebuah `i32` di dalam `Mutex<T>`, seperti yang kita lakukan di Kode 16-12. Berikutnya, kita membuat 10 *thread* dengan melakukan iterasi pada sebuah *range* angka. Kita menggunakan `thread::spawn` dan memberikan semua *thread* *closure* yang sama: sebuah *closure* yang memindahkan `counter` ke dalam *thread*, memperoleh *lock* pada `Mutex<T>` dengan memanggil metode `lock`, lalu menambahkan 1 ke nilai di dalam *mutex*. Ketika sebuah *thread* selesai menjalankan *closure*-nya, `num` akan keluar dari lingkup dan membuka *lock* sehingga *thread* lain dapat memperolehnya.

Di *thread* utama, kita mengumpulkan semua *join handle*. Kemudian, seperti yang kita lakukan di Kode 16-2, kita memanggil `join` pada setiap *handle* untuk memastikan semua *thread* selesai. Pada titik itu, *thread* utama akan memperoleh *lock* dan mencetak hasil dari program ini.

Kami sudah memberi petunjuk bahwa contoh ini tidak akan dapat dikompilasi. Sekarang mari kita cari tahu mengapa!

```console
{{#include ../listings/ch16-fearless-concurrency/listing-16-13/output.txt}}
```

Pesan error menyatakan bahwa nilai `counter` telah dipindahkan pada iterasi perulangan sebelumnya. Rust memberi tahu kita bahwa kita tidak bisa memindahkan _ownership_ *lock* `counter` ke banyak *thread*. Mari kita perbaiki error kompilator dengan metode *ownership* majemuk yang sudah kita bahas di Bab 15.

#### Ownership Majemuk dengan Banyak Thread

Di Bab 15, kita memberikan sebuah nilai kepada banyak pemilik dengan menggunakan *smart pointer* `Rc<T>` untuk membuat nilai yang dihitung referensinya. Mari kita lakukan hal yang sama di sini dan lihat apa yang terjadi. Kita akan membungkus `Mutex<T>` dalam `Rc<T>` di Kode 16-14 dan men-*clone* `Rc<T>` sebelum memindahkan _ownership_ ke *thread*.

<figure class="listing" id="listing-16-14">
<span class="file-name">Nama file: src/main.rs</span>


```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch16-fearless-concurrency/listing-16-14/src/main.rs}}
```


<figcaption>Kode 16-14: Mencoba menggunakan Rc&lt;T&gt; agar banyak thread dapat memiliki Mutex&lt;T&gt;</figcaption>
</figure>

Sekali lagi, kita mengompilasi dan mendapatkan... error yang berbeda! Kompilator banyak mengajarkan kita:

```console
{{#include ../listings/ch16-fearless-concurrency/listing-16-14/output.txt}}
```

Wah, pesan error itu sangat bertele-tele! Berikut bagian penting yang perlu difokuskan: `` `Rc<Mutex<i32>>` cannot be sent between threads safely ``. Kompilator juga memberi tahu kita alasannya: `` the trait `Send` is not implemented for `Rc<Mutex<i32>>` ``. Kita akan membahas `Send` di bagian berikutnya: ini adalah salah satu *trait* yang memastikan bahwa tipe-tipe yang kita gunakan dengan *thread* dimaksudkan untuk digunakan dalam situasi konkuren.

Sayangnya, `Rc<T>` tidak aman untuk dibagikan lintas *thread*. Ketika `Rc<T>` mengelola jumlah referensi, ia menambah jumlah setiap kali ada pemanggilan `clone` dan mengurangi jumlah setiap kali sebuah *clone* di-*drop*. Tetapi ia tidak menggunakan primitif konkurensi apa pun untuk memastikan bahwa perubahan pada jumlah tersebut tidak dapat diinterupsi oleh *thread* lain. Ini dapat menyebabkan jumlah yang salah—bug halus yang pada gilirannya dapat menyebabkan *memory leak* atau sebuah nilai di-*drop* sebelum kita selesai menggunakannya. Yang kita butuhkan adalah tipe yang persis seperti `Rc<T>`, tetapi yang melakukan perubahan pada jumlah referensi dengan cara yang aman untuk *thread*.

#### Penghitungan Referensi Atomik dengan `Arc<T>`

Untungnya, `Arc<T>` _adalah_ tipe seperti `Rc<T>` yang aman digunakan dalam situasi konkuren. Huruf _a_ berarti _atomic_, yang artinya ini adalah tipe yang _dihitung referensinya secara atomik_ (*atomically reference-counted*). *Atomic* adalah jenis primitif konkurensi tambahan yang tidak akan kita bahas secara mendalam di sini: lihat dokumentasi *standard library* untuk [`std::sync::atomic`][atomic]<!-- ignore --> untuk detail lebih lanjut. Untuk saat ini, kamu hanya perlu tahu bahwa *atomic* bekerja seperti tipe primitif tetapi aman untuk dibagikan lintas *thread*.

Kamu mungkin bertanya-tanya mengapa tidak semua tipe primitif bersifat atomik dan mengapa tipe *standard library* tidak diimplementasikan untuk menggunakan `Arc<T>` secara default. Alasannya adalah keamanan *thread* datang dengan biaya performa yang hanya ingin kamu bayar ketika benar-benar dibutuhkan. Jika kamu hanya melakukan operasi pada nilai dalam satu *thread*, kodemu bisa berjalan lebih cepat jika tidak perlu menegakkan jaminan yang disediakan oleh *atomic*.

Mari kembali ke contoh kita: `Arc<T>` dan `Rc<T>` memiliki API yang sama, sehingga kita memperbaiki program kita dengan mengubah baris `use`, pemanggilan `new`, dan pemanggilan `clone`. Kode di Kode 16-15 akhirnya akan dapat dikompilasi dan berjalan.

<figure class="listing" id="listing-16-15">
<span class="file-name">Nama file: src/main.rs</span>


```rust
{{#rustdoc_include ../listings/ch16-fearless-concurrency/listing-16-15/src/main.rs}}
```


<figcaption>Kode 16-15: Menggunakan Arc&lt;T&gt; untuk membungkus Mutex&lt;T&gt; agar dapat berbagi kepemilikan di banyak thread</figcaption>
</figure>

Kode ini akan mencetak berikut ini:

<!-- Not extracting output because changes to this output aren't significant;
the changes are likely to be due to the threads running differently rather than
changes in the compiler -->

```text
Result: 10
```

Kita berhasil! Kita menghitung dari 0 ke 10, yang mungkin tidak terlihat terlalu mengesankan, tetapi ini sangat mengajarkan kita banyak hal tentang `Mutex<T>` dan keamanan *thread*. Kamu juga bisa menggunakan struktur program ini untuk melakukan operasi yang lebih rumit daripada sekadar menambah penghitung. Dengan strategi ini, kamu dapat membagi sebuah perhitungan menjadi bagian-bagian yang independen, membagi bagian-bagian tersebut ke beberapa *thread*, lalu menggunakan `Mutex<T>` agar setiap *thread* memperbarui hasil akhir dengan bagiannya.

Perlu dicatat bahwa jika kamu melakukan operasi numerik sederhana, ada tipe yang lebih sederhana daripada tipe `Mutex<T>` yang disediakan oleh [modul `std::sync::atomic` dari *standard library*][atomic]<!-- ignore -->. Tipe-tipe ini menyediakan akses *atomic* yang aman dan konkuren ke tipe primitif. Kami memilih menggunakan `Mutex<T>` dengan tipe primitif untuk contoh ini agar kami dapat berfokus pada cara kerja `Mutex<T>`.

<!-- Old headings. Do not remove or links may break. -->

<a id="similarities-between-refcelltrct-and-mutextarct"></a>

### Membandingkan `RefCell<T>`/`Rc<T>` dan `Mutex<T>`/`Arc<T>`

Kamu mungkin memperhatikan bahwa `counter` bersifat *immutable* tetapi kita bisa mendapatkan referensi *mutable* ke nilai di dalamnya; ini berarti `Mutex<T>` menyediakan *interior mutability*, seperti yang dilakukan keluarga `Cell`. Sama seperti kita menggunakan `RefCell<T>` di Bab 15 untuk memungkinkan kita mengubah isi di dalam `Rc<T>`, kita menggunakan `Mutex<T>` untuk mengubah isi di dalam `Arc<T>`.

Detail lain yang perlu dicatat adalah bahwa Rust tidak dapat melindungimu dari semua jenis *logic error* ketika kamu menggunakan `Mutex<T>`. Ingat dari Bab 15 bahwa menggunakan `Rc<T>` datang dengan risiko membuat siklus referensi, di mana dua nilai `Rc<T>` saling mengacu, sehingga menyebabkan *memory leak*. Demikian pula, `Mutex<T>` datang dengan risiko membuat _deadlock_. Ini terjadi ketika sebuah operasi perlu mengunci dua sumber daya dan dua *thread* masing-masing telah memperoleh salah satu *lock*, sehingga keduanya saling menunggu selamanya. Jika kamu tertarik dengan *deadlock*, cobalah membuat program Rust yang mengalami *deadlock*; kemudian, teliti strategi mitigasi *deadlock* untuk *mutex* dalam bahasa apa pun dan cobalah mengimplementasikannya di Rust. Dokumentasi API *standard library* untuk `Mutex<T>` dan `MutexGuard` menawarkan informasi yang berguna.

Kita akan menutup bab ini dengan membahas *trait* `Send` dan `Sync` dan bagaimana kita dapat menggunakannya dengan tipe kustom.

[atomic]: ../std/sync/atomic/index.html
