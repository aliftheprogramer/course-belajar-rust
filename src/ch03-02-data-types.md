<a id="data-types"></a>

## Tipe Data

Setiap nilai di Rust memiliki suatu *tipe data*, yang memberi tahu Rust jenis data
apa yang sedang ditentukan sehingga Rust tahu bagaimana cara mengolah data tersebut.
Kita akan melihat dua subset tipe data: skalar dan majemuk.

Ingatlah bahwa Rust adalah bahasa *statically typed*, yang berarti Rust harus
mengetahui tipe dari semua variabel pada waktu kompilasi. Kompilator biasanya dapat
menyimpulkan tipe yang ingin kita gunakan berdasarkan nilainya dan cara kita
menggunakannya. Dalam kasus ketika banyak tipe mungkin dipakai, seperti ketika kita
mengonversi `String` menjadi tipe numerik menggunakan `parse` di bagian [“Membandingkan
Tebakan dengan Angka Rahasia”][comparing-the-guess-to-the-secret-number]<!-- ignore -->
pada Bab 2, kita harus menambahkan anotasi tipe, seperti ini:

```rust
let guess: u32 = "42".parse().expect("Not a number!");
```

Jika kita tidak menambahkan anotasi tipe `: u32` seperti yang ditunjukkan pada kode
sebelumnya, Rust akan menampilkan error berikut, yang berarti kompilator memerlukan
informasi tambahan dari kita untuk mengetahui tipe mana yang kita inginkan:

```console
{{#include ../listings/ch03-common-programming-concepts/output-only-01-no-type-annotations/output.txt}}
```

Kamu akan melihat anotasi tipe yang berbeda untuk tipe data lainnya.

### Tipe Skalar

Tipe *skalar* merepresentasikan satu nilai tunggal. Rust memiliki empat tipe skalar
utama: integer, bilangan floating-point, Boolean, dan karakter. Kamu mungkin
mengenalinya dari bahasa pemrograman lain. Mari langsung lihat cara kerjanya di Rust.

<a id="integer-types"></a>

#### Tipe Integer

*Integer* adalah angka tanpa komponen pecahan. Kita telah menggunakan satu tipe
integer di Bab 2, yaitu tipe `u32`. Deklarasi tipe ini menunjukkan bahwa nilai yang
terkait dengannya harus berupa integer tanpa tanda (tipe integer bertanda diawali
dengan `i`, bukan `u`) yang memakan 32 bit ruang. Tabel 3-1 menunjukkan tipe integer
bawaan di Rust. Kita dapat menggunakan salah satu varian ini untuk mendeklarasikan
tipe dari sebuah nilai integer.

<span class="caption">Tabel 3-1: Tipe Integer di Rust</span>

| Panjang  | Bertanda  | Tanpa Tanda |
| ------- | ------- | -------- |
| 8-bit   | `i8`    | `u8`     |
| 16-bit  | `i16`   | `u16`    |
| 32-bit  | `i32`   | `u32`    |
| 64-bit  | `i64`   | `u64`    |
| 128-bit | `i128`  | `u128`   |
| Bergantung arsitektur | `isize` | `usize`  |

Setiap varian dapat bertanda atau tanpa tanda dan memiliki ukuran yang eksplisit.
*Bertanda* dan *tanpa tanda* merujuk pada apakah angka tersebut mungkin bernilai
negatif—dengan kata lain, apakah angka tersebut perlu memiliki tanda bersamanya
(bertanda) atau apakah angka tersebut hanya akan selalu positif sehingga dapat
direpresentasikan tanpa tanda (tanpa tanda). Ini seperti menulis angka di atas
kertas: ketika tanda itu penting, sebuah angka ditulis dengan tanda plus atau tanda
minus; namun, ketika aman untuk berasumsi bahwa angka tersebut positif, angka itu
ditulis tanpa tanda. Angka bertanda disimpan menggunakan representasi
[two’s complement][twos-complement]<!-- ignore -->.

Setiap varian bertanda dapat menyimpan angka dari −(2<sup>n − 1</sup>) hingga
2<sup>n − 1</sup> − 1 secara inklusif, dengan *n* adalah jumlah bit yang digunakan
varian tersebut. Jadi, `i8` dapat menyimpan angka dari −(2<sup>7</sup>) hingga
2<sup>7</sup> − 1, yang sama dengan −128 hingga 127. Varian tanpa tanda dapat
menyimpan angka dari 0 hingga 2<sup>n</sup> − 1, jadi `u8` dapat menyimpan angka dari
0 hingga 2<sup>8</sup> − 1, yang sama dengan 0 hingga 255.

Selain itu, tipe `isize` dan `usize` bergantung pada arsitektur komputer tempat
programmu berjalan: 64 bit jika kamu berada di arsitektur 64-bit dan 32 bit jika kamu
berada di arsitektur 32-bit.

Kamu dapat menulis literal integer dalam salah satu bentuk yang ditunjukkan pada Tabel
3-2. Perlu diperhatikan bahwa literal angka yang dapat berupa beberapa tipe numerik
memungkinkan penggunaan sufiks tipe, seperti `57u8`, untuk menentukan tipenya. Literal
angka juga dapat menggunakan `_` sebagai pemisah visual agar angka lebih mudah dibaca,
seperti `1_000`, yang akan memiliki nilai yang sama seolah-olah kamu menulis `1000`.

<span class="caption">Tabel 3-2: Literal Integer di Rust</span>

| Literal angka  | Contoh       |
| ---------------- | ------------- |
| Desimal          | `98_222`      |
| Heksadesimal     | `0xff`        |
| Oktal            | `0o77`        |
| Biner            | `0b1111_0000` |
| Byte (hanya `u8`) | `b'A'`        |

Jadi, bagaimana kamu tahu tipe integer mana yang harus digunakan? Jika kamu ragu,
default Rust umumnya merupakan tempat yang baik untuk memulai: tipe integer secara
default adalah `i32`. Situasi utama di mana kamu akan menggunakan `isize` atau `usize`
adalah ketika mengindeks suatu jenis koleksi.

> ##### Integer Overflow
>
> Misalkan kamu memiliki variabel bertipe `u8` yang dapat menampung nilai antara 0
> dan 255. Jika kamu mencoba mengubah variabel tersebut ke nilai di luar rentang itu,
> seperti 256, *integer overflow* akan terjadi, yang dapat menghasilkan salah satu dari
> dua perilaku. Ketika kamu mengompilasi dalam mode debug, Rust menyertakan
> pemeriksaan untuk integer overflow yang menyebabkan programmu *panic* saat runtime
> jika perilaku ini terjadi. Rust menggunakan istilah *panicking* ketika sebuah program
> keluar dengan error; kita akan membahas panic secara lebih mendalam di bagian
> [“Error yang Tidak Dapat Dipulihkan dengan `panic!`”][unrecoverable-errors-with-panic]<!-- ignore -->
> pada Bab 9.
>
> Ketika kamu mengompilasi dalam mode rilis dengan flag `--release`, Rust *tidak*
> menyertakan pemeriksaan integer overflow yang menyebabkan panic. Sebagai gantinya, jika
> overflow terjadi, Rust melakukan *two’s complement wrapping*. Singkatnya, nilai yang
> lebih besar dari nilai maksimum yang dapat ditampung tipe tersebut akan “membungkus”
> ke nilai minimum yang dapat ditampung tipe tersebut. Dalam kasus `u8`, nilai 256
> menjadi 0, nilai 257 menjadi 1, dan seterusnya. Programnya tidak akan panic, tetapi
> variabel tersebut akan memiliki nilai yang kemungkinan besar bukan yang kamu harapkan.
> Mengandalkan perilaku wrapping dari integer overflow dianggap sebagai kesalahan.
>
> Untuk menangani kemungkinan overflow secara eksplisit, kamu dapat menggunakan keluarga
> method berikut yang disediakan oleh standard library untuk tipe numerik primitif:
>
> - Melakukan wrap di semua mode kompilasi dengan method `wrapping_*`, seperti
>   `wrapping_add`.
> - Mengembalikan nilai `None` jika terjadi overflow dengan method `checked_*`.
> - Mengembalikan nilai dan sebuah Boolean yang menunjukkan apakah terjadi overflow
>   dengan method `overflowing_*`.
> - Melakukan saturasi pada nilai minimum atau maksimum dari tipe tersebut dengan method
>   `saturating_*`.

#### Tipe Floating-Point

Rust juga memiliki dua tipe primitif untuk *bilangan floating-point*, yaitu angka
yang memiliki titik desimal. Tipe floating-point Rust adalah `f32` dan `f64`, yang
masing-masing berukuran 32 bit dan 64 bit. Tipe default adalah `f64` karena pada CPU
modern, kecepatannya kurang lebih sama dengan `f32` tetapi mampu memberikan presisi
yang lebih tinggi. Semua tipe floating-point bersifat bertanda.

Berikut adalah contoh yang menunjukkan bilangan floating-point dalam aksi:

<span class="filename">Nama berkas: src/main.rs</span>

```rust
{{#rustdoc_include ../listings/ch03-common-programming-concepts/no-listing-06-floating-point/src/main.rs}}
```

Bilangan floating-point direpresentasikan sesuai dengan standar IEEE-754.

#### Operasi Numerik

Rust mendukung operasi matematika dasar yang kamu harapkan untuk semua tipe angka:
penjumlahan, pengurangan, perkalian, pembagian, dan sisa bagi. Pembagian integer
memotong hasilnya menuju nol ke integer terdekat. Kode berikut menunjukkan cara
menggunakan setiap operasi numerik dalam pernyataan `let`:

<span class="filename">Nama berkas: src/main.rs</span>

```rust
{{#rustdoc_include ../listings/ch03-common-programming-concepts/no-listing-07-numeric-operations/src/main.rs}}
```

Setiap ekspresi dalam pernyataan ini menggunakan operator matematika dan dievaluasi
menjadi satu nilai tunggal, yang kemudian diikat ke sebuah variabel. [Lampiran
B][appendix_b]<!-- ignore --> berisi daftar semua operator yang disediakan Rust.

#### Tipe Boolean

Seperti di sebagian besar bahasa pemrograman lain, tipe Boolean di Rust memiliki dua
kemungkinan nilai: `true` dan `false`. Boolean berukuran satu byte. Tipe Boolean di
Rust ditulis menggunakan `bool`. Misalnya:

<span class="filename">Nama berkas: src/main.rs</span>

```rust
{{#rustdoc_include ../listings/ch03-common-programming-concepts/no-listing-08-boolean/src/main.rs}}
```

Cara utama untuk menggunakan nilai Boolean adalah melalui kondisional, seperti
ekspresi `if`. Kita akan membahas cara kerja ekspresi `if` di Rust pada bagian
[“Alur Kontrol”][control-flow]<!-- ignore -->.

#### Tipe Karakter

Tipe `char` di Rust adalah tipe alfabetis paling primitif dalam bahasa ini. Berikut
beberapa contoh cara mendeklarasikan nilai `char`:

<span class="filename">Nama berkas: src/main.rs</span>

```rust
{{#rustdoc_include ../listings/ch03-common-programming-concepts/no-listing-09-char/src/main.rs}}
```

Perhatikan bahwa kita menuliskan literal `char` dengan tanda kutip tunggal, berbeda
dengan literal string yang menggunakan tanda kutip ganda. Tipe `char` di Rust
berukuran 4 byte dan merepresentasikan sebuah *Unicode scalar value*, yang berarti
tipe ini dapat merepresentasikan jauh lebih banyak hal daripada sekadar ASCII. Huruf
beraksen; karakter Tionghoa, Jepang, dan Korea; emoji; dan spasi lebar-nol semuanya
merupakan nilai `char` yang valid di Rust. Unicode scalar value berkisar dari `U+0000`
hingga `U+D7FF` dan `U+E000` hingga `U+10FFFF` secara inklusif. Namun, “karakter”
sebenarnya bukanlah konsep dalam Unicode, sehingga intuisi manusiamu tentang apa itu
“karakter” mungkin tidak sama dengan apa yang dimaksud `char` di Rust. Kita akan
membahas topik ini secara mendetail di bagian [“Menyimpan Teks Ter-enkode UTF-8 dengan
String”][strings]<!-- ignore --> pada Bab 8.

### Tipe Majemuk

*Tipe majemuk* dapat mengelompokkan beberapa nilai menjadi satu tipe. Rust memiliki dua
tipe majemuk primitif: tuple dan array.

<a id="the-tuple-type"></a>

#### Tipe Tuple

*Tuple* adalah cara umum untuk mengelompokkan sejumlah nilai dengan berbagai tipe
menjadi satu tipe majemuk. Tuple memiliki panjang tetap: setelah dideklarasikan, tuple
tidak dapat bertambah atau berkurang ukurannya.

Kita membuat tuple dengan menulis daftar nilai yang dipisahkan koma di dalam tanda
kurung. Setiap posisi dalam tuple memiliki tipe, dan tipe dari nilai-nilai yang
berbeda dalam tuple tidak harus sama. Kita telah menambahkan anotasi tipe opsional
dalam contoh ini:

<span class="filename">Nama berkas: src/main.rs</span>

```rust
{{#rustdoc_include ../listings/ch03-common-programming-concepts/no-listing-10-tuples/src/main.rs}}
```

Variabel `tup` terikat ke seluruh tuple karena tuple dianggap sebagai satu elemen
majemuk tunggal. Untuk mendapatkan nilai-nilai individual dari sebuah tuple, kita dapat
menggunakan pencocokan pola untuk mendestrukturisasi nilai tuple, seperti ini:

<span class="filename">Nama berkas: src/main.rs</span>

```rust
{{#rustdoc_include ../listings/ch03-common-programming-concepts/no-listing-11-destructuring-tuples/src/main.rs}}
```

Program ini pertama-tama membuat sebuah tuple dan mengikatnya ke variabel `tup`.
Kemudian, program menggunakan sebuah pola dengan `let` untuk mengambil `tup` dan
mengubahnya menjadi tiga variabel terpisah, yaitu `x`, `y`, dan `z`. Ini disebut
*destructuring* karena memecah tuple tunggal menjadi tiga bagian. Terakhir, program
mencetak nilai dari `y`, yaitu `6.4`.

Kita juga dapat mengakses elemen tuple secara langsung dengan menggunakan titik (`.`)
diikuti dengan indeks dari nilai yang ingin kita akses. Misalnya:

<span class="filename">Nama berkas: src/main.rs</span>

```rust
{{#rustdoc_include ../listings/ch03-common-programming-concepts/no-listing-12-tuple-indexing/src/main.rs}}
```

Program ini membuat tuple `x` lalu mengakses setiap elemen tuple menggunakan indeks
masing-masing. Seperti di sebagian besar bahasa pemrograman, indeks pertama dalam
tuple adalah 0.

Tuple tanpa nilai apa pun memiliki nama khusus, yaitu *unit*. Nilai ini dan tipe
yang bersesuaian keduanya ditulis `()` dan merepresentasikan nilai kosong atau tipe
kembalian kosong. Ekspresi secara implisit mengembalikan nilai unit jika mereka tidak
mengembalikan nilai lain.

#### Tipe Array

Cara lain untuk memiliki kumpulan beberapa nilai adalah dengan *array*. Berbeda dengan
tuple, setiap elemen dalam array harus memiliki tipe yang sama. Berbeda dengan array di
beberapa bahasa lain, array di Rust memiliki panjang tetap.

Kita menulis nilai dalam array sebagai daftar yang dipisahkan koma di dalam kurung siku:

<span class="filename">Nama berkas: src/main.rs</span>

```rust
{{#rustdoc_include ../listings/ch03-common-programming-concepts/no-listing-13-arrays/src/main.rs}}
```

Array berguna ketika kamu ingin data-mu dialokasikan di *stack*, sama seperti tipe-tipe
lain yang telah kita lihat sejauh ini, alih-alih di *heap* (kita akan membahas stack dan
heap lebih lanjut di [Bab 4][stack-and-heap]<!-- ignore -->), atau ketika kamu ingin
memastikan selalu memiliki jumlah elemen yang tetap. Namun, array tidak sefleksibel
tipe vector. Vector adalah tipe koleksi serupa yang disediakan oleh standard library
dan *boleh* bertambah atau berkurang ukurannya karena isinya berada di heap. Jika kamu
ragu apakah harus menggunakan array atau vector, kemungkinan besar kamu sebaiknya
menggunakan vector. [Bab 8][vectors]<!-- ignore --> membahas vector secara lebih
mendetail.

Meskipun demikian, array lebih berguna ketika kamu tahu bahwa jumlah elemennya tidak
perlu berubah. Misalnya, jika kamu menggunakan nama-nama bulan dalam sebuah program,
kamu mungkin akan menggunakan array alih-alih vector karena kamu tahu bahwa array
tersebut akan selalu berisi 12 elemen:

```rust
let months = ["January", "February", "March", "April", "May", "June", "July",
              "August", "September", "October", "November", "December"];
```

Kamu menulis tipe array menggunakan kurung siku dengan tipe setiap elemen, diikuti
titik koma, lalu jumlah elemen dalam array, seperti ini:

```rust
let a: [i32; 5] = [1, 2, 3, 4, 5];
```

Di sini, `i32` adalah tipe dari setiap elemen. Setelah titik koma, angka `5`
menunjukkan bahwa array berisi lima elemen.

Kamu juga dapat menginisialisasi array agar setiap elemennya berisi nilai yang sama
dengan menentukan nilai awal, diikuti titik koma, lalu panjang array di dalam kurung
siku, seperti yang ditunjukkan di sini:

```rust
let a = [3; 5];
```

Array bernama `a` akan berisi `5` elemen yang semuanya diatur ke nilai `3` pada awalnya.
Ini sama dengan menulis `let a = [3, 3, 3, 3, 3];` tetapi dengan cara yang lebih ringkas.

<!-- Old headings. Do not remove or links may break. -->
<a id="accessing-array-elements"></a>

#### Mengakses Elemen Array

Array adalah satu blok memori tunggal dengan ukuran yang diketahui dan tetap, yang
dapat dialokasikan di stack. Kamu dapat mengakses elemen array menggunakan pengindeksan,
seperti ini:

<span class="filename">Nama berkas: src/main.rs</span>

```rust
{{#rustdoc_include ../listings/ch03-common-programming-concepts/no-listing-14-array-indexing/src/main.rs}}
```

Dalam contoh ini, variabel bernama `first` akan mendapatkan nilai `1` karena itulah nilai
pada indeks `[0]` dalam array. Variabel bernama `second` akan mendapatkan nilai `2` dari
indeks `[1]` dalam array.

#### Mengakses Elemen Array yang Tidak Valid

Mari kita lihat apa yang terjadi jika kamu mencoba mengakses elemen array yang berada
di luar akhir array. Misalkan kamu menjalankan kode ini, mirip dengan permainan tebak
angka di Bab 2, untuk mendapatkan indeks array dari pengguna:

<span class="filename">Nama berkas: src/main.rs</span>

```rust,ignore,panics
{{#rustdoc_include ../listings/ch03-common-programming-concepts/no-listing-15-invalid-array-access/src/main.rs}}
```

Kode ini berhasil dikompilasi. Jika kamu menjalankan kode ini menggunakan `cargo run`
dan memasukkan `0`, `1`, `2`, `3`, atau `4`, program akan mencetak nilai yang sesuai di
indeks tersebut dalam array. Jika sebaliknya kamu memasukkan angka yang berada di luar
akhir array, seperti `10`, kamu akan melihat keluaran seperti ini:

<!-- manual-regeneration
cd listings/ch03-common-programming-concepts/no-listing-15-invalid-array-access
cargo run
10
-->

```console
thread 'main' panicked at src/main.rs:19:19:
index out of bounds: the len is 5 but the index is 10
note: run with `RUST_BACKTRACE=1` environment variable to display a backtrace
```

Program mengalami error saat runtime pada titik penggunaan nilai yang tidak valid dalam
operasi pengindeksan. Program keluar dengan pesan error dan tidak menjalankan pernyataan
`println!` terakhir. Ketika kamu mencoba mengakses elemen menggunakan pengindeksan, Rust
akan memeriksa bahwa indeks yang kamu tentukan kurang dari panjang array. Jika indeks
lebih besar atau sama dengan panjangnya, Rust akan panic. Pemeriksaan ini harus dilakukan
saat runtime, terutama dalam kasus ini, karena kompilator tidak mungkin mengetahui nilai
apa yang akan dimasukkan pengguna saat menjalankan kode nanti.

Ini adalah contoh prinsip keamanan memori Rust yang sedang bekerja. Di banyak bahasa
tingkat rendah, pemeriksaan semacam ini tidak dilakukan, dan ketika kamu memberikan
indeks yang salah, memori yang tidak valid dapat diakses. Rust melindungimu dari jenis
error ini dengan langsung keluar alih-alih mengizinkan akses memori dan melanjutkan.
Bab 9 membahas lebih banyak tentang penanganan error di Rust dan bagaimana kamu dapat
menulis kode yang mudah dibaca dan aman, yang tidak panic maupun mengizinkan akses memori
yang tidak valid.

[comparing-the-guess-to-the-secret-number]: ch02-00-guessing-game-tutorial.html#comparing-the-guess-to-the-secret-number
[twos-complement]: https://en.wikipedia.org/wiki/Two%27s_complement
[control-flow]: ch03-05-control-flow.html#control-flow
[strings]: ch08-02-strings.html#storing-utf-8-encoded-text-with-strings
[stack-and-heap]: ch04-01-what-is-ownership.html#the-stack-and-the-heap
[vectors]: ch08-01-vectors.html
[unrecoverable-errors-with-panic]: ch09-01-unrecoverable-errors-with-panic.html
[appendix_b]: appendix-02-operators.md
