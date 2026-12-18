## Cara Menulis Tes

_Tes_ adalah fungsi Rust yang memverifikasi bahwa kode non-tes berjalan sesuai harapan.
Badan fungsi tes biasanya melakukan tiga tindakan ini:

- Menyiapkan data atau keadaan (state) yang dibutuhkan.
- Menjalankan kode yang ingin kita uji.
- Menegaskan (assert) bahwa hasilnya sesuai dengan yang kita harapkan.

Mari kita lihat fitur yang disediakan Rust khusus untuk menulis tes yang melakukan
tindakan-tindakan ini, yang meliputi atribut `test`, beberapa makro, dan atribut
`should_panic`.

<!-- Judul lama. Jangan dihapus atau tautan bisa rusak. -->

<a id="the-anatomy-of-a-test-function"></a>

### Menyusun Fungsi Tes

Pada bentuk paling sederhana, tes di Rust adalah fungsi yang diberi anotasi atribut
`test`. Atribut adalah metadata tentang potongan kode Rust; contohnya adalah atribut
`derive` yang kita pakai dengan struct di Bab 5. Untuk mengubah sebuah fungsi menjadi
fungsi tes, tambahkan `#[test]` pada baris sebelum `fn`. Ketika kamu menjalankan tes
dengan perintah `cargo test`, Rust membangun binary test runner yang menjalankan fungsi
yang beranotasi tersebut dan melaporkan apakah setiap fungsi tes berhasil atau gagal.

Setiap kali kita membuat proyek pustaka baru dengan Cargo, sebuah modul tes berisi fungsi
tes dibuatkan secara otomatis untuk kita. Modul ini memberi kamu templat untuk menulis
tes sehingga kamu tidak perlu mencari struktur dan sintaks yang tepat setiap kali
memulai proyek baru. Kamu bisa menambahkan sebanyak mungkin fungsi tes dan modul tes
sesuai keinginan!

Kita akan menjelajahi beberapa aspek cara kerja tes dengan bereksperimen pada templat tes
sebelum kita menguji kode apa pun. Setelah itu, kita akan menulis beberapa tes nyata yang
memanggil kode yang sudah kita tulis dan menegaskan bahwa perilakunya benar.

Mari kita buat proyek pustaka baru bernama `adder` yang akan menjumlahkan dua angka:

```console
$ cargo new adder --lib
     Created library `adder` project
$ cd adder
```

Isi file _src/lib.rs_ di pustaka `adder` kamu seharusnya terlihat seperti Kode 11-1.

<figure class="listing" id="listing-11-1">
<span class="file-name">Nama file: src/lib.rs</span>


<!-- manual-regeneration
cd listings/ch11-writing-automated-tests
rm -rf listing-11-01
cargo new listing-11-01 --lib --name adder
cd listing-11-01
echo "$ cargo test" > output.txt
RUSTFLAGS="-A unused_variables -A dead_code" RUST_TEST_THREADS=1 cargo test >> output.txt 2>&1
git diff output.txt # commit any relevant changes; discard irrelevant ones
cd ../../..
-->

```rust,noplayground
{{#rustdoc_include ../listings/ch11-writing-automated-tests/listing-11-01/src/lib.rs}}
```


<figcaption>Kode 11-1: Kode yang dibuat otomatis oleh <code>cargo new</code></figcaption>
</figure>

File ini dimulai dengan fungsi `add` contoh supaya kita punya sesuatu untuk diuji.

Untuk saat ini, mari kita fokus pada fungsi `it_works` saja. Perhatikan anotasi `#[test]`:
atribut ini menandakan bahwa ini adalah fungsi tes, sehingga test runner tahu untuk
memperlakukan fungsi ini sebagai tes. Kita mungkin juga memiliki fungsi non-tes di dalam
modul `tests` untuk membantu menyiapkan skenario umum atau melakukan operasi umum, sehingga
kita selalu perlu menandai fungsi mana yang merupakan tes.

Badan fungsi contoh menggunakan makro `assert_eq!` untuk menegaskan bahwa `result`, yang
berisi hasil pemanggilan `add` dengan 2 dan 2, sama dengan 4. Penegasan ini menjadi contoh
format untuk tes yang khas. Mari kita jalankan untuk melihat bahwa tes ini lolos.

Perintah `cargo test` menjalankan semua tes dalam proyek kita, seperti yang ditunjukkan
pada Kode 11-2.

<figure class="listing" id="listing-11-2">


```console
{{#include ../listings/ch11-writing-automated-tests/listing-11-01/output.txt}}
```


<figcaption>Kode 11-2: Keluaran dari menjalankan tes yang dibuat otomatis</figcaption>
</figure>

Cargo mengompilasi dan menjalankan tes tersebut. Kita melihat baris `running 1 test`.
Baris berikutnya menampilkan nama fungsi tes yang dibuat, bernama `tests::it_works`, dan
hasil menjalankan tes itu adalah `ok`. Ringkasan keseluruhan `test result: ok.` berarti
bahwa semua tes lolos, dan bagian yang berbunyi `1 passed; 0 failed` menghitung jumlah tes
yang lolos atau gagal.

Sebuah tes bisa ditandai sebagai diabaikan (ignored) sehingga tidak dijalankan pada kondisi
tertentu; kita akan membahasnya di bagian [“Mengabaikan Tes Kecuali Diminta
Secara Khusus”][ignoring]<!-- ignore --> nanti dalam bab ini. Karena kita belum melakukan
itu di sini, ringkasan menampilkan `0 ignored`. Kita juga bisa memberikan argumen ke
perintah `cargo test` untuk hanya menjalankan tes yang namanya cocok dengan sebuah string;
ini disebut _filtering_, dan akan kita bahas di bagian [“Menjalankan Sebagian Tes
Berdasarkan Nama”][subset]<!-- ignore -->. Di sini, kita tidak memfilter tes yang dijalankan,
sehingga di akhir ringkasan tertulis `0 filtered out`.

Statistik `0 measured` adalah untuk tes benchmark yang mengukur performa. Tes benchmark,
sampai saat tulisan ini dibuat, hanya tersedia di Rust nightly. Lihat
[dokumentasi tentang tes benchmark][bench] untuk mempelajari lebih lanjut.

Bagian berikutnya dari keluaran tes yang dimulai dari `Doc-tests adder` berisi hasil dari
tes dokumentasi apa pun. Kita belum punya tes dokumentasi, tetapi Rust bisa mengompilasi
contoh kode apa pun yang muncul dalam dokumentasi API kita. Fitur ini membantu menjaga
dokumentasi dan kode tetap sinkron! Kita akan membahas cara menulis tes dokumentasi di
bagian [“Komentar Dokumentasi sebagai Tes”][doc-comments]<!-- ignore --> pada Bab 14. Untuk
sekarang, kita akan mengabaikan keluaran `Doc-tests`.

Mari kita mulai menyesuaikan tes dengan kebutuhan kita sendiri. Pertama, ubah nama fungsi
`it_works` menjadi nama lain, misalnya `exploration`, seperti ini:

<span class="filename">Nama file: src/lib.rs</span>

```rust,noplayground
{{#rustdoc_include ../listings/ch11-writing-automated-tests/no-listing-01-changing-test-name/src/lib.rs}}
```

Lalu, jalankan `cargo test` lagi. Keluaran sekarang menampilkan `exploration` alih-alih
`it_works`:

```console
{{#include ../listings/ch11-writing-automated-tests/no-listing-01-changing-test-name/output.txt}}
```

Sekarang kita akan menambahkan tes lain, tetapi kali ini kita akan membuat tes yang gagal!
Tes gagal ketika sesuatu di dalam fungsi tes mengalami panic. Setiap tes dijalankan di thread
baru, dan ketika thread utama melihat bahwa thread tes telah mati, tes ditandai sebagai gagal.
Di Bab 9, kita membahas bahwa cara paling sederhana untuk menyebabkan panic adalah dengan
memanggil makro `panic!`. Tambahkan tes baru sebagai fungsi bernama `another`, sehingga file
_src/lib.rs_ kamu terlihat seperti Kode 11-3.

<figure class="listing" id="listing-11-3">
<span class="file-name">Nama file: src/lib.rs</span>


```rust,panics,noplayground
{{#rustdoc_include ../listings/ch11-writing-automated-tests/listing-11-03/src/lib.rs}}
```


<figcaption>Kode 11-3: Menambahkan tes kedua yang akan gagal karena kita memanggil makro <code>panic!</code></figcaption>
</figure>

Jalankan tes lagi menggunakan `cargo test`. Keluarannya seharusnya terlihat seperti Kode 11-4,
yang menunjukkan bahwa tes `exploration` kita lolos dan `another` gagal.

<figure class="listing" id="listing-11-4">


```console
{{#include ../listings/ch11-writing-automated-tests/listing-11-03/output.txt}}
```


<figcaption>Kode 11-4: Hasil tes ketika satu tes lolos dan satu tes gagal</figcaption>
</figure>

<!-- manual-regeneration
rg panicked listings/ch11-writing-automated-tests/listing-11-03/output.txt
check the line number of the panic matches the line number in the following paragraph
 -->

Alih-alih `ok`, baris `test tests::another` menampilkan `FAILED`. Dua bagian baru muncul di
antara hasil per tes dan ringkasan: yang pertama menampilkan alasan rinci untuk setiap
kegagalan tes. Dalam kasus ini, kita mendapat rincian bahwa `tests::another` gagal karena
mengalami panic dengan pesan `Make this test fail` di baris 17 pada file _src/lib.rs_.
Bagian berikutnya hanya mencantumkan nama semua tes yang gagal, yang berguna ketika ada banyak
tes dan banyak keluaran kegagalan yang rinci. Kita bisa memakai nama tes yang gagal untuk
menjalankan hanya tes itu agar lebih mudah di-debug; kita akan membahas lebih banyak cara
menjalankan tes di bagian [“Mengontrol Cara Tes Dijalankan”][controlling-how-tests-are-run]<!-- ignore -->.

Ringkasan muncul di bagian akhir: secara keseluruhan, hasil tes kita adalah `FAILED`. Satu tes
lolos dan satu tes gagal.

Sekarang setelah kamu melihat bagaimana hasil tes tampil dalam berbagai skenario, mari kita lihat
beberapa makro selain `panic!` yang berguna dalam tes.

<!-- Judul lama. Jangan dihapus atau tautan bisa rusak. -->

<a id="checking-results-with-the-assert-macro"></a>

### Memeriksa Hasil dengan `assert!`

Makro `assert!`, yang disediakan oleh pustaka standar, berguna ketika kamu ingin memastikan
bahwa suatu kondisi dalam tes bernilai `true`. Kita memberikan makro `assert!` sebuah argumen
yang dievaluasi menjadi Boolean. Jika nilainya `true`, tidak terjadi apa-apa dan tes lolos.
Jika nilainya `false`, makro `assert!` memanggil `panic!` sehingga tes gagal. Memakai makro
`assert!` membantu kita memeriksa bahwa kode kita berfungsi sesuai dengan yang kita maksudkan.

Di Bab 5, Kode 5-15, kita memakai struct `Rectangle` dan method `can_hold`, yang diulang di sini
pada Kode 11-5. Mari kita taruh kode ini di file _src/lib.rs_, lalu tulis beberapa tes untuknya
memakai makro `assert!`.

<figure class="listing" id="listing-11-5">
<span class="file-name">Nama file: src/lib.rs</span>


```rust,noplayground
{{#rustdoc_include ../listings/ch11-writing-automated-tests/listing-11-05/src/lib.rs}}
```


<figcaption>Kode 11-5: Struct <code>Rectangle</code> dan method <code>can_hold</code>-nya dari Bab 5</figcaption>
</figure>

Method `can_hold` mengembalikan sebuah Boolean, yang berarti ini adalah kasus penggunaan yang
sempurna untuk makro `assert!`. Pada Kode 11-6, kita menulis tes yang menguji method `can_hold`
dengan membuat instans `Rectangle` yang memiliki lebar 8 dan tinggi 7, lalu menegaskan bahwa ia
bisa menampung instans `Rectangle` lain yang memiliki lebar 5 dan tinggi 1.

<figure class="listing" id="listing-11-6">
<span class="file-name">Nama file: src/lib.rs</span>


```rust,noplayground
{{#rustdoc_include ../listings/ch11-writing-automated-tests/listing-11-06/src/lib.rs:here}}
```


<figcaption>Kode 11-6: Tes untuk <code>can_hold</code> yang memeriksa apakah persegi panjang yang lebih besar benar-benar dapat menampung persegi panjang yang lebih kecil</figcaption>
</figure>

Perhatikan baris `use super::*;` di dalam modul `tests`. Modul `tests` adalah modul biasa yang
mengikuti aturan visibilitas biasa yang sudah kita bahas di Bab 7 pada bagian [“Path untuk
Merujuk ke Item dalam Pohon Modul”][paths-for-referring-to-an-item-in-the-module-tree]<!-- ignore -->.
Karena modul `tests` adalah modul dalam (inner module), kita perlu membawa kode yang diuji di modul
luar ke dalam scope modul dalam. Kita memakai glob di sini, sehingga apa pun yang kita definisikan di
modul luar tersedia untuk modul `tests` ini.

Kita memberi nama tes kita `larger_can_hold_smaller`, dan kita membuat dua instans `Rectangle` yang
kita butuhkan. Lalu, kita memanggil makro `assert!` dan memberinya hasil dari pemanggilan
`larger.can_hold(&smaller)`. Ekspresi ini seharusnya mengembalikan `true`, sehingga tes kita
seharusnya lolos. Mari kita cari tahu!

```console
{{#include ../listings/ch11-writing-automated-tests/listing-11-06/output.txt}}
```

Ternyata lolos! Mari kita tambahkan tes lain, kali ini menegaskan bahwa persegi panjang yang lebih
kecil tidak bisa menampung persegi panjang yang lebih besar:

<span class="filename">Nama file: src/lib.rs</span>

```rust,noplayground
{{#rustdoc_include ../listings/ch11-writing-automated-tests/no-listing-02-adding-another-rectangle-test/src/lib.rs:here}}
```

Karena hasil yang benar dari fungsi `can_hold` dalam kasus ini adalah `false`, kita perlu
meniadakan (negasi) hasil tersebut sebelum kita memberikannya ke makro `assert!`. Akibatnya, tes
kita akan lolos jika `can_hold` mengembalikan `false`:

```console
{{#include ../listings/ch11-writing-automated-tests/no-listing-02-adding-another-rectangle-test/output.txt}}
```

Dua tes lolos! Sekarang mari kita lihat apa yang terjadi pada hasil tes kita ketika kita
memasukkan bug ke dalam kode. Kita akan mengubah implementasi method `can_hold` dengan mengganti
tanda lebih besar (`>`) dengan tanda lebih kecil (`<`) ketika membandingkan lebar:

```rust,not_desired_behavior,noplayground
{{#rustdoc_include ../listings/ch11-writing-automated-tests/no-listing-03-introducing-a-bug/src/lib.rs:here}}
```

Menjalankan tes sekarang menghasilkan keluaran berikut:

```console
{{#include ../listings/ch11-writing-automated-tests/no-listing-03-introducing-a-bug/output.txt}}
```

Tes kita berhasil menangkap bug tersebut! Karena `larger.width` bernilai `8` dan `smaller.width`
bernilai `5`, perbandingan lebar dalam `can_hold` sekarang mengembalikan `false`: 8 tidak lebih
kecil dari 5.

<!-- Judul lama. Jangan dihapus atau tautan bisa rusak. -->

<a id="testing-equality-with-the-assert_eq-and-assert_ne-macros"></a>

### Menguji Kesetaraan dengan `assert_eq!` dan `assert_ne!`

Cara umum untuk memverifikasi fungsionalitas adalah dengan menguji kesetaraan antara hasil kode
yang diuji dan nilai yang kita harapkan dikembalikan oleh kode tersebut. Kamu bisa melakukannya
dengan memakai makro `assert!` dan memberinya ekspresi yang memakai operator `==`. Namun, karena
tes ini sangat umum, pustaka standar menyediakan sepasang makro—`assert_eq!` dan `assert_ne!`—untuk
melakukan tes ini dengan lebih mudah. Makro-makro ini masing-masing membandingkan dua argumen untuk
kesetaraan atau ketidaksetaraan. Mereka juga mencetak kedua nilai jika penegasan gagal, sehingga
lebih mudah melihat _mengapa_ tes gagal; sebaliknya, makro `assert!` hanya memberi tahu bahwa
ekspresi `==` menghasilkan `false`, tanpa mencetak nilai yang menyebabkan `false` tersebut.

Pada Kode 11-7, kita menulis fungsi bernama `add_two` yang menambahkan `2` ke parameternya, lalu
kita menguji fungsi ini menggunakan makro `assert_eq!`.

<figure class="listing" id="listing-11-7">
<span class="file-name">Nama file: src/lib.rs</span>


```rust,noplayground
{{#rustdoc_include ../listings/ch11-writing-automated-tests/listing-11-07/src/lib.rs}}
```


<figcaption>Kode 11-7: Menguji fungsi <code>add_two</code> menggunakan makro <code>assert_eq!</code></figcaption>
</figure>

Mari kita periksa apakah tes ini lolos!

```console
{{#include ../listings/ch11-writing-automated-tests/listing-11-07/output.txt}}
```

Kita membuat variabel bernama `result` yang menyimpan hasil pemanggilan `add_two(2)`. Lalu, kita
memberikan `result` dan `4` sebagai argumen ke makro `assert_eq!`. Baris keluaran untuk tes ini
adalah `test tests::it_adds_two ... ok`, dan teks `ok` menunjukkan bahwa tes kita lolos!

Mari kita masukkan bug ke dalam kode kita untuk melihat seperti apa `assert_eq!` ketika gagal.
Ubah implementasi fungsi `add_two` agar menambahkan `3` sebagai gantinya:

```rust,not_desired_behavior,noplayground
{{#rustdoc_include ../listings/ch11-writing-automated-tests/no-listing-04-bug-in-add-two/src/lib.rs:here}}
```

Jalankan tes lagi:

```console
{{#include ../listings/ch11-writing-automated-tests/no-listing-04-bug-in-add-two/output.txt}}
```

Tes kita berhasil menangkap bug tersebut! Tes `tests::it_adds_two` gagal, dan pesannya memberi
tahu kita bahwa penegasan yang gagal adalah `left == right` serta apa nilai `left` dan `right`.
Pesan ini membantu kita mulai melakukan debugging: argumen `left`, tempat kita memiliki hasil
pemanggilan `add_two(2)`, bernilai `5`, sedangkan argumen `right` bernilai `4`. Kamu bisa
membayangkan betapa membantunya ini ketika kita memiliki banyak tes yang berjalan.

Perlu dicatat bahwa dalam beberapa bahasa dan kerangka kerja tes, parameter untuk fungsi penegasan
kesetaraan disebut `expected` dan `actual`, dan urutan argumen yang kita tentukan itu penting.
Namun, di Rust, parameter tersebut disebut `left` dan `right`, dan urutan saat kita menuliskan nilai
yang kita harapkan dan nilai yang dihasilkan kode tidak penting. Kita bisa menulis penegasan dalam
tes ini sebagai `assert_eq!(4, result)`, yang akan menghasilkan pesan kegagalan yang sama yang
menampilkan `` assertion `left == right` failed ``.

Makro `assert_ne!` akan lolos jika dua nilai yang kita berikan tidak sama dan akan gagal jika keduanya
sama. Makro ini paling berguna untuk kasus ketika kita tidak yakin nilai apa yang _akan_ dihasilkan,
tetapi kita tahu nilai apa yang pasti _tidak boleh_ dihasilkan. Misalnya, jika kita menguji fungsi
yang dijamin mengubah inputnya dengan cara tertentu, tetapi cara perubahannya bergantung pada hari
dalam seminggu saat kita menjalankan tes, hal terbaik untuk ditegaskan mungkin adalah bahwa output
fungsi tidak sama dengan input-nya.

Secara internal, makro `assert_eq!` dan `assert_ne!` masing-masing menggunakan operator `==` dan
`!=`. Ketika penegasan gagal, makro-makro ini mencetak argumennya menggunakan format debug, yang
berarti nilai yang dibandingkan harus mengimplementasikan trait `PartialEq` dan `Debug`. Semua tipe
primitif dan sebagian besar tipe pustaka standar mengimplementasikan trait ini. Untuk struct dan enum
yang kamu definisikan sendiri, kamu perlu mengimplementasikan `PartialEq` untuk menegaskan kesetaraan
tipe tersebut. Kamu juga perlu mengimplementasikan `Debug` untuk mencetak nilai ketika penegasan
gagal. Karena kedua trait ini adalah trait yang bisa di-derive, seperti yang disebutkan di Kode 5-12
pada Bab 5, biasanya ini cukup mudah dilakukan dengan menambahkan anotasi `#[derive(PartialEq, Debug)]`
pada definisi struct atau enum kamu. Lihat Lampiran C, [“Trait yang Bisa Di-derive,”][derivable-traits]<!-- ignore -->
untuk penjelasan lebih rinci tentang trait ini dan trait lain yang bisa di-derive.

### Menambahkan Pesan Kegagalan Kustom

Kamu juga bisa menambahkan pesan kustom yang akan dicetak bersama pesan kegagalan sebagai argumen
opsional untuk makro `assert!`, `assert_eq!`, dan `assert_ne!`. Argumen apa pun yang ditentukan setelah
argumen wajib akan diteruskan ke makro `format!` (dibahas di [“Menggabungkan dengan `+` atau
`format!`”][concatenating]<!--
ignore --> di Bab 8), sehingga kamu bisa memberikan string format yang berisi placeholder `{}` dan nilai
yang akan mengisi placeholder tersebut. Pesan kustom berguna untuk mendokumentasikan arti sebuah
penegasan; ketika tes gagal, kamu akan punya gambaran yang lebih baik tentang masalah pada kode.

Misalnya, kita punya fungsi yang menyapa orang berdasarkan nama dan kita ingin menguji bahwa nama yang
kita berikan ke fungsi muncul dalam keluaran:

<span class="filename">Nama file: src/lib.rs</span>

```rust,noplayground
{{#rustdoc_include ../listings/ch11-writing-automated-tests/no-listing-05-greeter/src/lib.rs}}
```

Persyaratan untuk program ini belum disepakati, dan kita cukup yakin bahwa teks `Hello` di awal sapaan
akan berubah. Kita memutuskan tidak ingin harus memperbarui tes setiap kali persyaratan berubah, jadi
alih-alih memeriksa kesetaraan persis dengan nilai yang dikembalikan oleh fungsi `greeting`, kita hanya
akan menegaskan bahwa keluaran mengandung teks dari parameter input.

Sekarang mari kita masukkan bug ke dalam kode ini dengan mengubah `greeting` sehingga tidak menyertakan
`name`, untuk melihat seperti apa tampilan kegagalan tes default:

```rust,not_desired_behavior,noplayground
{{#rustdoc_include ../listings/ch11-writing-automated-tests/no-listing-06-greeter-with-bug/src/lib.rs:here}}
```

Menjalankan tes ini menghasilkan berikut:

```console
{{#include ../listings/ch11-writing-automated-tests/no-listing-06-greeter-with-bug/output.txt}}
```

Hasil ini hanya menunjukkan bahwa penegasan gagal dan di baris mana penegasan itu berada. Pesan
kegagalan yang lebih berguna akan mencetak nilai dari fungsi `greeting`. Mari kita tambahkan pesan
kegagalan kustom yang terdiri dari string format dengan placeholder yang diisi dengan nilai sebenarnya
yang kita dapatkan dari fungsi `greeting`:

```rust,ignore
{{#rustdoc_include ../listings/ch11-writing-automated-tests/no-listing-07-custom-failure-message/src/lib.rs:here}}
```

Sekarang ketika kita menjalankan tes, kita akan mendapat pesan error yang lebih informatif:

```console
{{#include ../listings/ch11-writing-automated-tests/no-listing-07-custom-failure-message/output.txt}}
```

Kita bisa melihat nilai yang benar-benar kita dapatkan di keluaran tes, yang akan membantu kita
men-debug apa yang terjadi, alih-alih apa yang kita harapkan terjadi.

### Memeriksa Panic dengan `should_panic`

Selain memeriksa nilai kembalian, penting juga untuk memeriksa bahwa kode kita menangani kondisi
error sesuai harapan. Misalnya, pertimbangkan tipe `Guess` yang kita buat di Bab 9, Kode 9-13. Kode
lain yang memakai `Guess` bergantung pada jaminan bahwa instans `Guess` hanya akan berisi nilai antara
1 dan 100. Kita bisa menulis tes yang memastikan bahwa mencoba membuat instans `Guess` dengan nilai di
luar rentang itu akan menyebabkan panic.

Kita melakukannya dengan menambahkan atribut `should_panic` ke fungsi tes kita. Tes lolos jika kode di
dalam fungsi mengalami panic; tes gagal jika kode di dalam fungsi tidak mengalami panic.

Kode 11-8 menunjukkan tes yang memastikan bahwa kondisi error dari `Guess::new` terjadi seperti yang
kita harapkan.

<figure class="listing" id="listing-11-8">
<span class="file-name">Nama file: src/lib.rs</span>


```rust,noplayground
{{#rustdoc_include ../listings/ch11-writing-automated-tests/listing-11-08/src/lib.rs}}
```


<figcaption>Kode 11-8: Menguji bahwa suatu kondisi akan menyebabkan <code>panic!</code></figcaption>
</figure>

Kita menaruh atribut `#[should_panic]` setelah atribut `#[test]` dan sebelum fungsi tes yang diterapkannya.
Mari kita lihat hasilnya ketika tes ini lolos:

```console
{{#include ../listings/ch11-writing-automated-tests/listing-11-08/output.txt}}
```

Terlihat bagus! Sekarang mari kita masukkan bug ke dalam kode kita dengan menghapus kondisi bahwa fungsi
`new` akan mengalami panic jika nilainya lebih besar dari 100:

```rust,not_desired_behavior,noplayground
{{#rustdoc_include ../listings/ch11-writing-automated-tests/no-listing-08-guess-with-bug/src/lib.rs:here}}
```

Ketika kita menjalankan tes di Kode 11-8, tes itu akan gagal:

```console
{{#include ../listings/ch11-writing-automated-tests/no-listing-08-guess-with-bug/output.txt}}
```

Kita tidak mendapat pesan yang terlalu membantu dalam kasus ini, tetapi ketika kita melihat fungsi tes,
kita melihat bahwa ia beranotasi `#[should_panic]`. Kegagalan yang kita dapat berarti bahwa kode di dalam
fungsi tes tidak menyebabkan panic.

Tes yang memakai `should_panic` bisa jadi kurang presisi. Tes `should_panic` akan tetap lolos meskipun
tes mengalami panic karena alasan yang berbeda dari yang kita harapkan. Untuk membuat tes `should_panic`
lebih presisi, kita bisa menambahkan parameter opsional `expected` pada atribut `should_panic`. Test
harness akan memastikan bahwa pesan kegagalan mengandung teks yang diberikan. Misalnya, pertimbangkan
kode `Guess` yang sudah dimodifikasi pada Kode 11-9, di mana fungsi `new` mengalami panic dengan pesan
yang berbeda tergantung apakah nilainya terlalu kecil atau terlalu besar.

<figure class="listing" id="listing-11-9">
<span class="file-name">Nama file: src/lib.rs</span>


```rust,noplayground
{{#rustdoc_include ../listings/ch11-writing-automated-tests/listing-11-09/src/lib.rs:here}}
```


<figcaption>Kode 11-9: Menguji <code>panic!</code> dengan pesan panic yang mengandung substring tertentu</figcaption>
</figure>

Tes ini akan lolos karena nilai yang kita masukkan ke parameter `expected` pada atribut `should_panic`
adalah substring dari pesan yang menyebabkan fungsi `Guess::new` mengalami panic. Kita bisa saja
menentukan seluruh pesan panic yang kita harapkan, yang dalam kasus ini adalah `Guess value must be less
than or equal to 100, got 200`. Apa yang kamu tentukan bergantung pada seberapa banyak bagian pesan panic
yang unik atau dinamis, dan seberapa presisi kamu ingin tesmu. Dalam kasus ini, sebuah substring dari
pesan panic sudah cukup untuk memastikan bahwa kode di dalam fungsi tes menjalankan kasus
`else if value > 100`.

Untuk melihat apa yang terjadi ketika tes `should_panic` dengan pesan `expected` gagal, mari kita
kembali memasukkan bug ke dalam kode dengan menukar badan dari blok `if value < 1` dan blok
`else if value > 100`:

```rust,ignore,not_desired_behavior
{{#rustdoc_include ../listings/ch11-writing-automated-tests/no-listing-09-guess-with-panic-msg-bug/src/lib.rs:here}}
```

Kali ini ketika kita menjalankan tes `should_panic`, tes itu akan gagal:

```console
{{#include ../listings/ch11-writing-automated-tests/no-listing-09-guess-with-panic-msg-bug/output.txt}}
```

Pesan kegagalan menunjukkan bahwa tes ini memang mengalami panic seperti yang kita harapkan, tetapi
pesan panic tidak mengandung string yang diharapkan `less than or equal to 100`. Pesan panic yang
sebenarnya kita dapat dalam kasus ini adalah `Guess value must be greater than or equal to 1, got 200`.
Sekarang kita bisa mulai mencari tahu di mana bug kita berada!

### Menggunakan `Result<T, E>` dalam Tes

Semua tes kita sejauh ini mengalami panic ketika gagal. Kita juga bisa menulis tes yang memakai
`Result<T, E>`! Berikut tes dari Kode 11-1, yang ditulis ulang untuk memakai `Result<T, E>` dan
mengembalikan `Err` alih-alih mengalami panic:

```rust,noplayground
{{#rustdoc_include ../listings/ch11-writing-automated-tests/no-listing-10-result-in-tests/src/lib.rs:here}}
```

Fungsi `it_works` sekarang memiliki tipe kembalian `Result<(), String>`. Di dalam badan fungsi, alih-alih
memanggil makro `assert_eq!`, kita mengembalikan `Ok(())` ketika tes lolos dan `Err` yang berisi `String`
ketika tes gagal.

Menulis tes agar mengembalikan `Result<T, E>` memungkinkanmu memakai operator tanda tanya di dalam badan
tes, yang bisa menjadi cara praktis untuk menulis tes yang seharusnya gagal jika operasi apa pun di dalamnya
mengembalikan varian `Err`.

Kamu tidak bisa memakai anotasi `#[should_panic]` pada tes yang memakai `Result<T, E>`. Untuk menegaskan
bahwa sebuah operasi mengembalikan varian `Err`, _jangan_ gunakan operator tanda tanya pada nilai
`Result<T, E>`. Sebagai gantinya, gunakan `assert!(value.is_err())`.

Sekarang setelah kamu mengetahui beberapa cara untuk menulis tes, mari kita lihat apa yang terjadi saat
kita menjalankan tes dan menjelajahi berbagai opsi yang bisa kita gunakan dengan `cargo test`.

[concatenating]: ch08-02-strings.html#concatenating-with--or-format
[bench]: ../unstable-book/library-features/test.html
[ignoring]: ch11-02-running-tests.html#ignoring-tests-unless-specifically-requested
[subset]: ch11-02-running-tests.html#running-a-subset-of-tests-by-name
[controlling-how-tests-are-run]: ch11-02-running-tests.html#controlling-how-tests-are-run
[derivable-traits]: appendix-03-derivable-traits.html
[doc-comments]: ch14-02-publishing-to-crates-io.html#documentation-comments-as-tests
[paths-for-referring-to-an-item-in-the-module-tree]: ch07-03-paths-for-referring-to-an-item-in-the-module-tree.html
