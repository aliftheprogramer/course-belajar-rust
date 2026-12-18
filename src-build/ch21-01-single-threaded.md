## Membangun Web Server Single-Threaded

Kita akan mulai dengan membuat web server single-threaded berfungsi. Sebelum kita mulai, mari kita lihat gambaran singkat tentang protokol-protokol yang terlibat dalam membangun web server. Detail protokol ini berada di luar cakupan buku ini, tetapi gambaran singkat akan memberimu informasi yang kamu butuhkan.

Dua protokol utama dalam web server adalah _Hypertext Transfer Protocol_ _(HTTP)_ dan _Transmission Control Protocol_ _(TCP)_. Kedua protokol ini adalah protokol _request-response_, yang berarti _client_ memulai permintaan dan _server_ mendengarkan permintaan tersebut lalu memberikan respons kepada client. Isi dari permintaan dan respons tersebut ditentukan oleh protokol.

TCP adalah protokol tingkat lebih rendah yang menjelaskan detail bagaimana informasi berpindah dari satu server ke server lain, tetapi tidak menentukan informasi itu sendiri. HTTP dibangun di atas TCP dengan mendefinisikan isi dari permintaan dan respons. Secara teknis, HTTP dapat digunakan dengan protokol lain, tetapi pada sebagian besar kasus, HTTP mengirim datanya melalui TCP. Kita akan bekerja dengan byte mentah dari permintaan dan respons TCP serta HTTP.

### Mendengarkan Koneksi TCP

Web server kita perlu mendengarkan koneksi TCP, jadi itulah bagian pertama yang akan kita kerjakan. Pustaka standar menyediakan modul `std::net` yang memungkinkan kita melakukan ini. Mari kita buat proyek baru dengan cara yang biasa:

```console
$ cargo new hello
     Created binary (application) `hello` project
$ cd hello
```

Sekarang, masukkan kode di Daftar Kode 21-1 ke dalam _src/main.rs_ untuk memulai. Kode ini akan mendengarkan di alamat lokal `127.0.0.1:7878` untuk aliran TCP yang masuk. Ketika menerima aliran masuk, kode ini akan mencetak `Connection established!`.

<figure class="listing" id="listing-21-1">
<span class="file-name">Nama file: src/main.rs</span>


```rust,no_run
{{#rustdoc_include ../listings/ch21-web-server/listing-21-01/src/main.rs}}
```


<figcaption>Kode 21-1: Mendengarkan aliran masuk dan mencetak pesan ketika kita menerima sebuah aliran</figcaption>
</figure>

Dengan menggunakan `TcpListener`, kita dapat mendengarkan koneksi TCP di alamat `127.0.0.1:7878`. Dalam alamat tersebut, bagian sebelum titik dua adalah alamat IP yang merepresentasikan komputermu (ini sama di setiap komputer dan tidak merepresentasikan komputer penulis secara khusus), dan `7878` adalah port. Kita memilih port ini karena dua alasan: HTTP biasanya tidak diterima di port ini, sehingga server kita kecil kemungkinannya bentrok dengan web server lain yang mungkin berjalan di komputermu, dan 7878 jika diketik di ponsel akan membentuk kata _rust_.

Fungsi `bind` dalam skenario ini bekerja seperti fungsi `new` karena ia akan mengembalikan instance `TcpListener` yang baru. Fungsi ini dinamakan `bind` karena dalam jaringan, menghubungkan diri ke sebuah port untuk mendengarkan dikenal sebagai “binding to a port” (mengikat ke sebuah port).

Fungsi `bind` mengembalikan `Result<T, E>`, yang menunjukkan bahwa proses binding bisa gagal, misalnya jika kita menjalankan dua instance program kita sehingga ada dua program yang mendengarkan di port yang sama. Karena kita menulis server dasar hanya untuk tujuan belajar, kita tidak akan repot menangani jenis error seperti ini; sebagai gantinya, kita menggunakan `unwrap` untuk menghentikan program jika terjadi error.

Method `incoming` pada `TcpListener` mengembalikan sebuah iterator yang memberi kita urutan aliran (lebih tepatnya, aliran bertipe `TcpStream`). Satu _stream_ merepresentasikan koneksi terbuka antara client dan server. _Connection_ adalah nama untuk keseluruhan proses permintaan dan respons, di mana client terhubung ke server, server menghasilkan respons, dan server menutup koneksi. Dengan demikian, kita akan membaca dari `TcpStream` untuk melihat apa yang dikirim client lalu menulis respons kita ke aliran untuk mengirim data kembali ke client. Secara keseluruhan, loop `for` ini akan memproses setiap koneksi secara bergiliran dan menghasilkan serangkaian aliran untuk kita tangani.

Untuk saat ini, penanganan aliran kita hanya terdiri dari pemanggilan `unwrap` untuk menghentikan program jika aliran memiliki error; jika tidak ada error, program akan mencetak sebuah pesan. Kita akan menambahkan fungsionalitas lebih lanjut untuk kasus sukses di daftar kode berikutnya. Alasan kita mungkin menerima error dari method `incoming` ketika client terhubung ke server adalah karena kita sebenarnya tidak mengiterasi koneksi. Sebaliknya, kita mengiterasi _percobaan koneksi_. Koneksi mungkin tidak berhasil karena berbagai alasan, banyak di antaranya bergantung pada sistem operasi. Misalnya, banyak sistem operasi memiliki batas jumlah koneksi terbuka simultan yang dapat mereka dukung; percobaan koneksi baru di luar jumlah tersebut akan menghasilkan error sampai beberapa koneksi terbuka ditutup.

Mari kita coba menjalankan kode ini! Jalankan `cargo run` di terminal lalu buka _127.0.0.1:7878_ di browser web. Browser akan menampilkan pesan error seperti “Connection reset” karena server saat ini belum mengirim data kembali. Namun, ketika kamu melihat terminal, kamu seharusnya melihat beberapa pesan yang tercetak ketika browser terhubung ke server!

```text
     Running `target/debug/hello`
Connection established!
Connection established!
Connection established!
```

Terkadang kamu akan melihat beberapa pesan tercetak untuk satu permintaan browser; alasannya bisa jadi karena browser meminta halaman sekaligus meminta sumber daya lain, seperti ikon _favicon.ico_ yang muncul di tab browser.

Bisa juga browser mencoba terhubung ke server beberapa kali karena server tidak merespons dengan data apa pun. Ketika `stream` keluar dari scope dan di-drop di akhir loop, koneksi ditutup sebagai bagian dari implementasi `drop`. Browser terkadang menangani koneksi yang tertutup dengan mencoba ulang, karena masalahnya mungkin bersifat sementara.

Browser juga terkadang membuka beberapa koneksi ke server tanpa mengirim permintaan apa pun, agar jika mereka *kemudian* mengirim permintaan, permintaan itu dapat berjalan lebih cepat. Ketika ini terjadi, server kita akan melihat setiap koneksi, terlepas dari ada atau tidaknya permintaan melalui koneksi tersebut. Banyak versi browser berbasis Chrome, misalnya, melakukan ini; kamu dapat menonaktifkan optimisasi tersebut dengan menggunakan mode penjelajahan pribadi atau dengan menggunakan browser lain.

Faktor yang penting adalah kita telah berhasil mendapatkan sebuah handle ke koneksi TCP!

Ingat untuk menghentikan program dengan menekan <kbd>ctrl</kbd>-<kbd>C</kbd> ketika kamu selesai menjalankan versi kode tertentu. Lalu, jalankan ulang program dengan perintah `cargo run` setiap kali kamu membuat perubahan kode, untuk memastikan kamu menjalankan kode yang paling baru.

### Membaca Permintaan

Mari kita implementasikan fungsionalitas untuk membaca permintaan dari browser! Untuk memisahkan tanggung jawab antara terlebih dahulu mendapatkan koneksi lalu melakukan sesuatu dengan koneksi tersebut, kita akan memulai fungsi baru untuk memproses koneksi. Dalam fungsi baru `handle_connection` ini, kita akan membaca data dari aliran TCP dan mencetaknya agar kita dapat melihat data yang dikirim dari browser. Ubah kodenya agar terlihat seperti Daftar Kode 21-2.

<figure class="listing" id="listing-21-2">
<span class="file-name">Nama file: src/main.rs</span>


```rust,no_run
{{#rustdoc_include ../listings/ch21-web-server/listing-21-02/src/main.rs}}
```


<figcaption>Kode 21-2: Membaca dari <code>TcpStream</code> dan mencetak datanya</figcaption>
</figure>

Kita membawa `std::io::BufReader` dan `std::io::prelude` ke dalam scope agar dapat mengakses trait dan tipe yang memungkinkan kita membaca dari dan menulis ke aliran. Di dalam loop `for` pada fungsi `main`, alih-alih mencetak pesan yang menyatakan bahwa kita membuat koneksi, sekarang kita memanggil fungsi baru `handle_connection` dan meneruskan `stream` ke dalamnya.

Dalam fungsi `handle_connection`, kita membuat instance `BufReader` baru yang membungkus referensi ke `stream`. `BufReader` menambahkan buffering dengan mengelola pemanggilan method trait `std::io::Read` untuk kita.

Kita membuat variabel bernama `http_request` untuk mengumpulkan baris-baris permintaan yang dikirim browser ke server kita. Kita menunjukkan bahwa kita ingin mengumpulkan baris-baris ini dalam sebuah vector dengan menambahkan anotasi tipe `Vec<_>`.

`BufReader` mengimplementasikan trait `std::io::BufRead`, yang menyediakan method `lines`. Method `lines` mengembalikan iterator dari `Result<String, std::io::Error>` dengan memecah aliran data setiap kali ia menemukan byte newline. Untuk mendapatkan setiap `String`, kita menggunakan `map` dan `unwrap` pada setiap `Result`. `Result` bisa berupa error jika datanya bukan UTF-8 yang valid atau jika terjadi masalah saat membaca dari aliran. Sekali lagi, program produksi seharusnya menangani error ini dengan lebih anggun, tetapi kita memilih untuk menghentikan program ketika terjadi error demi kesederhanaan.

Browser menandai akhir dari permintaan HTTP dengan mengirim dua karakter newline berturut-turut, jadi untuk mendapatkan satu permintaan dari aliran, kita mengambil baris-baris sampai kita mendapatkan baris yang berupa string kosong. Setelah kita mengumpulkan baris-baris ke dalam vector, kita mencetaknya menggunakan format debug yang rapi agar kita dapat melihat instruksi yang dikirim browser web ke server kita.

Mari kita coba kode ini! Jalankan program dan buat permintaan di browser web lagi. Perhatikan bahwa kita masih akan mendapatkan halaman error di browser, tetapi keluaran program kita di terminal sekarang akan terlihat mirip dengan ini:

<!-- manual-regeneration
cd listings/ch21-web-server/listing-21-02
cargo run
make a request to 127.0.0.1:7878
Can't automate because the output depends on making requests
-->

```console
$ cargo run
   Compiling hello v0.1.0 (file:///projects/hello)
    Finished `dev` profile [unoptimized + debuginfo] target(s) in 0.42s
     Running `target/debug/hello`
Request: [
    "GET / HTTP/1.1",
    "Host: 127.0.0.1:7878",
    "User-Agent: Mozilla/5.0 (Macintosh; Intel Mac OS X 10.15; rv:99.0) Gecko/20100101 Firefox/99.0",
    "Accept: text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,*/*;q=0.8",
    "Accept-Language: en-US,en;q=0.5",
    "Accept-Encoding: gzip, deflate, br",
    "DNT: 1",
    "Connection: keep-alive",
    "Upgrade-Insecure-Requests: 1",
    "Sec-Fetch-Dest: document",
    "Sec-Fetch-Mode: navigate",
    "Sec-Fetch-Site: none",
    "Sec-Fetch-User: ?1",
    "Cache-Control: max-age=0",
]
```

Bergantung pada browser-mu, keluaran yang kamu dapatkan mungkin sedikit berbeda. Sekarang setelah kita mencetak data permintaan, kita dapat melihat mengapa kita mendapatkan beberapa koneksi dari satu permintaan browser dengan melihat path setelah `GET` di baris pertama permintaan. Jika koneksi yang berulang semuanya meminta _/_, kita tahu bahwa browser terus-menerus mencoba mengambil _/_ karena tidak mendapatkan respons dari program kita.

Mari kita uraikan data permintaan ini untuk memahami apa yang diminta browser dari program kita.

<!-- Old headings. Do not remove or links may break. -->

<a id="a-closer-look-at-an-http-request"></a>
<a id="looking-closer-at-an-http-request"></a>

### Melihat Lebih Dekat Permintaan HTTP

HTTP adalah protokol berbasis teks, dan sebuah permintaan memiliki format seperti ini:

```text
Method Request-URI HTTP-Version CRLF
headers CRLF
message-body
```

Baris pertama adalah _request line_ yang berisi informasi tentang apa yang diminta client. Bagian pertama dari request line menunjukkan method yang digunakan, seperti `GET` atau `POST`, yang menjelaskan bagaimana client membuat permintaan ini. Client kita menggunakan permintaan `GET`, yang berarti ia meminta informasi.

Bagian berikutnya dari request line adalah _/_, yang menunjukkan _uniform resource identifier_ _(URI)_ yang diminta client: URI hampir sama dengan _uniform resource locator_ _(URL)_, tetapi tidak persis sama. Perbedaan antara URI dan URL tidak penting untuk tujuan kita di bab ini, tetapi spesifikasi HTTP menggunakan istilah _URI_, jadi kita cukup membayangkan _URL_ sebagai pengganti _URI_ di sini.

Bagian terakhir adalah versi HTTP yang digunakan client, lalu request line diakhiri dengan urutan CRLF. (_CRLF_ adalah singkatan dari _carriage return_ dan _line feed_, yang merupakan istilah dari zaman mesin tik!) Urutan CRLF juga dapat ditulis sebagai `\r\n`, di mana `\r` adalah carriage return dan `\n` adalah line feed. _Urutan CRLF_ memisahkan request line dari sisa data permintaan. Perhatikan bahwa ketika CRLF dicetak, kita melihat baris baru dimulai alih-alih `\r\n`.

Melihat data request line yang kita terima dari menjalankan program kita sejauh ini, kita melihat bahwa `GET` adalah method-nya, _/_ adalah request URI, dan `HTTP/1.1` adalah versinya.

Setelah request line, baris-baris berikutnya yang dimulai dari `Host:` dan seterusnya adalah header. Permintaan `GET` tidak memiliki body.

Cobalah membuat permintaan dari browser lain atau meminta alamat yang berbeda, seperti _127.0.0.1:7878/test_, untuk melihat bagaimana data permintaan berubah.

Sekarang kita tahu apa yang diminta browser, mari kita kirimkan beberapa data kembali!

### Menulis Respons

Kita akan mengimplementasikan pengiriman data sebagai respons terhadap permintaan client. Respons memiliki format berikut:

```text
HTTP-Version Status-Code Reason-Phrase CRLF
headers CRLF
message-body
```

Baris pertama adalah _status line_ yang berisi versi HTTP yang digunakan dalam respons, kode status numerik yang merangkum hasil permintaan, dan reason phrase yang memberikan deskripsi teks dari kode status tersebut. Setelah urutan CRLF terdapat header apa pun, urutan CRLF lain, dan body dari respons.

Berikut adalah contoh respons yang menggunakan HTTP versi 1.1 dan memiliki kode status 200, reason phrase OK, tanpa header, dan tanpa body:

```text
HTTP/1.1 200 OK\r\n\r\n
```

Kode status 200 adalah respons sukses standar. Teks tersebut adalah respons HTTP sukses yang sangat kecil. Mari kita tulis ini ke aliran sebagai respons kita terhadap permintaan yang berhasil! Dari fungsi `handle_connection`, hapus `println!` yang mencetak data permintaan dan gantikan dengan kode di Daftar Kode 21-3.

<figure class="listing" id="listing-21-3">
<span class="file-name">Nama file: src/main.rs</span>


```rust,no_run
{{#rustdoc_include ../listings/ch21-web-server/listing-21-03/src/main.rs:here}}
```


<figcaption>Kode 21-3: Menulis respons HTTP sukses yang sangat kecil ke aliran</figcaption>
</figure>

Baris baru pertama mendefinisikan variabel `response` yang menyimpan data pesan sukses. Kemudian, kita memanggil `as_bytes` pada `response` untuk mengubah data string menjadi byte. Method `write_all` pada `stream` menerima `&[u8]` dan mengirim byte tersebut langsung melalui koneksi. Karena operasi `write_all` bisa gagal, kita menggunakan `unwrap` pada hasil error seperti sebelumnya. Sekali lagi, dalam aplikasi nyata, kamu akan menambahkan penanganan error di sini.

Dengan perubahan ini, mari kita jalankan kode kita dan buat permintaan. Kita tidak lagi mencetak data apa pun ke terminal, jadi kita tidak akan melihat keluaran apa pun selain keluaran dari Cargo. Ketika kamu membuka _127.0.0.1:7878_ di browser web, kamu seharusnya mendapatkan halaman kosong alih-alih error. Kamu baru saja menulis dengan tangan kode untuk menerima permintaan HTTP dan mengirim respons!

### Mengembalikan HTML Sungguhan

Mari kita implementasikan fungsionalitas untuk mengembalikan lebih dari sekadar halaman kosong. Buat file baru _hello.html_ di root direktori proyekmu, bukan di direktori _src_. Kamu bisa memasukkan HTML apa pun yang kamu inginkan; Daftar Kode 21-4 menunjukkan salah satu kemungkinan.

<figure class="listing" id="listing-21-4">
<span class="file-name">Nama file: hello.html</span>


```html
{{#include ../listings/ch21-web-server/listing-21-05/hello.html}}
```


<figcaption>Kode 21-4: Contoh file HTML yang akan dikembalikan dalam sebuah respons</figcaption>
</figure>

Ini adalah dokumen HTML5 minimal dengan sebuah heading dan beberapa teks. Untuk mengembalikan ini dari server ketika sebuah permintaan diterima, kita akan memodifikasi `handle_connection` seperti ditunjukkan pada Daftar Kode 21-5 untuk membaca file HTML, menambahkannya ke respons sebagai body, dan mengirimnya.

<figure class="listing" id="listing-21-5">
<span class="file-name">Nama file: src/main.rs</span>


```rust,no_run
{{#rustdoc_include ../listings/ch21-web-server/listing-21-05/src/main.rs:here}}
```


<figcaption>Kode 21-5: Mengirim isi dari <em>hello.html</em> sebagai body respons</figcaption>
</figure>

Kita telah menambahkan `fs` ke pernyataan `use` untuk membawa modul sistem berkas pustaka standar ke dalam scope. Kode untuk membaca isi file ke dalam string seharusnya sudah tidak asing; kita menggunakannya ketika membaca isi file untuk proyek I/O kita di Daftar Kode 12-4.

Selanjutnya, kita menggunakan `format!` untuk menambahkan isi file sebagai body respons sukses. Untuk memastikan respons HTTP yang valid, kita menambahkan header `Content-Length`, yang diatur ke ukuran body respons kita—dalam kasus ini, ukuran `hello.html`.

Jalankan kode ini dengan `cargo run` dan buka _127.0.0.1:7878_ di browser; kamu seharusnya melihat HTML-mu ditampilkan!

Saat ini, kita mengabaikan data permintaan di `http_request` dan hanya mengirimkan kembali isi file HTML secara tanpa syarat. Artinya, jika kamu mencoba meminta _127.0.0.1:7878/something-else_ di browser, kamu tetap akan mendapatkan respons HTML yang sama. Untuk saat ini, server kita sangat terbatas dan tidak melakukan apa yang dilakukan kebanyakan web server. Kita ingin menyesuaikan respons kita berdasarkan permintaan, dan hanya mengirim kembali file HTML untuk permintaan yang well-formed ke _/_.

### Memvalidasi Permintaan dan Merespons Secara Selektif

Saat ini, web server kita akan mengembalikan HTML di dalam file apa pun yang diminta client. Mari kita tambahkan fungsionalitas untuk memeriksa bahwa browser meminta _/_ sebelum mengembalikan file HTML, dan mengembalikan error jika browser meminta hal lain. Untuk ini, kita perlu memodifikasi `handle_connection`, seperti ditunjukkan pada Daftar Kode 21-6. Kode baru ini memeriksa isi permintaan yang diterima terhadap apa yang kita ketahui tentang bentuk permintaan untuk _/_ dan menambahkan blok `if` dan `else` untuk memperlakukan permintaan secara berbeda.

<figure class="listing" id="listing-21-6">
<span class="file-name">Nama file: src/main.rs</span>


```rust,no_run
{{#rustdoc_include ../listings/ch21-web-server/listing-21-06/src/main.rs:here}}
```


<figcaption>Kode 21-6: Menangani permintaan ke <em>/</em> secara berbeda dari permintaan lainnya</figcaption>
</figure>

Kita hanya akan melihat baris pertama dari permintaan HTTP, jadi alih-alih membaca seluruh permintaan ke dalam vector, kita memanggil `next` untuk mendapatkan item pertama dari iterator. `unwrap` pertama menangani `Option` dan menghentikan program jika iterator tidak memiliki item. `unwrap` kedua menangani `Result` dan memiliki efek yang sama dengan `unwrap` yang ada di `map` yang ditambahkan pada Daftar Kode 21-2.

Selanjutnya, kita memeriksa `request_line` untuk melihat apakah sama dengan request line dari permintaan GET ke path _/_. Jika ya, blok `if` mengembalikan isi dari file HTML kita.

Jika `request_line` _tidak_ sama dengan permintaan GET ke path _/_, artinya kita menerima permintaan lain. Kita akan menambahkan kode ke blok `else` sebentar lagi untuk merespons semua permintaan lainnya.

Jalankan kode ini sekarang dan minta _127.0.0.1:7878_; kamu seharusnya mendapatkan HTML di _hello.html_. Jika kamu membuat permintaan lain, seperti _127.0.0.1:7878/something-else_, kamu akan mendapatkan error koneksi seperti yang kamu lihat ketika menjalankan kode di Daftar Kode 21-1 dan Daftar Kode 21-2.

Sekarang mari kita tambahkan kode di Daftar Kode 21-7 ke blok `else` untuk mengembalikan respons dengan kode status 404, yang menandakan bahwa konten untuk permintaan tersebut tidak ditemukan. Kita juga akan mengembalikan beberapa HTML untuk halaman yang akan dirender di browser yang menunjukkan respons kepada pengguna akhir.

<figure class="listing" id="listing-21-7">
<span class="file-name">Nama file: src/main.rs</span>


```rust,no_run
{{#rustdoc_include ../listings/ch21-web-server/listing-21-07/src/main.rs:here}}
```


<figcaption>Kode 21-7: Merespons dengan kode status 404 dan halaman error jika selain <em>/</em> yang diminta</figcaption>
</figure>

Di sini, respons kita memiliki status line dengan kode status 404 dan reason phrase `NOT FOUND`. Body respons akan berupa HTML di dalam file _404.html_. Kamu perlu membuat file _404.html_ di samping _hello.html_ untuk halaman error; sekali lagi, silakan gunakan HTML apa pun yang kamu inginkan, atau gunakan contoh HTML di Daftar Kode 21-8.

<figure class="listing" id="listing-21-8">
<span class="file-name">Nama file: 404.html</span>


```html
{{#include ../listings/ch21-web-server/listing-21-07/404.html}}
```


<figcaption>Kode 21-8: Contoh konten untuk halaman yang dikirim kembali pada respons 404 apa pun</figcaption>
</figure>

Dengan perubahan ini, jalankan server kamu lagi. Meminta _127.0.0.1:7878_ seharusnya mengembalikan isi _hello.html_, dan permintaan lain, seperti _127.0.0.1:7878/foo_, seharusnya mengembalikan HTML error dari _404.html_.

<!-- Old headings. Do not remove or links may break. -->

<a id="a-touch-of-refactoring"></a>

### Refactoring

Saat ini, blok `if` dan `else` memiliki banyak pengulangan: keduanya membaca file dan menulis isi file ke aliran. Satu-satunya perbedaan adalah status line dan nama file. Mari kita buat kodenya lebih ringkas dengan memisahkan perbedaan tersebut ke dalam baris `if` dan `else` terpisah yang akan menetapkan nilai status line dan nama file ke variabel; lalu kita dapat menggunakan variabel tersebut secara tanpa syarat dalam kode untuk membaca file dan menulis respons. Daftar Kode 21-9 menunjukkan kode hasilnya setelah mengganti blok `if` dan `else` yang besar.

<figure class="listing" id="listing-21-9">
<span class="file-name">Nama file: src/main.rs</span>


```rust,no_run
{{#rustdoc_include ../listings/ch21-web-server/listing-21-09/src/main.rs:here}}
```


<figcaption>Kode 21-9: Me-refactor blok <code>if</code> dan <code>else</code> agar hanya berisi kode yang berbeda antara kedua kasus</figcaption>
</figure>

Sekarang blok `if` dan `else` hanya mengembalikan nilai yang sesuai untuk status line dan nama file dalam sebuah tuple; kemudian kita menggunakan destructuring untuk menetapkan kedua nilai ini ke `status_line` dan `filename` dengan menggunakan sebuah pola dalam pernyataan `let`, seperti yang dibahas di Bab 19.

Kode yang sebelumnya terduplikasi sekarang berada di luar blok `if` dan `else` dan menggunakan variabel `status_line` dan `filename`. Ini membuat perbedaan antara kedua kasus lebih mudah dilihat, dan artinya kita hanya memiliki satu tempat untuk memperbarui kode jika kita ingin mengubah cara pembacaan file dan penulisan respons bekerja. Perilaku kode di Daftar Kode 21-9 akan sama dengan yang ada di Daftar Kode 21-7.

Hebat! Sekarang kita memiliki web server sederhana dalam sekitar 40 baris kode Rust yang merespons satu permintaan dengan halaman konten dan merespons semua permintaan lain dengan respons 404.

Saat ini, server kita berjalan di satu thread, yang berarti hanya dapat melayani satu permintaan dalam satu waktu. Mari kita periksa bagaimana hal itu bisa menjadi masalah dengan mensimulasikan beberapa permintaan yang lambat. Setelah itu, kita akan memperbaikinya agar server kita dapat menangani beberapa permintaan sekaligus.
