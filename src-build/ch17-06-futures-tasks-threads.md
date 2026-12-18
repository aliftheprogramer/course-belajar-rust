## Menyatukan Semuanya: Future, Task, dan Thread

Seperti yang kita lihat di [Bab 16][ch16]<!-- ignore -->, *thread* menyediakan satu pendekatan untuk konkurensi. Kita sudah melihat pendekatan lain di bab ini: menggunakan async dengan future dan stream. Jika kamu bertanya-tanya kapan harus memilih satu metode daripada yang lain, jawabannya: tergantung! Dan dalam banyak kasus, pilihannya bukan *thread* _atau_ async, melainkan *thread* _dan_ async.

Banyak sistem operasi telah menyediakan model konkurensi berbasis *thread* selama beberapa dekade, dan banyak bahasa pemrograman mendukungnya sebagai hasilnya. Namun, model-model ini tidak lepas dari *trade-off*. Di banyak sistem operasi, mereka menggunakan cukup banyak memori untuk setiap *thread*. *Thread* juga hanya menjadi pilihan ketika sistem operasi dan perangkat kerasmu mendukungnya. Tidak seperti komputer desktop dan *mobile* arus utama, beberapa sistem tertanam bahkan tidak memiliki OS, sehingga juga tidak memiliki *thread*.

Model async memberikan serangkaian *trade-off* yang berbeda—dan pada akhirnya saling melengkapi. Dalam model async, operasi konkuren tidak memerlukan *thread* sendiri. Sebaliknya, mereka dapat berjalan di atas *task*, seperti ketika kita menggunakan `trpl::spawn_task` untuk memulai pekerjaan dari fungsi sinkron di bagian stream. *Task* mirip dengan *thread*, tetapi alih-alih dikelola oleh sistem operasi, ia dikelola oleh kode tingkat *library*: *runtime*.

Ada alasan mengapa API untuk men-*spawn* *thread* dan men-*spawn* *task* sangat mirip. *Thread* berfungsi sebagai batas untuk sekumpulan operasi sinkron; konkurensi dimungkinkan _di antara_ *thread*. *Task* berfungsi sebagai batas untuk sekumpulan operasi _asinkron_; konkurensi dimungkinkan baik _di antara_ maupun _di dalam_ *task*, karena sebuah *task* dapat berpindah di antara future di badannya. Terakhir, future adalah unit konkurensi paling granular di Rust, dan setiap future dapat merepresentasikan sebuah pohon dari future lain. *Runtime*—khususnya, *executor*-nya—mengelola *task*, dan *task* mengelola future. Dalam hal itu, *task* mirip dengan *thread* ringan yang dikelola *runtime*, dengan kemampuan tambahan yang berasal dari dikelola oleh *runtime* alih-alih oleh sistem operasi.

Ini tidak berarti bahwa *task* async selalu lebih baik daripada *thread* (atau sebaliknya). Konkurensi dengan *thread* dalam beberapa hal adalah model pemrograman yang lebih sederhana daripada konkurensi dengan `async`. Itu bisa menjadi kekuatan atau kelemahan. *Thread* agak bersifat “tembak dan lupakan”; mereka tidak memiliki padanan asli untuk future, sehingga mereka hanya berjalan sampai selesai tanpa diinterupsi kecuali oleh sistem operasi itu sendiri.

Ternyata, *thread* dan *task* sering bekerja sangat baik bersama, karena *task* dapat (setidaknya di beberapa *runtime*) dipindahkan di antara *thread*. Bahkan, di balik layar, *runtime* yang sudah kita gunakan—termasuk fungsi `spawn_blocking` dan `spawn_task`—secara default bersifat *multithreaded*! Banyak *runtime* menggunakan pendekatan yang disebut _work stealing_ untuk memindahkan *task* secara transparan di antara *thread*, berdasarkan seberapa sibuk *thread-thread* tersebut saat ini, untuk meningkatkan performa keseluruhan sistem. Pendekatan itu sebenarnya membutuhkan *thread* _dan_ *task*, dan karenanya juga future.

Ketika memikirkan metode mana yang harus digunakan kapan, pertimbangkan aturan praktis berikut:

- Jika pekerjaannya _sangat dapat diparalelkan_ (yaitu, terikat CPU), seperti memproses sekumpulan data di mana setiap bagian dapat diproses secara terpisah, *thread* adalah pilihan yang lebih baik.
- Jika pekerjaannya _sangat konkuren_ (yaitu, terikat I/O), seperti menangani pesan dari banyak sumber berbeda yang mungkin datang pada interval atau laju yang berbeda-beda, async adalah pilihan yang lebih baik.

Dan jika kamu membutuhkan paralelisme sekaligus konkurensi, kamu tidak harus memilih antara *thread* dan async. Kamu dapat menggunakannya bersama-sama dengan bebas, membiarkan masing-masing memainkan peran yang paling cocok untuknya. Misalnya, Kode 17-25 menunjukkan contoh yang cukup umum dari perpaduan semacam ini dalam kode Rust dunia nyata.

<figure class="listing" id="listing-17-25">
<span class="file-name">Nama file: src/main.rs</span>


```rust
{{#rustdoc_include ../listings/ch17-async-await/listing-17-25/src/main.rs:all}}
```


<figcaption>Kode 17-25: Mengirim pesan dengan kode blocking di sebuah thread dan menunggu pesan-pesan tersebut di dalam blok async</figcaption>
</figure>

Kita mulai dengan membuat *channel* async, lalu men-*spawn* sebuah *thread* yang mengambil _ownership_ sisi pengirim dari *channel* tersebut menggunakan kata kunci `move`. Di dalam *thread*, kita mengirim angka 1 sampai 10, dengan tidur selama satu detik di antara setiap pengiriman. Terakhir, kita menjalankan future yang dibuat dengan blok async yang diberikan ke `trpl::block_on`, seperti yang telah kita lakukan sepanjang bab ini. Di dalam future tersebut, kita menunggu pesan-pesan itu, sama seperti pada contoh pengiriman pesan lainnya yang telah kita lihat.

Untuk kembali ke skenario yang kita buka di awal bab, bayangkan menjalankan sekumpulan tugas encoding video menggunakan *thread* khusus (karena encoding video bersifat terikat komputasi) tetapi memberi tahu UI bahwa operasi-operasi tersebut sudah selesai menggunakan *channel* async. Ada sangat banyak contoh kombinasi semacam ini dalam kasus penggunaan dunia nyata.

## Ringkasan

Ini bukan terakhir kalinya kamu akan melihat konkurensi di buku ini. Proyek di [Bab 21][ch21]<!-- ignore --> akan menerapkan konsep-konsep ini dalam situasi yang lebih realistis dibanding contoh-contoh sederhana yang dibahas di sini, dan membandingkan pemecahan masalah dengan *threading* versus *task* dan future secara lebih langsung.

Apa pun pendekatan yang kamu pilih, Rust memberimu alat yang kamu butuhkan untuk menulis kode konkuren yang aman dan cepat—baik untuk *web server* dengan throughput tinggi maupun sistem operasi tertanam.

Selanjutnya, kita akan membahas cara-cara idiomatis untuk memodelkan masalah dan menyusun solusi seiring program Rust-mu bertambah besar. Selain itu, kita akan membahas bagaimana idiom Rust berhubungan dengan idiom yang mungkin sudah kamu kenal dari pemrograman berorientasi objek.

[ch16]: ch16-00-concurrency.html
[combining-futures]: ch17-03-more-futures.html#building-our-own-async-abstractions
[streams]: ch17-04-streams.html#composing-streams
[ch21]: ch21-00-final-project-a-web-server.html
