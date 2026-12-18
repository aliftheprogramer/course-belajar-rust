## Apa Itu Kepemilikan (*Ownership*)?

Kepemilikan (*ownership*) adalah serangkaian aturan yang mengatur bagaimana program Rust mengelola memori. Semua program harus mengatur cara penggunaan memori komputer saat berjalan. Beberapa bahasa memiliki *garbage collection* yang secara berkala mencari memori yang sudah tidak digunakan selama program berjalan; di bahasa lain, programmer harus secara eksplisit mengalokasikan dan membebaskan memori. Rust menggunakan pendekatan ketiga: memori dikelola melalui sistem kepemilikan dengan serangkaian aturan yang diperiksa oleh kompilator. Jika salah satu aturan dilanggar, program tidak akan bisa dikompilasi. Tidak ada fitur kepemilikan yang akan memperlambat program kamu saat berjalan.

Karena kepemilikan adalah konsep baru bagi banyak programmer, dibutuhkan waktu untuk terbiasa. Kabar baiknya, semakin berpengalaman kamu dengan Rust dan aturan sistem kepemilikan, semakin mudah bagimu untuk menulis kode yang aman dan efisien secara alami. Tetap semangat!

Setelah memahami kepemilikan, kamu akan memiliki fondasi yang kuat untuk memahami fitur-fitur yang membuat Rust unik. Dalam bab ini, kamu akan mempelajari kepemilikan melalui beberapa contoh yang berfokus pada struktur data yang sangat umum: *string*.

> ### Stack dan Heap
>
> Banyak bahasa pemrograman tidak mengharuskan kamu terlalu sering memikirkan *stack* dan *heap*. Namun, di bahasa pemrograman sistem seperti Rust, apakah sebuah nilai berada di *stack* atau di *heap* memengaruhi bagaimana bahasa tersebut berperilaku dan mengapa kamu harus membuat keputusan tertentu. Beberapa bagian dari kepemilikan akan dijelaskan terkait *stack* dan *heap* nanti di bab ini, jadi berikut ini penjelasan singkat sebagai persiapan.
>
> Baik *stack* maupun *heap* adalah bagian dari memori yang tersedia untuk kode kamu gunakan saat *runtime*, tetapi keduanya disusun dengan cara yang berbeda. *Stack* menyimpan nilai sesuai urutan kedatangannya dan mengeluarkannya dalam urutan kebalikannya. Ini disebut _last in, first out (LIFO)_. Bayangkan tumpukan piring: ketika kamu menambah piring, kamu meletakkannya di atas tumpukan, dan ketika butuh piring, kamu mengambil yang paling atas. Menambah atau mengambil piring dari tengah atau bawah tentu tidak akan semudah itu! Menambahkan data disebut _push ke stack_, dan mengeluarkan data disebut _pop dari stack_. Semua data yang disimpan di *stack* harus memiliki ukuran yang sudah diketahui dan tetap. Data dengan ukuran yang tidak diketahui saat kompilasi, atau ukuran yang mungkin berubah, harus disimpan di *heap* sebagai gantinya.
>
> *Heap* lebih tidak terstruktur: ketika kamu menyimpan data di *heap*, kamu meminta sejumlah ruang tertentu. *Memory allocator* akan mencari tempat kosong di *heap* yang cukup besar, menandainya sebagai sedang digunakan, dan mengembalikan sebuah _pointer_, yaitu alamat lokasi tersebut. Proses ini disebut _mengalokasikan di heap_ dan kadang disingkat menjadi _mengalokasikan_ (memasukkan nilai ke *stack* tidak dianggap sebagai alokasi). Karena *pointer* ke *heap* memiliki ukuran yang sudah diketahui dan tetap, kamu dapat menyimpan *pointer* tersebut di *stack*, tetapi ketika ingin mendapatkan datanya yang sebenarnya, kamu harus mengikuti *pointer* itu. Bayangkan saat kamu makan di restoran. Ketika masuk, kamu menyebutkan jumlah orang dalam rombonganmu, lalu pelayan mencari meja kosong yang muat untuk semua orang dan mengantarmu ke sana. Jika ada anggota rombongan yang datang terlambat, mereka bisa menanyakan di mana kalian duduk untuk menemukanmu.
>
> Memasukkan data ke *stack* lebih cepat daripada mengalokasikan di *heap*, karena pengalokasi tidak pernah perlu mencari tempat untuk menyimpan data baru; lokasinya selalu berada di puncak *stack*. Sebaliknya, mengalokasikan ruang di *heap* membutuhkan lebih banyak pekerjaan, karena pengalokasi harus terlebih dahulu menemukan ruang yang cukup besar untuk menampung data, lalu melakukan pencatatan untuk mempersiapkan alokasi berikutnya.
>
> Mengakses data di *heap* umumnya lebih lambat dibandingkan mengakses data di *stack*, karena kamu harus mengikuti *pointer* untuk sampai ke sana. Prosesor modern lebih cepat jika tidak banyak melompat-lompat di dalam memori. Melanjutkan analogi tadi, bayangkan seorang pelayan restoran yang mengambil pesanan dari banyak meja. Akan paling efisien jika ia mencatat semua pesanan di satu meja sebelum pindah ke meja berikutnya. Mencatat pesanan dari meja A, lalu meja B, lalu A lagi, lalu B lagi, akan jauh lebih lambat. Dengan cara yang sama, prosesor biasanya bekerja lebih baik jika memproses data yang berdekatan dengan data lain (seperti di *stack*) daripada data yang berada lebih jauh (seperti yang bisa berada di *heap*).
>
> Ketika kodemu memanggil sebuah fungsi, nilai-nilai yang dikirim ke fungsi tersebut (termasuk, mungkin, *pointer* ke data di *heap*) dan variabel lokal fungsi akan dimasukkan ke *stack*. Ketika fungsi selesai, nilai-nilai tersebut dikeluarkan dari *stack*.
>
> Melacak bagian kode mana yang menggunakan data *heap* yang mana, meminimalkan jumlah data duplikat di *heap*, dan membersihkan data *heap* yang tidak terpakai agar ruangnya tidak habis, semua itu adalah masalah yang ditangani oleh kepemilikan. Setelah kamu memahami kepemilikan, kamu tidak akan sering perlu memikirkan *stack* dan *heap*. Tetapi mengetahui bahwa tujuan utama kepemilikan adalah mengelola data di *heap* dapat membantu menjelaskan mengapa ia bekerja seperti itu.

### Aturan Kepemilikan

Pertama, mari kita lihat aturan kepemilikan. Ingat aturan-aturan ini saat kita membahas contoh-contoh yang mengilustrasikannya:

- Setiap nilai dalam Rust memiliki sebuah _owner_.
- Hanya boleh ada satu _owner_ pada satu waktu.
- Ketika _owner_ keluar dari *scope*, nilainya akan di-*drop*.

### Scope Variabel

Sekarang setelah kita melewati sintaks dasar Rust, kita tidak akan menyertakan semua kode `fn main() {` dalam contoh. Jadi, jika kamu mengikuti langkah-langkahnya, pastikan untuk memasukkan contoh-contoh berikut ke dalam fungsi `main` secara manual. Dengan demikian, contoh-contoh kita akan sedikit lebih ringkas, sehingga kita bisa fokus pada detail sebenarnya, bukan kode *boilerplate*.

Sebagai contoh pertama tentang kepemilikan, kita akan melihat *scope* dari beberapa variabel. *Scope* adalah rentang dalam program di mana sebuah item valid. Perhatikan variabel berikut:

```rust
let s = "hello";
```

Variabel `s` merujuk ke sebuah *string literal*, yaitu nilai string yang ditulis langsung (*hardcoded*) di dalam teks program kita. Variabel ini valid mulai dari titik ia dideklarasikan hingga akhir *scope* saat ini. Kode 4-1 menunjukkan sebuah program dengan komentar yang menjelaskan di mana variabel `s` valid.

<figure class="listing" id="listing-4-1">


```rust
{{#rustdoc_include ../listings/ch04-understanding-ownership/listing-04-01/src/main.rs:here}}
```


<figcaption>Kode 4-1: Sebuah variabel dan <em>scope</em> tempat ia valid</figcaption>
</figure>

Dengan kata lain, ada dua titik waktu penting di sini:

- Ketika `s` masuk ke *scope*, ia valid.
- Ia tetap valid hingga ia keluar dari *scope*.

Pada titik ini, hubungan antara *scope* dan kapan variabel valid mirip dengan bahasa pemrograman lain. Sekarang kita akan membangun pemahaman ini dengan memperkenalkan tipe `String`.

### Tipe `String`

Untuk mengilustrasikan aturan kepemilikan, kita membutuhkan tipe data yang lebih kompleks daripada yang sudah dibahas di bagian [“Tipe Data”][data-types] pada Bab 3. Tipe-tipe yang dibahas sebelumnya memiliki ukuran yang sudah diketahui, dapat disimpan di *stack* dan dikeluarkan dari *stack* ketika *scope*-nya berakhir, serta dapat dengan cepat dan mudah disalin untuk membuat *instance* baru yang independen jika bagian kode lain perlu menggunakan nilai yang sama di *scope* yang berbeda. Tetapi kita ingin melihat data yang disimpan di *heap* dan mempelajari bagaimana Rust tahu kapan harus membersihkan data tersebut, dan tipe `String` adalah contoh yang bagus.

Kita akan berfokus pada bagian-bagian dari `String` yang berkaitan dengan kepemilikan. Aspek-aspek ini juga berlaku untuk tipe data kompleks lainnya, baik yang disediakan oleh *standard library* maupun yang kamu buat sendiri. Kita akan membahas aspek `String` yang tidak berkaitan dengan kepemilikan di [Bab 8][ch8]<!-- ignore -->.

Kita sudah pernah melihat *string literal*, di mana nilai string ditulis langsung di dalam program. *String literal* memang praktis, tetapi tidak cocok untuk setiap situasi ketika kita ingin menggunakan teks. Salah satu alasannya adalah karena *string literal* bersifat *immutable*. Alasan lainnya adalah tidak setiap nilai string dapat diketahui saat kita menulis kode: misalnya, bagaimana jika kita ingin mengambil input dari pengguna dan menyimpannya? Untuk situasi seperti inilah Rust memiliki tipe `String`. Tipe ini mengelola data yang dialokasikan di *heap* dan karenanya mampu menyimpan teks dalam jumlah yang tidak kita ketahui saat kompilasi. Kamu dapat membuat `String` dari sebuah *string literal* menggunakan fungsi `from`, seperti berikut:

```rust
let s = String::from("hello");
```

Operator *double colon* `::` memungkinkan kita menempatkan fungsi `from` ini dalam *namespace* tipe `String`, alih-alih menggunakan nama seperti `string_from`. Kita akan membahas sintaks ini lebih lanjut di bagian [“Method”][methods]<!-- ignore --> pada Bab 5, dan ketika membahas *namespacing* dengan modul di [“Path untuk Merujuk Item dalam Pohon Modul”][paths-module-tree]<!-- ignore --> pada Bab 7.

Jenis string seperti ini *dapat* dimutasi:

```rust
{{#rustdoc_include ../listings/ch04-understanding-ownership/no-listing-01-can-mutate-string/src/main.rs:here}}
```

Jadi, apa perbedaannya di sini? Mengapa `String` dapat dimutasi sedangkan *literal* tidak? Perbedaannya terletak pada cara kedua tipe ini menangani memori.

### Memori dan Alokasi

Pada kasus *string literal*, kita mengetahui isinya saat kompilasi, sehingga teksnya ditulis langsung ke dalam *executable* akhir. Inilah sebabnya *string literal* cepat dan efisien. Namun, sifat-sifat ini hanya muncul karena *string literal* bersifat *immutable*. Sayangnya, kita tidak bisa memasukkan sepotong memori ke dalam *binary* untuk setiap teks yang ukurannya tidak diketahui saat kompilasi dan ukurannya mungkin berubah saat program berjalan.

Dengan tipe `String`, untuk mendukung teks yang *mutable* dan dapat bertambah panjang, kita perlu mengalokasikan sejumlah memori di *heap*, yang ukurannya tidak diketahui saat kompilasi, untuk menampung isinya. Ini berarti:

- Memori harus diminta dari *memory allocator* saat *runtime*.
- Kita membutuhkan cara untuk mengembalikan memori ini ke *allocator* ketika kita selesai menggunakan `String`.

Bagian pertama dilakukan oleh kita: ketika kita memanggil `String::from`, implementasinya meminta memori yang dibutuhkan. Ini hampir universal di bahasa pemrograman.

Namun, bagian kedua berbeda. Di bahasa dengan *garbage collector (GC)*, GC melacak dan membersihkan memori yang tidak lagi digunakan, sehingga kita tidak perlu memikirkannya. Di sebagian besar bahasa tanpa GC, tanggung jawab kita adalah mengidentifikasi kapan memori tidak lagi digunakan dan memanggil kode untuk membebaskannya secara eksplisit, sama seperti ketika kita memintanya. Melakukan ini dengan benar secara historis merupakan masalah pemrograman yang sulit. Jika kita lupa, kita akan membuang-buang memori. Jika kita melakukannya terlalu cepat, kita akan memiliki variabel yang tidak valid. Jika kita melakukannya dua kali, itu juga bug. Kita harus memasangkan tepat satu `allocate` dengan tepat satu `free`.

Rust mengambil jalan yang berbeda: memori akan dikembalikan secara otomatis begitu variabel yang memilikinya keluar dari *scope*. Berikut versi dari contoh *scope* kita di Kode 4-1, tetapi menggunakan `String` alih-alih *string literal*:

```rust
{{#rustdoc_include ../listings/ch04-understanding-ownership/no-listing-02-string-scope/src/main.rs:here}}
```

Ada titik alami di mana kita dapat mengembalikan memori yang dibutuhkan `String` ke *allocator*: yaitu ketika `s` keluar dari *scope*. Ketika sebuah variabel keluar dari *scope*, Rust memanggil fungsi khusus untuk kita. Fungsi ini disebut `drop`, dan di sinilah pembuat `String` dapat menempatkan kode untuk mengembalikan memori. Rust memanggil `drop` secara otomatis pada kurung kurawal penutup.

> Catatan: Di C++, pola membebaskan sumber daya pada akhir masa hidup suatu item ini kadang disebut _Resource Acquisition Is Initialization (RAII)_. Fungsi `drop` di Rust akan terasa familiar bagi kamu jika pernah menggunakan pola RAII.

Pola ini berdampak besar pada cara kode Rust ditulis. Mungkin terlihat sederhana saat ini, tetapi perilaku kode bisa menjadi tidak terduga dalam situasi yang lebih rumit ketika kita ingin beberapa variabel menggunakan data yang telah kita alokasikan di *heap*. Mari kita jelajahi beberapa situasi tersebut sekarang.

<!-- Old headings. Do not remove or links may break. -->

<a id="ways-variables-and-data-interact-move"></a>

#### Variabel dan Data yang Berinteraksi dengan *Move*

Beberapa variabel dapat berinteraksi dengan data yang sama dengan cara yang berbeda di Rust. Kode 4-2 menunjukkan contoh menggunakan bilangan bulat.

<figure class="listing" id="listing-4-2">


```rust
{{#rustdoc_include ../listings/ch04-understanding-ownership/listing-04-02/src/main.rs:here}}
```


<figcaption>Kode 4-2: Menetapkan nilai integer dari variabel <code>x</code> ke <code>y</code></figcaption>
</figure>

Kita mungkin bisa menebak apa yang dilakukan kode ini: “Ikat nilai `5` ke `x`; kemudian, buat salinan dari nilai di `x` dan ikat ke `y`.” Sekarang kita memiliki dua variabel, `x` dan `y`, dan keduanya sama dengan `5`. Inilah yang memang terjadi, karena bilangan bulat adalah nilai sederhana dengan ukuran yang sudah diketahui dan tetap, dan kedua nilai `5` ini dimasukkan ke *stack*.

Sekarang mari kita lihat versi `String`:

```rust
{{#rustdoc_include ../listings/ch04-understanding-ownership/no-listing-03-string-move/src/main.rs:here}}
```

Ini terlihat sangat mirip, sehingga kita mungkin mengira cara kerjanya juga sama: yaitu, baris kedua akan membuat salinan dari nilai di `s1` dan mengikatnya ke `s2`. Tetapi ini tidak sepenuhnya yang terjadi.

Perhatikan Gambar 4-1 untuk melihat apa yang terjadi pada `String` di balik layar. Sebuah `String` terdiri dari tiga bagian, ditunjukkan di sebelah kiri: sebuah *pointer* ke memori yang menyimpan isi string, sebuah *length*, dan sebuah *capacity*. Kelompok data ini disimpan di *stack*. Di sebelah kanan adalah memori di *heap* yang menyimpan isinya.

<img alt="Two tables: the first table contains the representation of s1 on the
stack, consisting of its length (5), capacity (5), and a pointer to the first
value in the second table. The second table contains the representation of the
string data on the heap, byte by byte." src="img/trpl04-01.svg" class="center"
style="width: 50%;" />

<span class="caption">Gambar 4-1: Representasi dalam memori dari sebuah `String` yang berisi nilai `"hello"` yang diikat ke `s1`</span>

*Length* adalah berapa banyak memori, dalam byte, yang sedang digunakan oleh isi `String`. *Capacity* adalah total memori, dalam byte, yang telah diterima `String` dari *allocator*. Perbedaan antara *length* dan *capacity* itu penting, tetapi tidak dalam konteks ini, jadi untuk saat ini, tidak apa-apa untuk mengabaikan *capacity*.

Ketika kita menetapkan `s1` ke `s2`, data `String` disalin, yang berarti kita menyalin *pointer*, *length*, dan *capacity* yang ada di *stack*. Kita tidak menyalin data di *heap* yang ditunjuk oleh *pointer* tersebut. Dengan kata lain, representasi data di dalam memori terlihat seperti Gambar 4-2.

<img alt="Three tables: tables s1 and s2 representing those strings on the
stack, respectively, and both pointing to the same string data on the heap."
src="img/trpl04-02.svg" class="center" style="width: 50%;" />

<span class="caption">Gambar 4-2: Representasi dalam memori dari variabel `s2` yang memiliki salinan *pointer*, *length*, dan *capacity* dari `s1`</span>

Representasinya *tidak* terlihat seperti Gambar 4-3, yaitu apa yang akan terjadi di memori jika Rust menyalin juga data di *heap*. Jika Rust melakukan ini, operasi `s2 = s1` bisa sangat mahal dari sisi performa *runtime* jika data di *heap* berukuran besar.

<img alt="Four tables: two tables representing the stack data for s1 and s2,
and each points to its own copy of string data on the heap."
src="img/trpl04-03.svg" class="center" style="width: 50%;" />

<span class="caption">Gambar 4-3: Kemungkinan lain dari apa yang dilakukan `s2 = s1` jika Rust juga menyalin data di *heap*</span>

Sebelumnya, kita mengatakan bahwa ketika sebuah variabel keluar dari *scope*, Rust secara otomatis memanggil fungsi `drop` dan membersihkan memori *heap* milik variabel tersebut. Tetapi Gambar 4-2 menunjukkan kedua *pointer* data mengarah ke lokasi yang sama. Ini menjadi masalah: ketika `s2` dan `s1` keluar dari *scope*, keduanya akan mencoba membebaskan memori yang sama. Ini dikenal sebagai error *double free* dan merupakan salah satu bug keamanan memori yang telah kita sebutkan sebelumnya. Membebaskan memori dua kali dapat menyebabkan korupsi memori, yang berpotensi menimbulkan celah keamanan.

Untuk menjamin keamanan memori, setelah baris `let s2 = s1;`, Rust menganggap `s1` tidak lagi valid. Oleh karena itu, Rust tidak perlu membebaskan apa pun ketika `s1` keluar dari *scope*. Lihat apa yang terjadi ketika kamu mencoba menggunakan `s1` setelah `s2` dibuat; ini tidak akan berhasil:

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch04-understanding-ownership/no-listing-04-cant-use-after-move/src/main.rs:here}}
```

Kamu akan mendapatkan error seperti ini karena Rust mencegahmu menggunakan referensi yang sudah tidak valid:

```console
{{#include ../listings/ch04-understanding-ownership/no-listing-04-cant-use-after-move/output.txt}}
```

Jika kamu pernah mendengar istilah *shallow copy* dan *deep copy* saat bekerja dengan bahasa lain, konsep menyalin *pointer*, *length*, dan *capacity* tanpa menyalin datanya mungkin terdengar seperti *shallow copy*. Tetapi karena Rust juga membuat variabel pertama menjadi tidak valid, alih-alih disebut *shallow copy*, hal ini dikenal sebagai *move*. Dalam contoh ini, kita akan mengatakan bahwa `s1` telah *dipindahkan* (*moved*) ke `s2`. Jadi, yang sebenarnya terjadi ditunjukkan pada Gambar 4-4.

<img alt="Three tables: tables s1 and s2 representing those strings on the
stack, respectively, and both pointing to the same string data on the heap.
Table s1 is grayed out because s1 is no longer valid; only s2 can be used to
access the heap data." src="img/trpl04-04.svg" class="center" style="width:
50%;" />

<span class="caption">Gambar 4-4: Representasi dalam memori setelah `s1` dibuat tidak valid</span>

Itu menyelesaikan masalah kita! Dengan hanya `s2` yang valid, ketika ia keluar dari *scope*, hanya ia yang akan membebaskan memori, dan selesai.

Selain itu, ada pilihan desain yang tersirat dari hal ini: Rust tidak akan pernah secara otomatis membuat salinan “dalam” (*deep*) dari data kamu. Oleh karena itu, penyalinan *otomatis* apa pun dapat dianggap murah dari sisi performa *runtime*.

#### Scope dan Penetapan (*Assignment*)

Kebalikan dari hal ini juga berlaku untuk hubungan antara *scoping*, kepemilikan, dan memori yang dibebaskan melalui fungsi `drop`. Ketika kamu menetapkan nilai baru sepenuhnya ke variabel yang sudah ada, Rust akan memanggil `drop` dan segera membebaskan memori dari nilai awal tersebut. Perhatikan kode berikut, misalnya:

```rust
{{#rustdoc_include ../listings/ch04-understanding-ownership/no-listing-04b-replacement-drop/src/main.rs:here}}
```

Awalnya kita mendeklarasikan variabel `s` dan mengikatnya ke sebuah `String` dengan nilai `"hello"`. Kemudian, kita segera membuat `String` baru dengan nilai `"ahoy"` dan menetapkannya ke `s`. Pada titik ini, tidak ada yang merujuk ke nilai asli di *heap*. Gambar 4-5 mengilustrasikan data di *stack* dan *heap* sekarang:

<img alt="One table representing the string value on the stack, pointing to
the second piece of string data (ahoy) on the heap, with the original string
data (hello) grayed out because it cannot be accessed anymore."
src="img/trpl04-05.svg" class="center" style="width: 50%;" />

<span class="caption">Gambar 4-5: Representasi dalam memori setelah nilai awal sepenuhnya diganti</span>

Dengan demikian, string asli segera keluar dari *scope*. Rust akan menjalankan fungsi `drop` padanya dan memorinya akan segera dibebaskan. Ketika kita mencetak nilainya di akhir, hasilnya akan menjadi `"ahoy, world!"`.

<!-- Old headings. Do not remove or links may break. -->

<a id="ways-variables-and-data-interact-clone"></a>

#### Variabel dan Data yang Berinteraksi dengan *Clone*

Jika kita *memang* ingin menyalin data *heap* dari `String` secara mendalam, bukan hanya data *stack*-nya, kita bisa menggunakan metode umum bernama `clone`. Kita akan membahas sintaks *method* di Bab 5, tetapi karena *method* adalah fitur umum di banyak bahasa pemrograman, kamu mungkin sudah pernah melihatnya sebelumnya.

Berikut contoh penggunaan metode `clone` dalam aksi:

```rust
{{#rustdoc_include ../listings/ch04-understanding-ownership/no-listing-05-clone/src/main.rs:here}}
```

Ini berfungsi dengan baik dan secara eksplisit menghasilkan perilaku seperti yang ditunjukkan pada Gambar 4-3, di mana data di *heap* *memang* ikut disalin.

Ketika kamu melihat pemanggilan `clone`, kamu tahu bahwa beberapa kode arbitrer sedang dieksekusi dan kode tersebut bisa jadi mahal. Ini menjadi indikator visual bahwa ada sesuatu yang berbeda sedang terjadi.

#### Data yang Hanya di *Stack*: *Copy*

Ada satu hal lagi yang belum kita bahas. Kode yang menggunakan bilangan bulat—sebagian di antaranya ditunjukkan di Kode 4-2—berfungsi dan valid:

```rust
{{#rustdoc_include ../listings/ch04-understanding-ownership/no-listing-06-copy/src/main.rs:here}}
```

Namun, kode ini tampaknya bertentangan dengan apa yang baru saja kita pelajari: kita tidak memanggil `clone`, tetapi `x` tetap valid dan tidak dipindahkan ke `y`.

Alasannya adalah bahwa tipe seperti bilangan bulat yang memiliki ukuran yang sudah diketahui saat kompilasi disimpan sepenuhnya di *stack*, sehingga menyalin nilai sebenarnya dapat dilakukan dengan cepat. Artinya, tidak ada alasan untuk mencegah `x` tetap valid setelah kita membuat variabel `y`. Dengan kata lain, tidak ada perbedaan antara penyalinan dalam (*deep*) dan dangkal (*shallow*) di sini, sehingga memanggil `clone` tidak akan menghasilkan sesuatu yang berbeda dari penyalinan dangkal biasa, dan kita bisa menghilangkannya.

Rust memiliki anotasi khusus yang disebut *trait* `Copy` yang dapat kita pasang pada tipe-tipe yang disimpan di *stack*, seperti bilangan bulat (kita akan membahas *trait* lebih lanjut di [Bab 10][traits]<!-- ignore -->). Jika sebuah tipe mengimplementasikan *trait* `Copy`, variabel yang menggunakannya tidak dipindahkan, melainkan disalin dengan mudah, sehingga tetap valid setelah ditetapkan ke variabel lain.

Rust tidak akan membiarkan kita memberi anotasi `Copy` pada sebuah tipe jika tipe tersebut, atau salah satu bagiannya, telah mengimplementasikan *trait* `Drop`. Jika tipe tersebut membutuhkan sesuatu yang khusus terjadi ketika nilainya keluar dari *scope* dan kita menambahkan anotasi `Copy` pada tipe itu, kita akan mendapatkan error waktu kompilasi. Untuk mempelajari cara menambahkan anotasi `Copy` ke tipe kamu agar mengimplementasikan *trait* tersebut, lihat [“Derivable Traits”][derivable-traits]<!-- ignore --> di Lampiran C.

Jadi, tipe apa saja yang mengimplementasikan *trait* `Copy`? Kamu bisa memeriksa dokumentasi untuk tipe tertentu untuk memastikannya, tetapi sebagai aturan umum, kelompok nilai skalar sederhana apa pun dapat mengimplementasikan `Copy`, dan tidak ada yang membutuhkan alokasi atau berupa suatu bentuk sumber daya yang dapat mengimplementasikan `Copy`. Berikut beberapa tipe yang mengimplementasikan `Copy`:

- Semua tipe bilangan bulat, seperti `u32`.
- Tipe Boolean, `bool`, dengan nilai `true` dan `false`.
- Semua tipe bilangan floating-point, seperti `f64`.
- Tipe karakter, `char`.
- *Tuple*, jika hanya berisi tipe yang juga mengimplementasikan `Copy`. Misalnya, `(i32, i32)` mengimplementasikan `Copy`, tetapi `(i32, String)` tidak.

### Kepemilikan dan Fungsi

Mekanisme mengirim nilai ke sebuah fungsi mirip dengan saat menetapkan nilai ke sebuah variabel. Mengirim variabel ke fungsi akan memindahkan atau menyalin, sama seperti penetapan. Kode 4-3 memiliki contoh dengan beberapa anotasi yang menunjukkan di mana variabel masuk dan keluar dari *scope*.

<figure class="listing" id="listing-4-3">
<span class="file-name">Nama file: src/main.rs</span>


```rust
{{#rustdoc_include ../listings/ch04-understanding-ownership/listing-04-03/src/main.rs}}
```


<figcaption>Kode 4-3: Fungsi dengan kepemilikan dan <em>scope</em> yang dianotasi</figcaption>
</figure>

Jika kita mencoba menggunakan `s` setelah pemanggilan `takes_ownership`, Rust akan menampilkan error waktu kompilasi. Pemeriksaan statis ini melindungi kita dari kesalahan. Cobalah menambahkan kode ke `main` yang menggunakan `s` dan `x` untuk melihat di mana kamu bisa menggunakannya dan di mana aturan kepemilikan mencegahmu melakukannya.

### Nilai Kembalian dan *Scope*

Mengembalikan nilai juga dapat memindahkan kepemilikan. Kode 4-4 menunjukkan contoh fungsi yang mengembalikan sebuah nilai, dengan anotasi yang serupa dengan Kode 4-3.

<figure class="listing" id="listing-4-4">
<span class="file-name">Nama file: src/main.rs</span>


```rust
{{#rustdoc_include ../listings/ch04-understanding-ownership/listing-04-04/src/main.rs}}
```


<figcaption>Kode 4-4: Memindahkan kepemilikan dari nilai kembalian</figcaption>
</figure>

Kepemilikan sebuah variabel selalu mengikuti pola yang sama: menetapkan nilai ke variabel lain akan memindahkannya. Ketika sebuah variabel yang menyimpan data di *heap* keluar dari *scope*, nilainya akan dibersihkan oleh `drop` kecuali kepemilikan data tersebut telah dipindahkan ke variabel lain.

Meskipun ini berhasil, mengambil kepemilikan lalu mengembalikannya dari setiap fungsi cukup merepotkan. Bagaimana jika kita ingin membiarkan sebuah fungsi menggunakan sebuah nilai tanpa mengambil kepemilikannya? Cukup menjengkelkan bahwa apa pun yang kita kirim juga harus dikembalikan jika kita ingin menggunakannya lagi, ditambah data hasil dari badan fungsi yang mungkin juga ingin kita kembalikan.

Rust memang memungkinkan kita mengembalikan beberapa nilai menggunakan *tuple*, seperti ditunjukkan pada Kode 4-5.

<figure class="listing" id="listing-4-5">
<span class="file-name">Nama file: src/main.rs</span>


```rust
{{#rustdoc_include ../listings/ch04-understanding-ownership/listing-04-05/src/main.rs}}
```


<figcaption>Kode 4-5: Mengembalikan kembali kepemilikan dari parameter</figcaption>
</figure>

Namun, ini terlalu merepotkan dan membutuhkan banyak pekerjaan untuk konsep yang seharusnya umum. Untungnya, Rust memiliki fitur untuk menggunakan sebuah nilai tanpa memindahkan kepemilikan: *reference*.

[data-types]: ch03-02-data-types.html#data-types
[ch8]: ch08-02-strings.html
[traits]: ch10-02-traits.html
[derivable-traits]: appendix-03-derivable-traits.html
[methods]: ch05-03-method-syntax.html#methods
[paths-module-tree]: ch07-03-paths-for-referring-to-an-item-in-the-module-tree.html
