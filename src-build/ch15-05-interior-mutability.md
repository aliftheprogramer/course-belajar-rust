## `RefCell<T>` dan Pola Interior Mutability

*Interior mutability* adalah pola desain di Rust yang memungkinkan kamu memodifikasi data meskipun ada reference immutable ke data tersebut; biasanya, tindakan ini dilarang oleh aturan peminjaman. Untuk memodifikasi data, pola ini menggunakan kode `unsafe` di dalam sebuah struktur data untuk membengkokkan aturan normal Rust yang mengatur mutasi dan peminjaman. Kode unsafe menunjukkan kepada kompilator bahwa kita memeriksa aturan tersebut secara manual alih-alih mengandalkan kompilator untuk memeriksanya untuk kita; kita akan membahas kode unsafe lebih lanjut di Bab 20.

Kita hanya bisa menggunakan tipe yang menerapkan pola interior mutability ketika kita dapat memastikan bahwa aturan peminjaman akan diikuti saat *runtime*, meskipun kompilator tidak dapat menjaminnya. Kode `unsafe` yang terlibat kemudian dibungkus dalam API yang aman, dan tipe luarnya tetap immutable.

Mari kita jelajahi konsep ini dengan melihat tipe `RefCell<T>` yang mengikuti pola interior mutability.

<!-- Old headings. Do not remove or links may break. -->

<a id="enforcing-borrowing-rules-at-runtime-with-refcellt"></a>

### Menegakkan Aturan Peminjaman saat Runtime

Tidak seperti `Rc<T>`, tipe `RefCell<T>` merepresentasikan kepemilikan tunggal (*single ownership*) atas data yang dipegangnya. Lalu, apa yang membuat `RefCell<T>` berbeda dari tipe seperti `Box<T>`? Ingat kembali aturan peminjaman yang sudah kamu pelajari di Bab 4:

- Pada waktu tertentu, kamu bisa memiliki *salah satu dari* satu reference mutable *atau* sejumlah reference immutable (tidak keduanya).
- Reference harus selalu valid.

Dengan reference dan `Box<T>`, invarian aturan peminjaman ditegakkan saat kompilasi. Dengan `RefCell<T>`, invarian ini ditegakkan *saat runtime*. Dengan reference, jika kamu melanggar aturan ini, kamu akan mendapatkan error kompilator. Dengan `RefCell<T>`, jika kamu melanggar aturan ini, program kamu akan panic dan berhenti.

Keuntungan memeriksa aturan peminjaman saat kompilasi adalah bahwa error akan tertangkap lebih awal dalam proses pengembangan, dan tidak ada dampak terhadap performa runtime karena semua analisis sudah diselesaikan sebelumnya. Karena alasan-alasan itu, memeriksa aturan peminjaman saat kompilasi adalah pilihan terbaik dalam sebagian besar kasus, dan inilah alasan mengapa itu menjadi default Rust.

Keuntungan memeriksa aturan peminjaman saat runtime sebagai gantinya adalah bahwa skenario aman-memori tertentu menjadi diizinkan, di mana skenario itu akan dilarang oleh pemeriksaan saat kompilasi. Analisis statis, seperti kompilator Rust, pada dasarnya bersifat konservatif. Beberapa properti kode mustahil dideteksi dengan menganalisis kode: contoh paling terkenal adalah *Halting Problem*, yang berada di luar cakupan buku ini tetapi merupakan topik menarik untuk dipelajari.

Karena beberapa analisis tidak mungkin dilakukan, jika kompilator Rust tidak dapat memastikan bahwa kode mematuhi aturan ownership, ia mungkin menolak program yang sebenarnya benar; dalam hal ini, ia bersifat konservatif. Jika Rust menerima program yang salah, pengguna tidak akan bisa mempercayai jaminan yang diberikan Rust. Namun, jika Rust menolak program yang benar, programmer akan sedikit repot, tetapi tidak ada hal katastrofik yang bisa terjadi. Tipe `RefCell<T>` berguna ketika kamu yakin kode kamu mematuhi aturan peminjaman tetapi kompilator tidak mampu memahami dan menjaminnya.

Serupa dengan `Rc<T>`, `RefCell<T>` hanya digunakan dalam skenario *single-threaded* dan akan memberikan error saat kompilasi jika kamu mencoba menggunakannya dalam konteks *multithreaded*. Kita akan membahas cara mendapatkan fungsionalitas `RefCell<T>` dalam program multithreaded di Bab 16.

Berikut adalah rangkuman alasan untuk memilih `Box<T>`, `Rc<T>`, atau `RefCell<T>`:

- `Rc<T>` memungkinkan banyak pemilik dari data yang sama; `Box<T>` dan `RefCell<T>` memiliki satu pemilik.
- `Box<T>` mengizinkan peminjaman immutable atau mutable yang diperiksa saat kompilasi; `Rc<T>` hanya mengizinkan peminjaman immutable yang diperiksa saat kompilasi; `RefCell<T>` mengizinkan peminjaman immutable atau mutable yang diperiksa saat runtime.
- Karena `RefCell<T>` mengizinkan peminjaman mutable yang diperiksa saat runtime, kamu dapat memodifikasi nilai di dalam `RefCell<T>` meskipun `RefCell<T>`-nya immutable.

Memodifikasi nilai di dalam sebuah nilai immutable adalah pola interior mutability. Mari kita lihat situasi di mana interior mutability berguna dan periksa bagaimana hal itu mungkin.

<!-- Old headings. Do not remove or links may break. -->

<a id="interior-mutability-a-mutable-borrow-to-an-immutable-value"></a>

### Menggunakan Interior Mutability

Salah satu konsekuensi dari aturan peminjaman adalah bahwa ketika kamu memiliki nilai immutable, kamu tidak bisa meminjamnya secara mutable. Misalnya, kode ini tidak akan terkompilasi:

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch15-smart-pointers/no-listing-01-cant-borrow-immutable-as-mutable/src/main.rs}}
```

Jika kamu mencoba mengompilasi kode ini, kamu akan mendapatkan error berikut:

```console
{{#include ../listings/ch15-smart-pointers/no-listing-01-cant-borrow-immutable-as-mutable/output.txt}}
```

Namun, ada situasi di mana akan berguna jika sebuah nilai dapat memodifikasi dirinya sendiri di dalam metodenya tetapi tampak immutable bagi kode lain. Kode di luar metode nilai tersebut tidak akan bisa memodifikasi nilai itu. Menggunakan `RefCell<T>` adalah salah satu cara untuk mendapatkan kemampuan interior mutability, tetapi `RefCell<T>` tidak sepenuhnya menghindari aturan peminjaman: borrow checker di kompilator mengizinkan interior mutability ini, dan aturan peminjaman diperiksa saat runtime sebagai gantinya. Jika kamu melanggar aturan tersebut, kamu akan mendapatkan `panic!` alih-alih error kompilator.

Mari kita kerjakan contoh praktis di mana kita dapat menggunakan `RefCell<T>` untuk memodifikasi nilai yang immutable dan melihat mengapa itu berguna.

<!-- Old headings. Do not remove or links may break. -->

<a id="a-use-case-for-interior-mutability-mock-objects"></a>

#### Pengujian dengan Mock Object

Terkadang selama pengujian, seorang programmer akan menggunakan sebuah tipe sebagai pengganti tipe lain, untuk mengamati perilaku tertentu dan memastikan bahwa perilaku itu diimplementasikan dengan benar. Tipe pengganti ini disebut *test double*. Bayangkan dalam arti *stunt double* dalam pembuatan film, di mana seseorang menggantikan aktor untuk melakukan adegan yang sangat sulit. Test double menggantikan tipe lain ketika kita menjalankan tes. *Mock object* adalah jenis test double tertentu yang mencatat apa yang terjadi selama tes sehingga kamu bisa memastikan bahwa tindakan yang benar telah dilakukan.

Rust tidak memiliki objek dalam arti yang sama seperti bahasa lain memiliki objek, dan Rust tidak memiliki fungsionalitas mock object yang sudah built-in di library standar seperti beberapa bahasa lain. Namun, kamu tentu saja bisa membuat struct yang akan melayani tujuan yang sama dengan mock object.

Berikut adalah skenario yang akan kita uji: Kita akan membuat library yang melacak sebuah nilai terhadap nilai maksimum dan mengirim pesan berdasarkan seberapa dekat nilai saat ini dengan nilai maksimum. Library ini bisa digunakan, misalnya, untuk melacak kuota pengguna atas jumlah panggilan API yang diizinkan untuk mereka lakukan.

Library kita hanya akan menyediakan fungsionalitas untuk melacak seberapa dekat sebuah nilai dengan maksimum dan apa pesan yang harus dikirim pada waktu tertentu. Aplikasi yang menggunakan library kita diharapkan menyediakan mekanisme untuk mengirim pesan: aplikasi bisa menampilkan pesan langsung kepada pengguna, mengirim email, mengirim pesan teks, atau melakukan hal lain. Library tidak perlu mengetahui detail itu. Yang dibutuhkannya hanyalah sesuatu yang mengimplementasikan trait yang akan kita sediakan, bernama `Messenger`. Kode 15-20 menunjukkan kode library tersebut.

<figure class="listing" id="listing-15-20">
<span class="file-name">Nama file: src/lib.rs</span>


```rust,noplayground
{{#rustdoc_include ../listings/ch15-smart-pointers/listing-15-20/src/lib.rs}}
```


<figcaption>Kode 15-20: Sebuah library untuk melacak seberapa dekat sebuah nilai dengan nilai maksimum dan memberi peringatan ketika nilai berada pada level tertentu</figcaption>
</figure>

Salah satu bagian penting dari kode ini adalah trait `Messenger` memiliki satu metode bernama `send` yang menerima reference immutable ke `self` dan teks pesan. Trait ini adalah antarmuka yang harus diimplementasikan oleh mock object kita agar mock tersebut dapat digunakan dengan cara yang sama seperti objek nyata. Bagian penting lainnya adalah kita ingin menguji perilaku metode `set_value` pada `LimitTracker`. Kita bisa mengubah apa yang kita berikan untuk parameter `value`, tetapi `set_value` tidak mengembalikan apa pun yang bisa kita gunakan untuk membuat asersi. Kita ingin dapat menyatakan bahwa jika kita membuat `LimitTracker` dengan sesuatu yang mengimplementasikan trait `Messenger` dan nilai `max` tertentu, messenger akan diminta untuk mengirim pesan yang sesuai ketika kita memberikan angka `value` yang berbeda-beda.

Kita membutuhkan mock object yang, alih-alih mengirim email atau pesan teks ketika kita memanggil `send`, hanya akan mencatat pesan-pesan yang diminta untuk dikirim. Kita bisa membuat instance baru dari mock object, membuat `LimitTracker` yang menggunakan mock object tersebut, memanggil metode `set_value` pada `LimitTracker`, lalu memeriksa bahwa mock object memiliki pesan yang kita harapkan. Kode 15-21 menunjukkan percobaan untuk mengimplementasikan mock object yang melakukan hal tersebut, tetapi borrow checker tidak akan mengizinkannya.

<figure class="listing" id="listing-15-21">
<span class="file-name">Nama file: src/lib.rs</span>


```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch15-smart-pointers/listing-15-21/src/lib.rs:here}}
```


<figcaption>Kode 15-21: Percobaan mengimplementasikan <code>MockMessenger</code> yang tidak diizinkan oleh borrow checker</figcaption>
</figure>

Kode tes ini mendefinisikan struct `MockMessenger` yang memiliki field `sent_messages` berisi `Vec` dari nilai `String` untuk mencatat pesan-pesan yang diminta untuk dikirim. Kita juga mendefinisikan fungsi terkait `new` agar lebih mudah membuat nilai `MockMessenger` baru yang dimulai dengan daftar pesan yang kosong. Kemudian kita mengimplementasikan trait `Messenger` untuk `MockMessenger` sehingga kita dapat memberikan `MockMessenger` ke `LimitTracker`. Dalam definisi metode `send`, kita mengambil pesan yang diberikan sebagai parameter dan menyimpannya dalam daftar `sent_messages` di `MockMessenger`.

Dalam tes, kita menguji apa yang terjadi ketika `LimitTracker` diminta untuk mengatur `value` menjadi sesuatu yang lebih dari 75 persen nilai `max`. Pertama, kita membuat `MockMessenger` baru, yang akan dimulai dengan daftar pesan yang kosong. Kemudian, kita membuat `LimitTracker` baru dan memberinya reference ke `MockMessenger` baru tersebut serta nilai `max` sebesar `100`. Kita memanggil metode `set_value` pada `LimitTracker` dengan nilai `80`, yang lebih dari 75 persen dari 100. Kemudian, kita memastikan bahwa daftar pesan yang dicatat oleh `MockMessenger` seharusnya sekarang berisi satu pesan.

Namun, ada satu masalah dengan tes ini, seperti yang ditunjukkan di sini:

```console
{{#include ../listings/ch15-smart-pointers/listing-15-21/output.txt}}
```

Kita tidak bisa memodifikasi `MockMessenger` untuk mencatat pesan-pesan, karena metode `send` menerima reference immutable ke `self`. Kita juga tidak bisa mengambil saran dari teks error untuk menggunakan `&mut self` di kedua definisi metode `impl` dan definisi trait. Kita tidak ingin mengubah trait `Messenger` semata-mata demi pengujian. Sebagai gantinya, kita perlu mencari cara agar kode tes kita bekerja dengan benar pada desain kita yang sudah ada.

Ini adalah situasi di mana interior mutability dapat membantu! Kita akan menyimpan `sent_messages` di dalam `RefCell<T>`, dan kemudian metode `send` akan dapat memodifikasi `sent_messages` untuk menyimpan pesan-pesan yang sudah kita lihat. Kode 15-22 menunjukkan seperti apa hasilnya.

<figure class="listing" id="listing-15-22">
<span class="file-name">Nama file: src/lib.rs</span>


```rust,noplayground
{{#rustdoc_include ../listings/ch15-smart-pointers/listing-15-22/src/lib.rs:here}}
```


<figcaption>Kode 15-22: Menggunakan <code>RefCell&lt;T&gt;</code> untuk memodifikasi nilai di dalam sementara nilai luar dianggap immutable</figcaption>
</figure>

Field `sent_messages` sekarang bertipe `RefCell<Vec<String>>` alih-alih `Vec<String>`. Dalam fungsi `new`, kita membuat instance `RefCell<Vec<String>>` baru yang membungkus vektor kosong.

Untuk implementasi metode `send`, parameter pertama tetap berupa peminjaman immutable dari `self`, yang sesuai dengan definisi trait. Kita memanggil `borrow_mut` pada `RefCell<Vec<String>>` di `self.sent_messages` untuk mendapatkan reference mutable ke nilai di dalam `RefCell<Vec<String>>`, yaitu vektornya. Kemudian, kita dapat memanggil `push` pada reference mutable ke vektor untuk mencatat pesan-pesan yang dikirim selama tes.

Perubahan terakhir yang harus kita lakukan ada pada asersi: untuk melihat berapa banyak item di dalam vektor bagian dalam, kita memanggil `borrow` pada `RefCell<Vec<String>>` untuk mendapatkan reference immutable ke vektor tersebut.

Sekarang setelah kamu melihat cara menggunakan `RefCell<T>`, mari kita telusuri cara kerjanya!

<!-- Old headings. Do not remove or links may break. -->

<a id="keeping-track-of-borrows-at-runtime-with-refcellt"></a>

#### Melacak Peminjaman saat Runtime

Ketika membuat reference immutable dan mutable, kita masing-masing menggunakan sintaks `&` dan `&mut`. Dengan `RefCell<T>`, kita menggunakan metode `borrow` dan `borrow_mut`, yang merupakan bagian dari API aman milik `RefCell<T>`. Metode `borrow` mengembalikan tipe smart pointer `Ref<T>`, dan `borrow_mut` mengembalikan tipe smart pointer `RefMut<T>`. Kedua tipe ini mengimplementasikan `Deref`, sehingga kita bisa memperlakukannya seperti reference biasa.

`RefCell<T>` melacak berapa banyak smart pointer `Ref<T>` dan `RefMut<T>` yang sedang aktif. Setiap kali kita memanggil `borrow`, `RefCell<T>` menaikkan hitungan peminjaman immutable yang aktif. Ketika sebuah nilai `Ref<T>` keluar dari scope, hitungan peminjaman immutable berkurang 1. Sama seperti aturan peminjaman saat kompilasi, `RefCell<T>` memungkinkan kita memiliki banyak peminjaman immutable atau satu peminjaman mutable pada waktu tertentu.

Jika kita mencoba melanggar aturan ini, alih-alih mendapatkan error kompilator seperti yang terjadi pada reference, implementasi `RefCell<T>` akan panic saat runtime. Kode 15-23 menunjukkan modifikasi dari implementasi `send` di Kode 15-22. Kita dengan sengaja mencoba membuat dua peminjaman mutable yang aktif dalam scope yang sama untuk menunjukkan bahwa `RefCell<T>` mencegah kita melakukan hal ini saat runtime.

<figure class="listing" id="listing-15-23">
<span class="file-name">Nama file: src/lib.rs</span>


```rust,ignore,panics
{{#rustdoc_include ../listings/ch15-smart-pointers/listing-15-23/src/lib.rs:here}}
```


<figcaption>Kode 15-23: Membuat dua reference mutable dalam scope yang sama untuk melihat bahwa <code>RefCell&lt;T&gt;</code> akan panic</figcaption>
</figure>

Kita membuat variabel `one_borrow` untuk smart pointer `RefMut<T>` yang dikembalikan dari `borrow_mut`. Kemudian, kita membuat peminjaman mutable lain dengan cara yang sama dalam variabel `two_borrow`. Ini menghasilkan dua reference mutable dalam scope yang sama, yang tidak diizinkan. Ketika kita menjalankan tes untuk library kita, kode di Kode 15-23 akan terkompilasi tanpa error apa pun, tetapi tes akan gagal:

```console
{{#include ../listings/ch15-smart-pointers/listing-15-23/output.txt}}
```

Perhatikan bahwa kode panic dengan pesan `already borrowed: BorrowMutError`. Inilah cara `RefCell<T>` menangani pelanggaran aturan peminjaman saat runtime.

Memilih untuk menangkap error peminjaman saat runtime alih-alih saat kompilasi, seperti yang telah kita lakukan di sini, berarti kamu berpotensi menemukan kesalahan di kodemu lebih lambat dalam proses pengembangan: mungkin baru ketika kodemu sudah di-deploy ke produksi. Selain itu, kodemu juga akan mengalami sedikit penalti performa saat runtime karena harus melacak peminjaman saat runtime alih-alih saat kompilasi. Namun, menggunakan `RefCell<T>` memungkinkan kita menulis mock object yang dapat memodifikasi dirinya sendiri untuk mencatat pesan-pesan yang sudah dilihatnya ketika kita menggunakannya dalam konteks di mana hanya nilai immutable yang diizinkan. Kamu bisa menggunakan `RefCell<T>` meskipun ada trade-off-nya, untuk mendapatkan fungsionalitas lebih dari yang disediakan reference biasa.

<!-- Old headings. Do not remove or links may break. -->

<a id="having-multiple-owners-of-mutable-data-by-combining-rc-t-and-ref-cell-t"></a>
<a id="allowing-multiple-owners-of-mutable-data-with-rct-and-refcellt"></a>

### Mengizinkan Banyak Pemilik untuk Data Mutable

Cara umum menggunakan `RefCell<T>` adalah dalam kombinasi dengan `Rc<T>`. Ingat bahwa `Rc<T>` memungkinkanmu memiliki banyak pemilik dari suatu data, tetapi hanya memberikan akses immutable ke data tersebut. Jika kamu memiliki `Rc<T>` yang menyimpan `RefCell<T>`, kamu bisa mendapatkan nilai yang dapat memiliki banyak pemilik *dan* yang bisa kamu modifikasi!

Sebagai contoh, ingat contoh cons list di Kode 15-18 di mana kita menggunakan `Rc<T>` untuk mengizinkan banyak daftar berbagi kepemilikan atas daftar lain. Karena `Rc<T>` hanya menyimpan nilai immutable, kita tidak bisa mengubah nilai apa pun dalam daftar setelah kita membuatnya. Mari kita tambahkan `RefCell<T>` untuk kemampuannya mengubah nilai dalam daftar. Kode 15-24 menunjukkan bahwa dengan menggunakan `RefCell<T>` dalam definisi `Cons`, kita dapat memodifikasi nilai yang tersimpan di semua daftar.

<figure class="listing" id="listing-15-24">
<span class="file-name">Nama file: src/main.rs</span>


```rust
{{#rustdoc_include ../listings/ch15-smart-pointers/listing-15-24/src/main.rs}}
```


<figcaption>Kode 15-24: Menggunakan <code>Rc&lt;RefCell&lt;i32&gt;&gt;</code> untuk membuat <code>List</code> yang dapat kita modifikasi</figcaption>
</figure>

Kita membuat nilai yang merupakan instance dari `Rc<RefCell<i32>>` dan menyimpannya dalam variabel bernama `value` agar kita bisa mengaksesnya secara langsung nanti. Kemudian, kita membuat `List` di `a` dengan varian `Cons` yang menyimpan `value`. Kita perlu meng-clone `value` agar baik `a` maupun `value` memiliki kepemilikan atas nilai `5` di dalamnya, alih-alih memindahkan kepemilikan dari `value` ke `a` atau membuat `a` meminjam dari `value`.

Kita membungkus daftar `a` dalam `Rc<T>` agar ketika kita membuat daftar `b` dan `c`, keduanya dapat merujuk ke `a`, seperti yang kita lakukan di Kode 15-18.

Setelah kita membuat daftar di `a`, `b`, dan `c`, kita ingin menambahkan 10 ke nilai di dalam `value`. Kita melakukannya dengan memanggil `borrow_mut` pada `value`, yang menggunakan fitur dereferencing otomatis yang sudah kita bahas di [“Di Mana Operator `->`?”][wheres-the---operator]<!-- ignore --> di Bab 5 untuk men-dereference `Rc<T>` menjadi nilai `RefCell<T>` di dalamnya. Metode `borrow_mut` mengembalikan smart pointer `RefMut<T>`, dan kita menggunakan operator dereference padanya lalu mengubah nilai di dalamnya.

Ketika kita mencetak `a`, `b`, dan `c`, kita bisa melihat bahwa semuanya memiliki nilai yang sudah dimodifikasi yaitu `15` alih-alih `5`:

```console
{{#include ../listings/ch15-smart-pointers/listing-15-24/output.txt}}
```

Teknik ini cukup keren! Dengan menggunakan `RefCell<T>`, kita memiliki nilai `List` yang secara lahiriah immutable. Tetapi kita bisa menggunakan metode-metode pada `RefCell<T>` yang menyediakan akses ke interior mutability-nya sehingga kita bisa memodifikasi data kita ketika dibutuhkan. Pemeriksaan aturan peminjaman saat runtime melindungi kita dari data race, dan terkadang sepadan untuk menukar sedikit kecepatan demi fleksibilitas ini dalam struktur data kita. Perlu dicatat bahwa `RefCell<T>` tidak bekerja untuk kode multithreaded! `Mutex<T>` adalah versi thread-safe dari `RefCell<T>`, dan kita akan membahas `Mutex<T>` di Bab 16.

[wheres-the---operator]: ch05-03-method-syntax.html#wheres-the---operator
