## Fungsi

Fungsi banyak digunakan dalam kode Rust. Kamu sudah melihat salah satu fungsi
terpenting dalam bahasa ini: fungsi `main`, yang menjadi titik masuk dari banyak
program. Kamu juga sudah melihat kata kunci `fn`, yang memungkinkanmu mendeklarasikan
fungsi baru.

Kode Rust menggunakan *snake case* sebagai gaya konvensional untuk nama fungsi dan
variabel, yaitu semua huruf kecil dan garis bawah memisahkan kata-kata. Berikut adalah
program yang berisi contoh definisi fungsi:

<span class="filename">Nama berkas: src/main.rs</span>

```rust
{{#rustdoc_include ../listings/ch03-common-programming-concepts/no-listing-16-functions/src/main.rs}}
```

Kita mendefinisikan fungsi di Rust dengan menulis `fn` diikuti nama fungsi dan sepasang
tanda kurung. Kurung kurawal memberi tahu kompilator di mana badan fungsi dimulai dan
diakhiri.

Kita dapat memanggil fungsi apa pun yang sudah kita definisikan dengan menulis namanya
diikuti sepasang tanda kurung. Karena `another_function` didefinisikan dalam program,
fungsi ini dapat dipanggil dari dalam fungsi `main`. Perhatikan bahwa kita
mendefinisikan `another_function` *setelah* fungsi `main` dalam kode sumber; kita juga
bisa mendefinisikannya sebelumnya. Rust tidak peduli di mana kamu mendefinisikan
fungsimu, selama fungsi tersebut didefinisikan di suatu scope yang dapat dilihat oleh
pemanggilnya.

Mari kita mulai proyek biner baru bernama *functions* untuk mengeksplorasi fungsi
lebih lanjut. Letakkan contoh `another_function` di *src/main.rs* dan jalankan. Kamu
seharusnya melihat keluaran berikut:

```console
{{#include ../listings/ch03-common-programming-concepts/no-listing-16-functions/output.txt}}
```

Baris-baris dieksekusi sesuai dengan urutan kemunculannya dalam fungsi `main`. Pertama
pesan “Hello, world!” dicetak, lalu `another_function` dipanggil dan pesannya dicetak.

### Parameter

Kita dapat mendefinisikan fungsi yang memiliki *parameter*, yaitu variabel khusus yang
menjadi bagian dari signature fungsi. Ketika sebuah fungsi memiliki parameter, kamu dapat
memberikan nilai konkret untuk parameter tersebut. Secara teknis, nilai konkret ini
disebut *argumen*, tetapi dalam percakapan sehari-hari, orang cenderung menggunakan kata
*parameter* dan *argumen* secara bergantian, baik untuk variabel dalam definisi fungsi
maupun nilai konkret yang diteruskan saat kamu memanggil fungsi.

Dalam versi `another_function` ini kita menambahkan sebuah parameter:

<span class="filename">Nama berkas: src/main.rs</span>

```rust
{{#rustdoc_include ../listings/ch03-common-programming-concepts/no-listing-17-functions-with-parameters/src/main.rs}}
```

Coba jalankan program ini; kamu seharusnya mendapatkan keluaran berikut:

```console
{{#include ../listings/ch03-common-programming-concepts/no-listing-17-functions-with-parameters/output.txt}}
```

Deklarasi `another_function` memiliki satu parameter bernama `x`. Tipe dari `x`
ditentukan sebagai `i32`. Ketika kita meneruskan `5` ke `another_function`, makro
`println!` menempatkan `5` di tempat pasangan kurung kurawal yang berisi `x` berada
dalam format string.

Dalam signature fungsi, kamu *harus* mendeklarasikan tipe dari setiap parameter. Ini
adalah keputusan yang disengaja dalam desain Rust: mewajibkan anotasi tipe dalam
definisi fungsi berarti kompilator hampir tidak pernah memerlukanmu untuk
menggunakannya di tempat lain dalam kode untuk mengetahui tipe yang kamu maksud.
Kompilator juga mampu memberikan pesan error yang lebih membantu jika ia tahu tipe apa
yang diharapkan fungsi.

Ketika mendefinisikan beberapa parameter, pisahkan deklarasi parameter dengan koma,
seperti ini:

<span class="filename">Nama berkas: src/main.rs</span>

```rust
{{#rustdoc_include ../listings/ch03-common-programming-concepts/no-listing-18-functions-with-multiple-parameters/src/main.rs}}
```

Contoh ini membuat fungsi bernama `print_labeled_measurement` dengan dua parameter.
Parameter pertama bernama `value` dan bertipe `i32`. Parameter kedua bernama
`unit_label` dan bertipe `char`. Fungsi kemudian mencetak teks yang berisi `value` dan
`unit_label`.

Mari coba jalankan kode ini. Ganti program yang ada di berkas *src/main.rs* pada proyek
*functions*-mu dengan contoh sebelumnya dan jalankan menggunakan `cargo run`:

```console
{{#include ../listings/ch03-common-programming-concepts/no-listing-18-functions-with-multiple-parameters/output.txt}}
```

Karena kita memanggil fungsi dengan `5` sebagai nilai untuk `value` dan `'h'` sebagai
nilai untuk `unit_label`, keluaran program berisi nilai-nilai tersebut.

### Pernyataan dan Ekspresi

Badan fungsi terdiri dari serangkaian pernyataan yang secara opsional diakhiri dengan
sebuah ekspresi. Sejauh ini, fungsi-fungsi yang telah kita bahas belum menyertakan
ekspresi di akhir, tetapi kamu sudah melihat ekspresi sebagai bagian dari sebuah
pernyataan. Karena Rust adalah bahasa berbasis ekspresi, perbedaan ini penting untuk
dipahami. Bahasa lain tidak memiliki perbedaan yang sama, jadi mari kita lihat apa itu
pernyataan dan ekspresi serta bagaimana perbedaannya memengaruhi badan fungsi.

- *Pernyataan* adalah instruksi yang melakukan suatu aksi dan tidak mengembalikan
  nilai.
- *Ekspresi* dievaluasi menjadi sebuah nilai hasil.

Mari kita lihat beberapa contoh.

Sebenarnya kita sudah pernah menggunakan pernyataan dan ekspresi. Membuat variabel dan
memberinya nilai dengan kata kunci `let` adalah sebuah pernyataan. Pada Kode 3-1,
`let y = 6;` adalah sebuah pernyataan.

<figure class="listing" id="listing-3-1">
<span class="file-name">Nama file: src/main.rs</span>


```rust
{{#rustdoc_include ../listings/ch03-common-programming-concepts/listing-03-01/src/main.rs}}
```


<figcaption>Kode 3-1: Deklarasi fungsi <code>main</code> yang berisi satu pernyataan</figcaption>
</figure>

Definisi fungsi juga merupakan pernyataan; seluruh contoh sebelumnya adalah sebuah
pernyataan dengan sendirinya. (Seperti yang akan kita lihat sebentar lagi, memanggil
fungsi bukanlah pernyataan.)

Pernyataan tidak mengembalikan nilai. Oleh karena itu, kamu tidak dapat menugaskan
pernyataan `let` ke variabel lain, seperti yang dicoba dilakukan kode berikut; kamu
akan mendapatkan error:

<span class="filename">Nama berkas: src/main.rs</span>

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch03-common-programming-concepts/no-listing-19-statements-vs-expressions/src/main.rs}}
```

Ketika kamu menjalankan program ini, error yang kamu dapatkan terlihat seperti ini:

```console
{{#include ../listings/ch03-common-programming-concepts/no-listing-19-statements-vs-expressions/output.txt}}
```

Pernyataan `let y = 6` tidak mengembalikan nilai, sehingga tidak ada yang bisa diikat
oleh `x`. Ini berbeda dengan yang terjadi di bahasa lain, seperti C dan Ruby, di mana
penugasan mengembalikan nilai dari penugasan tersebut. Di bahasa-bahasa itu, kamu dapat
menulis `x = y = 6` dan membuat `x` dan `y` sama-sama memiliki nilai `6`; hal itu tidak
berlaku di Rust.

Ekspresi dievaluasi menjadi sebuah nilai dan membentuk sebagian besar kode lain yang
akan kamu tulis di Rust. Pertimbangkan operasi matematika, seperti `5 + 6`, yang
merupakan ekspresi dan dievaluasi menjadi nilai `11`. Ekspresi dapat menjadi bagian dari
pernyataan: pada Kode 3-1, `6` dalam pernyataan `let y = 6;` adalah sebuah ekspresi
yang dievaluasi menjadi nilai `6`. Memanggil fungsi adalah sebuah ekspresi. Memanggil
makro adalah sebuah ekspresi. Blok scope baru yang dibuat dengan kurung kurawal juga
merupakan ekspresi, misalnya:

<span class="filename">Nama berkas: src/main.rs</span>

```rust
{{#rustdoc_include ../listings/ch03-common-programming-concepts/no-listing-20-blocks-are-expressions/src/main.rs}}
```

Ekspresi ini:

```rust,ignore
{
    let x = 3;
    x + 1
}
```

adalah sebuah blok yang, dalam kasus ini, dievaluasi menjadi `4`. Nilai tersebut diikat
ke `y` sebagai bagian dari pernyataan `let`. Perhatikan baris `x + 1` tanpa titik koma di
akhir, yang berbeda dari sebagian besar baris yang telah kamu lihat sejauh ini. Ekspresi
tidak menyertakan titik koma di akhir. Jika kamu menambahkan titik koma di akhir sebuah
ekspresi, kamu mengubahnya menjadi pernyataan, dan ia tidak akan mengembalikan nilai.
Ingatlah hal ini saat kamu mempelajari nilai kembalian fungsi dan ekspresi berikutnya.

### Fungsi dengan Nilai Kembalian

Fungsi dapat mengembalikan nilai ke kode yang memanggilnya. Kita tidak memberi nama pada
nilai kembalian, tetapi kita harus mendeklarasikan tipenya setelah tanda panah (`->`).
Di Rust, nilai kembalian fungsi identik dengan nilai dari ekspresi terakhir dalam blok
badan fungsi. Kamu dapat mengembalikan nilai lebih awal dari fungsi dengan menggunakan
kata kunci `return` dan menentukan nilainya, tetapi sebagian besar fungsi secara implisit
mengembalikan ekspresi terakhir. Berikut adalah contoh fungsi yang mengembalikan nilai:

<span class="filename">Nama berkas: src/main.rs</span>

```rust
{{#rustdoc_include ../listings/ch03-common-programming-concepts/no-listing-21-function-return-values/src/main.rs}}
```

Tidak ada pemanggilan fungsi, makro, atau bahkan pernyataan `let` dalam fungsi `five`—hanya
angka `5` saja. Itu adalah fungsi yang sepenuhnya valid di Rust. Perhatikan bahwa tipe
kembalian fungsi juga ditentukan, yaitu `-> i32`. Cobalah jalankan kode ini; keluarannya
seharusnya terlihat seperti ini:

```console
{{#include ../listings/ch03-common-programming-concepts/no-listing-21-function-return-values/output.txt}}
```

Angka `5` dalam `five` adalah nilai kembalian fungsi tersebut, itulah sebabnya tipe
kembaliannya adalah `i32`. Mari kita periksa ini lebih detail. Ada dua hal penting:
pertama, baris `let x = five();` menunjukkan bahwa kita menggunakan nilai kembalian dari
sebuah fungsi untuk menginisialisasi variabel. Karena fungsi `five` mengembalikan `5`,
baris itu sama dengan berikut ini:

```rust
let x = 5;
```

Kedua, fungsi `five` tidak memiliki parameter dan mendefinisikan tipe nilai kembaliannya,
tetapi badan fungsinya hanya berupa `5` tunggal tanpa titik koma karena itu adalah
ekspresi yang nilainya ingin kita kembalikan.

Mari kita lihat contoh lain:

<span class="filename">Nama berkas: src/main.rs</span>

```rust
{{#rustdoc_include ../listings/ch03-common-programming-concepts/no-listing-22-function-parameter-and-return/src/main.rs}}
```

Menjalankan kode ini akan mencetak `The value of x is: 6`. Tetapi apa yang terjadi jika
kita menempatkan titik koma di akhir baris yang berisi `x + 1`, sehingga mengubahnya dari
ekspresi menjadi pernyataan?

<span class="filename">Nama berkas: src/main.rs</span>

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch03-common-programming-concepts/no-listing-23-statements-dont-return-values/src/main.rs}}
```

Mengompilasi kode ini akan menghasilkan error seperti berikut:

```console
{{#include ../listings/ch03-common-programming-concepts/no-listing-23-statements-dont-return-values/output.txt}}
```

Pesan error utama, `mismatched types`, mengungkap inti masalah dalam kode ini. Definisi
fungsi `plus_one` menyatakan bahwa ia akan mengembalikan `i32`, tetapi pernyataan tidak
dievaluasi menjadi sebuah nilai, yang dinyatakan dengan `()`, yaitu tipe unit. Oleh karena
itu, tidak ada yang dikembalikan, yang bertentangan dengan definisi fungsi dan
menghasilkan error. Dalam keluaran ini, Rust memberikan pesan yang mungkin membantu
memperbaiki masalah ini: ia menyarankan untuk menghapus titik koma, yang akan
memperbaiki error tersebut.
