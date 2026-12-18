<!-- Old headings. Do not remove or links may break. -->

<a id="using-message-passing-to-transfer-data-between-threads"></a>

## Mentransfer Data Antar-Thread dengan Pengiriman Pesan

Salah satu pendekatan yang semakin populer untuk memastikan konkurensi yang aman adalah _pengiriman pesan_ (*message passing*), di mana *thread* atau aktor saling berkomunikasi dengan mengirimkan pesan yang berisi data. Berikut ini ide tersebut dalam sebuah slogan dari [dokumentasi bahasa Go](https://golang.org/doc/effective_go.html#concurrency): “Jangan berkomunikasi dengan berbagi memori; sebaliknya, berbagilah memori dengan berkomunikasi.”

Untuk mewujudkan konkurensi berbasis pengiriman pesan, *standard library* Rust menyediakan implementasi *channel*. _Channel_ adalah konsep pemrograman umum di mana data dikirim dari satu *thread* ke *thread* lain.

Kamu bisa membayangkan *channel* dalam pemrograman seperti saluran air satu arah, misalnya sungai atau aliran. Jika kamu memasukkan sesuatu seperti bebek karet ke dalam sungai, ia akan hanyut mengikuti arus sampai ke ujung jalur air tersebut.

Sebuah *channel* memiliki dua bagian: _transmitter_ dan _receiver_. Bagian *transmitter* adalah lokasi hulu tempat kamu memasukkan bebek karet ke sungai, dan bagian *receiver* adalah tempat bebek karet itu berakhir di hilir. Satu bagian kode memanggil metode pada *transmitter* dengan data yang ingin dikirim, dan bagian lain memeriksa ujung penerima untuk pesan yang datang. Sebuah *channel* dikatakan _ditutup_ (*closed*) jika salah satu bagian *transmitter* atau *receiver* di-*drop*.

Di sini, kita akan membangun sebuah program yang memiliki satu *thread* untuk menghasilkan nilai dan mengirimkannya melalui *channel*, serta *thread* lain yang akan menerima nilai-nilai tersebut dan mencetaknya. Kita akan mengirim nilai-nilai sederhana antar-*thread* menggunakan *channel* untuk mengilustrasikan fitur ini. Setelah kamu terbiasa dengan tekniknya, kamu bisa menggunakan *channel* untuk *thread* mana pun yang perlu berkomunikasi satu sama lain, seperti sistem obrolan atau sistem di mana banyak *thread* mengerjakan bagian-bagian dari suatu perhitungan dan mengirimkan bagian-bagian tersebut ke satu *thread* yang mengagregasi hasilnya.

Pertama, di Kode 16-6, kita akan membuat sebuah *channel* tetapi belum melakukan apa pun dengannya. Perhatikan bahwa kode ini belum akan dapat dikompilasi karena Rust tidak dapat mengetahui tipe nilai apa yang ingin kita kirim melalui *channel*.

<figure class="listing" id="listing-16-6">
<span class="file-name">Nama file: src/main.rs</span>


```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch16-fearless-concurrency/listing-16-06/src/main.rs}}
```


<figcaption>Kode 16-6: Membuat channel dan menugaskan kedua bagiannya ke tx dan rx</figcaption>
</figure>

Kita membuat *channel* baru menggunakan fungsi `mpsc::channel`; `mpsc` singkatan dari _multiple producer, single consumer_ (banyak produser, satu konsumer). Singkatnya, cara *standard library* Rust mengimplementasikan *channel* berarti sebuah *channel* dapat memiliki banyak ujung _pengirim_ (*sending*) yang menghasilkan nilai, tetapi hanya satu ujung _penerima_ (*receiving*) yang mengonsumsi nilai-nilai tersebut. Bayangkan beberapa aliran yang mengalir bersama ke dalam satu sungai besar: semua yang dikirim lewat salah satu aliran akan berakhir di satu sungai di ujungnya. Kita akan mulai dengan satu produser untuk saat ini, tetapi kita akan menambahkan banyak produser ketika contoh ini sudah berjalan.

Fungsi `mpsc::channel` mengembalikan sebuah *tuple*, di mana elemen pertamanya adalah ujung pengirim—*transmitter*—dan elemen keduanya adalah ujung penerima—*receiver*. Singkatan `tx` dan `rx` secara tradisional digunakan di banyak bidang untuk _transmitter_ dan _receiver_, sehingga kita menamai variabel kita demikian untuk menunjukkan masing-masing ujung. Kita menggunakan pernyataan `let` dengan sebuah pola yang men-*destructure* *tuple* tersebut; kita akan membahas penggunaan pola dalam pernyataan `let` dan *destructuring* di Bab 19. Untuk saat ini, cukup ketahui bahwa menggunakan pernyataan `let` dengan cara ini adalah pendekatan yang praktis untuk mengambil bagian-bagian dari *tuple* yang dikembalikan oleh `mpsc::channel`.

Mari kita pindahkan ujung pengirim ke dalam *thread* yang di-*spawn* dan minta ia mengirim satu *string* sehingga *thread* yang di-*spawn* berkomunikasi dengan *thread* utama, seperti yang ditunjukkan di Kode 16-7. Ini seperti memasukkan bebek karet ke sungai di hulu atau mengirim pesan obrolan dari satu *thread* ke *thread* lain.

<figure class="listing" id="listing-16-7">
<span class="file-name">Nama file: src/main.rs</span>


```rust
{{#rustdoc_include ../listings/ch16-fearless-concurrency/listing-16-07/src/main.rs}}
```


</figure>

Sekali lagi, kita menggunakan `thread::spawn` untuk membuat *thread* baru lalu menggunakan `move` untuk memindahkan `tx` ke dalam *closure* sehingga *thread* yang di-*spawn* memiliki `tx`. *Thread* yang di-*spawn* perlu memiliki *transmitter* agar dapat mengirim pesan melalui *channel*.

*Transmitter* memiliki metode `send` yang menerima nilai yang ingin kita kirim. Metode `send` mengembalikan tipe `Result<T, E>`, sehingga jika *receiver* sudah di-*drop* dan tidak ada tempat untuk mengirim nilai, operasi pengiriman akan mengembalikan error. Dalam contoh ini, kita memanggil `unwrap` untuk melakukan *panic* jika terjadi error. Namun, dalam aplikasi nyata, kita seharusnya menanganinya dengan benar: kembali ke Bab 9 untuk meninjau strategi penanganan *error* yang tepat.

Di Kode 16-8, kita akan mengambil nilai dari *receiver* di *thread* utama. Ini seperti mengambil bebek karet dari air di ujung sungai atau menerima pesan obrolan.

<figure class="listing" id="listing-16-8">
<span class="file-name">Nama file: src/main.rs</span>


```rust
{{#rustdoc_include ../listings/ch16-fearless-concurrency/listing-16-08/src/main.rs}}
```


</figure>

*Receiver* memiliki dua metode yang berguna: `recv` dan `try_recv`. Kita menggunakan `recv`, singkatan dari _receive_ (terima), yang akan memblokir eksekusi *thread* utama dan menunggu sampai sebuah nilai dikirim melalui *channel*. Setelah sebuah nilai dikirim, `recv` akan mengembalikannya dalam sebuah `Result<T, E>`. Ketika *transmitter* ditutup, `recv` akan mengembalikan error untuk menandakan bahwa tidak ada lagi nilai yang akan datang.

Metode `try_recv` tidak memblokir, tetapi sebaliknya akan langsung mengembalikan `Result<T, E>`: sebuah nilai `Ok` yang berisi pesan jika tersedia dan nilai `Err` jika pada saat itu tidak ada pesan. Menggunakan `try_recv` berguna jika *thread* ini memiliki pekerjaan lain yang harus dilakukan sambil menunggu pesan: kita dapat menulis perulangan yang memanggil `try_recv` setiap beberapa saat, menangani pesan jika tersedia, dan jika tidak, mengerjakan pekerjaan lain sebentar sebelum memeriksa lagi.

Kita menggunakan `recv` dalam contoh ini untuk kesederhanaan; kita tidak memiliki pekerjaan lain untuk *thread* utama selain menunggu pesan, sehingga memblokir *thread* utama adalah pilihan yang tepat.

Ketika kita menjalankan kode di Kode 16-8, kita akan melihat nilai dicetak dari *thread* utama:

<!-- Not extracting output because changes to this output aren't significant;
the changes are likely to be due to the threads running differently rather than
changes in the compiler -->

```text
Got: hi
```

Sempurna!

<!-- Old headings. Do not remove or links may break. -->

<a id="channels-and-ownership-transference"></a>

### Mentransfer Ownership Melalui Channel

Aturan *ownership* memainkan peran penting dalam pengiriman pesan karena membantu kamu menulis kode konkuren yang aman. Mencegah error dalam pemrograman konkuren adalah keuntungan dari memikirkan *ownership* di seluruh program Rust-mu. Mari kita lakukan eksperimen untuk menunjukkan bagaimana *channel* dan *ownership* bekerja sama untuk mencegah masalah: kita akan mencoba menggunakan nilai `val` di *thread* yang di-*spawn* _setelah_ kita mengirimkannya melalui *channel*. Coba kompilasi kode di Kode 16-9 untuk melihat mengapa kode ini tidak diizinkan.

<figure class="listing" id="listing-16-9">
<span class="file-name">Nama file: src/main.rs</span>


```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch16-fearless-concurrency/listing-16-09/src/main.rs}}
```


<figcaption>Kode 16-9: Mencoba menggunakan val setelah kita mengirimkannya melalui channel</figcaption>
</figure>

Di sini, kita mencoba mencetak `val` setelah kita mengirimkannya melalui channel lewat `tx.send`. Mengizinkan hal ini adalah ide yang buruk: setelah nilai dikirim ke *thread* lain, *thread* tersebut dapat mengubah atau men-*drop*-nya sebelum kita mencoba menggunakan nilai itu lagi. Kemungkinan besar, modifikasi dari *thread* lain dapat menyebabkan error atau hasil yang tidak terduga karena data yang tidak konsisten atau tidak ada. Namun, Rust memberi kita error jika kita mencoba mengompilasi kode di Kode 16-9:

```console
{{#include ../listings/ch16-fearless-concurrency/listing-16-09/output.txt}}
```

Kesalahan konkurensi kita telah menyebabkan error saat kompilasi. Fungsi `send` mengambil *ownership* dari parameternya, dan ketika nilai dipindahkan, *receiver* mengambil *ownership*-nya. Ini mencegah kita secara tidak sengaja menggunakan nilai itu lagi setelah mengirimkannya; sistem *ownership* memeriksa bahwa semuanya baik-baik saja.

<!-- Old headings. Do not remove or links may break. -->

<a id="sending-multiple-values-and-seeing-the-receiver-waiting"></a>

### Mengirim Banyak Nilai

Kode di Kode 16-8 berhasil dikompilasi dan dijalankan, tetapi kode itu belum secara jelas menunjukkan bahwa dua *thread* terpisah sedang berbicara satu sama lain melalui *channel*.

Di Kode 16-10, kita telah melakukan beberapa modifikasi yang akan membuktikan bahwa kode di Kode 16-8 berjalan secara konkuren: *thread* yang di-*spawn* sekarang akan mengirim beberapa pesan dan berhenti sejenak selama satu detik di antara setiap pesan.

<figure class="listing" id="listing-16-10">
<span class="file-name">Nama file: src/main.rs</span>


```rust,noplayground
{{#rustdoc_include ../listings/ch16-fearless-concurrency/listing-16-10/src/main.rs}}
```


<figcaption>Kode 16-10: Mengirim beberapa pesan dan berjeda di antara setiap pesan</figcaption>
</figure>

Kali ini, *thread* yang di-*spawn* memiliki sebuah *vector* *string* yang ingin kita kirim ke *thread* utama. Kita melakukan iterasi pada *vector* tersebut, mengirim setiap *string* satu per satu, dan berjeda di antara setiap pengiriman dengan memanggil fungsi `thread::sleep` dengan nilai `Duration` selama satu detik.

Di *thread* utama, kita tidak lagi memanggil fungsi `recv` secara eksplisit: sebaliknya, kita memperlakukan `rx` sebagai sebuah *iterator*. Untuk setiap nilai yang diterima, kita mencetaknya. Ketika *channel* ditutup, iterasi akan berakhir.

Ketika menjalankan kode di Kode 16-10, kamu seharusnya melihat keluaran berikut dengan jeda satu detik di antara setiap baris:

<!-- Not extracting output because changes to this output aren't significant;
the changes are likely to be due to the threads running differently rather than
changes in the compiler -->

```text
Got: hi
Got: from
Got: the
Got: thread
```

Karena kita tidak memiliki kode yang berhenti atau menunda di perulangan `for` di *thread* utama, kita dapat mengetahui bahwa *thread* utama sedang menunggu untuk menerima nilai dari *thread* yang di-*spawn*.

<!-- Old headings. Do not remove or links may break. -->

<a id="creating-multiple-producers-by-cloning-the-transmitter"></a>

### Membuat Banyak Produser

Sebelumnya kita menyebutkan bahwa `mpsc` adalah akronim dari _multiple producer, single consumer_. Mari kita manfaatkan `mpsc` dan kembangkan kode di Kode 16-10 untuk membuat beberapa *thread* yang semuanya mengirim nilai ke *receiver* yang sama. Kita dapat melakukannya dengan meng-*clone* *transmitter*, seperti yang ditunjukkan di Kode 16-11.

<figure class="listing" id="listing-16-11">
<span class="file-name">Nama file: src/main.rs</span>


```rust,noplayground
{{#rustdoc_include ../listings/ch16-fearless-concurrency/listing-16-11/src/main.rs:here}}
```


<figcaption>Kode 16-11: Mengirim banyak pesan dari banyak produser</figcaption>
</figure>

Kali ini, sebelum kita membuat *thread* pertama yang di-*spawn*, kita memanggil `clone` pada *transmitter*. Ini akan memberi kita *transmitter* baru yang dapat kita berikan ke *thread* pertama yang di-*spawn*. Kita memberikan *transmitter* asli ke *thread* kedua yang di-*spawn*. Ini memberi kita dua *thread*, masing-masing mengirim pesan yang berbeda ke satu *receiver*.

Ketika kamu menjalankan kode ini, keluaranmu seharusnya terlihat kurang lebih seperti ini:

<!-- Not extracting output because changes to this output aren't significant;
the changes are likely to be due to the threads running differently rather than
changes in the compiler -->

```text
Got: hi
Got: more
Got: from
Got: messages
Got: for
Got: the
Got: thread
Got: you
```

Kamu mungkin melihat nilai-nilai dalam urutan lain, bergantung pada sistemmu. Inilah yang membuat konkurensi menarik sekaligus sulit. Jika kamu bereksperimen dengan `thread::sleep`, dengan memberikan berbagai nilai di *thread* yang berbeda, setiap eksekusi akan lebih bersifat nondeterministik dan menghasilkan keluaran yang berbeda setiap kali.

Sekarang setelah kita melihat cara kerja *channel*, mari kita lihat metode lain untuk konkurensi.
