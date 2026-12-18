## Lampiran G - Bagaimana Rust Dibuat dan “Nightly Rust”

Lampiran ini membahas bagaimana Rust dibuat dan bagaimana hal itu memengaruhimu sebagai pengembang Rust.

### Stabilitas Tanpa Stagnasi

Sebagai sebuah bahasa, Rust sangat peduli terhadap kestabilan kodemu. Kami ingin Rust menjadi fondasi yang kokoh untuk kamu bangun di atasnya, dan jika segalanya terus berubah, hal itu tidak mungkin tercapai. Pada saat yang sama, jika kami tidak bisa bereksperimen dengan fitur-fitur baru, kami mungkin baru menemukan cacat penting setelah rilis, ketika kami sudah tidak bisa mengubah apa pun.

Solusi kami untuk masalah ini kami sebut “stabilitas tanpa stagnasi”, dan prinsip utamanya adalah: kamu seharusnya tidak pernah takut untuk memutakhirkan ke versi baru Rust stabil. Setiap pemutakhiran seharusnya tidak merepotkan, tetapi juga harus membawa fitur baru, lebih sedikit bug, dan waktu kompilasi yang lebih cepat.

### Tut, Tut! Kanal Rilis dan Naik Kereta

Pengembangan Rust berjalan dengan _jadwal kereta_. Artinya, seluruh pengembangan dilakukan di cabang utama repositori Rust. Rilis mengikuti model kereta rilis perangkat lunak, yang juga telah digunakan oleh Cisco IOS dan proyek perangkat lunak lainnya. Ada tiga _kanal rilis_ untuk Rust:

- Nightly
- Beta
- Stable

Sebagian besar pengembang Rust terutama menggunakan kanal stable, tetapi mereka yang ingin mencoba fitur-fitur baru yang masih eksperimental dapat menggunakan nightly atau beta.

Berikut contoh bagaimana proses pengembangan dan rilis berjalan: anggap saja tim Rust sedang mengerjakan rilis Rust 1.5. Rilis itu terjadi pada Desember 2015, tetapi kita akan memakai nomor versi yang realistis. Sebuah fitur baru ditambahkan ke Rust: sebuah commit masuk ke cabang utama. Setiap malam, sebuah versi nightly baru dari Rust dibuat. Setiap hari adalah hari rilis, dan rilis-rilis ini dibuat secara otomatis oleh infrastruktur rilis kami. Jadi, seiring berjalannya waktu, rilis kami terlihat seperti ini, sekali setiap malam:

```text
nightly: * - - * - - *
```

Setiap enam minggu, saatnya menyiapkan rilis baru! Cabang `beta` dari repositori Rust dipisahkan dari cabang utama yang digunakan nightly. Sekarang, ada dua rilis:

```text
nightly: * - - * - - *
                     |
beta:                *
```

Kebanyakan pengguna Rust tidak aktif menggunakan rilis beta, tetapi mereka menguji terhadap beta di sistem CI mereka untuk membantu Rust menemukan kemungkinan regresi. Sementara itu, tetap ada rilis nightly setiap malam:

```text
nightly: * - - * - - * - - * - - *
                     |
beta:                *
```

Misalkan ditemukan sebuah regresi. Untung kita punya waktu untuk menguji rilis beta sebelum regresi itu menyelinap ke rilis stable! Perbaikannya diterapkan di cabang utama, sehingga nightly ikut diperbaiki, lalu perbaikan itu di-backport ke cabang `beta`, dan sebuah rilis beta baru dibuat:

```text
nightly: * - - * - - * - - * - - * - - *
                     |
beta:                * - - - - - - - - *
```

Enam minggu setelah beta pertama dibuat, saatnya untuk rilis stable! Cabang `stable` dibuat dari cabang `beta`:

```text
nightly: * - - * - - * - - * - - * - - * - * - *
                     |
beta:                * - - - - - - - - *
                                       |
stable:                                *
```

Hore! Rust 1.5 sudah selesai! Namun, kita melupakan satu hal: karena enam minggu sudah berlalu, kita juga perlu beta baru untuk versi _berikutnya_ dari Rust, yaitu 1.6. Jadi, setelah `stable` bercabang dari `beta`, versi `beta` berikutnya bercabang lagi dari `nightly`:

```text
nightly: * - - * - - * - - * - - * - - * - * - *
                     |                         |
beta:                * - - - - - - - - *       *
                                       |
stable:                                *
```

Ini disebut “model kereta” karena setiap enam minggu, sebuah rilis “berangkat dari stasiun”, tetapi tetap harus menempuh perjalanan melalui kanal beta sebelum tiba sebagai rilis stable.

Rust dirilis setiap enam minggu, dengan teratur seperti jam. Jika kamu mengetahui tanggal satu rilis Rust, kamu bisa mengetahui tanggal rilis berikutnya: enam minggu kemudian. Salah satu sisi baik dari jadwal rilis setiap enam minggu adalah kereta berikutnya akan segera datang. Jika sebuah fitur kebetulan tidak masuk ke rilis tertentu, tidak perlu khawatir: rilis lain akan segera terjadi! Ini membantu mengurangi tekanan untuk memasukkan fitur yang mungkin belum matang mendekati tenggat rilis.

Berkat proses ini, kamu selalu bisa mencoba build Rust berikutnya dan memverifikasi sendiri bahwa pemutakhirannya mudah: jika sebuah rilis beta tidak bekerja seperti yang diharapkan, kamu bisa melaporkannya ke tim dan memperbaikinya sebelum rilis stable berikutnya terjadi! Kerusakan pada rilis beta relatif jarang, tetapi `rustc` tetaplah sebuah perangkat lunak, dan bug memang ada.

### Waktu Pemeliharaan

Proyek Rust mendukung versi stable yang paling baru. Ketika sebuah versi stable baru dirilis, versi lama mencapai akhir masa hidupnya (*end of life*, EOL). Ini berarti setiap versi didukung selama enam minggu.

<a id="unstable-features"></a>

### Fitur Tidak Stabil

Ada satu jebakan lagi dalam model rilis ini: fitur tidak stabil. Rust menggunakan teknik yang disebut “feature flags” untuk menentukan fitur mana yang diaktifkan dalam sebuah rilis tertentu. Jika sebuah fitur baru sedang dikembangkan secara aktif, fitur itu masuk ke cabang utama, dan karenanya masuk ke nightly, tetapi berada di balik _feature flag_. Jika kamu sebagai pengguna ingin mencoba fitur yang masih dikerjakan itu, kamu bisa, tetapi kamu harus menggunakan rilis nightly dari Rust dan memberi anotasi pada kode sumbermu dengan flag yang sesuai untuk ikut serta.

Jika kamu menggunakan rilis beta atau stable dari Rust, kamu tidak bisa menggunakan feature flag apa pun. Inilah kunci yang memungkinkan kami mendapatkan manfaat praktis dari fitur baru sebelum kami menyatakannya stabil selamanya. Mereka yang ingin ikut mencicipi bagian paling mutakhir dapat melakukannya, dan mereka yang menginginkan pengalaman yang sangat kokoh dapat tetap menggunakan stable dan yakin bahwa kodenya tidak akan rusak. Stabilitas tanpa stagnasi.

Buku ini hanya memuat informasi tentang fitur stabil, karena fitur yang masih dikerjakan terus berubah, dan pasti akan berbeda antara saat buku ini ditulis dan saat fitur tersebut diaktifkan di build stable. Kamu bisa menemukan dokumentasi untuk fitur khusus nightly secara daring.

### Rustup dan Peran Rust Nightly

Rustup memudahkan perpindahan antar kanal rilis Rust yang berbeda, baik secara global maupun per proyek. Secara default, Rust stable yang akan terpasang. Untuk memasang nightly, misalnya:

```console
$ rustup toolchain install nightly
```

Kamu juga bisa melihat semua _toolchain_ (rilis Rust dan komponen terkait) yang sudah kamu pasang dengan `rustup`. Berikut contohnya di salah satu komputer Windows milik penulis buku ini:

```powershell
> rustup toolchain list
stable-x86_64-pc-windows-msvc (default)
beta-x86_64-pc-windows-msvc
nightly-x86_64-pc-windows-msvc
```

Seperti yang kamu lihat, toolchain stable adalah default. Sebagian besar pengguna Rust menggunakan stable untuk sebagian besar waktu. Kamu mungkin ingin menggunakan stable sebagian besar waktu, tetapi menggunakan nightly pada proyek tertentu, karena kamu membutuhkan fitur mutakhir. Untuk melakukannya, kamu bisa menggunakan `rustup override` di direktori proyek tersebut untuk mengatur toolchain nightly sebagai yang harus digunakan `rustup` saat kamu berada di direktori itu:

```console
$ cd ~/projects/needs-nightly
$ rustup override set nightly
```

Sekarang, setiap kali kamu memanggil `rustc` atau `cargo` di dalam _~/projects/needs-nightly_, `rustup` akan memastikan bahwa kamu menggunakan Rust nightly, bukan Rust stable yang menjadi default. Ini sangat berguna saat kamu memiliki banyak proyek Rust!

### Proses RFC dan Tim

Lalu, bagaimana kamu mengetahui tentang fitur-fitur baru ini? Model pengembangan Rust mengikuti sebuah _proses Request For Comments (RFC)_. Jika kamu menginginkan perbaikan di Rust, kamu bisa menulis proposal, yang disebut RFC.

Siapa pun dapat menulis RFC untuk meningkatkan Rust, dan proposal tersebut ditinjau dan dibahas oleh tim Rust, yang terdiri dari banyak subtim topik. Ada daftar lengkap tim [di situs web Rust](https://www.rust-lang.org/governance), yang mencakup tim untuk setiap bidang proyek: desain bahasa, implementasi kompilator, infrastruktur, dokumentasi, dan lainnya. Tim yang sesuai membaca proposal dan komentarnya, menulis beberapa komentar sendiri, dan pada akhirnya tercapai konsensus untuk menerima atau menolak fitur tersebut.

Jika fitur tersebut diterima, sebuah issue dibuka di repositori Rust, dan seseorang dapat mengimplementasikannya. Orang yang mengimplementasikannya sangat mungkin bukan orang yang mengusulkan fitur tersebut sejak awal! Ketika implementasinya siap, fitur itu masuk ke cabang utama di balik feature gate, seperti yang kita bahas di bagian [“Fitur Tidak Stabil”](#fitur-tidak-stabil)<!-- ignore -->.

Setelah beberapa waktu, begitu pengembang Rust yang menggunakan rilis nightly sudah sempat mencoba fitur baru itu, anggota tim akan membahas fitur tersebut, bagaimana hasilnya di nightly, dan memutuskan apakah fitur itu layak masuk ke Rust stable atau tidak. Jika keputusannya adalah melanjutkan, feature gate dihapus, dan fitur tersebut sekarang dianggap stabil! Fitur itu naik kereta menuju rilis stable Rust yang baru.
