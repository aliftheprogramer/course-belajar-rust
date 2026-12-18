## *Panic* atau Tidak *Panic*

Jadi, bagaimana kamu memutuskan kapan harus memanggil `panic!` dan kapan harus mengembalikan `Result`? Ketika kode mengalami panic, tidak ada cara untuk memulihkan diri. Kamu bisa memanggil `panic!` untuk setiap situasi error, baik ada kemungkinan untuk memulihkan diri atau tidak, tetapi dengan begitu kamu membuat keputusan bahwa suatu situasi tidak dapat dipulihkan atas nama kode pemanggil. Ketika kamu memilih untuk mengembalikan nilai `Result`, kamu memberi kode pemanggil pilihan. Kode pemanggil dapat memilih untuk mencoba memulihkan diri dengan cara yang sesuai untuk situasinya, atau ia dapat memutuskan bahwa nilai `Err` dalam kasus ini tidak dapat dipulihkan, sehingga ia dapat memanggil `panic!` dan mengubah error yang sebenarnya dapat dipulihkan menjadi error yang tidak dapat dipulihkan. Oleh karena itu, mengembalikan `Result` adalah pilihan default yang baik ketika kamu mendefinisikan fungsi yang mungkin gagal.

Dalam situasi seperti contoh, kode prototipe, dan pengujian, lebih tepat untuk menulis kode yang panic daripada mengembalikan `Result`. Mari kita jelajahi alasannya, lalu membahas situasi ketika kompilator tidak dapat mengetahui bahwa kegagalan itu mustahil, tetapi kamu sebagai manusia dapat mengetahuinya. Bab ini akan ditutup dengan beberapa pedoman umum tentang cara memutuskan apakah harus panic dalam kode library.

### Contoh, Kode Prototipe, dan Pengujian

Ketika kamu menulis contoh untuk mengilustrasikan suatu konsep, menyertakan kode penanganan error yang kokoh juga dapat membuat contoh menjadi kurang jelas. Dalam contoh, dipahami bahwa pemanggilan method seperti `unwrap` yang bisa menyebabkan panic dimaksudkan sebagai placeholder untuk cara kamu ingin aplikasimu menangani error, yang bisa berbeda tergantung pada apa yang dilakukan bagian lain dari kodemu.

Demikian pula, method `unwrap` dan `expect` sangat berguna ketika kamu sedang membuat prototipe dan belum siap memutuskan cara menangani error. Keduanya meninggalkan penanda yang jelas di kodemu untuk saat kamu siap membuat programmu lebih tangguh.

Jika pemanggilan method gagal dalam sebuah pengujian, kamu ingin seluruh pengujian gagal, bahkan jika method tersebut bukan fungsionalitas yang sedang diuji. Karena `panic!` adalah cara sebuah pengujian ditandai sebagai gagal, memanggil `unwrap` atau `expect` adalah hal yang tepat untuk terjadi.

<!-- Old headings. Do not remove or links may break. -->

<a id="cases-in-which-you-have-more-information-than-the-compiler"></a>

### Ketika Kamu Memiliki Informasi Lebih Banyak daripada Kompilator

Juga tepat untuk memanggil `expect` ketika kamu memiliki logika lain yang memastikan bahwa `Result` akan memiliki nilai `Ok`, tetapi logika tersebut bukan sesuatu yang dipahami kompilator. Kamu tetap akan memiliki nilai `Result` yang perlu kamu tangani: Operasi yang kamu panggil secara umum tetap memiliki kemungkinan gagal, meskipun secara logika tidak mungkin dalam situasi spesifikmu. Jika kamu dapat memastikan dengan memeriksa kode secara manual bahwa kamu tidak akan pernah memiliki varian `Err`, sangat wajar untuk memanggil `expect` dan mendokumentasikan alasan mengapa kamu yakin tidak akan pernah memiliki varian `Err` dalam teks argumen. Berikut contohnya:

```rust
{{#rustdoc_include ../listings/ch09-error-handling/no-listing-08-unwrap-that-cant-fail/src/main.rs:here}}
```

Kita membuat instance `IpAddr` dengan mem-parsing string yang di-hardcode. Kita bisa melihat bahwa `127.0.0.1` adalah alamat IP yang valid, jadi tidak masalah menggunakan `expect` di sini. Namun, memiliki string yang di-hardcode dan valid tidak mengubah tipe kembalian dari method `parse`: Kita tetap mendapatkan nilai `Result`, dan kompilator tetap akan membuat kita menangani `Result` seolah-olah varian `Err` adalah kemungkinan, karena kompilator tidak cukup pintar untuk melihat bahwa string ini selalu merupakan alamat IP yang valid. Jika string alamat IP berasal dari pengguna alih-alih di-hardcode ke dalam program dan karena itu *memang* memiliki kemungkinan gagal, kita tentu ingin menangani `Result` dengan cara yang lebih kokoh. Menyebutkan asumsi bahwa alamat IP ini di-hardcode akan mendorong kita untuk mengubah `expect` menjadi kode penanganan error yang lebih baik jika, di masa depan, kita perlu mendapatkan alamat IP dari sumber lain.

### Pedoman untuk Penanganan Error

Sebaiknya kode kamu panic ketika ada kemungkinan kode kamu bisa berakhir dalam keadaan buruk. Dalam konteks ini, *keadaan buruk* adalah ketika suatu asumsi, jaminan, kontrak, atau invarian telah dilanggar, seperti ketika nilai yang tidak valid, nilai yang saling bertentangan, atau nilai yang hilang diberikan ke kodemu—ditambah satu atau lebih hal berikut:

- Keadaan buruk tersebut adalah sesuatu yang tidak terduga, berlawanan dengan sesuatu yang kemungkinan besar akan terjadi sesekali, seperti pengguna yang memasukkan data dengan format yang salah.
- Kodemu setelah titik ini perlu mengandalkan bahwa tidak berada dalam keadaan buruk ini, alih-alih memeriksa masalah di setiap langkah.
- Tidak ada cara yang baik untuk mengodekan informasi ini dalam tipe yang kamu gunakan. Kita akan mengerjakan contoh dari maksud kita di [“Mengodekan Keadaan dan Perilaku sebagai Tipe”][encoding]<!-- ignore --> di Bab 18.

Jika seseorang memanggil kodemu dan memberikan nilai yang tidak masuk akal, sebaiknya kamu mengembalikan error jika memungkinkan sehingga pengguna library dapat memutuskan apa yang ingin mereka lakukan dalam kasus itu. Namun, dalam kasus ketika melanjutkan bisa tidak aman atau berbahaya, pilihan terbaik mungkin adalah memanggil `panic!` dan memberi tahu orang yang menggunakan library-mu tentang bug dalam kode mereka sehingga mereka dapat memperbaikinya selama pengembangan. Demikian pula, `panic!` sering tepat jika kamu memanggil kode eksternal yang berada di luar kendalimu dan mengembalikan keadaan tidak valid yang tidak bisa kamu perbaiki.

Namun, ketika kegagalan memang diharapkan, lebih tepat mengembalikan `Result` daripada memanggil `panic!`. Contohnya termasuk parser yang diberi data dengan format yang salah atau permintaan HTTP yang mengembalikan status yang menunjukkan bahwa kamu telah mencapai batas laju (*rate limit*). Dalam kasus-kasus ini, mengembalikan `Result` menunjukkan bahwa kegagalan adalah kemungkinan yang diharapkan dan kode pemanggil harus memutuskan cara menanganinya.

Ketika kodemu melakukan operasi yang dapat membahayakan pengguna jika dipanggil menggunakan nilai yang tidak valid, kodemu harus memverifikasi terlebih dahulu bahwa nilainya valid dan panic jika nilainya tidak valid. Ini sebagian besar untuk alasan keamanan: Mencoba mengoperasikan data yang tidak valid dapat mengekspos kodemu pada kerentanan. Inilah alasan utama mengapa pustaka standar akan memanggil `panic!` jika kamu mencoba mengakses memori di luar batas: Mencoba mengakses memori yang bukan milik struktur data saat ini adalah masalah keamanan yang umum. Fungsi sering memiliki *kontrak*: Perilakunya hanya dijamin jika input memenuhi persyaratan tertentu. Panic ketika kontrak dilanggar masuk akal karena pelanggaran kontrak selalu menunjukkan bug di sisi pemanggil, dan itu bukan jenis error yang ingin kamu minta untuk ditangani secara eksplisit oleh kode pemanggil. Faktanya, tidak ada cara yang masuk akal bagi kode pemanggil untuk memulihkan diri; para *programmer* pemanggil perlu memperbaiki kodenya. Kontrak untuk suatu fungsi, terutama ketika pelanggaran akan menyebabkan panic, harus dijelaskan dalam dokumentasi API fungsi tersebut.

Namun, memiliki banyak pemeriksaan error di semua fungsimu akan bertele-tele dan menjengkelkan. Untungnya, kamu dapat menggunakan sistem tipe Rust (dan dengan demikian pemeriksaan tipe yang dilakukan kompilator) untuk melakukan banyak pemeriksaan untukmu. Jika fungsimu memiliki tipe tertentu sebagai parameter, kamu dapat melanjutkan logika kodemu dengan mengetahui bahwa kompilator sudah memastikan bahwa kamu memiliki nilai yang valid. Misalnya, jika kamu memiliki tipe alih-alih `Option`, programmu mengharapkan untuk memiliki *sesuatu* alih-alih *tidak ada apa-apa*. Kodemu kemudian tidak perlu menangani dua kasus untuk varian `Some` dan `None`: Ia hanya akan memiliki satu kasus untuk pasti memiliki nilai. Kode yang mencoba memberikan tidak ada apa-apa ke fungsimu bahkan tidak akan dapat dikompilasi, sehingga fungsimu tidak perlu memeriksa kasus itu saat runtime. Contoh lain adalah menggunakan tipe integer tanpa tanda seperti `u32`, yang memastikan bahwa parameter tidak pernah negatif.

<!-- Old headings. Do not remove or links may break. -->

<a id="creating-custom-types-for-validation"></a>

### Tipe Kustom untuk Validasi

Mari kita bawa ide menggunakan sistem tipe Rust untuk memastikan bahwa kita memiliki nilai yang valid selangkah lebih jauh dan lihat cara membuat tipe kustom untuk validasi. Ingat game tebak-tebakan di Bab 2, di mana kode kita meminta pengguna untuk menebak angka antara 1 dan 100. Kita tidak pernah memvalidasi bahwa tebakan pengguna berada di antara angka-angka tersebut sebelum membandingkannya dengan angka rahasia kita; kita hanya memvalidasi bahwa tebakannya positif. Dalam kasus ini, konsekuensinya tidak terlalu parah: Output kita “Too high” atau “Too low” tetap benar. Namun, akan menjadi peningkatan yang berguna untuk membimbing pengguna menuju tebakan yang valid dan memiliki perilaku yang berbeda ketika pengguna menebak angka yang di luar rentang dibandingkan ketika pengguna mengetik, misalnya, huruf.

Salah satu cara untuk melakukan ini adalah dengan mem-parsing tebakan sebagai `i32` alih-alih hanya `u32` agar dapat mengizinkan angka yang berpotensi negatif, lalu menambahkan pemeriksaan bahwa angka berada dalam rentang, seperti ini:

<figure class="listing">
<span class="file-name">Nama file: src/main.rs</span>


```rust,ignore
{{#rustdoc_include ../listings/ch09-error-handling/no-listing-09-guess-out-of-range/src/main.rs:here}}
```


</figure>

Ekspresi `if` memeriksa apakah nilai kita berada di luar rentang, memberi tahu pengguna tentang masalahnya, dan memanggil `continue` untuk memulai iterasi berikutnya dari loop dan meminta tebakan lain. Setelah ekspresi `if`, kita dapat melanjutkan dengan perbandingan antara `guess` dan angka rahasia, dengan mengetahui bahwa `guess` berada di antara 1 dan 100.

Namun, ini bukan solusi yang ideal: Jika sangat krusial bahwa program hanya beroperasi pada nilai antara 1 dan 100, dan ada banyak fungsi dengan persyaratan ini, memiliki pemeriksaan seperti ini di setiap fungsi akan membosankan (dan mungkin memengaruhi performa).

Sebagai gantinya, kita dapat membuat tipe baru dalam modul khusus dan menempatkan validasi dalam sebuah fungsi untuk membuat instance dari tipe tersebut, alih-alih mengulang validasi di mana-mana. Dengan begitu, aman bagi fungsi untuk menggunakan tipe baru dalam signature-nya dan dengan yakin menggunakan nilai yang mereka terima. Kode 9-13 menunjukkan salah satu cara untuk mendefinisikan tipe `Guess` yang hanya akan membuat instance `Guess` jika fungsi `new` menerima nilai antara 1 dan 100.

<figure class="listing" id="listing-9-13">
<span class="file-name">Nama file: src/guessing_game.rs</span>


```rust
{{#rustdoc_include ../listings/ch09-error-handling/listing-09-13/src/guessing_game.rs}}
```


<figcaption>Kode 9-13: Tipe <code>Guess</code> yang hanya akan melanjutkan dengan nilai antara 1 dan 100</figcaption>
</figure>

Perhatikan bahwa kode di *src/guessing_game.rs* ini bergantung pada penambahan deklarasi modul `mod guessing_game;` di *src/lib.rs* yang belum kita tampilkan di sini. Di dalam file modul baru ini, kita mendefinisikan struct bernama `Guess` yang memiliki field bernama `value` yang menyimpan `i32`. Di sinilah angka akan disimpan.

Kemudian, kita mengimplementasikan fungsi asosiasi bernama `new` pada `Guess` yang membuat instance nilai `Guess`. Fungsi `new` didefinisikan memiliki satu parameter bernama `value` bertipe `i32` dan mengembalikan `Guess`. Kode di badan fungsi `new` menguji `value` untuk memastikan nilainya antara 1 dan 100. Jika `value` tidak lolos pengujian ini, kita memanggil `panic!`, yang akan memberi tahu programmer yang menulis kode pemanggil bahwa mereka memiliki bug yang perlu diperbaiki, karena membuat `Guess` dengan `value` di luar rentang ini akan melanggar kontrak yang diandalkan oleh `Guess::new`. Kondisi di mana `Guess::new` mungkin panic seharusnya dibahas dalam dokumentasi API yang menghadap publik; kita akan membahas konvensi dokumentasi yang menunjukkan kemungkinan `panic!` dalam dokumentasi API yang kamu buat di Bab 14. Jika `value` lolos pengujian, kita membuat `Guess` baru dengan field `value` diatur ke parameter `value` dan mengembalikan `Guess`.

Selanjutnya, kita mengimplementasikan method bernama `value` yang meminjam `self`, tidak memiliki parameter lain, dan mengembalikan `i32`. Jenis method seperti ini kadang disebut *getter* karena tujuannya adalah untuk mengambil beberapa data dari field-nya dan mengembalikannya. Method publik ini diperlukan karena field `value` dari struct `Guess` bersifat privat. Penting bahwa field `value` bersifat privat sehingga kode yang menggunakan struct `Guess` tidak diizinkan untuk mengatur `value` secara langsung: Kode di luar modul `guessing_game` *harus* menggunakan fungsi `Guess::new` untuk membuat instance `Guess`, sehingga memastikan bahwa tidak ada cara bagi `Guess` untuk memiliki `value` yang belum diperiksa oleh kondisi dalam fungsi `Guess::new`.

Sebuah fungsi yang memiliki parameter atau mengembalikan hanya angka antara 1 dan 100 kemudian dapat mendeklarasikan dalam signature-nya bahwa ia menerima atau mengembalikan `Guess` alih-alih `i32` dan tidak perlu melakukan pemeriksaan tambahan apa pun di badannya.

## Ringkasan

Fitur penanganan error Rust dirancang untuk membantumu menulis kode yang lebih tangguh. Makro `panic!` memberi sinyal bahwa programmu berada dalam keadaan yang tidak dapat ditangani dan memungkinkanmu memberi tahu proses untuk berhenti alih-alih mencoba melanjutkan dengan nilai yang tidak valid atau salah. Enum `Result` menggunakan sistem tipe Rust untuk menunjukkan bahwa operasi mungkin gagal dengan cara yang dapat dipulihkan oleh kodemu. Kamu juga dapat menggunakan `Result` untuk memberi tahu kode yang memanggil kodemu bahwa ia juga perlu menangani kemungkinan keberhasilan atau kegagalan. Menggunakan `panic!` dan `Result` dalam situasi yang tepat akan membuat kodemu lebih andal dalam menghadapi masalah yang tak terhindarkan.

Sekarang setelah kamu melihat cara-cara berguna pustaka standar menggunakan generic dengan enum `Option` dan `Result`, kita akan membahas cara kerja generic dan bagaimana kamu dapat menggunakannya dalam kodemu.

[encoding]: ch18-03-oo-design-patterns.html#encoding-states-and-behavior-as-types
