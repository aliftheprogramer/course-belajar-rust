## Mengontrol Cara Tes Dijalankan

Sama seperti `cargo run` mengompilasi kodemu lalu menjalankan binary yang dihasilkan,
`cargo test` mengompilasi kodemu dalam mode tes lalu menjalankan binary tes yang
dihasilkan. Perilaku default binary yang dihasilkan oleh `cargo test` adalah menjalankan
semua tes secara paralel dan menangkap keluaran yang dihasilkan selama tes berjalan,
sehingga keluaran tersebut tidak ditampilkan dan keluaran yang terkait hasil tes lebih
mudah dibaca. Namun, kamu bisa menentukan opsi baris perintah untuk mengubah perilaku
default ini.

Beberapa opsi baris perintah diteruskan ke `cargo test`, dan beberapa lainnya diteruskan
ke binary tes yang dihasilkan. Untuk memisahkan kedua jenis argumen ini, kamu menuliskan
argumen untuk `cargo test` diikuti pemisah `--`, lalu argumen untuk binary tes. Menjalankan
`cargo test --help` menampilkan opsi yang bisa dipakai dengan `cargo test`, dan menjalankan
`cargo test -- --help` menampilkan opsi yang bisa dipakai setelah pemisah. Opsi-opsi ini juga
didokumentasikan di [bagian “Tests” dari _The `rustc` Book_][tests].

[tests]: https://doc.rust-lang.org/rustc/tests/index.html

### Menjalankan Tes secara Paralel atau Berurutan

Ketika kamu menjalankan beberapa tes, secara default tes-tes tersebut berjalan secara paralel
menggunakan thread, yang berarti tes selesai lebih cepat dan kamu mendapat umpan balik lebih
awal. Karena tes berjalan pada waktu yang sama, kamu harus memastikan bahwa tesmu tidak saling
bergantung atau bergantung pada keadaan bersama (shared state) apa pun, termasuk lingkungan
bersama, seperti direktori kerja saat ini atau variabel lingkungan.

Misalnya, bayangkan setiap tesmu menjalankan kode yang membuat sebuah file di disk bernama
_test-output.txt_ dan menulis beberapa data ke file tersebut. Lalu, setiap tes membaca data di
file itu dan menegaskan bahwa file tersebut berisi nilai tertentu, yang berbeda di setiap tes.
Karena tes berjalan pada waktu yang sama, satu tes mungkin menimpa file di antara waktu ketika
tes lain sedang menulis dan membaca file tersebut. Tes kedua kemudian akan gagal, bukan karena
kodenya salah, melainkan karena tes-tes saling mengganggu ketika berjalan secara paralel. Salah
satu solusinya adalah memastikan setiap tes menulis ke file yang berbeda; solusi lainnya adalah
menjalankan tes satu per satu.

Jika kamu tidak ingin menjalankan tes secara paralel atau jika kamu menginginkan kontrol yang
lebih rinci atas jumlah thread yang dipakai, kamu bisa mengirim flag `--test-threads` beserta
jumlah thread yang kamu inginkan ke binary tes. Perhatikan contoh berikut:

```console
$ cargo test -- --test-threads=1
```

Kita mengatur jumlah thread tes menjadi `1`, memberi tahu program untuk tidak memakai
paralelisme. Menjalankan tes menggunakan satu thread akan lebih lama daripada menjalankannya
secara paralel, tetapi tes tidak akan saling mengganggu jika mereka memakai keadaan bersama.

### Menampilkan Keluaran Fungsi

Secara default, jika sebuah tes lolos, pustaka tes Rust menangkap apa pun yang dicetak ke
standard output. Misalnya, jika kita memanggil `println!` di dalam tes dan tes itu lolos, kita
tidak akan melihat keluaran `println!` di terminal; kita hanya melihat baris yang menunjukkan
bahwa tes itu lolos. Jika sebuah tes gagal, kita akan melihat apa pun yang dicetak ke standard
output bersama dengan sisa pesan kegagalan.

Sebagai contoh, Kode 11-10 memiliki fungsi konyol yang mencetak nilai parameternya dan
mengembalikan 10, serta sebuah tes yang lolos dan sebuah tes yang gagal.

<figure class="listing" id="listing-11-10">
<span class="file-name">Nama file: src/lib.rs</span>


```rust,panics,noplayground
{{#rustdoc_include ../listings/ch11-writing-automated-tests/listing-11-10/src/lib.rs}}
```


<figcaption>Kode 11-10: Tes untuk fungsi yang memanggil <code>println!</code></figcaption>
</figure>

Ketika kita menjalankan tes-tes ini dengan `cargo test`, kita akan melihat keluaran berikut:

```console
{{#include ../listings/ch11-writing-automated-tests/listing-11-10/output.txt}}
```

Perhatikan bahwa di mana pun dalam keluaran ini kita tidak melihat `I got the value 4`, yang
dicetak ketika tes yang lolos dijalankan. Keluaran tersebut telah ditangkap. Keluaran dari tes
yang gagal, `I got the value 8`, muncul di bagian keluaran ringkasan tes, yang juga menampilkan
penyebab kegagalan tes.

Jika kita ingin melihat nilai yang dicetak untuk tes yang lolos juga, kita bisa memberi tahu Rust
untuk menampilkan keluaran tes yang sukses juga dengan `--show-output`:

```console
$ cargo test -- --show-output
```

Ketika kita menjalankan tes pada Kode 11-10 lagi dengan flag `--show-output`, kita melihat keluaran
berikut:

```console
{{#include ../listings/ch11-writing-automated-tests/output-only-01-show-output/output.txt}}
```

### Menjalankan Sebagian Tes Berdasarkan Nama

Menjalankan seluruh rangkaian tes terkadang bisa memakan waktu lama. Jika kamu sedang mengerjakan
kode di area tertentu, kamu mungkin hanya ingin menjalankan tes yang terkait dengan kode tersebut.
Kamu bisa memilih tes mana yang akan dijalankan dengan memberikan nama tes atau beberapa nama tes
sebagai argumen ke `cargo test`.

Untuk mendemonstrasikan cara menjalankan sebagian tes, pertama-tama kita akan membuat tiga tes untuk
fungsi `add_two` kita, seperti yang ditunjukkan pada Kode 11-11, lalu memilih mana yang akan dijalankan.

<figure class="listing" id="listing-11-11">
<span class="file-name">Nama file: src/lib.rs</span>


```rust,noplayground
{{#rustdoc_include ../listings/ch11-writing-automated-tests/listing-11-11/src/lib.rs}}
```


<figcaption>Kode 11-11: Tiga tes dengan tiga nama berbeda</figcaption>
</figure>

Jika kita menjalankan tes tanpa memberikan argumen apa pun, seperti yang kita lihat sebelumnya, semua
tes akan berjalan secara paralel:

```console
{{#include ../listings/ch11-writing-automated-tests/listing-11-11/output.txt}}
```

#### Menjalankan Tes Tunggal

Kita bisa memberikan nama fungsi tes apa pun ke `cargo test` untuk hanya menjalankan tes tersebut:

```console
{{#include ../listings/ch11-writing-automated-tests/output-only-02-single-test/output.txt}}
```

Hanya tes dengan nama `one_hundred` yang berjalan; dua tes lainnya tidak cocok dengan nama tersebut.
Keluaran tes memberi tahu kita bahwa ada tes lain yang tidak dijalankan dengan menampilkan
`2 filtered out` di bagian akhir.

Kita tidak bisa menentukan nama beberapa tes dengan cara ini; hanya nilai pertama yang diberikan ke
`cargo test` yang akan dipakai. Tetapi ada cara untuk menjalankan beberapa tes.

#### Memfilter untuk Menjalankan Beberapa Tes

Kita bisa menentukan sebagian dari nama tes, dan tes apa pun yang namanya cocok dengan nilai tersebut
akan dijalankan. Misalnya, karena dua nama tes kita mengandung `add`, kita bisa menjalankan kedua tes
itu dengan menjalankan `cargo test add`:

```console
{{#include ../listings/ch11-writing-automated-tests/output-only-03-multiple-tests/output.txt}}
```

Perintah ini menjalankan semua tes yang memiliki `add` dalam namanya dan memfilter keluar tes yang
bernama `one_hundred`. Perhatikan juga bahwa modul tempat sebuah tes berada menjadi bagian dari nama
tes tersebut, sehingga kita bisa menjalankan semua tes dalam sebuah modul dengan memfilter berdasarkan
nama modul tersebut.

<!-- Judul lama. Jangan dihapus atau tautan bisa rusak. -->

<a id="ignoring-some-tests-unless-specifically-requested"></a>

### Mengabaikan Tes Kecuali Diminta Secara Khusus

Terkadang beberapa tes tertentu membutuhkan waktu yang sangat lama untuk dijalankan, sehingga kamu
mungkin ingin mengecualikannya selama sebagian besar eksekusi `cargo test`. Alih-alih mendaftar semua
tes yang ingin kamu jalankan sebagai argumen, kamu bisa memberi anotasi pada tes yang memakan waktu
dengan atribut `ignore` untuk mengecualikannya, seperti yang ditunjukkan di sini:

<span class="filename">Nama file: src/lib.rs</span>

```rust,noplayground
{{#rustdoc_include ../listings/ch11-writing-automated-tests/no-listing-11-ignore-a-test/src/lib.rs:here}}
```

Setelah `#[test]`, kita menambahkan baris `#[ignore]` pada tes yang ingin kita kecualikan. Sekarang
ketika kita menjalankan tes kita, `it_works` berjalan, tetapi `expensive_test` tidak:

```console
{{#include ../listings/ch11-writing-automated-tests/no-listing-11-ignore-a-test/output.txt}}
```

Fungsi `expensive_test` tercantum sebagai `ignored`. Jika kita ingin menjalankan hanya tes yang
diabaikan, kita bisa menggunakan `cargo test -- --ignored`:

```console
{{#include ../listings/ch11-writing-automated-tests/output-only-04-running-ignored/output.txt}}
```

Dengan mengontrol tes mana yang dijalankan, kamu bisa memastikan hasil `cargo test` kamu didapat
dengan cepat. Ketika kamu sudah sampai pada titik di mana masuk akal untuk memeriksa hasil tes yang
`ignored` dan kamu punya waktu untuk menunggu hasilnya, kamu bisa menjalankan `cargo test -- --ignored`
sebagai gantinya. Jika kamu ingin menjalankan semua tes, baik yang diabaikan maupun tidak, kamu bisa
menjalankan `cargo test -- --include-ignored`.
