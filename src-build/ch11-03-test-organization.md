## Organisasi Tes

Seperti yang disebutkan di awal bab, pengujian adalah disiplin yang kompleks, dan orang yang berbeda
memakai terminologi dan organisasi yang berbeda. Komunitas Rust memikirkan tes dalam dua kategori utama:
tes unit dan tes integrasi. _Tes unit_ berukuran kecil dan lebih fokus, menguji satu modul secara terisolasi
dalam satu waktu, dan dapat menguji antarmuka privat. _Tes integrasi_ sepenuhnya eksternal terhadap
pustakamu dan memakai kodemu dengan cara yang sama seperti kode eksternal lainnya, hanya memakai antarmuka
publik, dan berpotensi menjalankan beberapa modul dalam satu tes.

Menulis kedua jenis tes ini penting untuk memastikan bahwa bagian-bagian pustakamu bekerja sesuai harapan,
baik secara terpisah maupun bersama-sama.

### Tes Unit

Tujuan tes unit adalah menguji setiap unit kode secara terisolasi dari kode lainnya agar dengan cepat
dapat menentukan di mana kode berfungsi dan tidak berfungsi sesuai harapan. Kamu akan menaruh tes unit di
direktori _src_ di setiap file bersama kode yang diujinya. Konvensinya adalah membuat modul bernama `tests`
di setiap file untuk berisi fungsi-fungsi tes, dan memberi anotasi pada modul tersebut dengan `cfg(test)`.

#### Modul `tests` dan `#[cfg(test)]`

Anotasi `#[cfg(test)]` pada modul `tests` memberi tahu Rust untuk mengompilasi dan menjalankan kode tes
hanya ketika kamu menjalankan `cargo test`, bukan ketika kamu menjalankan `cargo build`. Ini menghemat
waktu kompilasi ketika kamu hanya ingin membangun pustaka dan menghemat ruang pada artefak hasil kompilasi
karena tes tidak disertakan. Kamu akan melihat bahwa karena tes integrasi berada di direktori yang berbeda,
mereka tidak memerlukan anotasi `#[cfg(test)]`. Namun, karena tes unit berada di file yang sama dengan
kodenya, kamu akan memakai `#[cfg(test)]` untuk menentukan bahwa tes tersebut tidak boleh disertakan dalam
hasil kompilasi.

Ingat bahwa ketika kita membuat proyek `adder` baru di bagian pertama bab ini, Cargo menghasilkan kode ini
untuk kita:

<span class="filename">Nama file: src/lib.rs</span>

```rust,noplayground
{{#rustdoc_include ../listings/ch11-writing-automated-tests/listing-11-01/src/lib.rs}}
```

Pada modul `tests` yang dibuat otomatis, atribut `cfg` adalah singkatan dari _configuration_ (konfigurasi)
dan memberi tahu Rust bahwa item berikutnya hanya boleh disertakan jika ada opsi konfigurasi tertentu. Dalam
kasus ini, opsi konfigurasinya adalah `test`, yang disediakan oleh Rust untuk mengompilasi dan menjalankan
tes. Dengan memakai atribut `cfg`, Cargo hanya mengompilasi kode tes kita jika kita benar-benar menjalankan
tes dengan `cargo test`. Ini mencakup fungsi pembantu (helper) apa pun yang mungkin ada di dalam modul ini,
selain fungsi yang beranotasi `#[test]`.

<!-- Judul lama. Jangan dihapus atau tautan bisa rusak. -->

<a id="testing-private-functions"></a>

#### Tes Fungsi Privat

Ada perdebatan di komunitas pengujian tentang apakah fungsi privat sebaiknya diuji secara langsung, dan
beberapa bahasa lain menyulitkan atau bahkan tidak mungkin untuk menguji fungsi privat. Terlepas dari
aliran pengujian mana yang kamu anut, aturan privasi Rust memang memungkinkanmu menguji fungsi privat.
Perhatikan kode pada Kode 11-12 dengan fungsi privat `internal_adder`.

<figure class="listing" id="listing-11-12">
<span class="file-name">Nama file: src/lib.rs</span>


```rust,noplayground
{{#rustdoc_include ../listings/ch11-writing-automated-tests/listing-11-12/src/lib.rs}}
```


<figcaption>Kode 11-12: Menguji fungsi privat</figcaption>
</figure>

Perhatikan bahwa fungsi `internal_adder` tidak diberi tanda `pub`. Tes hanyalah kode Rust, dan modul `tests`
hanyalah modul lain. Seperti yang kita bahas di [“Path untuk Merujuk ke Item dalam Pohon Modul”][paths]<!-- ignore -->,
item di modul anak (child) dapat memakai item di modul leluhurnya. Dalam tes ini, kita membawa semua item milik
induk modul `tests` ke dalam scope dengan `use super::*`, dan kemudian tes dapat memanggil `internal_adder`.
Jika kamu tidak berpikir bahwa fungsi privat seharusnya diuji, tidak ada yang ada di Rust yang akan memaksamu
untuk melakukannya.

### Tes Integrasi

Di Rust, tes integrasi sepenuhnya eksternal terhadap pustakamu. Mereka memakai pustakamu dengan cara yang
sama seperti kode lain mana pun, yang berarti mereka hanya bisa memanggil fungsi yang merupakan bagian dari
API publik pustakamu. Tujuannya adalah menguji apakah banyak bagian pustakamu bekerja sama dengan benar.
Unit kode yang bekerja dengan benar secara mandiri bisa bermasalah ketika diintegrasikan, sehingga cakupan
tes untuk kode yang sudah terintegrasi juga penting. Untuk membuat tes integrasi, kamu pertama-tama
membutuhkan direktori _tests_.

#### Direktori _tests_

Kita membuat direktori _tests_ di level atas direktori proyek kita, di samping _src_. Cargo tahu untuk
mencari file tes integrasi di direktori ini. Kita kemudian bisa membuat sebanyak mungkin file tes yang kita
mau, dan Cargo akan mengompilasi setiap file sebagai crate individual.

Mari kita buat sebuah tes integrasi. Dengan kode di Kode 11-12 masih berada di file _src/lib.rs_, buat
direktori _tests_, dan buat file baru bernama _tests/integration_test.rs_. Struktur direktorimu seharusnya
terlihat seperti ini:

```text
adder
├── Cargo.lock
├── Cargo.toml
├── src
│   └── lib.rs
└── tests
    └── integration_test.rs
```

Masukkan kode di Kode 11-13 ke dalam file _tests/integration_test.rs_.

<figure class="listing" id="listing-11-13">
<span class="file-name">Nama file: tests/integration_test.rs</span>


```rust,ignore
{{#rustdoc_include ../listings/ch11-writing-automated-tests/listing-11-13/tests/integration_test.rs}}
```


<figcaption>Kode 11-13: Tes integrasi untuk sebuah fungsi dalam crate <code>adder</code></figcaption>
</figure>

Setiap file dalam direktori _tests_ adalah crate terpisah, sehingga kita perlu membawa pustaka kita ke
dalam scope setiap crate tes. Karena itu, kita menambahkan `use adder::add_two;` di bagian atas kode, yang
tidak kita butuhkan pada tes unit.

Kita tidak perlu memberi anotasi kode apa pun di _tests/integration_test.rs_ dengan `#[cfg(test)]`. Cargo
memperlakukan direktori _tests_ secara khusus dan hanya mengompilasi file di direktori ini ketika kita
menjalankan `cargo test`. Jalankan `cargo test` sekarang:

```console
{{#include ../listings/ch11-writing-automated-tests/listing-11-13/output.txt}}
```

Tiga bagian keluaran mencakup tes unit, tes integrasi, dan tes dokumentasi. Perhatikan bahwa jika ada tes
dalam sebuah bagian yang gagal, bagian-bagian berikutnya tidak akan dijalankan. Misalnya, jika sebuah tes
unit gagal, tidak akan ada keluaran untuk tes integrasi dan tes dokumentasi, karena tes-tes tersebut hanya
akan dijalankan jika semua tes unit lolos.

Bagian pertama untuk tes unit sama dengan yang sudah kita lihat: satu baris untuk setiap tes unit (salah
satunya bernama `internal` yang kita tambahkan di Kode 11-12) dan kemudian sebuah baris ringkasan untuk tes
unit.

Bagian tes integrasi dimulai dengan baris `Running tests/integration_test.rs`. Selanjutnya, ada satu baris
untuk setiap fungsi tes dalam tes integrasi tersebut dan sebuah baris ringkasan untuk hasil tes integrasi
tepat sebelum bagian `Doc-tests adder` dimulai.

Setiap file tes integrasi memiliki bagiannya sendiri, sehingga jika kita menambahkan lebih banyak file di
direktori _tests_, akan ada lebih banyak bagian tes integrasi.

Kita masih bisa menjalankan fungsi tes integrasi tertentu dengan menentukan nama fungsi tes sebagai argumen
ke `cargo test`. Untuk menjalankan semua tes dalam file tes integrasi tertentu, gunakan argumen `--test` pada
`cargo test` diikuti dengan nama file tersebut:

```console
{{#include ../listings/ch11-writing-automated-tests/output-only-05-single-integration/output.txt}}
```

Perintah ini hanya menjalankan tes dalam file _tests/integration_test.rs_.

#### Submodul dalam Tes Integrasi

Ketika kamu menambahkan lebih banyak tes integrasi, kamu mungkin ingin membuat lebih banyak file di direktori
_tests_ untuk membantu mengorganisasinya; misalnya, kamu bisa mengelompokkan fungsi tes berdasarkan
fungsionalitas yang diujinya. Seperti yang disebutkan sebelumnya, setiap file di direktori _tests_
dikompilasi sebagai crate terpisah sendiri, yang berguna untuk membuat scope terpisah agar lebih mendekati
cara pengguna akhir memakai crate-mu. Namun, ini berarti file di direktori _tests_ tidak berbagi perilaku
yang sama dengan file di _src_, seperti yang sudah kamu pelajari di Bab 7 tentang cara memisahkan kode menjadi
modul dan file.

Perbedaan perilaku file di direktori _tests_ paling terlihat ketika kamu memiliki sekumpulan fungsi pembantu
yang ingin dipakai di beberapa file tes integrasi, dan kamu mencoba mengikuti langkah-langkah di bagian
[“Memisahkan Modul ke dalam File Berbeda”][separating-modules-into-files]<!-- ignore --> Bab 7 untuk mengekstraknya
menjadi modul bersama. Misalnya, jika kita membuat _tests/common.rs_ dan menaruh fungsi bernama `setup` di
dalamnya, kita bisa menambahkan kode ke `setup` yang ingin kita panggil dari beberapa fungsi tes di beberapa
file tes:

<span class="filename">Nama file: tests/common.rs</span>

```rust,noplayground
{{#rustdoc_include ../listings/ch11-writing-automated-tests/no-listing-12-shared-test-code-problem/tests/common.rs}}
```

Ketika kita menjalankan tes lagi, kita akan melihat bagian baru dalam keluaran tes untuk file _common.rs_,
meskipun file ini tidak berisi fungsi tes apa pun dan kita juga tidak memanggil fungsi `setup` dari mana pun:

```console
{{#include ../listings/ch11-writing-automated-tests/no-listing-12-shared-test-code-problem/output.txt}}
```

Munculnya `common` dalam hasil tes dengan tampilan `running 0 tests` untuknya bukanlah yang kita inginkan.
Kita hanya ingin berbagi beberapa kode dengan file tes integrasi lainnya. Untuk menghindari `common` muncul
dalam keluaran tes, alih-alih membuat _tests/common.rs_, kita akan membuat _tests/common/mod.rs_. Struktur
direktori proyek sekarang terlihat seperti ini:

```text
├── Cargo.lock
├── Cargo.toml
├── src
│   └── lib.rs
└── tests
    ├── common
    │   └── mod.rs
    └── integration_test.rs
```

Ini adalah konvensi penamaan lama yang juga dipahami Rust, yang kita sebutkan di bagian [“Path File Alternatif”][alt-paths]<!-- ignore -->
di Bab 7. Memberi nama file seperti ini memberi tahu Rust untuk tidak memperlakukan modul `common` sebagai file tes
integrasi. Ketika kita memindahkan kode fungsi `setup` ke _tests/common/mod.rs_ dan menghapus file _tests/common.rs_,
bagian dalam keluaran tes tidak akan muncul lagi. File di subdirektori direktori _tests_ tidak dikompilasi sebagai
crate terpisah atau memiliki bagian dalam keluaran tes.

Setelah kita membuat _tests/common/mod.rs_, kita bisa memakainya dari file tes integrasi mana pun sebagai modul.
Berikut contoh memanggil fungsi `setup` dari tes `it_adds_two` di _tests/integration_test.rs_:

<span class="filename">Nama file: tests/integration_test.rs</span>

```rust,ignore
{{#rustdoc_include ../listings/ch11-writing-automated-tests/no-listing-13-fix-shared-test-code-problem/tests/integration_test.rs}}
```

Perhatikan bahwa deklarasi `mod common;` sama dengan deklarasi modul yang kita demonstrasikan pada Kode 7-21.
Kemudian, di dalam fungsi tes, kita bisa memanggil fungsi `common::setup()`.

#### Tes Integrasi untuk Crate Binary

Jika proyek kita adalah crate binary yang hanya berisi file _src/main.rs_ dan tidak memiliki file _src/lib.rs_,
kita tidak bisa membuat tes integrasi di direktori _tests_ dan membawa fungsi yang didefinisikan di file
_src/main.rs_ ke dalam scope dengan pernyataan `use`. Hanya crate pustaka yang mengekspos fungsi yang bisa dipakai
crate lain; crate binary dimaksudkan untuk dijalankan secara mandiri.

Ini adalah salah satu alasan mengapa proyek Rust yang menyediakan binary memiliki file _src/main.rs_ yang sederhana
dan memanggil logika yang berada di file _src/lib.rs_. Dengan struktur itu, tes integrasi _bisa_ menguji crate
pustaka dengan `use` untuk membuat fungsionalitas penting tersedia. Jika fungsionalitas penting berjalan dengan
benar, sedikit kode di file _src/main.rs_ juga akan berjalan, dan sedikit kode itu tidak perlu diuji.

## Ringkasan

Fitur pengujian Rust menyediakan cara untuk menentukan bagaimana kode seharusnya berfungsi untuk memastikan
bahwa kode terus bekerja seperti yang kamu harapkan, bahkan ketika kamu membuat perubahan. Tes unit menguji
bagian-bagian berbeda dari pustaka secara terpisah dan dapat menguji detail implementasi privat. Tes integrasi
memeriksa bahwa banyak bagian pustaka bekerja sama dengan benar, dan mereka memakai API publik pustaka untuk
menguji kode dengan cara yang sama seperti kode eksternal akan memakainya. Meskipun sistem tipe dan aturan
kepemilikan Rust membantu mencegah beberapa jenis bug, tes tetap penting untuk mengurangi bug logika yang
berkaitan dengan bagaimana kode kamu seharusnya berperilaku.

Mari gabungkan pengetahuan yang kamu pelajari di bab ini dan bab-bab sebelumnya untuk mengerjakan sebuah proyek!

[paths]: ch07-03-paths-for-referring-to-an-item-in-the-module-tree.html
[separating-modules-into-files]: ch07-05-separating-modules-into-different-files.html
[alt-paths]: ch07-05-separating-modules-into-different-files.html#alternate-file-paths
