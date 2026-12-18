# Membuat Permainan Tebak-Tebakan

Mari langsung terjun ke Rust dengan mengerjakan sebuah proyek praktik bersama-sama!
Bab ini memperkenalkanmu pada beberapa konsep dasar Rust dengan menunjukkan cara
menggunakannya dalam program yang nyata. Kamu akan mempelajari `let`, `match`,
method, associated function, crate eksternal, dan lainnya! Di bab-bab berikutnya,
kita akan membahas gagasan-gagasan ini secara lebih mendalam. Di bab ini, kamu
hanya akan berlatih dasar-dasarnya.

Kita akan mengimplementasikan soal pemrograman klasik untuk pemula: permainan
tebak angka. Begini cara kerjanya: program akan membangkitkan bilangan bulat acak
antara 1 dan 100. Kemudian, program meminta pemain untuk memasukkan tebakan.
Setelah tebakan dimasukkan, program akan menunjukkan apakah tebakan tersebut terlalu
kecil atau terlalu besar. Jika tebakannya benar, permainan akan mencetak pesan
selamat dan keluar.

## Menyiapkan Proyek Baru

Untuk menyiapkan proyek baru, buka direktori *projects* yang kamu buat di Bab 1
dan buat proyek baru menggunakan Cargo, seperti ini:

```console
$ cargo new guessing_game
$ cd guessing_game
```

Perintah pertama, `cargo new`, menerima nama proyek (`guessing_game`) sebagai
argumen pertamanya. Perintah kedua berpindah ke direktori proyek baru tersebut.

Lihat berkas *Cargo.toml* yang dihasilkan:

<!-- manual-regeneration
cd listings/ch02-guessing-game-tutorial
rm -rf no-listing-01-cargo-new
cargo new no-listing-01-cargo-new --name guessing_game
cd no-listing-01-cargo-new
cargo run > output.txt 2>&1
cd ../../..
-->

<span class="filename">Nama berkas: Cargo.toml</span>

```toml
{{#include ../listings/ch02-guessing-game-tutorial/no-listing-01-cargo-new/Cargo.toml}}
```

Seperti yang sudah kamu lihat di Bab 1, `cargo new` membuatkan program “Hello, world!”
untukmu. Coba lihat berkas *src/main.rs*:

<span class="filename">Nama berkas: src/main.rs</span>

```rust
{{#rustdoc_include ../listings/ch02-guessing-game-tutorial/no-listing-01-cargo-new/src/main.rs}}
```

Sekarang mari kita kompilasi program “Hello, world!” ini dan menjalankannya dalam
satu langkah menggunakan perintah `cargo run`:

```console
{{#include ../listings/ch02-guessing-game-tutorial/no-listing-01-cargo-new/output.txt}}
```

Perintah `run` sangat berguna ketika kamu perlu dengan cepat melakukan iterasi pada
sebuah proyek, seperti yang akan kita lakukan dalam permainan ini, dengan menguji
setiap iterasi dengan cepat sebelum berpindah ke iterasi berikutnya.

Buka kembali berkas *src/main.rs*. Kamu akan menulis semua kode di berkas ini.

## Memproses Tebakan

Bagian pertama dari program permainan tebak angka akan meminta input dari
pengguna, memproses input tersebut, dan memeriksa bahwa input berada dalam bentuk
yang diharapkan. Untuk memulai, kita akan membiarkan pemain memasukkan tebakan.
Masukkan kode pada Kode 2-1 ke dalam *src/main.rs*.

<figure class="listing" id="listing-2-1">
<span class="file-name">Nama file: src/main.rs</span>


```rust,ignore
{{#rustdoc_include ../listings/ch02-guessing-game-tutorial/listing-02-01/src/main.rs:all}}
```


<figcaption>Kode 2-1: Kode yang menerima tebakan dari pengguna dan mencetaknya</figcaption>
</figure>

Kode ini mengandung banyak informasi, jadi mari kita bahas baris demi baris. Untuk
mendapatkan input pengguna lalu mencetak hasilnya sebagai output, kita perlu
memasukkan library input/output `io` ke dalam scope. Library `io` berasal dari
standard library, yang dikenal sebagai `std`:

```rust,ignore
{{#rustdoc_include ../listings/ch02-guessing-game-tutorial/listing-02-01/src/main.rs:io}}
```

Secara default, Rust memiliki sekumpulan item yang didefinisikan dalam standard
library dan secara otomatis dibawa ke dalam scope setiap program. Kumpulan ini
disebut *prelude*, dan kamu dapat melihat semua isinya
[di dokumentasi standard library][prelude].

Jika tipe yang ingin kamu gunakan tidak ada di prelude, kamu harus membawa tipe
tersebut ke dalam scope secara eksplisit dengan pernyataan `use`. Menggunakan
library `std::io` memberimu sejumlah fitur berguna, termasuk kemampuan untuk
menerima input pengguna.

Seperti yang sudah kamu lihat di Bab 1, fungsi `main` adalah titik masuk ke dalam
program:

```rust,ignore
{{#rustdoc_include ../listings/ch02-guessing-game-tutorial/listing-02-01/src/main.rs:main}}
```

Sintaks `fn` mendeklarasikan fungsi baru; tanda kurung, `()`, menunjukkan bahwa
tidak ada parameter; dan kurung kurawal, `{`, memulai badan fungsi.

Seperti yang juga sudah kamu pelajari di Bab 1, `println!` adalah makro yang
mencetak string ke layar:

```rust,ignore
{{#rustdoc_include ../listings/ch02-guessing-game-tutorial/listing-02-01/src/main.rs:print}}
```

Kode ini mencetak sebuah prompt yang menyatakan apa permainan ini dan meminta input
dari pengguna.

<a id="storing-values-with-variables"></a>

### Menyimpan Nilai dengan Variabel

Selanjutnya, kita akan membuat *variabel* untuk menyimpan input pengguna, seperti
ini:

```rust,ignore
{{#rustdoc_include ../listings/ch02-guessing-game-tutorial/listing-02-01/src/main.rs:string}}
```

Sekarang programnya mulai menarik! Ada banyak hal yang terjadi dalam satu baris
kecil ini. Kita menggunakan pernyataan `let` untuk membuat variabel. Berikut contoh
lainnya:

```rust,ignore
let apples = 5;
```

Baris ini membuat variabel baru bernama `apples` dan mengikatnya ke nilai `5`.
Di Rust, variabel bersifat *immutable* secara default, yang berarti setelah kita
memberi variabel sebuah nilai, nilai tersebut tidak akan berubah. Kita akan
membahas konsep ini secara mendetail di bagian
[“Variabel dan Mutabilitas”][variables-and-mutability]<!-- ignore --> pada Bab 3.
Untuk membuat variabel menjadi *mutable*, kita menambahkan `mut` sebelum nama
variabel:

```rust,ignore
let apples = 5; // tidak dapat diubah
let mut bananas = 5; // dapat diubah
```

> Catatan: Sintaks `//` memulai sebuah komentar yang berlanjut sampai akhir baris.
> Rust mengabaikan semua yang ada di dalam komentar. Kita akan membahas komentar
> secara lebih detail di [Bab 3][comments]<!-- ignore -->.

Kembali ke program permainan tebak angka, sekarang kamu tahu bahwa `let mut guess`
akan memperkenalkan variabel *mutable* bernama `guess`. Tanda sama dengan (`=`)
memberi tahu Rust bahwa kita ingin mengikat sesuatu ke variabel tersebut sekarang.
Di sisi kanan tanda sama dengan adalah nilai yang akan diikat ke `guess`, yaitu
hasil dari pemanggilan `String::new`, sebuah fungsi yang mengembalikan instance
baru dari `String`. [`String`][string]<!-- ignore --> adalah tipe string yang
disediakan oleh standard library, berupa potongan teks yang dapat bertambah
panjangnya dan ter-enkode UTF-8.

Sintaks `::` pada baris `::new` menunjukkan bahwa `new` adalah associated function
dari tipe `String`. *Associated function* adalah fungsi yang diimplementasikan pada
sebuah tipe, dalam kasus ini `String`. Fungsi `new` ini membuat string baru yang
kosong. Kamu akan menemukan fungsi `new` pada banyak tipe karena itu adalah nama
umum untuk fungsi yang membuat nilai baru dari suatu jenis.

Secara keseluruhan, baris `let mut guess = String::new();` telah membuat variabel
*mutable* yang saat ini terikat ke sebuah instance `String` baru yang kosong. Wah!

### Menerima Input Pengguna

Ingat bahwa kita telah memasukkan fungsionalitas input/output dari standard library
dengan `use std::io;` di baris pertama program. Sekarang kita akan memanggil fungsi
`stdin` dari modul `io`, yang memungkinkan kita menangani input pengguna:

```rust,ignore
{{#rustdoc_include ../listings/ch02-guessing-game-tutorial/listing-02-01/src/main.rs:read}}
```

Jika kita tidak mengimpor modul `io` dengan `use std::io;` di awal program, kita
tetap dapat menggunakan fungsi tersebut dengan menulis pemanggilan fungsinya sebagai
`std::io::stdin`. Fungsi `stdin` mengembalikan sebuah instance dari
[`std::io::Stdin`][iostdin]<!-- ignore -->, yaitu tipe yang merepresentasikan
handle ke standard input terminal-mu.

Selanjutnya, baris `.read_line(&mut guess)` memanggil method
[`read_line`][read_line]<!-- ignore --> pada handle standard input untuk mendapatkan
input dari pengguna. Kita juga memberikan `&mut guess` sebagai argumen untuk
`read_line` untuk memberi tahu di string mana input pengguna harus disimpan.
Seluruh tugas `read_line` adalah mengambil apa pun yang diketik pengguna ke standard
input dan menambahkannya ke sebuah string (tanpa menimpa isinya), sehingga kita
memberikan string tersebut sebagai argumen. Argumen string harus *mutable* agar
method dapat mengubah isi string tersebut.

Tanda `&` menunjukkan bahwa argumen ini adalah sebuah *reference*, yang memberimu
cara agar beberapa bagian kode dapat mengakses satu bagian data tanpa perlu menyalin
data tersebut ke dalam memori berkali-kali. Reference adalah fitur yang kompleks,
dan salah satu keunggulan besar Rust adalah betapa aman dan mudahnya menggunakan
reference. Kamu tidak perlu mengetahui banyak detail itu untuk menyelesaikan
program ini. Untuk saat ini, yang perlu kamu ketahui adalah bahwa, seperti
variabel, reference bersifat *immutable* secara default. Oleh karena itu, kamu
perlu menulis `&mut guess` alih-alih `&guess` agar menjadi *mutable*. (Bab 4 akan
menjelaskan reference dengan lebih menyeluruh.)

<!-- Old headings. Do not remove or links may break. -->

<a id="handling-potential-failure-with-the-result-type"></a>

<a id="handling-potential-failure-with-result"></a>

### Menangani Potensi Kegagalan dengan `Result`

Kita masih mengerjakan baris kode ini. Sekarang kita membahas baris teks ketiga,
tetapi perhatikan bahwa ini masih merupakan bagian dari satu baris logika kode.
Bagian berikutnya adalah method ini:

```rust,ignore
{{#rustdoc_include ../listings/ch02-guessing-game-tutorial/listing-02-01/src/main.rs:expect}}
```

Kita bisa saja menulis kode ini sebagai:

```rust,ignore
io::stdin().read_line(&mut guess).expect("Failed to read line");
```

Namun, satu baris yang panjang sulit dibaca, jadi sebaiknya kita memecahnya. Sering
kali bijaksana untuk menambahkan baris baru dan spasi lainnya guna membantu
memecah baris yang panjang ketika kamu memanggil method dengan sintaks
`.method_name()`. Sekarang mari kita bahas apa yang dilakukan baris ini.

Seperti yang disebutkan sebelumnya, `read_line` menempatkan apa pun yang dimasukkan
pengguna ke dalam string yang kita berikan kepadanya, tetapi ia juga mengembalikan
sebuah nilai `Result`. [`Result`][result]<!-- ignore --> adalah sebuah
[_enumeration_][enums]<!-- ignore -->, yang sering disebut *enum*, yaitu tipe yang
dapat berada dalam salah satu dari beberapa kemungkinan keadaan. Kita menyebut setiap
kemungkinan keadaan sebagai *variant*.

[Bab 6][enums]<!-- ignore --> akan membahas enum secara lebih mendetail. Tujuan dari
tipe `Result` ini adalah untuk menyandikan informasi penanganan error.

Variant dari `Result` adalah `Ok` dan `Err`. Variant `Ok` menandakan bahwa operasi
berhasil, dan variant ini berisi nilai yang berhasil dibuat. Variant `Err` berarti
operasi gagal, dan variant ini berisi informasi tentang bagaimana atau mengapa
operasi tersebut gagal.

Nilai dari tipe `Result`, seperti nilai dari tipe apa pun, memiliki method yang
didefinisikan padanya. Sebuah instance dari `Result` memiliki
[method `expect`][expect]<!-- ignore --> yang dapat kamu panggil. Jika instance
`Result` ini adalah nilai `Err`, `expect` akan menyebabkan program crash dan
menampilkan pesan yang kamu berikan sebagai argumen untuk `expect`. Jika method
`read_line` mengembalikan `Err`, kemungkinan besar itu adalah hasil dari error yang
berasal dari sistem operasi yang mendasarinya. Jika instance `Result` ini adalah
nilai `Ok`, `expect` akan mengambil nilai pengembalian yang dipegang oleh `Ok` dan
hanya mengembalikan nilai itu kepadamu agar dapat kamu gunakan. Dalam kasus ini,
nilai tersebut adalah jumlah byte dalam input pengguna.

Jika kamu tidak memanggil `expect`, program akan tetap dapat dikompilasi, tetapi
kamu akan mendapatkan peringatan:

```console
{{#include ../listings/ch02-guessing-game-tutorial/no-listing-02-without-expect/output.txt}}
```

Rust memperingatkan bahwa kamu belum menggunakan nilai `Result` yang dikembalikan
dari `read_line`, yang menandakan bahwa program belum menangani kemungkinan error.

Cara yang benar untuk menghilangkan peringatan tersebut adalah dengan benar-benar
menulis kode penanganan error, tetapi dalam kasus kita, kita hanya ingin program ini
crash ketika terjadi masalah, jadi kita dapat menggunakan `expect`. Kamu akan
mempelajari cara pulih dari error di [Bab 9][recover]<!-- ignore -->.

### Mencetak Nilai dengan Placeholder `println!`

Selain kurung kurawal penutup, hanya ada satu baris lagi dalam kode sejauh ini yang
perlu dibahas:

```rust,ignore
{{#rustdoc_include ../listings/ch02-guessing-game-tutorial/listing-02-01/src/main.rs:print_guess}}
```

Baris ini mencetak string yang sekarang berisi input pengguna. Pasangan kurung
kurawal `{}` adalah placeholder: anggaplah `{}` sebagai capit kepiting kecil yang
menahan sebuah nilai di tempatnya. Saat mencetak nilai sebuah variabel, nama
variabel dapat ditempatkan di dalam kurung kurawal. Saat mencetak hasil evaluasi
sebuah ekspresi, letakkan kurung kurawal kosong di dalam format string, lalu ikuti
format string tersebut dengan daftar ekspresi yang dipisahkan koma untuk dicetak di
setiap placeholder kurung kurawal kosong, dengan urutan yang sama. Mencetak sebuah
variabel dan hasil dari sebuah ekspresi dalam satu pemanggilan `println!` akan
terlihat seperti ini:

```rust
let x = 5;
let y = 10;

println!("x = {x} and y + 2 = {}", y + 2);
```

Kode ini akan mencetak `x = 5 and y + 2 = 12`.

### Menguji Bagian Pertama

Mari uji bagian pertama dari permainan tebak angka. Jalankan menggunakan `cargo run`:

<!-- manual-regeneration
cd listings/ch02-guessing-game-tutorial/listing-02-01/
cargo clean
cargo run
input 6 -->

```console
$ cargo run
   Compiling guessing_game v0.1.0 (file:///projects/guessing_game)
    Finished `dev` profile [unoptimized + debuginfo] target(s) in 6.44s
     Running `target/debug/guessing_game`
Guess the number!
Please input your guess.
6
You guessed: 6
```

Pada titik ini, bagian pertama dari permainan sudah selesai: kita menerima input dari
keyboard lalu mencetaknya.

## Membangkitkan Angka Rahasia

Selanjutnya, kita perlu membangkitkan angka rahasia yang akan ditebak oleh pengguna.
Angka rahasia harus berbeda setiap kali agar permainan tetap seru dimainkan lebih
dari sekali. Kita akan menggunakan angka acak antara 1 dan 100 agar permainan tidak
terlalu sulit. Rust belum menyertakan fungsionalitas bilangan acak di dalam standard
library-nya. Namun, tim Rust menyediakan [crate `rand`][randcrate] yang memiliki
fungsionalitas tersebut.

<!-- Old headings. Do not remove or links may break. -->
<a id="using-a-crate-to-get-more-functionality"></a>

### Menambah Fungsionalitas dengan Crate

Ingat bahwa crate adalah kumpulan berkas kode sumber Rust. Proyek yang sedang kita
bangun adalah sebuah crate biner, yaitu sebuah executable. Crate `rand` adalah crate
library, yang berisi kode yang dimaksudkan untuk digunakan dalam program lain dan
tidak dapat dieksekusi sendiri.

Koordinasi Cargo terhadap crate eksternal adalah tempat Cargo benar-benar bersinar.
Sebelum kita dapat menulis kode yang menggunakan `rand`, kita perlu mengubah berkas
*Cargo.toml* agar menyertakan crate `rand` sebagai dependensi. Buka berkas tersebut
sekarang dan tambahkan baris berikut di bagian paling bawah, di bawah judul bagian
`[dependencies]` yang dibuat Cargo untukmu. Pastikan kamu menuliskan `rand` persis
seperti di sini, dengan nomor versi ini, atau contoh kode dalam tutorial ini mungkin
tidak akan berfungsi:

<!-- When updating the version of `rand` used, also update the version of
`rand` used in these files so they all match:

* ch01-01-installation.md
* ch07-04-bringing-paths-into-scope-with-the-use-keyword.md
* ch14-03-cargo-workspaces.md
-->

<span class="filename">Nama berkas: Cargo.toml</span>

```toml
{{#include ../listings/ch02-guessing-game-tutorial/listing-02-02/Cargo.toml:8:}}
```

Dalam berkas *Cargo.toml*, semua yang mengikuti sebuah judul adalah bagian dari
bagian tersebut yang berlanjut sampai bagian lain dimulai. Di dalam `[dependencies]`,
kamu memberi tahu Cargo crate eksternal mana yang bergantung pada proyekmu dan versi
mana dari crate tersebut yang kamu butuhkan. Dalam kasus ini, kita menentukan crate
`rand` dengan penentu versi semantik `0.10.1`. Cargo memahami
[Semantic Versioning][semver]<!-- ignore --> (kadang disebut *SemVer*), yaitu standar
untuk menulis nomor versi. Penentu `0.10.1` sebenarnya adalah singkatan dari
`^0.10.1`, yang berarti versi apa pun yang setidaknya 0.10.1 tetapi di bawah 0.11.0.

Cargo menganggap versi-versi ini memiliki API publik yang kompatibel dengan versi
0.10.1, dan spesifikasi ini memastikan bahwa kamu akan mendapatkan rilis patch
terbaru yang masih dapat dikompilasi dengan kode di bab ini. Versi 0.11.0 atau yang
lebih tinggi tidak dijamin memiliki API yang sama dengan yang digunakan contoh-contoh
berikut.

Sekarang, tanpa mengubah kode apa pun, mari bangun proyeknya, seperti yang
ditunjukkan pada Kode 2-2.

<!-- manual-regeneration
cd listings/ch02-guessing-game-tutorial/listing-02-02/
rm Cargo.lock
cargo clean
cargo build -->

<figure class="listing" id="listing-2-2">


```console
$ cargo build
    Updating crates.io index
     Locking 8 packages to latest Rust 1.96.0 compatible versions
  Downloaded rand_core v0.10.1
  Downloaded chacha20 v0.10.1
  Downloaded rand v0.10.1
  Downloaded 3 crates (162.9KiB) in 0.59s
   Compiling libc v0.2.186
   Compiling rand_core v0.10.1
   Compiling getrandom v0.4.3
   Compiling cfg-if v1.0.4
   Compiling chacha20 v0.10.1
   Compiling rand v0.10.1
   Compiling guessing_game v0.1.0 (file:///projects/guessing_game)
    Finished `dev` profile [unoptimized + debuginfo] target(s) in 2.03s
```


<figcaption>Kode 2-2: Keluaran dari menjalankan <code>cargo build</code> setelah menambahkan crate <code>rand</code> sebagai dependensi</figcaption>
</figure>

Kamu mungkin melihat nomor versi yang berbeda (tetapi semuanya akan kompatibel
dengan kode, berkat SemVer!) dan baris yang berbeda (tergantung sistem operasi), dan
baris-baris tersebut mungkin berada dalam urutan yang berbeda.

Ketika kita menyertakan dependensi eksternal, Cargo mengambil versi terbaru dari
semua yang dibutuhkan dependensi tersebut dari *registry*, yaitu salinan data dari
[Crates.io][cratesio]. Crates.io adalah tempat orang-orang di ekosistem Rust
mempublikasikan proyek Rust open source mereka agar dapat digunakan orang lain.

Setelah memperbarui registry, Cargo memeriksa bagian `[dependencies]` dan mengunduh
crate apa pun yang tercantum dan belum diunduh. Dalam kasus ini, meskipun kita hanya
mencantumkan `rand` sebagai dependensi, Cargo juga mengambil crate lain yang
dibutuhkan `rand` agar dapat berfungsi. Setelah mengunduh crate-crate tersebut, Rust
mengompilasinya dan kemudian mengompilasi proyek dengan dependensi yang tersedia.

Jika kamu langsung menjalankan `cargo build` lagi tanpa membuat perubahan apa pun,
kamu tidak akan mendapatkan keluaran apa pun selain baris `Finished`. Cargo tahu
bahwa ia sudah mengunduh dan mengompilasi dependensi, dan kamu belum mengubah apa
pun tentangnya di berkas *Cargo.toml*. Cargo juga tahu bahwa kamu belum mengubah
apa pun pada kodemu, jadi ia tidak mengompilasi ulang kode tersebut. Karena tidak ada
yang perlu dikerjakan, ia langsung keluar.

Jika kamu membuka berkas *src/main.rs*, membuat perubahan kecil, lalu menyimpannya dan
membangun lagi, kamu hanya akan melihat dua baris keluaran:

<!-- manual-regeneration
cd listings/ch02-guessing-game-tutorial/listing-02-02/
touch src/main.rs
cargo build -->

```console
$ cargo build
   Compiling guessing_game v0.1.0 (file:///projects/guessing_game)
    Finished `dev` profile [unoptimized + debuginfo] target(s) in 0.13s
```

Baris-baris ini menunjukkan bahwa Cargo hanya memperbarui build dengan perubahan
kecilmu pada berkas *src/main.rs*. Dependensimu tidak berubah, jadi Cargo tahu bahwa
ia dapat menggunakan kembali apa yang sudah diunduh dan dikompilasi untuk dependensi
tersebut.

<!-- Old headings. Do not remove or links may break. -->
<a id="ensuring-reproducible-builds-with-the-cargo-lock-file"></a>

#### Memastikan Build yang Dapat Direproduksi

Cargo memiliki mekanisme yang memastikan bahwa kamu dapat membangun ulang artefak
yang sama setiap kali kamu atau orang lain membangun kodemu: Cargo hanya akan
menggunakan versi dependensi yang kamu tentukan sampai kamu menyatakan sebaliknya.
Sebagai contoh, misalkan minggu depan versi 0.10.2 dari crate `rand` dirilis, dan
versi itu berisi perbaikan bug penting, tetapi juga berisi regresi yang akan merusak
kodemu. Untuk menangani hal ini, Rust membuat berkas *Cargo.lock* saat kamu pertama
kali menjalankan `cargo build`, jadi sekarang kita memilikinya di direktori
*guessing_game*.

Saat kamu membangun proyek untuk pertama kali, Cargo mencari tahu semua versi
dependensi yang sesuai dengan kriteria lalu menuliskannya ke berkas *Cargo.lock*.
Saat kamu membangun proyekmu di masa depan, Cargo akan melihat bahwa berkas
*Cargo.lock* sudah ada dan akan menggunakan versi yang tercantum di sana, alih-alih
melakukan seluruh pekerjaan mencari tahu versi lagi. Ini membuatmu memiliki build
yang dapat direproduksi secara otomatis. Dengan kata lain, proyekmu akan tetap di
0.10.1 sampai kamu secara eksplisit melakukan pembaruan, berkat berkas *Cargo.lock*.
Karena berkas *Cargo.lock* penting untuk build yang dapat direproduksi, berkas ini
sering dimasukkan ke dalam source control bersama kode lain dalam proyekmu.

#### Memperbarui Crate untuk Mendapatkan Versi Baru

Ketika kamu *memang* ingin memperbarui sebuah crate, Cargo menyediakan perintah
`update`, yang akan mengabaikan berkas *Cargo.lock* dan mencari tahu semua versi
terbaru yang sesuai dengan spesifikasimu di *Cargo.toml*. Cargo kemudian akan
menuliskan versi-versi tersebut ke berkas *Cargo.lock*. Jika tidak, secara default,
Cargo hanya akan mencari versi yang lebih besar dari 0.10.1 dan lebih kecil dari
0.11.0. Jika crate `rand` telah merilis dua versi baru, 0.10.2 dan 0.999.0, kamu akan
melihat hal berikut jika menjalankan `cargo update`:

<!-- manual-regeneration
cd listings/ch02-guessing-game-tutorial/listing-02-02/
cargo update
assuming there is a new version of rand; otherwise use another update
as a guide to creating the hypothetical output shown here -->

```console
$ cargo update
    Updating crates.io index
     Locking 1 package to latest Rust 1.96.0 compatible version
    Updating rand v0.10.1 -> v0.10.2 (available: v0.999.0)
```

Cargo mengabaikan rilis 0.999.0. Pada titik ini, kamu juga akan melihat perubahan
di berkas *Cargo.lock* yang mencatat bahwa versi crate `rand` yang kamu gunakan
sekarang adalah 0.10.2. Untuk menggunakan `rand` versi 0.999.0 atau versi apa pun
dalam seri 0.999._x_, kamu harus mengubah berkas *Cargo.toml* agar terlihat seperti
ini (jangan benar-benar melakukan perubahan ini karena contoh-contoh berikut
mengasumsikan kamu menggunakan `rand` 0.10):

```toml
[dependencies]
rand = "0.999.0"
```

Saat kamu menjalankan `cargo build` berikutnya, Cargo akan memperbarui registry
crate yang tersedia dan mengevaluasi ulang kebutuhan `rand`-mu sesuai dengan versi
baru yang sudah kamu tentukan.

Masih banyak yang bisa dibahas tentang [Cargo][doccargo]<!-- ignore --> dan
[ekosistemnya][doccratesio]<!-- ignore -->, yang akan kita bahas di Bab 14, tetapi
untuk saat ini, itu saja yang perlu kamu ketahui. Cargo membuat penggunaan ulang
library menjadi sangat mudah, sehingga Rustacean dapat menulis proyek-proyek yang
lebih kecil yang dirakit dari sejumlah package.

<a id="generating-a-random-number"></a>

### Membangkitkan Angka Acak

Mari kita mulai menggunakan `rand` untuk membangkitkan angka yang akan ditebak.
Langkah berikutnya adalah memperbarui *src/main.rs*, seperti yang ditunjukkan pada
Kode 2-3.

<figure class="listing" id="listing-2-3">
<span class="file-name">Nama file: src/main.rs</span>


```rust,ignore
{{#rustdoc_include ../listings/ch02-guessing-game-tutorial/listing-02-03/src/main.rs:all}}
```


<figcaption>Kode 2-3: Menambahkan kode untuk membangkitkan angka acak</figcaption>
</figure>

Pertama, kita menambahkan baris `use rand::prelude::*;`. Modul `prelude` berisi bagian
crate `rand` yang paling sering digunakan, dan `use` membuat item-item tersebut
tersedia dalam scope program kita.

Selanjutnya, kita menambahkan dua baris di bagian tengah. Di baris pertama, kita
memanggil fungsi `rand::rng` yang memberi kita generator bilangan acak tertentu yang
akan kita gunakan: yaitu generator yang lokal untuk thread eksekusi saat ini dan
di-seed oleh sistem operasi. Kemudian, kita memanggil method `random_range` pada
generator bilangan acak tersebut. Method ini didefinisikan oleh trait `RngExt` yang
merupakan bagian dari modul `rand::prelude` yang kita bawa ke dalam scope dengan
pernyataan `use rand::prelude::*;`. Method `random_range` menerima sebuah ekspresi
rentang sebagai argumen dan menghasilkan bilangan acak dalam rentang tersebut.
Jenis ekspresi rentang yang kita gunakan di sini berbentuk `start..=end` dan bersifat
inklusif pada batas bawah dan batas atas, jadi kita perlu menentukan `1..=100` untuk
meminta angka antara 1 dan 100.

> Catatan: Kamu tidak akan langsung tahu apa yang harus dibawa ke dalam scope dan
> method serta fungsi mana yang harus dipanggil dari sebuah crate, jadi setiap crate
> memiliki dokumentasi dengan instruksi penggunaannya. Fitur menarik lainnya dari
> Cargo adalah menjalankan perintah `cargo doc --open` akan membangun dokumentasi
> yang disediakan oleh semua dependensimu secara lokal dan membukanya di peramban-mu.
> Jika kamu tertarik dengan fungsionalitas lain dari crate `rand`, misalnya, jalankan
> `cargo doc --open` dan klik `rand` di sidebar sebelah kiri.

Baris baru kedua mencetak angka rahasia. Ini berguna selama kita mengembangkan
program agar dapat mengujinya, tetapi kita akan menghapusnya dari versi final. Tidak
akan seru jika programnya langsung mencetak jawabannya saat dimulai!

Cobalah menjalankan programnya beberapa kali:

<!-- manual-regeneration
cd listings/ch02-guessing-game-tutorial/listing-02-03/
cargo run
4
cargo run
5
-->

```console
$ cargo run
   Compiling guessing_game v0.1.0 (file:///projects/guessing_game)
    Finished `dev` profile [unoptimized + debuginfo] target(s) in 0.02s
     Running `target/debug/guessing_game`
Guess the number!
The secret number is: 7
Please input your guess.
4
You guessed: 4

$ cargo run
    Finished `dev` profile [unoptimized + debuginfo] target(s) in 0.02s
     Running `target/debug/guessing_game`
Guess the number!
The secret number is: 83
Please input your guess.
5
You guessed: 5
```

Kamu seharusnya mendapatkan angka acak yang berbeda, dan semuanya harus berupa angka
antara 1 dan 100. Jika kamu mendapatkan peringatan, itu aman untuk diabaikan. Jika
kamu mendapatkan error, periksa apakah kamu memiliki `rand = "0.10.1"` di
*Cargo.toml*-mu karena versi `rand` di masa depan mungkin memiliki API yang berbeda,
tetapi versi apa pun dalam seri `0.10` seharusnya berfungsi dengan kode di bab ini.

<a id="comparing-the-guess-to-the-secret-number"></a>

## Membandingkan Tebakan dengan Angka Rahasia

Sekarang kita sudah memiliki input pengguna dan angka acak, kita bisa
membandingkannya. Langkah tersebut ditunjukkan pada Kode 2-4. Perlu diperhatikan
bahwa kode ini belum dapat dikompilasi, seperti yang akan kita jelaskan.

<figure class="listing" id="listing-2-4">
<span class="file-name">Nama file: src/main.rs</span>


```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch02-guessing-game-tutorial/listing-02-04/src/main.rs:here}}
```


<figcaption>Kode 2-4: Menangani kemungkinan nilai kembalian dari membandingkan dua angka</figcaption>
</figure>

Pertama, kita menambahkan pernyataan `use` lainnya, yang membawa tipe bernama
`std::cmp::Ordering` ke dalam scope dari standard library. Tipe `Ordering` adalah
enum lain dan memiliki variant `Less`, `Greater`, dan `Equal`. Ini adalah tiga hasil
yang mungkin terjadi saat kamu membandingkan dua nilai.

Kemudian, kita menambahkan lima baris baru di bagian bawah yang menggunakan tipe
`Ordering`. Method `cmp` membandingkan dua nilai dan dapat dipanggil pada apa pun
yang dapat dibandingkan. Ia menerima sebuah reference ke apa pun yang ingin kamu
bandingkan: di sini, ia membandingkan `guess` dengan `secret_number`. Kemudian, ia
mengembalikan sebuah variant dari enum `Ordering` yang kita bawa ke dalam scope
dengan pernyataan `use`. Kita menggunakan ekspresi
[`match`][match]<!-- ignore --> untuk memutuskan apa yang harus dilakukan selanjutnya
berdasarkan variant `Ordering` mana yang dikembalikan dari pemanggilan `cmp` dengan
nilai di `guess` dan `secret_number`.

Ekspresi `match` terdiri dari *arm*. Sebuah arm terdiri dari sebuah *pola* yang
akan dicocokkan, dan kode yang harus dijalankan jika nilai yang diberikan ke `match`
sesuai dengan pola arm tersebut. Rust mengambil nilai yang diberikan ke `match` dan
memeriksa pola setiap arm secara berurutan. Pola dan konstruksi `match` adalah fitur
Rust yang kuat: keduanya memungkinkanmu mengekspresikan berbagai situasi yang mungkin
dihadapi kodemu, dan memastikan kamu menangani semuanya. Fitur-fitur ini akan dibahas
secara mendetail di Bab 6 dan Bab 19, masing-masing.

Mari kita telusuri sebuah contoh dengan ekspresi `match` yang kita gunakan di sini.
Misalkan pengguna menebak 50 dan angka rahasia yang dibangkitkan secara acak kali
ini adalah 38.

Ketika kode membandingkan 50 dengan 38, method `cmp` akan mengembalikan
`Ordering::Greater` karena 50 lebih besar dari 38. Ekspresi `match` menerima nilai
`Ordering::Greater` dan mulai memeriksa pola setiap arm. Ia melihat pola arm pertama,
`Ordering::Less`, dan melihat bahwa nilai `Ordering::Greater` tidak cocok dengan
`Ordering::Less`, jadi ia mengabaikan kode di arm tersebut dan berpindah ke arm
berikutnya. Pola arm berikutnya adalah `Ordering::Greater`, yang *memang* cocok
dengan `Ordering::Greater`! Kode yang terkait di arm tersebut akan dijalankan dan
mencetak `Too big!` ke layar. Ekspresi `match` berakhir setelah pencocokan pertama
yang berhasil, sehingga dalam skenario ini ia tidak akan memeriksa arm terakhir.

Namun, kode di Kode 2-4 belum dapat dikompilasi. Mari kita coba:

<!--
The error numbers in this output should be that of the code **WITHOUT** the
anchor or snip comments
-->

```console
{{#include ../listings/ch02-guessing-game-tutorial/listing-02-04/output.txt}}
```

Inti dari error tersebut menyatakan bahwa ada *mismatched types* (tipe yang tidak
cocok). Rust memiliki sistem tipe yang kuat dan statis. Namun, Rust juga memiliki
*type inference*. Ketika kita menulis `let mut guess = String::new()`, Rust dapat
menyimpulkan bahwa `guess` seharusnya berupa `String` dan tidak memaksa kita untuk
menulis tipenya. `secret_number`, di sisi lain, adalah tipe angka. Beberapa tipe
angka Rust dapat memiliki nilai antara 1 dan 100: `i32`, angka 32-bit; `u32`, angka
32-bit tanpa tanda; `i64`, angka 64-bit; serta lainnya. Kecuali ditentukan lain, Rust
secara default menggunakan `i32`, yang merupakan tipe dari `secret_number` kecuali
kamu menambahkan informasi tipe di tempat lain yang menyebabkan Rust menyimpulkan
tipe angka yang berbeda. Alasan terjadinya error adalah Rust tidak dapat
membandingkan tipe string dengan tipe angka.

Pada akhirnya, kita ingin mengonversi `String` yang dibaca program sebagai input
menjadi tipe angka agar kita dapat membandingkannya secara numerik dengan angka
rahasia. Kita melakukannya dengan menambahkan baris ini ke dalam badan fungsi `main`:

<span class="filename">Nama berkas: src/main.rs</span>

```rust,ignore
{{#rustdoc_include ../listings/ch02-guessing-game-tutorial/no-listing-03-convert-string-to-number/src/main.rs:here}}
```

Barisnya adalah:

```rust,ignore
let guess: u32 = guess.trim().parse().expect("Please type a number!");
```

Kita membuat variabel bernama `guess`. Tunggu, bukankah program sudah memiliki
variabel bernama `guess`? Memang ada, tetapi Rust memungkinkan kita untuk
*shadowing* nilai `guess` sebelumnya dengan yang baru. *Shadowing* memungkinkan kita
menggunakan kembali nama variabel `guess` alih-alih memaksa kita membuat dua variabel
unik, misalnya `guess_str` dan `guess`. Kita akan membahas hal ini lebih detail di
[Bab 3][shadowing]<!-- ignore -->, tetapi untuk saat ini, ketahuilah bahwa fitur ini
sering digunakan ketika kamu ingin mengonversi sebuah nilai dari satu tipe ke tipe
lain.

Kita mengikat variabel baru ini ke ekspresi `guess.trim().parse()`. `guess` dalam
ekspresi tersebut merujuk ke variabel `guess` asli yang berisi input sebagai string.
Method `trim` pada instance `String` akan menghapus spasi kosong di awal dan akhir,
yang harus kita lakukan sebelum dapat mengonversi string ke `u32`, yang hanya dapat
berisi data numerik. Pengguna harus menekan <kbd>enter</kbd> agar `read_line` selesai
dan menerima tebakan mereka, yang menambahkan karakter baris baru ke dalam string.
Misalnya, jika pengguna mengetik <kbd>5</kbd> dan menekan <kbd>enter</kbd>, `guess`
akan terlihat seperti ini: `5\n`. `\n` merepresentasikan "newline" (baris baru).
(Di Windows, menekan <kbd>enter</kbd> menghasilkan carriage return dan newline,
`\r\n`.) Method `trim` menghapus `\n` atau `\r\n`, sehingga hanya tersisa `5`.

[Method `parse` pada string][parse]<!-- ignore --> mengonversi string ke tipe lain.
Di sini, kita menggunakannya untuk mengonversi dari string ke angka. Kita perlu
memberi tahu Rust tipe angka yang tepat yang kita inginkan dengan menggunakan
`let guess: u32`. Titik dua (`:`) setelah `guess` memberi tahu Rust bahwa kita akan
memberi anotasi tipe pada variabel tersebut. Rust memiliki beberapa tipe angka
bawaan; `u32` yang terlihat di sini adalah integer 32-bit tanpa tanda. Ini adalah
pilihan default yang baik untuk angka positif yang kecil. Kamu akan mempelajari tipe
angka lainnya di [Bab 3][integers]<!-- ignore -->.

Selain itu, anotasi `u32` dalam program contoh ini dan perbandingan dengan
`secret_number` berarti Rust akan menyimpulkan bahwa `secret_number` juga seharusnya
bertipe `u32`. Jadi, sekarang perbandingannya akan dilakukan antara dua nilai dengan
tipe yang sama!

Method `parse` hanya akan berfungsi pada karakter yang secara logis dapat dikonversi
menjadi angka dan dengan mudah dapat menyebabkan error. Misalnya, jika string berisi
`A👍%`, tidak ada cara untuk mengonversinya menjadi angka. Karena bisa gagal, method
`parse` mengembalikan tipe `Result`, sama seperti method `read_line` (yang dibahas
sebelumnya di [“Menangani Potensi Kegagalan dengan
`Result`”](#handling-potential-failure-with-result)<!-- ignore -->). Kita akan
memperlakukan `Result` ini dengan cara yang sama, yaitu dengan menggunakan method
`expect` lagi. Jika `parse` mengembalikan variant `Err` dari `Result` karena tidak
dapat membuat angka dari string, pemanggilan `expect` akan membuat permainan crash dan
mencetak pesan yang kita berikan. Jika `parse` berhasil mengonversi string menjadi
angka, ia akan mengembalikan variant `Ok` dari `Result`, dan `expect` akan
mengembalikan angka yang kita inginkan dari nilai `Ok`.

Mari kita jalankan programnya sekarang:

<!-- manual-regeneration
cd listings/ch02-guessing-game-tutorial/no-listing-03-convert-string-to-number/
touch src/main.rs
cargo run
  76
-->

```console
$ cargo run
   Compiling guessing_game v0.1.0 (file:///projects/guessing_game)
    Finished `dev` profile [unoptimized + debuginfo] target(s) in 0.26s
     Running `target/debug/guessing_game`
Guess the number!
The secret number is: 58
Please input your guess.
  76
You guessed: 76
Too big!
```

Keren! Meskipun ada spasi yang ditambahkan sebelum tebakan, program tetap dapat
mengetahui bahwa pengguna menebak 76. Jalankan programnya beberapa kali untuk
memverifikasi perilaku yang berbeda dengan berbagai jenis input: tebak angka dengan
benar, tebak angka yang terlalu besar, dan tebak angka yang terlalu kecil.

Kita sudah memiliki sebagian besar permainan yang berfungsi sekarang, tetapi pengguna
hanya dapat menebak sekali. Mari kita ubah itu dengan menambahkan perulangan!

## Mengizinkan Beberapa Tebakan dengan Perulangan

Kata kunci `loop` membuat perulangan tak terbatas. Kita akan menambahkan perulangan
untuk memberi pengguna lebih banyak kesempatan menebak angka:

<span class="filename">Nama berkas: src/main.rs</span>

```rust,ignore
{{#rustdoc_include ../listings/ch02-guessing-game-tutorial/no-listing-04-looping/src/main.rs:here}}
```

Seperti yang kamu lihat, kita telah memindahkan semua yang ada mulai dari prompt
input tebakan ke dalam sebuah perulangan. Pastikan untuk menjorokkan baris-baris di
dalam perulangan tambahan empat spasi dan jalankan programnya lagi. Program sekarang
akan meminta tebakan lain selamanya, yang sebenarnya memunculkan masalah baru.
Sepertinya pengguna tidak dapat keluar!

Pengguna selalu dapat menghentikan program dengan pintasan keyboard
<kbd>ctrl</kbd>-<kbd>C</kbd>. Tetapi ada cara lain untuk keluar dari monster yang
tak pernah puas ini, seperti yang disebutkan dalam pembahasan `parse` di
[“Membandingkan Tebakan dengan Angka Rahasia”](#comparing-the-guess-to-the-secret-number)<!-- ignore -->:
jika pengguna memasukkan jawaban yang bukan angka, program akan crash. Kita dapat
memanfaatkan hal itu untuk memungkinkan pengguna keluar, seperti yang ditunjukkan di
sini:

<!-- manual-regeneration
cd listings/ch02-guessing-game-tutorial/no-listing-04-looping/
touch src/main.rs
cargo run
(too small guess)
(too big guess)
(correct guess)
quit
-->

```console
$ cargo run
   Compiling guessing_game v0.1.0 (file:///projects/guessing_game)
    Finished `dev` profile [unoptimized + debuginfo] target(s) in 0.23s
     Running `target/debug/guessing_game`
Guess the number!
The secret number is: 59
Please input your guess.
45
You guessed: 45
Too small!
Please input your guess.
60
You guessed: 60
Too big!
Please input your guess.
59
You guessed: 59
You win!
Please input your guess.
quit

thread 'main' (6694925) panicked at src/main.rs:28:47:
Please type a number!: ParseIntError { kind: InvalidDigit }
note: run with `RUST_BACKTRACE=1` environment variable to display a backtrace
```

Mengetik `quit` memang akan menghentikan permainan, tetapi seperti yang kamu perhatikan,
memasukkan input bukan angka apa pun juga akan menghentikannya. Ini jelas kurang
optimal; kita ingin permainan juga berhenti ketika angka yang benar ditebak.

<a id="quitting-after-a-correct-guess"></a>

### Keluar Setelah Tebakan Benar

Mari kita program permainan agar keluar ketika pengguna menang dengan menambahkan
pernyataan `break`:

<span class="filename">Nama berkas: src/main.rs</span>

```rust,ignore
{{#rustdoc_include ../listings/ch02-guessing-game-tutorial/no-listing-05-quitting/src/main.rs:here}}
```

Menambahkan baris `break` setelah `You win!` membuat program keluar dari perulangan
ketika pengguna menebak angka rahasia dengan benar. Keluar dari perulangan juga
berarti keluar dari program, karena perulangan adalah bagian terakhir dari `main`.

### Menangani Input yang Tidak Valid

Untuk lebih menyempurnakan perilaku permainan, alih-alih membuat program crash ketika
pengguna memasukkan sesuatu yang bukan angka, mari kita buat permainan mengabaikan
input bukan angka sehingga pengguna dapat melanjutkan menebak. Kita dapat melakukannya
dengan mengubah baris tempat `guess` dikonversi dari `String` ke `u32`, seperti yang
ditunjukkan pada Kode 2-5.

<figure class="listing" id="listing-2-5">
<span class="file-name">Nama file: src/main.rs</span>


```rust,ignore
{{#rustdoc_include ../listings/ch02-guessing-game-tutorial/listing-02-05/src/main.rs:here}}
```


<figcaption>Kode 2-5: Mengabaikan tebakan yang bukan angka dan meminta tebakan lain alih-alih membuat program crash</figcaption>
</figure>

Kita beralih dari pemanggilan `expect` ke ekspresi `match` untuk berpindah dari
crash saat terjadi error menjadi menangani error tersebut. Ingat bahwa `parse`
mengembalikan tipe `Result` dan `Result` adalah enum yang memiliki variant `Ok` dan
`Err`. Kita menggunakan ekspresi `match` di sini, seperti yang kita lakukan dengan
hasil `Ordering` dari method `cmp`.

Jika `parse` berhasil mengubah string menjadi angka, ia akan mengembalikan nilai `Ok`
yang berisi angka hasilnya. Nilai `Ok` tersebut akan cocok dengan pola arm pertama,
dan ekspresi `match` hanya akan mengembalikan nilai `num` yang dihasilkan `parse` dan
dimasukkan ke dalam nilai `Ok`. Angka tersebut akan berakhir tepat di tempat yang kita
inginkan, yaitu di variabel `guess` baru yang kita buat.

Jika `parse` *tidak* dapat mengubah string menjadi angka, ia akan mengembalikan nilai
`Err` yang berisi informasi lebih lanjut tentang error tersebut. Nilai `Err` tidak
cocok dengan pola `Ok(num)` di arm `match` pertama, tetapi cocok dengan pola `Err(_)`
di arm kedua. Garis bawah, `_`, adalah nilai penangkap-semua; dalam contoh ini, kita
menyatakan bahwa kita ingin mencocokkan semua nilai `Err`, apa pun informasi yang ada
di dalamnya. Jadi, program akan menjalankan kode arm kedua, yaitu `continue`, yang
memberi tahu program untuk langsung ke iterasi berikutnya dari `loop` dan meminta
tebakan lain. Dengan demikian, secara efektif program mengabaikan semua error yang
mungkin ditemui `parse`!

Sekarang semua yang ada di program seharusnya berfungsi sebagaimana mestinya. Mari
kita coba:

<!-- manual-regeneration
cd listings/ch02-guessing-game-tutorial/listing-02-05/
cargo run
(too small guess)
(too big guess)
foo
(correct guess)
-->

```console
$ cargo run
   Compiling guessing_game v0.1.0 (file:///projects/guessing_game)
    Finished `dev` profile [unoptimized + debuginfo] target(s) in 0.13s
     Running `target/debug/guessing_game`
Guess the number!
The secret number is: 61
Please input your guess.
10
You guessed: 10
Too small!
Please input your guess.
99
You guessed: 99
Too big!
Please input your guess.
foo
Please input your guess.
61
You guessed: 61
You win!
```

Luar biasa! Dengan satu penyesuaian kecil terakhir, kita akan menyelesaikan permainan
tebak angka. Ingat bahwa program masih mencetak angka rahasia. Itu berhasil untuk
pengujian, tetapi merusak permainan. Mari kita hapus `println!` yang mencetak angka
rahasia. Kode 2-6 menunjukkan kode final.

<figure class="listing" id="listing-2-6">
<span class="file-name">Nama file: src/main.rs</span>


```rust,ignore
{{#rustdoc_include ../listings/ch02-guessing-game-tutorial/listing-02-06/src/main.rs}}
```


<figcaption>Kode 2-6: Kode lengkap permainan tebak angka</figcaption>
</figure>

Pada titik ini, kamu telah berhasil membangun permainan tebak angka. Selamat!

## Ringkasan

Proyek ini adalah cara praktik untuk memperkenalkanmu pada banyak konsep baru Rust:
`let`, `match`, fungsi, penggunaan crate eksternal, dan lainnya. Dalam beberapa bab
berikutnya, kamu akan mempelajari konsep-konsep ini secara lebih mendalam. Bab 3
membahas konsep yang dimiliki sebagian besar bahasa pemrograman, seperti variabel,
tipe data, dan fungsi, serta menunjukkan cara menggunakannya di Rust. Bab 4
mengeksplorasi *ownership*, fitur yang membuat Rust berbeda dari bahasa lain. Bab 5
membahas struct dan sintaks method, dan Bab 6 menjelaskan cara kerja enum.

[prelude]: ../std/prelude/index.html
[variables-and-mutability]: ch03-01-variables-and-mutability.html#variables-and-mutability
[comments]: ch03-04-comments.html
[string]: ../std/string/struct.String.html
[iostdin]: ../std/io/struct.Stdin.html
[read_line]: ../std/io/struct.Stdin.html#method.read_line
[result]: ../std/result/enum.Result.html
[enums]: ch06-00-enums.html
[expect]: ../std/result/enum.Result.html#method.expect
[recover]: ch09-02-recoverable-errors-with-result.html
[randcrate]: https://crates.io/crates/rand
[semver]: http://semver.org
[cratesio]: https://crates.io/
[doccargo]: https://doc.rust-lang.org/cargo/
[doccratesio]: https://doc.rust-lang.org/cargo/reference/publishing.html
[match]: ch06-02-match.html
[shadowing]: ch03-01-variables-and-mutability.html#shadowing
[parse]: ../std/primitive.str.html#method.parse
[integers]: ch03-02-data-types.html#integer-types
