## Halo, Cargo!

Cargo adalah sistem build dan manajer package Rust. Sebagian besar Rustacean
menggunakan alat ini untuk mengelola proyek Rust mereka karena Cargo menangani
banyak tugas untukmu, seperti membangun kodemu, mengunduh library yang menjadi
dependensi kodemu, dan membangun library-library tersebut. (Library yang
dibutuhkan kodemu kita sebut *dependensi*.)

Program Rust yang paling sederhana, seperti yang sudah kita tulis sejauh ini,
tidak memiliki dependensi apa pun. Jika kita membangun proyek “Hello, world!”
dengan Cargo, Cargo hanya akan menggunakan bagian yang menangani pembangunan
kodemu. Seiring kamu menulis program Rust yang lebih kompleks, kamu akan
menambahkan dependensi, dan jika kamu memulai proyek menggunakan Cargo, menambahkan
dependensi akan jauh lebih mudah dilakukan.

Karena sebagian besar proyek Rust menggunakan Cargo, sisa buku ini berasumsi bahwa
kamu juga menggunakan Cargo. Cargo sudah terpasang bersama Rust jika kamu
menggunakan installer resmi yang dibahas di bagian
[“Instalasi”][installation]<!-- ignore -->. Jika kamu memasang Rust dengan cara
lain, periksa apakah Cargo sudah terpasang dengan memasukkan perintah berikut di
terminal-mu:

```console
$ cargo --version
```

Jika kamu melihat nomor versi, berarti kamu sudah memilikinya! Jika kamu melihat
error, seperti `command not found`, lihat dokumentasi untuk metode instalasimu
guna mengetahui cara memasang Cargo secara terpisah.

### Membuat Proyek dengan Cargo

Mari kita buat proyek baru menggunakan Cargo dan lihat bagaimana perbedaannya
dengan proyek “Hello, world!” awal kita. Kembali ke direktori *projects*-mu
(atau di mana pun kamu memutuskan untuk menyimpan kodemu). Kemudian, di sistem
operasi apa pun, jalankan perintah berikut:

```console
$ cargo new hello_cargo
$ cd hello_cargo
```

Perintah pertama membuat direktori dan proyek baru bernama *hello_cargo*. Kita
menamai proyek kita *hello_cargo*, dan Cargo membuat berkas-berkasnya di dalam
direktori dengan nama yang sama.

Masuk ke direktori *hello_cargo* dan tampilkan daftar berkasnya. Kamu akan melihat
bahwa Cargo telah membuatkan dua berkas dan satu direktori untuk kita: berkas
*Cargo.toml* dan direktori *src* yang berisi berkas *main.rs*.

Cargo juga menginisialisasi repositori Git baru beserta berkas *.gitignore*. Berkas
Git tidak akan dibuat jika kamu menjalankan `cargo new` di dalam repositori Git
yang sudah ada; kamu dapat mengubah perilaku ini dengan menggunakan `cargo new --vcs=git`.

> Catatan: Git adalah sistem kontrol versi yang umum digunakan. Kamu dapat
> mengubah `cargo new` agar menggunakan sistem kontrol versi lain, atau tidak
> menggunakan sistem kontrol versi sama sekali, dengan flag `--vcs`. Jalankan
> `cargo new --help` untuk melihat opsi yang tersedia.

Buka *Cargo.toml* di text editor pilihanmu. Isinya seharusnya mirip dengan kode
pada Kode 1-2.

<figure class="listing" id="listing-1-2">
<span class="file-name">Nama file: Cargo.toml</span>


```toml
[package]
name = "hello_cargo"
version = "0.1.0"
edition = "2024"

[dependencies]
```


<figcaption>Kode 1-2: Isi <em>Cargo.toml</em> yang dibuat oleh <code>cargo new</code></figcaption>
</figure>

Berkas ini menggunakan format [_TOML_][toml]<!-- ignore --> (_Tom’s Obvious, Minimal
Language_), yang merupakan format konfigurasi Cargo.

Baris pertama, `[package]`, adalah judul bagian yang menandakan bahwa pernyataan
berikutnya sedang mengonfigurasi sebuah package. Seiring kita menambahkan lebih
banyak informasi ke berkas ini, kita akan menambahkan bagian-bagian lain.

Tiga baris berikutnya menetapkan informasi konfigurasi yang dibutuhkan Cargo untuk
mengompilasi programmu: nama, versi, dan edisi Rust yang digunakan. Kita akan
membahas kunci `edition` di [Lampiran E][appendix-e]<!-- ignore -->.

Baris terakhir, `[dependencies]`, adalah awal dari bagian tempat kamu mencantumkan
dependensi proyekmu. Di Rust, package kode disebut *crate*. Kita tidak memerlukan
crate lain untuk proyek ini, tetapi kita akan membutuhkannya pada proyek pertama di
Bab 2, jadi kita akan menggunakan bagian dependensi tersebut nanti.

Sekarang buka *src/main.rs* dan lihat isinya:

<span class="filename">Nama berkas: src/main.rs</span>

```rust
fn main() {
    println!("Hello, world!");
}
```

Cargo telah membuatkan program “Hello, world!” untukmu, sama seperti yang kita tulis
di Kode 1-1! Sejauh ini, perbedaan antara proyek kita dan proyek yang dibuat
Cargo adalah Cargo menempatkan kode di direktori *src*, dan kita memiliki berkas
konfigurasi *Cargo.toml* di direktori tingkat atas.

Cargo mengharapkan berkas sumbermu berada di dalam direktori *src*. Direktori
proyek di tingkat atas hanya untuk berkas README, informasi lisensi, berkas
konfigurasi, dan hal-hal lain yang tidak berhubungan dengan kodemu. Menggunakan
Cargo membantumu mengatur proyek. Setiap hal ada tempatnya, dan setiap hal berada
di tempatnya.

Jika kamu memulai proyek yang tidak menggunakan Cargo, seperti yang kita lakukan
pada proyek “Hello, world!”, kamu dapat mengubahnya menjadi proyek yang menggunakan
Cargo. Pindahkan kode proyek ke dalam direktori *src* dan buat berkas *Cargo.toml*
yang sesuai. Salah satu cara mudah untuk mendapatkan berkas *Cargo.toml* tersebut
adalah dengan menjalankan `cargo init`, yang akan membuatnya secara otomatis untukmu.

### Membangun dan Menjalankan Proyek Cargo

Sekarang mari kita lihat apa yang berbeda saat kita membangun dan menjalankan
program “Hello, world!” dengan Cargo! Dari direktori *hello_cargo*-mu, bangun
proyekmu dengan memasukkan perintah berikut:

```console
$ cargo build
   Compiling hello_cargo v0.1.0 (file:///projects/hello_cargo)
    Finished dev [unoptimized + debuginfo] target(s) in 2.85 secs
```

Perintah ini membuat berkas executable di *target/debug/hello_cargo* (atau
*target\debug\hello_cargo.exe* di Windows), alih-alih di direktori saat ini.
Karena build default adalah build debug, Cargo menaruh biner di direktori bernama
*debug*. Kamu dapat menjalankan executable tersebut dengan perintah ini:

```console
$ ./target/debug/hello_cargo # atau .\target\debug\hello_cargo.exe di Windows
Hello, world!
```

Jika semuanya berjalan lancar, `Hello, world!` seharusnya tercetak di terminal.
Menjalankan `cargo build` untuk pertama kali juga menyebabkan Cargo membuat berkas
baru di tingkat atas: *Cargo.lock*. Berkas ini mencatat versi pasti dari
dependensi dalam proyekmu. Proyek ini tidak memiliki dependensi, jadi berkasnya
agak kosong. Kamu tidak perlu pernah mengubah berkas ini secara manual; Cargo
mengelola isinya untukmu.

Kita baru saja membangun proyek dengan `cargo build` dan menjalankannya dengan
`./target/debug/hello_cargo`, tetapi kita juga dapat menggunakan `cargo run` untuk
mengompilasi kode dan kemudian menjalankan executable yang dihasilkan, semuanya
dalam satu perintah:

```console
$ cargo run
    Finished dev [unoptimized + debuginfo] target(s) in 0.0 secs
     Running `target/debug/hello_cargo`
Hello, world!
```

Menggunakan `cargo run` lebih praktis daripada harus mengingat untuk menjalankan
`cargo build` lalu menggunakan path lengkap ke biner, jadi kebanyakan developer
menggunakan `cargo run`.

Perhatikan bahwa kali ini kita tidak melihat keluaran yang menunjukkan bahwa Cargo
sedang mengompilasi `hello_cargo`. Cargo menyadari bahwa berkasnya tidak berubah,
jadi ia tidak membangun ulang melainkan langsung menjalankan biner. Jika kamu
telah mengubah kode sumbermu, Cargo akan membangun ulang proyek sebelum
menjalankannya, dan kamu akan melihat keluaran seperti ini:

```console
$ cargo run
   Compiling hello_cargo v0.1.0 (file:///projects/hello_cargo)
    Finished dev [unoptimized + debuginfo] target(s) in 0.33 secs
     Running `target/debug/hello_cargo`
Hello, world!
```

Cargo juga menyediakan perintah bernama `cargo check`. Perintah ini dengan cepat
memeriksa kodemu untuk memastikan bahwa kode tersebut dapat dikompilasi, tetapi
tidak menghasilkan executable:

```console
$ cargo check
   Checking hello_cargo v0.1.0 (file:///projects/hello_cargo)
    Finished dev [unoptimized + debuginfo] target(s) in 0.32 secs
```

Mengapa kamu tidak menginginkan executable? Sering kali, `cargo check` jauh lebih
cepat daripada `cargo build` karena melewati langkah menghasilkan executable. Jika
kamu terus-menerus memeriksa pekerjaanmu saat menulis kode, menggunakan `cargo check`
akan mempercepat proses untuk memberitahumu apakah proyekmu masih dapat
dikompilasi! Karena itu, banyak Rustacean menjalankan `cargo check` secara berkala
saat menulis program mereka untuk memastikan programnya dapat dikompilasi. Lalu,
mereka menjalankan `cargo build` ketika sudah siap menggunakan executable-nya.

Mari kita rangkum apa yang sudah kita pelajari tentang Cargo sejauh ini:

- Kita dapat membuat proyek menggunakan `cargo new`.
- Kita dapat membangun proyek menggunakan `cargo build`.
- Kita dapat membangun dan menjalankan proyek dalam satu langkah menggunakan `cargo run`.
- Kita dapat membangun proyek tanpa menghasilkan biner untuk memeriksa error
  menggunakan `cargo check`.
- Alih-alih menyimpan hasil build di direktori yang sama dengan kode kita, Cargo
  menyimpannya di direktori *target/debug*.

Keuntungan tambahan dari menggunakan Cargo adalah perintahnya sama saja tidak
peduli sistem operasi apa yang kamu gunakan. Oleh karena itu, mulai sekarang kami
tidak lagi memberikan instruksi khusus untuk Linux dan macOS versus Windows.

### Membangun untuk Rilis

Ketika proyekmu akhirnya siap dirilis, kamu dapat menggunakan `cargo build
--release` untuk mengompilasinya dengan optimisasi. Perintah ini akan membuat
executable di *target/release* alih-alih *target/debug*. Optimisasi membuat kode
Rust-mu berjalan lebih cepat, tetapi mengaktifkannya memperpanjang waktu yang
dibutuhkan programmu untuk dikompilasi. Inilah sebabnya ada dua profil yang
berbeda: satu untuk pengembangan, saat kamu ingin membangun ulang dengan cepat dan
sering, dan yang lain untuk membangun program final yang akan kamu berikan kepada
pengguna, yang tidak akan dibangun ulang berulang kali dan harus berjalan secepat
mungkin. Jika kamu sedang melakukan benchmark waktu eksekusi kodemu, pastikan untuk
menjalankan `cargo build --release` dan melakukan benchmark dengan executable di
*target/release*.

<!-- Old headings. Do not remove or links may break. -->
<a id="cargo-as-convention"></a>

### Memanfaatkan Konvensi Cargo

Untuk proyek sederhana, Cargo tidak memberikan banyak nilai tambah dibandingkan
hanya menggunakan `rustc`, tetapi nilainya akan terbukti seiring programmu
menjadi semakin rumit. Begitu program berkembang menjadi banyak berkas atau
membutuhkan dependensi, jauh lebih mudah untuk membiarkan Cargo mengatur proses
build.

Meskipun proyek `hello_cargo` sederhana, proyek ini sekarang sudah menggunakan
banyak perkakas nyata yang akan kamu gunakan sepanjang karier Rust-mu. Bahkan,
untuk mengerjakan proyek yang sudah ada, kamu dapat menggunakan perintah berikut
untuk mengambil kode menggunakan Git, berpindah ke direktori proyek tersebut, dan
membangunnya:

```console
$ git clone example.org/someproject
$ cd someproject
$ cargo build
```

Untuk informasi lebih lanjut tentang Cargo, lihat [dokumentasinya][cargo].

## Ringkasan

Kamu sudah memulai perjalanan Rust dengan sangat baik! Di bab ini, kamu telah
mempelajari cara untuk:

- Memasang versi stabil terbaru Rust menggunakan `rustup`.
- Memperbarui ke versi Rust yang lebih baru.
- Membuka dokumentasi yang terpasang secara lokal.
- Menulis dan menjalankan program “Hello, world!” menggunakan `rustc` secara langsung.
- Membuat dan menjalankan proyek baru menggunakan konvensi Cargo.

Ini adalah waktu yang tepat untuk membangun program yang lebih substansial agar
terbiasa membaca dan menulis kode Rust. Jadi, di Bab 2, kita akan membangun program
permainan tebak-tebakan. Jika kamu lebih suka mulai dengan mempelajari cara kerja
konsep pemrograman umum dalam Rust, lihat Bab 3 lalu kembali ke Bab 2.

[installation]: ch01-01-installation.html#installation
[toml]: https://toml.io
[appendix-e]: appendix-05-editions.html
[cargo]: https://doc.rust-lang.org/cargo/
