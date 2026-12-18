## Sintaks Pola

Dalam bagian ini, kita mengumpulkan semua sintaks yang valid dalam pola dan
membahas mengapa serta kapan kamu mungkin ingin menggunakan masing-masing.

### Mencocokkan Literal

Seperti yang kamu lihat di Bab 6, kamu bisa mencocokkan pola langsung dengan
literal. Kode berikut memberikan beberapa contohnya:

```rust
{{#rustdoc_include ../listings/ch19-patterns-and-matching/no-listing-01-literals/src/main.rs:here}}
```

Kode ini mencetak `one` karena nilai dalam `x` adalah `1`. Sintaks ini berguna
ketika kamu ingin kode mengambil tindakan tertentu jika menerima nilai konkret
tertentu.

### Mencocokkan Variabel yang Diberi Nama

Variabel yang diberi nama adalah pola *irrefutable* yang cocok dengan nilai apa
pun, dan kita sudah sering menggunakannya dalam buku ini. Namun, ada komplikasi
ketika kamu menggunakan variabel yang diberi nama di dalam ekspresi `match`, `if
let`, atau `while let`. Karena masing-masing ekspresi jenis ini memulai *scope*
baru, variabel yang dideklarasikan sebagai bagian dari pola di dalam ekspresi ini
akan menutupi (*shadow*) variabel dengan nama yang sama di luar konstruksi tersebut,
seperti halnya semua variabel. Di Kode 19-11, kita mendeklarasikan variabel bernama
`x` dengan nilai `Some(5)` dan variabel `y` dengan nilai `10`. Kemudian kita
membuat ekspresi `match` pada nilai `x`. Perhatikan pola di *arm* `match` dan
`println!` di akhir, dan coba tebak apa yang akan dicetak oleh kode ini sebelum
menjalankannya atau membaca lebih lanjut.

<figure class="listing" id="listing-19-11">
<span class="file-name">Nama file: src/main.rs</span>


```rust
{{#rustdoc_include ../listings/ch19-patterns-and-matching/listing-19-11/src/main.rs:here}}
```


<figcaption>Kode 19-11: Sebuah ekspresi <code>match</code> dengan <em>arm</em> yang memperkenalkan variabel baru yang menutupi variabel <code>y</code> yang sudah ada</figcaption>
</figure>

Mari kita telusuri apa yang terjadi ketika ekspresi `match` dijalankan. Pola pada
*arm* `match` pertama tidak cocok dengan nilai `x` yang sudah didefinisikan, sehingga
kode berlanjut.

Pola pada *arm* `match` kedua memperkenalkan variabel baru bernama `y` yang akan
cocok dengan nilai apa pun di dalam sebuah nilai `Some`. Karena kita berada di
*scope* baru di dalam ekspresi `match`, ini adalah variabel `y` yang baru, bukan `y`
yang kita deklarasikan di awal dengan nilai `10`. Pengikatan `y` yang baru ini akan
cocok dengan nilai apa pun di dalam `Some`, yang merupakan isi dari `x`. Oleh karena
itu, `y` yang baru ini terikat ke nilai di dalam `Some` pada `x`. Nilai tersebut
adalah `5`, sehingga ekspresi untuk *arm* itu dijalankan dan mencetak `Matched, y = 5`.

Jika `x` bernilai `None` alih-alih `Some(5)`, pola pada dua *arm* pertama tidak akan
cocok, sehingga nilai tersebut akan cocok dengan garis bawah (`_`). Kita tidak
memperkenalkan variabel `x` dalam pola pada *arm* garis bawah, sehingga `x` dalam
ekspresi masih merupakan `x` luar yang belum tertutupi. Dalam kasus hipotetis ini,
`match` akan mencetak `Default case, x = None`.

Ketika ekspresi `match` selesai, *scope*-nya berakhir, dan begitu pula *scope* dari
`y` bagian dalam. `println!` terakhir menghasilkan `at the end: x = Some(5), y = 10`.

Untuk membuat ekspresi `match` yang membandingkan nilai `x` dan `y` di luar, alih-alih
memperkenalkan variabel baru yang menutupi variabel `y` yang sudah ada, kita perlu
menggunakan kondisi *match guard* sebagai gantinya. Kita akan membahas *match guard*
nanti di bagian [“Menambahkan Kondisi dengan Match Guard”](#adding-conditionals-with-match-guards)<!-- ignore -->.

<!-- Old headings. Do not remove or links may break. -->
<a id="multiple-patterns"></a>

### Mencocokkan Beberapa Pola

Dalam ekspresi `match`, kamu bisa mencocokkan beberapa pola menggunakan sintaks `|`,
yang merupakan operator *or* pada pola. Misalnya, dalam kode berikut, kita
mencocokkan nilai `x` dengan *arm* `match`, dan yang pertama memiliki opsi *or*,
artinya jika nilai `x` cocok dengan salah satu nilai pada *arm* tersebut, kode *arm*
itu akan dijalankan:


```rust
{{#rustdoc_include ../listings/ch19-patterns-and-matching/no-listing-02-multiple-patterns/src/main.rs:here}}
```

Kode ini mencetak `one or two`.

### Mencocokkan Rentang Nilai dengan `..=`

Sintaks `..=` memungkinkan kita mencocokkan rentang nilai yang inklusif. Dalam kode
berikut, ketika sebuah pola cocok dengan salah satu nilai dalam rentang yang
diberikan, *arm* tersebut akan dijalankan:

```rust
{{#rustdoc_include ../listings/ch19-patterns-and-matching/no-listing-03-ranges/src/main.rs:here}}
```

Jika `x` bernilai `1`, `2`, `3`, `4`, atau `5`, *arm* pertama akan cocok. Sintaks ini
lebih praktis untuk banyak nilai yang dicocokkan dibandingkan menggunakan operator
`|` untuk menyatakan gagasan yang sama; jika kita menggunakan `|`, kita harus menulis
`1 | 2 | 3 | 4 | 5`. Menentukan rentang jauh lebih singkat, terutama jika kita ingin
mencocokkan, misalnya, bilangan apa pun antara 1 dan 1.000!

Kompilator memeriksa bahwa rentang tidak kosong saat kompilasi, dan karena satu-
satunya tipe yang dapat dipastikan oleh Rust apakah rentangnya kosong atau tidak
adalah `char` dan nilai numerik, rentang hanya diizinkan dengan nilai numerik atau
`char`.

Berikut contoh menggunakan rentang nilai `char`:

```rust
{{#rustdoc_include ../listings/ch19-patterns-and-matching/no-listing-04-ranges-of-char/src/main.rs:here}}
```

Rust dapat memastikan bahwa `'c'` berada dalam rentang pola pertama dan mencetak
`early ASCII letter`.

### Men-*destructure* untuk Memecah Nilai

Kita juga bisa menggunakan pola untuk men-*destructure* *struct*, *enum*, dan *tuple*
guna menggunakan bagian-bagian berbeda dari nilai-nilai tersebut. Mari kita telusuri
satu per satu.

<!-- Old headings. Do not remove or links may break. -->

<a id="destructuring-structs"></a>

#### Struct

Kode 19-12 menunjukkan *struct* `Point` dengan dua *field*, `x` dan `y`, yang dapat
kita pecah menggunakan pola dengan pernyataan `let`.

<figure class="listing" id="listing-19-12">
<span class="file-name">Nama file: src/main.rs</span>


```rust
{{#rustdoc_include ../listings/ch19-patterns-and-matching/listing-19-12/src/main.rs}}
```


<figcaption>Kode 19-12: Men-<em>destructure</em> <em>field</em> sebuah <em>struct</em> menjadi variabel-variabel terpisah</figcaption>
</figure>

Kode ini membuat variabel `a` dan `b` yang cocok dengan nilai *field* `x` dan `y`
dari *struct* `p`. Contoh ini menunjukkan bahwa nama variabel dalam pola tidak harus
sama dengan nama *field* *struct*. Namun, adalah hal yang umum untuk mencocokkan nama
variabel dengan nama *field* agar lebih mudah mengingat variabel mana yang berasal
dari *field* mana. Karena penggunaan umum ini, dan karena menulis `let Point { x: x, y: y } = p;`
mengandung banyak pengulangan, Rust menyediakan singkatan untuk pola yang mencocokkan
*field* *struct*: Kamu hanya perlu menuliskan nama *field* *struct*, dan variabel
yang dibuat dari pola akan memiliki nama yang sama. Kode 19-13 berperilaku sama
dengan kode di Kode 19-12, tetapi variabel yang dibuat dalam pola `let` adalah `x`
dan `y` alih-alih `a` dan `b`.

<figure class="listing" id="listing-19-13">
<span class="file-name">Nama file: src/main.rs</span>


```rust
{{#rustdoc_include ../listings/ch19-patterns-and-matching/listing-19-13/src/main.rs}}
```


<figcaption>Kode 19-13: Men-<em>destructure</em> <em>field</em> <em>struct</em> menggunakan singkatan <em>field</em> <em>struct</em></figcaption>
</figure>

Kode ini membuat variabel `x` dan `y` yang cocok dengan *field* `x` dan `y` dari
variabel `p`. Hasilnya, variabel `x` dan `y` berisi nilai-nilai dari *struct* `p`.

Kita juga dapat men-*destructure* dengan nilai literal sebagai bagian dari pola
*struct*, alih-alih membuat variabel untuk semua *field*. Dengan melakukan ini, kita
dapat menguji beberapa *field* terhadap nilai tertentu sambil membuat variabel untuk
men-*destructure* *field* lainnya.

Pada Kode 19-14, kita memiliki ekspresi `match` yang memisahkan nilai `Point` menjadi
tiga kasus: titik yang berada tepat pada sumbu `x` (yang benar ketika `y = 0`), pada
sumbu `y` (`x = 0`), atau tidak pada kedua sumbu.

<figure class="listing" id="listing-19-14">
<span class="file-name">Nama file: src/main.rs</span>


```rust
{{#rustdoc_include ../listings/ch19-patterns-and-matching/listing-19-14/src/main.rs:here}}
```


<figcaption>Kode 19-14: Men-<em>destructure</em> dan mencocokkan nilai literal dalam satu pola</figcaption>
</figure>

*Arm* pertama akan mencocokkan titik mana pun yang berada pada sumbu `x` dengan
menentukan bahwa *field* `y` cocok jika nilainya sesuai dengan literal `0`. Pola
tetap membuat variabel `x` yang dapat kita gunakan dalam kode untuk *arm* ini.

Demikian pula, *arm* kedua mencocokkan titik mana pun pada sumbu `y` dengan
menentukan bahwa *field* `x` cocok jika nilainya `0`, dan membuat variabel `y` untuk
nilai *field* `y`. *Arm* ketiga tidak menentukan literal apa pun, sehingga cocok
dengan `Point` lainnya dan membuat variabel untuk *field* `x` maupun `y`.

Dalam contoh ini, nilai `p` cocok dengan *arm* kedua karena `x` berisi `0`, sehingga
kode ini akan mencetak `On the y axis at 7`.

Ingat bahwa ekspresi `match` berhenti memeriksa *arm* setelah menemukan pola pertama
yang cocok, sehingga meskipun `Point { x: 0, y: 0 }` berada pada sumbu `x` dan juga
sumbu `y`, kode ini hanya akan mencetak `On the x axis at 0`.

<!-- Old headings. Do not remove or links may break. -->

<a id="destructuring-enums"></a>

#### Enum

Kita sudah men-*destructure* *enum* dalam buku ini (misalnya, Kode 6-5 di Bab 6),
tetapi kita belum secara eksplisit membahas bahwa pola untuk men-*destructure* sebuah
*enum* sesuai dengan cara data yang tersimpan di dalam *enum* tersebut didefinisikan.
Sebagai contoh, pada Kode 19-15, kita menggunakan *enum* `Message` dari Kode 6-2 dan
menulis `match` dengan pola yang akan men-*destructure* setiap nilai di dalamnya.

<figure class="listing" id="listing-19-15">
<span class="file-name">Nama file: src/main.rs</span>


```rust
{{#rustdoc_include ../listings/ch19-patterns-and-matching/listing-19-15/src/main.rs}}
```


<figcaption>Kode 19-15: Men-<em>destructure</em> varian <em>enum</em> yang menyimpan berbagai jenis nilai</figcaption>
</figure>

Kode ini akan mencetak `Change color to red 0, green 160, and blue 255`. Cobalah
mengubah nilai `msg` untuk melihat kode dari *arm* lainnya dijalankan.

Untuk varian *enum* tanpa data, seperti `Message::Quit`, kita tidak bisa men-*destructure*
nilainya lebih lanjut. Kita hanya dapat mencocokkan nilai literal `Message::Quit`, dan
tidak ada variabel dalam pola tersebut.

Untuk varian *enum* yang berbentuk seperti *struct*, seperti `Message::Move`, kita dapat
menggunakan pola yang mirip dengan pola yang kita tentukan untuk mencocokkan *struct*.
Setelah nama varian, kita menempatkan kurung kurawal lalu mendaftar *field* dengan
variabel sehingga kita memecah bagian-bagiannya untuk digunakan dalam kode *arm* ini.
Di sini kita menggunakan bentuk singkatan seperti yang kita lakukan di Kode 19-13.

Untuk varian *enum* yang berbentuk seperti *tuple*, seperti `Message::Write` yang
menyimpan *tuple* dengan satu elemen dan `Message::ChangeColor` yang menyimpan *tuple*
dengan tiga elemen, polanya mirip dengan pola yang kita tentukan untuk mencocokkan
*tuple*. Jumlah variabel dalam pola harus sama dengan jumlah elemen dalam varian yang
sedang kita cocokkan.

<!-- Old headings. Do not remove or links may break. -->

<a id="destructuring-nested-structs-and-enums"></a>

#### *Struct* dan *Enum* Bersarang

Sejauh ini, semua contoh kita mencocokkan *struct* atau *enum* hanya satu level,
tetapi pencocokan juga bisa bekerja pada item bersarang! Misalnya, kita dapat
merefaktor kode di Kode 19-15 untuk mendukung warna RGB dan HSV dalam pesan
`ChangeColor`, seperti yang ditunjukkan di Kode 19-16.

<figure class="listing" id="listing-19-16">


```rust
{{#rustdoc_include ../listings/ch19-patterns-and-matching/listing-19-16/src/main.rs}}
```


<figcaption>Kode 19-16: Mencocokkan <em>enum</em> bersarang</figcaption>
</figure>

Pola pada *arm* pertama dalam ekspresi `match` cocok dengan varian enum
`Message::ChangeColor` yang berisi varian `Color::Rgb`; kemudian, pola mengikat ke
tiga nilai `i32` di dalamnya. Pola pada *arm* kedua juga cocok dengan varian enum
`Message::ChangeColor`, tetapi *enum* di dalamnya cocok dengan `Color::Hsv` sebagai
gantinya. Kita dapat menentukan kondisi kompleks ini dalam satu ekspresi `match`,
meskipun ada dua *enum* yang terlibat.

<!-- Old headings. Do not remove or links may break. -->

<a id="destructuring-structs-and-tuples"></a>

#### *Struct* dan *Tuple*

Kita dapat mencampur, mencocokkan, dan membuat bersarang pola *destructuring* dengan
cara yang lebih kompleks lagi. Contoh berikut menunjukkan *destructuring* yang rumit di
mana kita menempatkan *struct* dan *tuple* bersarang di dalam sebuah *tuple* dan
men-*destructure* semua nilai primitif:

```rust
{{#rustdoc_include ../listings/ch19-patterns-and-matching/no-listing-05-destructuring-structs-and-tuples/src/main.rs:here}}
```

Kode ini memungkinkan kita memecah tipe kompleks menjadi bagian-bagian
komponennya sehingga kita dapat menggunakan nilai-nilai yang kita minati secara
terpisah.

*Destructuring* dengan pola adalah cara yang praktis untuk menggunakan bagian-bagian
dari nilai, seperti nilai dari setiap *field* dalam sebuah *struct*, secara terpisah
satu sama lain.

### Mengabaikan Nilai dalam Pola

Kamu sudah melihat bahwa terkadang berguna untuk mengabaikan nilai dalam sebuah pola,
seperti pada *arm* terakhir dari `match`, untuk mendapatkan penangkap-semua yang
sebenarnya tidak melakukan apa-apa tetapi mencakup semua nilai yang tersisa. Ada
beberapa cara untuk mengabaikan seluruh nilai atau bagian dari nilai dalam sebuah
pola: menggunakan pola `_` (yang sudah kamu lihat), menggunakan pola `_` di dalam
pola lain, menggunakan nama yang diawali garis bawah, atau menggunakan `..` untuk
mengabaikan bagian sisa dari sebuah nilai. Mari kita jelajahi cara dan alasan
menggunakan masing-masing pola ini.

<!-- Old headings. Do not remove or links may break. -->

<a id="ignoring-an-entire-value-with-_"></a>

#### Seluruh Nilai dengan `_`

Kita sudah menggunakan garis bawah sebagai pola *wildcard* yang akan cocok dengan
nilai apa pun tetapi tidak mengikat ke nilai tersebut. Ini sangat berguna sebagai
*arm* terakhir dalam ekspresi `match`, tetapi kita juga bisa menggunakannya dalam pola
apa pun, termasuk parameter fungsi, seperti yang ditunjukkan di Kode 19-17.

<figure class="listing" id="listing-19-17">
<span class="file-name">Nama file: src/main.rs</span>


```rust
{{#rustdoc_include ../listings/ch19-patterns-and-matching/listing-19-17/src/main.rs}}
```


<figcaption>Kode 19-17: Menggunakan <code>_</code> dalam <em>signature</em> fungsi</figcaption>
</figure>

Kode ini akan sepenuhnya mengabaikan nilai `3` yang diteruskan sebagai argumen
pertama, dan akan mencetak `This code only uses the y parameter: 4`.

Dalam sebagian besar kasus ketika kamu tidak lagi membutuhkan parameter fungsi
tertentu, kamu akan mengubah *signature* sehingga tidak menyertakan parameter yang
tidak terpakai. Mengabaikan parameter fungsi bisa sangat berguna dalam kasus, misalnya,
ketika kamu mengimplementasikan sebuah *trait* dan membutuhkan *signature* tipe
tertentu, tetapi badan fungsi dalam implementasimu tidak membutuhkan salah satu
parameternya. Dengan begitu, kamu terhindar dari peringatan kompilator tentang
parameter fungsi yang tidak terpakai, seperti yang akan terjadi jika kamu menggunakan
sebuah nama.

<!-- Old headings. Do not remove or links may break. -->

<a id="ignoring-parts-of-a-value-with-a-nested-_"></a>

#### Bagian dari Nilai dengan `_` Bersarang

Kita juga bisa menggunakan `_` di dalam pola lain untuk mengabaikan hanya sebagian
dari sebuah nilai, misalnya ketika kita ingin menguji hanya sebagian dari nilai tetapi
tidak membutuhkan bagian lainnya dalam kode yang ingin kita jalankan. Kode 19-18
menunjukkan kode yang bertugas mengelola nilai sebuah pengaturan (*setting*). Syarat
bisnisnya adalah pengguna tidak diizinkan menimpa kustomisasi yang sudah ada pada
sebuah pengaturan, tetapi bisa membatalkan pengaturan tersebut dan memberinya nilai
jika saat ini belum diatur.

<figure class="listing" id="listing-19-18">


```rust
{{#rustdoc_include ../listings/ch19-patterns-and-matching/listing-19-18/src/main.rs:here}}
```


<figcaption>Kode 19-18: Menggunakan garis bawah dalam pola yang mencocokkan varian <code>Some</code> ketika kita tidak perlu menggunakan nilai di dalam <code>Some</code></figcaption>
</figure>

Kode ini akan mencetak `Can't overwrite an existing customized value` dan kemudian
`setting is Some(5)`. Pada *arm* `match` pertama, kita tidak perlu mencocokkan atau
menggunakan nilai di dalam kedua varian `Some`, tetapi kita perlu menguji kasus ketika
`setting_value` dan `new_setting_value` adalah varian `Some`. Dalam kasus itu, kita
mencetak alasan untuk tidak mengubah `setting_value`, dan nilainya memang tidak
diubah.

Dalam semua kasus lain (jika `setting_value` atau `new_setting_value` bernilai `None`)
yang dinyatakan oleh pola `_` pada *arm* kedua, kita ingin mengizinkan
`new_setting_value` menjadi `setting_value`.

Kita juga bisa menggunakan garis bawah di beberapa tempat dalam satu pola untuk
mengabaikan nilai-nilai tertentu. Kode 19-19 menunjukkan contoh mengabaikan nilai
kedua dan keempat dari sebuah *tuple* lima item.

<figure class="listing" id="listing-19-19">


```rust
{{#rustdoc_include ../listings/ch19-patterns-and-matching/listing-19-19/src/main.rs:here}}
```


<figcaption>Kode 19-19: Mengabaikan beberapa bagian dari sebuah <em>tuple</em></figcaption>
</figure>

Kode ini akan mencetak `Some numbers: 2, 8, 32`, dan nilai `4` dan `16` akan
diabaikan.

<!-- Old headings. Do not remove or links may break. -->

<a id="ignoring-an-unused-variable-by-starting-its-name-with-_"></a>

#### Variabel yang Tidak Terpakai dengan Memulai Namanya dengan `_`

Jika kamu membuat variabel tetapi tidak menggunakannya di mana pun, Rust biasanya
akan memberikan peringatan karena variabel yang tidak terpakai bisa jadi merupakan
bug. Namun, terkadang berguna untuk membuat variabel yang belum akan kamu gunakan,
misalnya ketika kamu sedang membuat *prototipe* atau baru memulai sebuah proyek.
Dalam situasi ini, kamu dapat memberi tahu Rust agar tidak memberi peringatan tentang
variabel yang tidak terpakai dengan memulai nama variabel dengan garis bawah. Pada
Kode 19-20, kita membuat dua variabel yang tidak terpakai, tetapi ketika kita
mengompilasi kode ini, kita seharusnya hanya mendapat peringatan tentang salah satunya.

<figure class="listing" id="listing-19-20">
<span class="file-name">Nama file: src/main.rs</span>


```rust
{{#rustdoc_include ../listings/ch19-patterns-and-matching/listing-19-20/src/main.rs}}
```


<figcaption>Kode 19-20: Memulai nama variabel dengan garis bawah untuk menghindari peringatan variabel tidak terpakai</figcaption>
</figure>

Di sini, kita mendapat peringatan karena tidak menggunakan variabel `y`, tetapi kita
tidak mendapat peringatan karena tidak menggunakan `_x`.

Perhatikan bahwa ada perbedaan halus antara hanya menggunakan `_` dan menggunakan nama
yang diawali garis bawah. Sintaks `_x` tetap mengikat nilai ke variabel, sedangkan `_`
sama sekali tidak mengikat. Untuk menunjukkan kasus di mana perbedaan ini penting, Kode
19-21 akan menghasilkan *error* bagi kita.

<figure class="listing" id="listing-19-21">


```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch19-patterns-and-matching/listing-19-21/src/main.rs:here}}
```


<figcaption>Kode 19-21: Variabel yang tidak terpakai dengan awalan garis bawah tetap mengikat nilai, yang dapat mengambil alih <em>ownership</em> dari nilai tersebut.</figcaption>
</figure>

Kita akan menerima *error* karena nilai `s` tetap dipindahkan ke `_s`, yang mencegah
kita menggunakan `s` lagi. Namun, menggunakan garis bawah saja tidak pernah mengikat
ke nilai. Kode 19-22 akan dapat dikompilasi tanpa *error* karena `s` tidak dipindahkan
ke `_`.

<figure class="listing" id="listing-19-22">


```rust
{{#rustdoc_include ../listings/ch19-patterns-and-matching/listing-19-22/src/main.rs:here}}
```


<figcaption>Kode 19-22: Menggunakan garis bawah tidak mengikat nilai.</figcaption>
</figure>

Kode ini berjalan dengan baik karena kita tidak pernah mengikat `s` ke apa pun; ia tidak
dipindahkan.

<a id="ignoring-remaining-parts-of-a-value-with-"></a>

#### Bagian Sisa dari Nilai dengan `..`

Untuk nilai yang memiliki banyak bagian, kita dapat menggunakan sintaks `..` untuk
menggunakan bagian-bagian tertentu dan mengabaikan sisanya, sehingga tidak perlu
mendaftar garis bawah untuk setiap nilai yang diabaikan. Pola `..` mengabaikan bagian
mana pun dari sebuah nilai yang belum kita cocokkan secara eksplisit dalam sisa pola.
Pada Kode 19-23, kita memiliki *struct* `Point` yang menyimpan koordinat dalam ruang
tiga dimensi. Dalam ekspresi `match`, kita hanya ingin beroperasi pada koordinat `x`
dan mengabaikan nilai pada *field* `y` dan `z`.

<figure class="listing" id="listing-19-23">


```rust
{{#rustdoc_include ../listings/ch19-patterns-and-matching/listing-19-23/src/main.rs:here}}
```


<figcaption>Kode 19-23: Mengabaikan semua <em>field</em> dari <code>Point</code> kecuali <code>x</code> dengan menggunakan <code>..</code></figcaption>
</figure>

Kita mendaftar nilai `x` lalu cukup menyertakan pola `..`. Ini lebih cepat daripada
harus menulis `y: _` dan `z: _`, terutama ketika kita bekerja dengan *struct* yang
memiliki banyak *field* dalam situasi di mana hanya satu atau dua *field* yang relevan.

Sintaks `..` akan diperluas menjadi sebanyak nilai yang dibutuhkan. Kode 19-24
menunjukkan cara menggunakan `..` dengan *tuple*.

<figure class="listing" id="listing-19-24">
<span class="file-name">Nama file: src/main.rs</span>


```rust
{{#rustdoc_include ../listings/ch19-patterns-and-matching/listing-19-24/src/main.rs}}
```


<figcaption>Kode 19-24: Hanya mencocokkan nilai pertama dan terakhir dalam sebuah <em>tuple</em> dan mengabaikan semua nilai lainnya</figcaption>
</figure>

Dalam kode ini, nilai pertama dan terakhir dicocokkan dengan `first` dan `last`.
`..` akan mencocokkan dan mengabaikan semua yang ada di tengah.

Namun, penggunaan `..` harus tidak ambigu. Jika tidak jelas nilai mana yang dimaksudkan
untuk dicocokkan dan mana yang harus diabaikan, Rust akan memberikan *error* kepada
kita. Kode 19-25 menunjukkan contoh penggunaan `..` secara ambigu, sehingga tidak
akan dapat dikompilasi.

<figure class="listing" id="listing-19-25">
<span class="file-name">Nama file: src/main.rs</span>


```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch19-patterns-and-matching/listing-19-25/src/main.rs}}
```


<figcaption>Kode 19-25: Upaya menggunakan <code>..</code> dengan cara yang ambigu</figcaption>
</figure>

Ketika kita mengompilasi contoh ini, kita mendapat *error* berikut:

```console
{{#include ../listings/ch19-patterns-and-matching/listing-19-25/output.txt}}
```

Rust tidak mungkin menentukan berapa banyak nilai dalam *tuple* yang harus diabaikan
sebelum mencocokkan sebuah nilai dengan `second`, lalu berapa banyak nilai berikutnya
yang harus diabaikan setelahnya. Kode ini bisa berarti kita ingin mengabaikan `2`,
mengikat `second` ke `4`, lalu mengabaikan `8`, `16`, dan `32`; atau kita ingin
mengabaikan `2` dan `4`, mengikat `second` ke `8`, lalu mengabaikan `16` dan `32`; dan
seterusnya. Nama variabel `second` tidak memiliki arti khusus bagi Rust, sehingga kita
mendapat *error* kompilator karena menggunakan `..` di dua tempat seperti ini bersifat
ambigu.

<!-- Old headings. Do not remove or links may break. -->

<a id="extra-conditionals-with-match-guards"></a>

<a id="adding-conditionals-with-match-guards"></a>

### Menambahkan Kondisi dengan Match Guard

*Match guard* adalah kondisi `if` tambahan, yang ditentukan setelah pola dalam sebuah
*arm* `match`, yang juga harus cocok agar *arm* tersebut dipilih. *Match guard* berguna
untuk mengekspresikan gagasan yang lebih kompleks daripada yang bisa dilakukan oleh pola
saja. Perlu dicatat, bagaimanapun, bahwa *match guard* hanya tersedia dalam ekspresi
`match`, bukan ekspresi `if let` atau `while let`.

Kondisinya dapat menggunakan variabel yang dibuat dalam pola. Kode 19-26 menunjukkan
`match` di mana *arm* pertama memiliki pola `Some(x)` dan juga memiliki *match guard*
`if x % 2 == 0` (yang akan bernilai `true` jika angkanya genap).

<figure class="listing" id="listing-19-26">


```rust
{{#rustdoc_include ../listings/ch19-patterns-and-matching/listing-19-26/src/main.rs:here}}
```


<figcaption>Kode 19-26: Menambahkan <em>match guard</em> ke sebuah pola</figcaption>
</figure>

Contoh ini akan mencetak `The number 4 is even`. Ketika `num` dibandingkan dengan pola
pada *arm* pertama, ia cocok karena `Some(4)` sesuai dengan `Some(x)`. Kemudian,
*match guard* memeriksa apakah sisa pembagian `x` dengan 2 sama dengan 0, dan karena
memang sama, *arm* pertama yang dipilih.

Jika `num` bernilai `Some(5)` sebagai gantinya, *match guard* pada *arm* pertama akan
bernilai `false` karena sisa pembagian 5 dengan 2 adalah 1, yang tidak sama dengan 0.
Rust kemudian akan berpindah ke *arm* kedua, yang akan cocok karena *arm* kedua tidak
memiliki *match guard* dan oleh karena itu cocok dengan varian `Some` apa pun.

Tidak ada cara untuk menyatakan kondisi `if x % 2 == 0` di dalam sebuah pola, sehingga
*match guard* memberi kita kemampuan untuk menyatakan logika ini. Kekurangan dari
ekspresivitas tambahan ini adalah kompilator tidak mencoba memeriksa *exhaustiveness*
ketika ekspresi *match guard* terlibat.

Ketika membahas Kode 19-11, kita menyebutkan bahwa kita bisa menggunakan *match guard*
untuk menyelesaikan masalah penutupan pola (*pattern shadowing*) kita. Ingat bahwa kita
membuat variabel baru di dalam pola pada ekspresi `match` alih-alih menggunakan variabel
di luar `match`. Variabel baru itu berarti kita tidak bisa menguji terhadap nilai
variabel luar. Kode 19-27 menunjukkan cara kita dapat menggunakan *match guard* untuk
memperbaiki masalah ini.

<figure class="listing" id="listing-19-27">
<span class="file-name">Nama file: src/main.rs</span>


```rust
{{#rustdoc_include ../listings/ch19-patterns-and-matching/listing-19-27/src/main.rs}}
```


<figcaption>Kode 19-27: Menggunakan <em>match guard</em> untuk menguji kesetaraan dengan variabel luar</figcaption>
</figure>

Kode ini sekarang akan mencetak `Default case, x = Some(5)`. Pola pada *arm* `match`
kedua tidak memperkenalkan variabel baru `y` yang akan menutupi `y` luar, sehingga kita
dapat menggunakan `y` luar dalam *match guard*. Alih-alih menentukan pola sebagai
`Some(y)`, yang akan menutupi `y` luar, kita menentukan `Some(n)`. Ini membuat variabel
baru `n` yang tidak menutupi apa pun karena tidak ada variabel `n` di luar `match`.

*Match guard* `if n == y` bukanlah sebuah pola dan oleh karena itu tidak memperkenalkan
variabel baru. `y` ini _adalah_ `y` luar, bukan `y` baru yang menutupinya, dan kita
dapat mencari nilai yang sama dengan `y` luar dengan membandingkan `n` dengan `y`.

Kamu juga dapat menggunakan operator *or* `|` dalam *match guard* untuk menentukan
beberapa pola; kondisi *match guard* akan berlaku untuk semua pola tersebut. Kode 19-28
menunjukkan urutan prioritas ketika menggabungkan pola yang menggunakan `|` dengan
*match guard*. Bagian penting dari contoh ini adalah bahwa *match guard* `if y` berlaku
untuk `4`, `5`, _dan_ `6`, meskipun sekilas mungkin terlihat seperti `if y` hanya berlaku
untuk `6`.

<figure class="listing" id="listing-19-28">


```rust
{{#rustdoc_include ../listings/ch19-patterns-and-matching/listing-19-28/src/main.rs:here}}
```


<figcaption>Kode 19-28: Menggabungkan beberapa pola dengan sebuah <em>match guard</em></figcaption>
</figure>

Kondisi *match* menyatakan bahwa *arm* hanya cocok jika nilai `x` sama dengan `4`, `5`,
atau `6` _dan_ jika `y` bernilai `true`. Ketika kode ini dijalankan, pola pada *arm*
pertama cocok karena `x` bernilai `4`, tetapi *match guard* `if y` bernilai `false`,
sehingga *arm* pertama tidak dipilih. Kode berpindah ke *arm* kedua, yang cocok, dan
program ini mencetak `no`. Alasannya adalah kondisi `if` berlaku untuk seluruh pola
`4 | 5 | 6`, bukan hanya untuk nilai terakhir `6`. Dengan kata lain, urutan prioritas
*match guard* terhadap sebuah pola berperilaku seperti ini:

```text
(4 | 5 | 6) if y => ...
```

bukan seperti ini:

```text
4 | 5 | (6 if y) => ...
```

Setelah menjalankan kode, perilaku urutan prioritas ini menjadi jelas: Jika *match guard*
hanya diterapkan pada nilai terakhir dalam daftar nilai yang ditentukan menggunakan
operator `|`, *arm* tersebut akan cocok, dan program akan mencetak `yes`.

<!-- Old headings. Do not remove or links may break. -->

<a id="-bindings"></a>

### Menggunakan Pengikatan `@`

Operator _at_ `@` memungkinkan kita membuat variabel yang menyimpan sebuah nilai pada
saat yang sama dengan kita menguji nilai tersebut terhadap pola. Pada Kode 19-29, kita
ingin menguji bahwa *field* `id` dari `Message::Hello` berada dalam rentang `3..=7`.
Kita juga ingin mengikat nilai tersebut ke variabel `id` agar bisa digunakan dalam kode
yang terkait dengan *arm* tersebut.

<figure class="listing" id="listing-19-29">


```rust
{{#rustdoc_include ../listings/ch19-patterns-and-matching/listing-19-29/src/main.rs:here}}
```


<figcaption>Kode 19-29: Menggunakan <code>@</code> untuk mengikat ke sebuah nilai dalam pola sekaligus mengujinya</figcaption>
</figure>

Contoh ini akan mencetak `Found an id in range: 5`. Dengan menentukan `id @` sebelum
rentang `3..=7`, kita menangkap nilai apa pun yang cocok dengan rentang tersebut ke dalam
variabel bernama `id` sekaligus menguji bahwa nilai tersebut cocok dengan pola rentang.

Pada *arm* kedua, di mana kita hanya menentukan rentang dalam pola, kode yang terkait
dengan *arm* tersebut tidak memiliki variabel yang berisi nilai aktual dari *field*
`id`. Nilai *field* `id` bisa saja 10, 11, atau 12, tetapi kode yang menyertai pola itu
tidak tahu yang mana. Kode pola tidak dapat menggunakan nilai dari *field* `id` karena
kita tidak menyimpan nilai `id` dalam sebuah variabel.

Pada *arm* terakhir, di mana kita menentukan sebuah variabel tanpa rentang, kita memang
memiliki nilai yang tersedia untuk digunakan dalam kode *arm* tersebut di dalam variabel
bernama `id`. Alasannya adalah kita menggunakan sintaks singkatan *field* *struct*. Namun,
kita tidak menerapkan pengujian apa pun pada nilai di *field* `id` pada *arm* ini, seperti
yang kita lakukan pada dua *arm* pertama: Nilai apa pun akan cocok dengan pola ini.

Dengan `@`, kita dapat menguji sebuah nilai dan menyimpannya dalam variabel dalam satu
pola.

## Ringkasan

Pola Rust sangat berguna untuk membedakan berbagai jenis data. Ketika digunakan dalam
ekspresi `match`, Rust memastikan bahwa polamu mencakup setiap nilai yang mungkin, atau
programmu tidak akan dapat dikompilasi. Pola dalam pernyataan `let` dan parameter fungsi
membuat konstruksi tersebut lebih berguna, memungkinkan nilai di-*destructure* menjadi
bagian-bagian yang lebih kecil dan menugaskan bagian-bagian tersebut ke variabel. Kita
dapat membuat pola sederhana maupun kompleks sesuai kebutuhan.

Berikutnya, untuk bab kedua terakhir dari buku ini, kita akan melihat beberapa aspek
lanjutan dari berbagai fitur Rust.
