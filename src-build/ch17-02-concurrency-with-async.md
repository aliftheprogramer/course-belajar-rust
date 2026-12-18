<!-- Old headings. Do not remove or links may break. -->

<a id="concurrency-with-async"></a>

## Menerapkan Konkurensi dengan Async

Di bagian ini, kita akan menerapkan async pada beberapa tantangan konkurensi yang sama yang kita atasi dengan *thread* di Bab 16. Karena kita sudah membahas banyak ide kunci di sana, di bagian ini kita akan berfokus pada apa yang berbeda antara *thread* dan future.

Dalam banyak kasus, API untuk bekerja dengan konkurensi menggunakan async sangat mirip dengan API untuk menggunakan *thread*. Dalam kasus lain, keduanya ternyata cukup berbeda. Bahkan ketika API _terlihat_ mirip antara *thread* dan async, sering kali perilakunya berbeda—dan hampir selalu karakteristik performanya berbeda.

<!-- Old headings. Do not remove or links may break. -->

<a id="counting"></a>

### Membuat Task Baru dengan `spawn_task`

Operasi pertama yang kita atasi di bagian [“Membuat Thread Baru dengan `spawn`”][thread-spawn]<!-- ignore --> di Bab 16 adalah menghitung naik di dua *thread* terpisah. Mari kita lakukan hal yang sama menggunakan async. *Crate* `trpl` menyediakan fungsi `spawn_task` yang terlihat sangat mirip dengan API `thread::spawn`, dan fungsi `sleep` yang merupakan versi async dari API `thread::sleep`. Kita dapat menggunakan keduanya bersama-sama untuk mengimplementasikan contoh penghitungan, seperti yang ditunjukkan di Kode 17-6.

<figure class="listing" id="listing-17-6">
<span class="file-name">Nama file: src/main.rs</span>


```rust
{{#rustdoc_include ../listings/ch17-async-await/listing-17-06/src/main.rs:all}}
```


<figcaption>Kode 17-6: Membuat task baru untuk mencetak satu hal sementara task utama mencetak sesuatu yang lain</figcaption>
</figure>

Sebagai titik awal, kita menyiapkan fungsi `main` kita dengan `trpl::block_on` sehingga fungsi level atas kita dapat bersifat async.

> Catatan: Mulai dari titik ini di bab, setiap contoh akan menyertakan kode pembungkus yang persis sama dengan `trpl::block_on` di `main`, jadi kita sering akan melewatkannya seperti yang kita lakukan dengan `main`. Ingat untuk menyertakannya di kodemu!

Kemudian kita menulis dua perulangan di dalam blok tersebut, masing-masing berisi pemanggilan `trpl::sleep`, yang menunggu setengah detik (500 milidetik) sebelum mengirim pesan berikutnya. Kita menempatkan satu perulangan di dalam badan `trpl::spawn_task` dan yang lainnya di perulangan `for` tingkat atas. Kita juga menambahkan `await` setelah pemanggilan `sleep`.

Kode ini berperilaku mirip dengan implementasi berbasis *thread*—termasuk fakta bahwa kamu mungkin melihat pesan muncul dalam urutan yang berbeda di terminalmu sendiri saat menjalankannya:

<!-- Not extracting output because changes to this output aren't significant;
the changes are likely to be due to the threads running differently rather than
changes in the compiler -->

```text
hi number 1 from the second task!
hi number 1 from the first task!
hi number 2 from the first task!
hi number 2 from the second task!
hi number 3 from the first task!
hi number 3 from the second task!
hi number 4 from the first task!
hi number 4 from the second task!
hi number 5 from the first task!
```

Versi ini berhenti segera setelah perulangan `for` di dalam blok async utama selesai, karena task yang di-*spawn* oleh `spawn_task` akan dihentikan ketika fungsi `main` berakhir. Jika kamu ingin task itu berjalan sampai selesai sepenuhnya, kamu perlu menggunakan *join handle* untuk menunggu task pertama selesai. Dengan *thread*, kita menggunakan metode `join` untuk “memblokir” sampai *thread* selesai berjalan. Di Kode 17-7, kita dapat menggunakan `await` untuk melakukan hal yang sama, karena *handle* task itu sendiri adalah sebuah future. Tipe `Output`-nya adalah `Result`, sehingga kita juga melakukan `unwrap` setelah menungguinya.

<figure class="listing" id="listing-17-7">
<span class="file-name">Nama file: src/main.rs</span>


```rust
{{#rustdoc_include ../listings/ch17-async-await/listing-17-07/src/main.rs:handle}}
```


<figcaption>Kode 17-7: Menggunakan await dengan join handle untuk menjalankan task sampai selesai</figcaption>
</figure>

Versi yang diperbarui ini berjalan sampai _kedua_ perulangan selesai:

<!-- Not extracting output because changes to this output aren't significant;
the changes are likely to be due to the threads running differently rather than
changes in the compiler -->

```text
hi number 1 from the second task!
hi number 1 from the first task!
hi number 2 from the first task!
hi number 2 from the second task!
hi number 3 from the first task!
hi number 3 from the second task!
hi number 4 from the first task!
hi number 4 from the second task!
hi number 5 from the first task!
hi number 6 from the first task!
hi number 7 from the first task!
hi number 8 from the first task!
hi number 9 from the first task!
```

Sejauh ini, tampaknya async dan *thread* memberi kita hasil yang serupa, hanya dengan sintaks yang berbeda: menggunakan `await` alih-alih memanggil `join` pada *join handle*, dan menunggu pemanggilan `sleep`.

Perbedaan yang lebih besar adalah bahwa kita tidak perlu men-*spawn* *thread* sistem operasi lain untuk melakukan ini. Bahkan, kita bahkan tidak perlu men-*spawn* task di sini. Karena blok async dikompilasi menjadi future anonim, kita dapat menempatkan setiap perulangan di dalam blok async dan membiarkan *runtime* menjalankan keduanya sampai selesai menggunakan fungsi `trpl::join`.

Di bagian [“Menunggu Semua Thread Selesai”][join-handles]<!-- ignore --> di Bab 16, kita menunjukkan cara menggunakan metode `join` pada tipe `JoinHandle` yang dikembalikan ketika kamu memanggil `std::thread::spawn`. Fungsi `trpl::join` mirip, tetapi untuk future. Ketika kamu memberinya dua future, ia menghasilkan satu future baru yang keluarannya adalah *tuple* yang berisi keluaran dari setiap future yang kamu berikan setelah _keduanya_ selesai. Dengan demikian, di Kode 17-8, kita menggunakan `trpl::join` untuk menunggu `fut1` dan `fut2` selesai. Kita _tidak_ menunggu `fut1` dan `fut2` satu per satu, melainkan future baru yang dihasilkan oleh `trpl::join`. Kita mengabaikan keluarannya, karena itu hanyalah *tuple* yang berisi dua nilai *unit*.

<figure class="listing" id="listing-17-8">
<span class="file-name">Nama file: src/main.rs</span>


```rust
{{#rustdoc_include ../listings/ch17-async-await/listing-17-08/src/main.rs:join}}
```


<figcaption>Kode 17-8: Menggunakan trpl::join untuk menunggu dua future anonim</figcaption>
</figure>

Ketika kita menjalankan ini, kita melihat kedua future berjalan sampai selesai:

<!-- Not extracting output because changes to this output aren't significant;
the changes are likely to be due to the threads running differently rather than
changes in the compiler -->

```text
hi number 1 from the first task!
hi number 1 from the second task!
hi number 2 from the first task!
hi number 2 from the second task!
hi number 3 from the first task!
hi number 3 from the second task!
hi number 4 from the first task!
hi number 4 from the second task!
hi number 5 from the first task!
hi number 6 from the first task!
hi number 7 from the first task!
hi number 8 from the first task!
hi number 9 from the first task!
```

Sekarang, kamu akan melihat urutan yang persis sama setiap kali, yang sangat berbeda dengan apa yang kita lihat dengan *thread* dan dengan `trpl::spawn_task` di Kode 17-7. Itu karena fungsi `trpl::join` bersifat _adil_ (*fair*), artinya ia memeriksa setiap future dengan frekuensi yang sama, bergantian di antara keduanya, dan tidak pernah membiarkan salah satunya melaju duluan jika yang lain sudah siap. Dengan *thread*, sistem operasi memutuskan *thread* mana yang akan diperiksa dan berapa lama membiarkannya berjalan. Dengan Rust async, *runtime* yang memutuskan task mana yang akan diperiksa. (Dalam praktiknya, detailnya menjadi rumit karena *runtime* async mungkin menggunakan *thread* sistem operasi di balik layar sebagai bagian dari cara ia mengelola konkurensi, sehingga menjamin keadilan bisa menjadi lebih banyak pekerjaan bagi *runtime*—tetapi itu tetap mungkin!) *Runtime* tidak harus menjamin keadilan untuk operasi tertentu, dan mereka sering menawarkan API yang berbeda agar kamu dapat memilih apakah kamu menginginkan keadilan atau tidak.

Cobalah beberapa variasi berikut dalam menunggu future dan lihat apa hasilnya:

- Hapus blok async dari sekitar salah satu atau kedua perulangan.
- Tunggu setiap blok async segera setelah mendefinisikannya.
- Bungkus hanya perulangan pertama dalam blok async, dan tunggu future yang dihasilkan setelah badan perulangan kedua.

Sebagai tantangan tambahan, coba cari tahu apa keluarannya dalam setiap kasus _sebelum_ menjalankan kodenya!

<!-- Old headings. Do not remove or links may break. -->

<a id="message-passing"></a>
<a id="counting-up-on-two-tasks-using-message-passing"></a>

<a id="sending-data-between-two-tasks-using-message-passing"></a>

### Mengirim Data Antara Dua Task Menggunakan Pengiriman Pesan

Berbagi data antar-future juga akan terasa familiar: kita akan menggunakan pengiriman pesan lagi, tetapi kali ini dengan versi async dari tipe dan fungsi. Kita akan mengambil jalur yang sedikit berbeda dari bagian [“Mentransfer Data Antar-Thread dengan Pengiriman Pesan”][message-passing-threads]<!-- ignore --> di Bab 16 untuk mengilustrasikan beberapa perbedaan kunci antara konkurensi berbasis *thread* dan berbasis future. Di Kode 17-9, kita akan memulai dengan hanya satu blok async—_tidak_ men-*spawn* task terpisah seperti kita men-*spawn* *thread* terpisah.

<figure class="listing" id="listing-17-9">
<span class="file-name">Nama file: src/main.rs</span>


```rust
{{#rustdoc_include ../listings/ch17-async-await/listing-17-09/src/main.rs:channel}}
```


<figcaption>Kode 17-9: Membuat channel async dan menugaskan kedua bagiannya ke tx dan rx</figcaption>
</figure>

Di sini, kita menggunakan `trpl::channel`, versi async dari API channel *multiple-producer, single-consumer* yang kita gunakan dengan *thread* di Bab 16. Versi async dari API ini hanya sedikit berbeda dari versi berbasis *thread*: ia menggunakan penerima `rx` yang *mutable*, bukan *immutable*, dan metode `recv`-nya menghasilkan future yang perlu kita tunggu alih-alih menghasilkan nilai secara langsung. Sekarang kita dapat mengirim pesan dari pengirim ke penerima. Perhatikan bahwa kita tidak perlu men-*spawn* *thread* terpisah atau bahkan task; kita hanya perlu menunggu pemanggilan `rx.recv`.

Metode `Receiver::recv` yang sinkron di `std::mpsc::channel` memblokir sampai ia menerima pesan. Metode `trpl::Receiver::recv` tidak, karena ia bersifat async. Alih-alih memblokir, ia mengembalikan kontrol ke *runtime* sampai salah satu terjadi: pesan diterima atau sisi pengiriman dari channel ditutup. Sebaliknya, kita tidak menunggu pemanggilan `send`, karena ia tidak memblokir. Ia tidak perlu memblokir, karena channel tempat kita mengirimkannya bersifat tidak terbatas (*unbounded*).

> Catatan: Karena semua kode async ini berjalan di dalam blok async dalam pemanggilan `trpl::block_on`, segala sesuatu di dalamnya dapat menghindari pemblokiran. Namun, kode _di luar_ blok itu akan memblokir sampai fungsi `block_on` selesai. Itulah inti dari fungsi `trpl::block_on`: ia memungkinkanmu _memilih_ di mana memblokir sekumpulan kode async tertentu, dan dengan demikian di mana beralih antara kode sinkron dan async.

Perhatikan dua hal tentang contoh ini. Pertama, pesan akan tiba seketika. Kedua, meskipun kita menggunakan future di sini, belum ada konkurensi. Semua hal dalam listing terjadi secara berurutan, sama seperti jika tidak ada future yang terlibat.

Mari kita atasi bagian pertama dengan mengirim serangkaian pesan dan tidur di antara setiap pesan, seperti yang ditunjukkan di Kode 17-10.

<!-- We cannot test this one because it never stops! -->

<figure class="listing" id="listing-17-10">
<span class="file-name">Nama file: src/main.rs</span>


```rust,ignore
{{#rustdoc_include ../listings/ch17-async-await/listing-17-10/src/main.rs:many-messages}}
```


<figcaption>Kode 17-10: Mengirim dan menerima banyak pesan melalui channel async serta tidur dengan await di antara setiap pesan</figcaption>
</figure>

Selain mengirim pesan, kita juga perlu menerimanya. Dalam kasus ini, karena kita tahu berapa banyak pesan yang akan datang, kita bisa melakukannya secara manual dengan memanggil `rx.recv().await` empat kali. Namun, di dunia nyata, kita umumnya akan menunggu sejumlah pesan yang _tidak diketahui_, sehingga kita perlu terus menunggu sampai kita memastikan bahwa tidak ada pesan lagi.

Di Kode 16-10, kita menggunakan perulangan `for` untuk memproses semua item yang diterima dari channel sinkron. Namun, Rust belum memiliki cara untuk menggunakan perulangan `for` dengan serangkaian item yang _dihasilkan secara asinkron_, sehingga kita perlu menggunakan perulangan yang belum pernah kita lihat sebelumnya: perulangan kondisional `while let`. Ini adalah versi perulangan dari konstruksi `if let` yang kita lihat di bagian [“Alur Kontrol Ringkas dengan `if let` dan `let...else`”][if-let]<!-- ignore --> di Bab 6. Perulangan akan terus dijalankan selama pola yang ditentukannya terus cocok dengan nilai.

Pemanggilan `rx.recv` menghasilkan sebuah future, yang kita tunggu. *Runtime* akan menjeda future tersebut sampai siap. Setelah sebuah pesan tiba, future akan resolve menjadi `Some(message)` sebanyak pesan yang datang. Ketika channel ditutup, terlepas dari apakah _ada_ pesan yang tiba, future akan resolve menjadi `None` untuk menunjukkan bahwa tidak ada lagi nilai dan karena itu kita harus berhenti melakukan *polling*—yaitu, berhenti menunggu.

Perulangan `while let` menyatukan semuanya. Jika hasil pemanggilan `rx.recv().await` adalah `Some(message)`, kita mendapatkan akses ke pesan tersebut dan dapat menggunakannya di badan perulangan, sama seperti dengan `if let`. Jika hasilnya adalah `None`, perulangan berakhir. Setiap kali perulangan selesai, ia mencapai titik await lagi, sehingga *runtime* menjedanya lagi sampai pesan lain tiba.

Kode sekarang berhasil mengirim dan menerima semua pesan. Sayangnya, masih ada beberapa masalah. Pertama, pesan tidak tiba dalam interval setengah detik. Mereka tiba sekaligus, 2 detik (2.000 milidetik) setelah kita memulai program. Kedua, program ini juga tidak pernah berhenti! Sebaliknya, ia menunggu pesan baru selamanya. Kamu perlu menghentikannya dengan menekan <kbd>ctrl</kbd>-<kbd>C</kbd>.

#### Kode di Dalam Satu Blok Async Dieksekusi Secara Linear

Mari kita mulai dengan memeriksa mengapa pesan-pesan tiba sekaligus setelah seluruh penundaan, alih-alih tiba dengan jeda di antara setiap pesan. Di dalam blok async tertentu, urutan kemunculan kata kunci `await` dalam kode juga merupakan urutan eksekusinya saat program berjalan.

Hanya ada satu blok async di Kode 17-10, sehingga semuanya berjalan secara linear. Masih belum ada konkurensi. Semua pemanggilan `tx.send` terjadi, diselingi dengan semua pemanggilan `trpl::sleep` dan titik await yang terkait. Baru setelah itu perulangan `while let` dapat melewati titik-titik await pada pemanggilan `recv`.

Untuk mendapatkan perilaku yang kita inginkan, di mana penundaan tidur terjadi di antara setiap pesan, kita perlu menempatkan operasi `tx` dan `rx` masing-masing dalam blok async mereka sendiri, seperti yang ditunjukkan di Kode 17-11. Kemudian *runtime* dapat mengeksekusi masing-masing secara terpisah menggunakan `trpl::join`, seperti di Kode 17-8. Sekali lagi, kita menunggu hasil pemanggilan `trpl::join`, bukan future individualnya. Jika kita menunggu future individual secara berurutan, kita hanya akan kembali ke alur sekuensial—persis seperti yang sedang kita coba _hindari_.

<!-- We cannot test this one because it never stops! -->

<figure class="listing" id="listing-17-11">
<span class="file-name">Nama file: src/main.rs</span>


```rust,ignore
{{#rustdoc_include ../listings/ch17-async-await/listing-17-11/src/main.rs:futures}}
```


<figcaption>Kode 17-11: Memisahkan send dan recv ke blok async mereka sendiri dan menunggu future untuk blok-blok tersebut</figcaption>
</figure>

Dengan kode yang diperbarui di Kode 17-11, pesan dicetak dalam interval 500 milidetik, alih-alih semuanya sekaligus setelah 2 detik.

#### Memindahkan Ownership ke Dalam Blok Async

Meskipun begitu, program masih tidak pernah berhenti, karena cara perulangan `while let` berinteraksi dengan `trpl::join`:

- Future yang dikembalikan dari `trpl::join` selesai hanya ketika _kedua_ future yang diberikan kepadanya telah selesai.
- Future `tx_fut` selesai setelah ia selesai tidur setelah mengirim pesan terakhir di `vals`.
- Future `rx_fut` tidak akan selesai sampai perulangan `while let` berakhir.
- Perulangan `while let` tidak akan berakhir sampai menunggu `rx.recv` menghasilkan `None`.
- Menunggu `rx.recv` hanya akan mengembalikan `None` ketika ujung lain dari channel ditutup.
- Channel hanya akan ditutup jika kita memanggil `rx.close` atau ketika sisi pengirim, `tx`, di-*drop*.
- Kita tidak memanggil `rx.close` di mana pun, dan `tx` tidak akan di-*drop* sampai blok async terluar yang diberikan ke `trpl::block_on` berakhir.
- Blok tidak dapat berakhir karena ia terblokir menunggu `trpl::join` selesai, yang membawa kita kembali ke awal daftar ini.

Saat ini, blok async tempat kita mengirim pesan hanya _meminjam_ `tx` karena mengirim pesan tidak memerlukan _ownership_, tetapi jika kita bisa _memindahkan_ `tx` ke dalam blok async itu, ia akan di-*drop* setelah blok itu berakhir. Di bagian [“Menangkap Referensi atau Memindahkan Ownership”][capture-or-move]<!-- ignore --> di Bab 13, kamu telah mempelajari cara menggunakan kata kunci `move` dengan *closure*, dan seperti yang dibahas di bagian [“Menggunakan *Closure* `move` dengan Thread”][move-threads]<!-- ignore --> di Bab 16, kita sering perlu memindahkan data ke dalam *closure* ketika bekerja dengan *thread*. Dinamika dasar yang sama berlaku untuk blok async, sehingga kata kunci `move` bekerja dengan blok async sama seperti dengan *closure*.

Di Kode 17-12, kita mengubah blok yang digunakan untuk mengirim pesan dari `async` menjadi `async move`.

<figure class="listing" id="listing-17-12">
<span class="file-name">Nama file: src/main.rs</span>


```rust
{{#rustdoc_include ../listings/ch17-async-await/listing-17-12/src/main.rs:with-move}}
```


<figcaption>Kode 17-12: Revisi dari kode di Kode 17-11 yang berhenti dengan benar saat selesai</figcaption>
</figure>

Ketika kita menjalankan versi _ini_ dari kode, ia berhenti dengan rapi setelah pesan terakhir dikirim dan diterima. Selanjutnya, mari kita lihat apa yang perlu diubah untuk mengirim data dari lebih dari satu future.

#### Menggabungkan Sejumlah Future dengan Makro `join!`

Channel async ini juga merupakan channel *multiple-producer*, sehingga kita dapat memanggil `clone` pada `tx` jika kita ingin mengirim pesan dari beberapa future, seperti yang ditunjukkan di Kode 17-13.

<figure class="listing" id="listing-17-13">
<span class="file-name">Nama file: src/main.rs</span>


```rust
{{#rustdoc_include ../listings/ch17-async-await/listing-17-13/src/main.rs:here}}
```


<figcaption>Kode 17-13: Menggunakan banyak produser dengan blok async</figcaption>
</figure>

Pertama, kita men-*clone* `tx`, membuat `tx1` di luar blok async pertama. Kita memindahkan `tx1` ke dalam blok itu sama seperti sebelumnya dengan `tx`. Kemudian, nanti, kita memindahkan `tx` yang asli ke dalam blok async _baru_, di mana kita mengirim lebih banyak pesan dengan jeda yang sedikit lebih lambat. Kebetulan kita menempatkan blok async baru ini setelah blok async untuk menerima pesan, tetapi ia juga bisa diletakkan sebelumnya. Yang penting adalah urutan future ditunggu, bukan urutan pembuatannya.

Kedua blok async untuk mengirim pesan perlu berupa blok `async move` agar `tx` dan `tx1` sama-sama di-*drop* saat blok-blok tersebut selesai. Jika tidak, kita akan kembali ke perulangan tak terbatas yang sama dengan yang kita mulai.

Terakhir, kita beralih dari `trpl::join` ke `trpl::join!` untuk menangani future tambahan: makro `join!` menunggu sejumlah future yang sewenang-wenang jika kita mengetahui jumlah future pada waktu kompilasi. Kita akan membahas menunggu kumpulan dengan jumlah future yang tidak diketahui nanti di bab ini.

Sekarang kita melihat semua pesan dari kedua future pengiriman, dan karena future pengiriman menggunakan jeda yang sedikit berbeda setelah mengirim, pesan juga diterima pada interval yang berbeda tersebut:

<!-- Not extracting output because changes to this output aren't significant;
the changes are likely to be due to the threads running differently rather than
changes in the compiler -->

```text
received 'hi'
received 'more'
received 'from'
received 'the'
received 'messages'
received 'future'
received 'for'
received 'you'
```

Kita telah mengeksplorasi cara menggunakan pengiriman pesan untuk mengirim data antar-future, bagaimana kode di dalam blok async berjalan secara sekuensial, cara memindahkan ownership ke dalam blok async, dan cara menggabungkan beberapa future. Selanjutnya, mari kita bahas bagaimana dan mengapa memberi tahu *runtime* bahwa ia dapat beralih ke task lain.

[thread-spawn]: ch16-01-threads.html#creating-a-new-thread-with-spawn
[join-handles]: ch16-01-threads.html#waiting-for-all-threads-to-finish
[message-passing-threads]: ch16-02-message-passing.html
[if-let]: ch06-03-if-let.html
[capture-or-move]: ch13-01-closures.html#capturing-references-or-moving-ownership
[move-threads]: ch16-01-threads.html#using-move-closures-with-threads
