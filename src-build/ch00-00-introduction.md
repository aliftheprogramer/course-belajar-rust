# Pendahuluan

> Catatan: Edisi buku ini sama dengan [The Rust Programming
> Language][nsprust] yang tersedia dalam format cetak dan e-book dari [No Starch
> Press][nsp].

[nsprust]: https://nostarch.com/rust-programming-language-3rd-edition
[nsp]: https://nostarch.com/

Selamat datang di _The Rust Programming Language_, sebuah buku pengantar tentang
Rust. Bahasa pemrograman Rust membantumu menulis perangkat lunak yang lebih cepat
dan lebih andal. Kemudahan penggunaan tingkat tinggi dan kendali tingkat rendah
sering kali bertentangan dalam desain bahasa pemrograman; Rust menantang
pertentangan tersebut. Dengan menyeimbangkan kemampuan teknis yang kuat dan
pengalaman developer yang menyenangkan, Rust memberimu pilihan untuk mengendalikan
detail tingkat rendah (seperti penggunaan memori) tanpa segala kerumitan yang
biasanya melekat pada kendali semacam itu.

## Untuk Siapa Rust

Rust sangat ideal bagi banyak orang dengan berbagai alasan. Mari kita lihat
beberapa kelompok yang paling penting.

### Tim Developer

Rust terbukti menjadi alat yang produktif untuk berkolaborasi di dalam tim
developer besar dengan tingkat pengetahuan pemrograman sistem yang beragam.
Kode tingkat rendah rawan berbagai bug halus, yang di sebagian besar bahasa lain
hanya dapat ditangkap melalui pengujian ekstensif dan tinjauan kode yang cermat
oleh developer berpengalaman. Di Rust, kompilator berperan sebagai penjaga gerbang
dengan menolak mengompilasi kode yang mengandung bug-bug sulit dideteksi ini,
termasuk bug konkurensi. Dengan bekerja bersama kompilator, tim dapat
memusatkan waktunya pada logika program alih-alih memburu bug.

Rust juga membawa alat pengembangan modern ke dunia pemrograman sistem:

- Cargo, manajer dependensi dan alat build yang sudah disertakan, membuat
  penambahan, kompilasi, dan pengelolaan dependensi menjadi mudah dan konsisten
  di seluruh ekosistem Rust.
- Alat pemformatan `rustfmt` memastikan gaya penulisan kode yang konsisten antar
  developer.
- Rust Language Server mendukung integrasi *integrated development environment*
  (IDE) untuk pelengkapan kode dan pesan error sebaris.

Dengan menggunakan alat-alat ini dan alat lainnya di ekosistem Rust, developer
dapat tetap produktif saat menulis kode tingkat sistem.

### Mahasiswa

Rust diperuntukkan bagi mahasiswa dan mereka yang tertarik mempelajari konsep
sistem. Dengan menggunakan Rust, banyak orang telah mempelajari topik seperti
pengembangan sistem operasi. Komunitasnya sangat terbuka dan senang menjawab
pertanyaan para mahasiswa. Melalui upaya seperti buku ini, tim Rust ingin
membuat konsep sistem lebih mudah diakses oleh lebih banyak orang, terutama
mereka yang baru mengenal pemrograman.

### Perusahaan

Ratusan perusahaan, besar maupun kecil, menggunakan Rust di lingkungan produksi
untuk berbagai keperluan, termasuk alat baris perintah, layanan web, perkakas
DevOps, perangkat embedded, analisis dan transcoding audio serta video,
cryptocurrency, bioinformatika, mesin pencari, aplikasi Internet of Things,
machine learning, bahkan bagian-bagian utama dari peramban web Firefox.

### Kontributor Open Source

Rust diperuntukkan bagi mereka yang ingin membangun bahasa pemrograman Rust,
komunitasnya, alat pengembangannya, dan library-nya. Kami sangat senang jika kamu
berkontribusi pada bahasa Rust.

### Orang yang Menghargai Kecepatan dan Stabilitas

Rust diperuntukkan bagi mereka yang mendambakan kecepatan dan stabilitas dalam
sebuah bahasa. Dengan kecepatan, kami memaksudkan dua hal: seberapa cepat kode
Rust dapat berjalan, dan seberapa cepat Rust memungkinkanmu menulis program.
Pemeriksaan kompilator Rust menjamin stabilitas saat ada penambahan fitur dan
refaktor. Hal ini berbeda dengan kode warisan yang rapuh di bahasa tanpa
pemeriksaan semacam ini, yang sering kali ditakuti developer untuk diubah. Dengan
berupaya mencapai *zero-cost abstraction*—fitur tingkat tinggi yang dikompilasi
menjadi kode tingkat rendah secepat kode yang ditulis secara manual—Rust
berusaha membuat kode yang aman juga menjadi kode yang cepat.

Bahasa Rust juga berharap dapat mendukung banyak pengguna lain; mereka yang
disebutkan di sini hanyalah sebagian dari pemangku kepentingan terbesar. Secara
keseluruhan, ambisi terbesar Rust adalah menghilangkan pertukaran (*trade-off*)
yang telah diterima para programmer selama puluhan tahun, dengan menghadirkan
keamanan *dan* produktivitas, kecepatan *dan* kemudahan penggunaan. Cobalah Rust,
dan lihat apakah pilihan-pilihannya cocok untukmu.

## Untuk Siapa Buku Ini

Buku ini mengasumsikan kamu sudah pernah menulis kode dalam bahasa pemrograman
lain, tetapi tidak berasumsi bahasa apa itu. Kami sudah berusaha membuat materi
ini dapat diakses secara luas oleh mereka dengan latar belakang pemrograman yang
beragam. Kami tidak banyak membahas apa itu pemrograman *sebenarnya* atau cara
berpikir tentangnya. Jika kamu benar-benar baru dalam pemrograman, kamu akan lebih
terbantu dengan membaca buku yang secara khusus memberikan pengantar pemrograman.

## Cara Menggunakan Buku Ini

Pada umumnya, buku ini mengasumsikan bahwa kamu membacanya secara berurutan dari
depan ke belakang. Bab-bab berikutnya membangun di atas konsep-konsep dari bab
sebelumnya, dan bab-bab sebelumnya mungkin tidak membahas detail suatu topik
secara mendalam, tetapi akan mengulasnya kembali di bab berikutnya.

Kamu akan menemukan dua jenis bab dalam buku ini: bab konsep dan bab proyek.
Di bab konsep, kamu akan mempelajari suatu aspek dari Rust. Di bab proyek, kita
akan membangun program-program kecil bersama-sama, dengan menerapkan apa yang
telah kamu pelajari sejauh ini. Bab 2, Bab 12, dan Bab 21 adalah bab proyek;
sisanya adalah bab konsep.

**Bab 1** menjelaskan cara memasang Rust, cara menulis program “Hello, world!”,
dan cara menggunakan Cargo, manajer package dan alat build Rust. **Bab 2**
adalah pengantar praktis untuk menulis program dalam Rust, dengan membangun
permainan tebak angka. Di sini, kita membahas konsep pada tingkat tinggi, dan bab
berikutnya akan memberikan detail tambahan. Jika kamu ingin langsung terjun
praktik, Bab 2 adalah tempatnya. Jika kamu adalah pembelajar yang sangat teliti
dan lebih suka mempelajari setiap detail sebelum melangkah ke berikutnya, kamu
mungkin ingin melewati Bab 2 dan langsung menuju **Bab 3**, yang membahas fitur
Rust yang mirip dengan bahasa pemrograman lain; kemudian, kamu dapat kembali ke
Bab 2 ketika ingin mengerjakan proyek yang menerapkan detail yang telah kamu
pelajari.

Di **Bab 4**, kamu akan mempelajari sistem kepemilikan (*ownership*) Rust. **Bab 5**
membahas struct dan method. **Bab 6** membahas enum, ekspresi `match`, serta
konstruksi alur kontrol `if let` dan `let...else`. Kamu akan menggunakan struct
dan enum untuk membuat tipe kustom.

Di **Bab 7**, kamu akan mempelajari sistem modul Rust dan aturan privasi untuk
mengatur kode serta *application programming interface* (API) publiknya. **Bab 8**
membahas beberapa struktur data koleksi umum yang disediakan oleh standard
library: vector, string, dan hash map. **Bab 9** mengulas filosofi dan teknik
penanganan error di Rust.

**Bab 10** menggali generic, trait, dan lifetime, yang memberimu kekuatan untuk
mendefinisikan kode yang berlaku untuk banyak tipe. **Bab 11** sepenuhnya
membahas pengujian, yang meskipun dengan jaminan keamanan Rust tetap diperlukan
untuk memastikan logika programmu benar. Di **Bab 12**, kita akan membangun
implementasi kita sendiri atas sebagian fungsi dari alat baris perintah `grep`
yang mencari teks di dalam berkas. Untuk ini, kita akan menggunakan banyak konsep
yang telah kita bahas di bab-bab sebelumnya.

**Bab 13** menjelajahi closure dan iterator: fitur Rust yang berasal dari bahasa
pemrograman fungsional. Di **Bab 14**, kita akan memeriksa Cargo lebih dalam dan
membicarakan praktik terbaik untuk membagikan library kepada orang lain. **Bab 15**
membahas smart pointer yang disediakan oleh standard library dan trait yang
memungkinkan fungsinya.

Di **Bab 16**, kita akan menelusuri berbagai model pemrograman konkuren dan
membahas bagaimana Rust membantumu memprogram dengan banyak thread tanpa rasa
takut. Di **Bab 17**, kita melanjutkan dengan mengeksplorasi sintaks async dan
await Rust, beserta task, future, dan stream, serta model konkurensi ringan yang
memungkinkannya.

**Bab 18** melihat bagaimana idiom Rust dibandingkan dengan prinsip pemrograman
berorientasi objek yang mungkin sudah kamu kenal. **Bab 19** adalah referensi
tentang pola (*pattern*) dan pencocokan pola, yang merupakan cara ampuh untuk
mengekspresikan gagasan di seluruh program Rust. **Bab 20** berisi kumpulan topik
lanjutan yang menarik, termasuk Rust unsafe, makro, dan lebih banyak tentang
lifetime, trait, tipe, fungsi, dan closure.

Di **Bab 21**, kita akan menyelesaikan sebuah proyek di mana kita akan
mengimplementasikan web server multithreaded tingkat rendah!

Terakhir, beberapa lampiran berisi informasi berguna tentang bahasa ini dalam
format yang lebih menyerupai referensi. **Lampiran A** membahas kata kunci Rust,
**Lampiran B** membahas operator dan simbol Rust, **Lampiran C** membahas trait
yang dapat diturunkan (*derivable trait*) yang disediakan oleh standard library,
**Lampiran D** membahas beberapa alat pengembangan yang berguna, dan **Lampiran E**
menjelaskan edisi Rust. Di **Lampiran F**, kamu dapat menemukan terjemahan buku
ini, dan di **Lampiran G** kita akan membahas bagaimana Rust dibuat dan apa itu
nightly Rust.

Tidak ada cara yang salah untuk membaca buku ini: jika kamu ingin melompat ke
depan, silakan! Kamu mungkin perlu kembali ke bab sebelumnya jika mengalami
kebingungan. Tetapi lakukan apa pun yang cocok untukmu.

<span id="ferris"></span>

Bagian penting dari proses belajar Rust adalah belajar membaca pesan error yang
ditampilkan oleh kompilator: pesan-pesan ini akan menuntunmu menuju kode yang
berjalan. Oleh karena itu, kami akan memberikan banyak contoh yang tidak dapat
dikompilasi beserta pesan error yang akan ditampilkan kompilator di setiap
situasi. Ketahuilah bahwa jika kamu memasukkan dan menjalankan contoh secara
acak, contoh itu mungkin tidak dapat dikompilasi! Pastikan kamu membaca teks di
sekitarnya untuk melihat apakah contoh yang ingin kamu jalankan memang dimaksudkan
untuk menghasilkan error. Dalam sebagian besar situasi, kami akan menuntunmu ke
versi yang benar dari kode apa pun yang tidak dapat dikompilasi. Ferris juga
akan membantumu membedakan kode yang tidak dimaksudkan untuk berjalan:

| Ferris                                                                                                           | Arti                                             |
| ---------------------------------------------------------------------------------------------------------------- | ------------------------------------------------ |
| <img src="img/ferris/does_not_compile.svg" class="ferris-explain" alt="Ferris with a question mark"/>            | Kode ini tidak dapat dikompilasi!                |
| <img src="img/ferris/panics.svg" class="ferris-explain" alt="Ferris throwing up their hands"/>                   | Kode ini mengalami panic!                        |
| <img src="img/ferris/not_desired_behavior.svg" class="ferris-explain" alt="Ferris with one claw up, shrugging"/> | Kode ini tidak menghasilkan perilaku yang diinginkan. |

Dalam sebagian besar situasi, kami akan menuntunmu ke versi yang benar dari kode
apa pun yang tidak dapat dikompilasi.

## Kode Sumber

Kode sumber tempat buku ini dibuat dapat ditemukan di
[GitHub][book].

[book]: https://github.com/rust-lang/book/tree/main/src
