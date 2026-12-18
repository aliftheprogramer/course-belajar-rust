## Tipe Data Generic

Kita menggunakan generic untuk membuat definisi item seperti signature fungsi
atau struct, yang kemudian bisa dipakai dengan banyak tipe data konkret. Mari
kita lihat dulu cara mendefinisikan fungsi, struct, enum, dan method dengan
generic. Setelah itu, kita akan membahas bagaimana generic memengaruhi performa
kode.

### Dalam Definisi Fungsi

Saat mendefinisikan fungsi yang memakai generic, kita menaruh generic di signature
fungsi, tempat biasanya kita menuliskan tipe data parameter dan nilai kembalian.
Dengan begitu, kode kita menjadi lebih fleksibel dan memberi lebih banyak
kemampuan kepada pemanggil fungsi, sekaligus mencegah duplikasi kode.

Melanjutkan contoh fungsi `largest`, Kode 10-4 menunjukkan dua fungsi yang sama-
sama mencari nilai terbesar dalam sebuah slice. Setelah itu, keduanya akan kita
gabungkan menjadi satu fungsi yang memakai generic.

<figure class="listing" id="listing-10-4">
<span class="file-name">Nama file: src/main.rs</span>


```rust
{{#rustdoc_include ../listings/ch10-generic-types-traits-and-lifetimes/listing-10-04/src/main.rs:here}}
```


<figcaption>Kode 10-4: Dua fungsi yang hanya berbeda pada nama dan tipe dalam signature-nya</figcaption>
</figure>

Fungsi `largest_i32` adalah fungsi yang kita ekstrak pada Kode 10-3 untuk mencari
`i32` terbesar dalam sebuah slice. Fungsi `largest_char` mencari `char` terbesar
dalam sebuah slice. Badan kedua fungsi memiliki kode yang sama, jadi mari kita
hilangkan duplikasi dengan memperkenalkan parameter tipe generic dalam satu fungsi
saja.

Untuk memparameterkan tipe dalam satu fungsi baru, kita perlu memberi nama pada
parameter tipe, sama seperti yang kita lakukan pada parameter nilai fungsi. Kamu
boleh memakai pengenal apa pun sebagai nama parameter tipe. Tetapi kita akan
memakai `T` karena, menurut konvensi, nama parameter tipe di Rust itu pendek,
seringkali hanya satu huruf, dan konvensi penamaan tipe di Rust adalah
UpperCamelCase. Singkatan dari _type_ (tipe), `T` adalah pilihan default bagi
sebagian besar programmer Rust.

Ketika kita memakai parameter di dalam badan fungsi, kita harus mendeklarasikan
nama parameter tersebut di signature agar kompilator tahu arti nama itu. Demikian
pula, ketika kita memakai nama parameter tipe dalam signature fungsi, kita harus
mendeklarasikan nama parameter tipe itu sebelum digunakan. Untuk mendefinisikan
fungsi generic `largest`, kita menaruh deklarasi nama tipe di dalam tanda kurung
sudut, `<>`, di antara nama fungsi dan daftar parameter, seperti ini:

```rust,ignore
fn largest<T>(list: &[T]) -> &T {
```

Kita membaca definisi ini sebagai “Fungsi `largest` bersifat generic terhadap
suatu tipe `T`.” Fungsi ini memiliki satu parameter bernama `list`, yaitu slice
berisi nilai bertipe `T`. Fungsi `largest` akan mengembalikan referensi ke nilai
dengan tipe `T` yang sama.

Kode 10-5 menunjukkan definisi fungsi `largest` gabungan yang memakai tipe data
generic dalam signature-nya. Kode ini juga memperlihatkan cara memanggil fungsi
dengan slice berisi nilai `i32` atau `char`. Perhatikan bahwa kode ini belum bisa
dikompilasi.

<figure class="listing" id="listing-10-5">
<span class="file-name">Nama file: src/main.rs</span>


```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch10-generic-types-traits-and-lifetimes/listing-10-05/src/main.rs}}
```


<figcaption>Kode 10-5: Fungsi <code>largest</code> yang memakai parameter tipe generic; ini belum bisa dikompilasi</figcaption>
</figure>

Jika kita mengompilasi kode ini sekarang, kita akan mendapat error berikut:

```console
{{#include ../listings/ch10-generic-types-traits-and-lifetimes/listing-10-05/output.txt}}
```

Teks bantuan menyebut `std::cmp::PartialOrd`, yang merupakan sebuah trait, dan
kita akan membahas trait di bagian berikutnya. Untuk sekarang, ketahui bahwa error
ini menyatakan bahwa badan `largest` tidak akan berfungsi untuk semua kemungkinan
tipe yang bisa menjadi `T`. Karena kita ingin membandingkan nilai bertipe `T` di
dalam badan fungsi, kita hanya bisa memakai tipe yang nilainya bisa diurutkan.
Untuk mengaktifkan perbandingan, pustaka standar memiliki trait
`std::cmp::PartialOrd` yang bisa kamu implementasikan pada tipe (lihat Lampiran C
untuk penjelasan lebih lanjut tentang trait ini). Untuk memperbaiki Kode 10-5, kita
bisa mengikuti saran dari teks bantuan dan membatasi tipe yang valid untuk `T`
hanya pada tipe yang mengimplementasikan `PartialOrd`. Kode tersebut kemudian akan
bisa dikompilasi, karena pustaka standar mengimplementasikan `PartialOrd` pada
`i32` maupun `char`.

### Dalam Definisi Struct

Kita juga bisa mendefinisikan struct yang memakai parameter tipe generic pada satu
atau lebih field menggunakan sintaks `<>`. Kode 10-6 mendefinisikan struct
`Point<T>` untuk menyimpan nilai koordinat `x` dan `y` dengan tipe apa pun.

<figure class="listing" id="listing-10-6">
<span class="file-name">Nama file: src/main.rs</span>


```rust
{{#rustdoc_include ../listings/ch10-generic-types-traits-and-lifetimes/listing-10-06/src/main.rs}}
```


<figcaption>Kode 10-6: Struct <code>Point&lt;T&gt;</code> yang menyimpan nilai <code>x</code> dan <code>y</code> bertipe <code>T</code></figcaption>
</figure>

Sintaks untuk memakai generic dalam definisi struct mirip dengan yang dipakai pada
definisi fungsi. Pertama, kita mendeklarasikan nama parameter tipe di dalam tanda
kurung sudut tepat setelah nama struct. Lalu, kita memakai tipe generic tersebut
dalam definisi struct di tempat yang seharusnya kita tulis tipe konkret.

Perhatikan bahwa karena kita hanya memakai satu tipe generic untuk mendefinisikan
`Point<T>`, definisi ini menyatakan bahwa struct `Point<T>` bersifat generic
terhadap suatu tipe `T`, dan field `x` serta `y` _keduanya_ bertipe sama, apa pun
tipe itu. Jika kita membuat instans `Point<T>` yang nilainya bertipe berbeda,
seperti pada Kode 10-7, kode kita tidak akan bisa dikompilasi.

<figure class="listing" id="listing-10-7">
<span class="file-name">Nama file: src/main.rs</span>


```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch10-generic-types-traits-and-lifetimes/listing-10-07/src/main.rs}}
```


<figcaption>Kode 10-7: Field <code>x</code> dan <code>y</code> harus bertipe sama karena keduanya memakai tipe generic data yang sama, yaitu <code>T</code>.</figcaption>
</figure>

Dalam contoh ini, ketika kita memberikan nilai integer `5` ke `x`, kita memberi
tahu kompilator bahwa tipe generic `T` akan menjadi integer untuk instans
`Point<T>` ini. Kemudian, ketika kita menetapkan `4.0` ke `y`, yang sudah kita
definisikan memiliki tipe sama dengan `x`, kita akan mendapat error
ketidakcocokan tipe seperti ini:

```console
{{#include ../listings/ch10-generic-types-traits-and-lifetimes/listing-10-07/output.txt}}
```

Untuk mendefinisikan struct `Point` di mana `x` dan `y` sama-sama generic tetapi
bisa memiliki tipe berbeda, kita bisa memakai beberapa parameter tipe generic.
Misalnya, pada Kode 10-8, kita mengubah definisi `Point` agar generic terhadap
tipe `T` dan `U`, dengan `x` bertipe `T` dan `y` bertipe `U`.

<figure class="listing" id="listing-10-8">
<span class="file-name">Nama file: src/main.rs</span>


```rust
{{#rustdoc_include ../listings/ch10-generic-types-traits-and-lifetimes/listing-10-08/src/main.rs}}
```


<figcaption>Kode 10-8: <code>Point&lt;T, U&gt;</code> yang generic terhadap dua tipe sehingga <code>x</code> dan <code>y</code> bisa berupa nilai dengan tipe berbeda</figcaption>
</figure>

Sekarang semua instans `Point` yang ditampilkan diperbolehkan! Kamu boleh memakai
berapa pun parameter tipe generic dalam sebuah definisi, tetapi jika memakai lebih
dari beberapa, kode akan sulit dibaca. Jika kamu merasa membutuhkan banyak tipe
generic dalam kode, itu bisa menjadi tanda bahwa kode perlu dipecah menjadi bagian
yang lebih kecil.

### Dalam Definisi Enum

Seperti pada struct, kita juga bisa mendefinisikan enum yang menyimpan tipe data
generic dalam variannya. Mari kita lihat lagi enum `Option<T>` yang disediakan
pustaka standar, yang sudah kita pakai di Bab 6:

```rust
enum Option<T> {
    Some(T),
    None,
}
```

Definisi ini sekarang seharusnya lebih masuk akal bagimu. Seperti yang kamu lihat,
enum `Option<T>` bersifat generic terhadap tipe `T` dan memiliki dua varian:
`Some`, yang menyimpan satu nilai bertipe `T`, dan varian `None` yang tidak
menyimpan nilai apa pun. Dengan memakai enum `Option<T>`, kita bisa menyatakan
konsep abstrak tentang nilai opsional, dan karena `Option<T>` bersifat generic,
kita bisa memakai abstraksi ini apa pun tipe dari nilai opsional tersebut.

Enum juga bisa memakai beberapa tipe generic. Definisi enum `Result` yang kita
pakai di Bab 9 adalah salah satu contohnya:

```rust
enum Result<T, E> {
    Ok(T),
    Err(E),
}
```

Enum `Result` bersifat generic terhadap dua tipe, `T` dan `E`, dan memiliki dua
varian: `Ok`, yang menyimpan nilai bertipe `T`, dan `Err`, yang menyimpan nilai
bertipe `E`. Definisi ini memudahkan kita memakai enum `Result` di mana pun ada
operasi yang mungkin berhasil (mengembalikan nilai bertipe `T`) atau gagal
(mengembalikan error bertipe `E`). Faktanya, inilah yang kita pakai untuk membuka
file pada Kode 9-3, di mana `T` diisi dengan tipe `std::fs::File` ketika file
berhasil dibuka dan `E` diisi dengan tipe `std::io::Error` ketika ada masalah saat
membukanya.

Ketika kamu menemukan situasi di kode dengan beberapa definisi struct atau enum
yang hanya berbeda pada tipe nilai yang mereka simpan, kamu bisa menghindari
duplikasi dengan memakai tipe generic.

### Dalam Definisi Method

Kita bisa mengimplementasikan method pada struct dan enum (seperti yang kita
lakukan di Bab 5) dan memakai tipe generic juga dalam definisinya. Kode 10-9
menunjukkan struct `Point<T>` yang kita definisikan pada Kode 10-6 dengan sebuah
method bernama `x` yang diimplementasikan padanya.

<figure class="listing" id="listing-10-9">
<span class="file-name">Nama file: src/main.rs</span>


```rust
{{#rustdoc_include ../listings/ch10-generic-types-traits-and-lifetimes/listing-10-09/src/main.rs}}
```


<figcaption>Kode 10-9: Mengimplementasikan method bernama <code>x</code> pada struct <code>Point&lt;T&gt;</code> yang mengembalikan referensi ke field <code>x</code> bertipe <code>T</code></figcaption>
</figure>

Di sini, kita mendefinisikan method bernama `x` pada `Point<T>` yang mengembalikan
referensi ke data dalam field `x`.

Perhatikan bahwa kita harus mendeklarasikan `T` tepat setelah `impl` agar kita
bisa memakai `T` untuk menyatakan bahwa kita sedang mengimplementasikan method
pada tipe `Point<T>`. Dengan mendeklarasikan `T` sebagai tipe generic setelah
`impl`, Rust bisa mengenali bahwa tipe di dalam tanda kurung sudut pada `Point`
adalah tipe generic, bukan tipe konkret. Kita bisa saja memilih nama lain untuk
parameter generic ini dibanding parameter generic yang dideklarasikan pada definisi
struct, tetapi memakai nama yang sama sudah menjadi konvensi. Jika kamu menulis
method di dalam `impl` yang mendeklarasikan tipe generic, method tersebut akan
didefinisikan pada setiap instans tipe itu, apa pun tipe konkret yang nantinya
menggantikan tipe generic.

Kita juga bisa menentukan batasan (constraint) pada tipe generic ketika
mendefinisikan method pada tipe tersebut. Misalnya, kita bisa mengimplementasikan
method hanya pada instans `Point<f32>` alih-alih pada instans `Point<T>` dengan
tipe generic apa pun. Pada Kode 10-10, kita memakai tipe konkret `f32`, yang
artinya kita tidak mendeklarasikan tipe apa pun setelah `impl`.

<figure class="listing" id="listing-10-10">
<span class="file-name">Nama file: src/main.rs</span>


```rust
{{#rustdoc_include ../listings/ch10-generic-types-traits-and-lifetimes/listing-10-10/src/main.rs:here}}
```


<figcaption>Kode 10-10: Blok <code>impl</code> yang hanya berlaku untuk struct dengan tipe konkret tertentu untuk parameter tipe generic <code>T</code></figcaption>
</figure>

Kode ini berarti tipe `Point<f32>` akan memiliki method `distance_from_origin`;
instans `Point<T>` lain di mana `T` bukan bertipe `f32` tidak akan memiliki method
ini. Method ini mengukur seberapa jauh titik kita dari titik dengan koordinat
(0.0, 0.0) dan memakai operasi matematika yang hanya tersedia untuk tipe bilangan
floating-point.

Parameter tipe generic dalam definisi struct tidak selalu sama dengan yang dipakai
dalam signature method pada struct yang sama. Kode 10-11 memakai tipe generic `X1`
dan `Y1` untuk struct `Point`, serta `X2` dan `Y2` untuk signature method `mixup`,
agar contohnya lebih jelas. Method ini membuat instans `Point` baru dengan nilai `x`
dari `Point` `self` (bertipe `X1`) dan nilai `y` dari `Point` yang diteruskan
sebagai argumen (bertipe `Y2`).

<figure class="listing" id="listing-10-11">
<span class="file-name">Nama file: src/main.rs</span>


```rust
{{#rustdoc_include ../listings/ch10-generic-types-traits-and-lifetimes/listing-10-11/src/main.rs}}
```


<figcaption>Kode 10-11: Method yang memakai tipe generic berbeda dari definisi struct-nya</figcaption>
</figure>

Di `main`, kita mendefinisikan `Point` yang memiliki `i32` untuk `x` (dengan nilai
`5`) dan `f64` untuk `y` (dengan nilai `10.4`). Variabel `p2` adalah struct `Point`
yang memiliki string slice untuk `x` (dengan nilai `"Hello"`) dan `char` untuk `y`
(dengan nilai `c`). Memanggil `mixup` pada `p1` dengan argumen `p2` menghasilkan
`p3`, yang akan memiliki `i32` untuk `x` karena `x` berasal dari `p1`. Variabel
`p3` akan memiliki `char` untuk `y` karena `y` berasal dari `p2`. Pemanggilan
makro `println!` akan mencetak `p3.x = 5, p3.y = c`.

Tujuan contoh ini adalah untuk menunjukkan situasi di mana sebagian parameter
generic dideklarasikan dengan `impl` dan sebagian lain dideklarasikan pada definisi
method. Di sini, parameter generic `X1` dan `Y1` dideklarasikan setelah `impl`
karena keduanya berkaitan dengan definisi struct. Parameter generic `X2` dan `Y2`
dideklarasikan setelah `fn mixup` karena keduanya hanya relevan untuk method
tersebut.

### Performa Kode yang Memakai Generic

Kamu mungkin bertanya-tanya apakah ada biaya runtime ketika memakai parameter tipe
generic. Kabar baiknya, memakai tipe generic tidak akan membuat programmu berjalan
lebih lambat dibanding jika memakai tipe konkret.

Rust mencapai ini dengan melakukan _monomorfisasi_ kode yang memakai generic pada
waktu kompilasi. _Monomorfisasi_ adalah proses mengubah kode generic menjadi kode
spesifik dengan mengisi tipe konkret yang dipakai saat kompilasi. Dalam proses ini,
kompilator melakukan kebalikan dari langkah yang kita gunakan untuk membuat fungsi
generic pada Kode 10-5: kompilator melihat semua tempat di mana kode generic
dipanggil dan menghasilkan kode untuk tipe konkret yang dipakai saat kode generic
itu dipanggil.

Mari kita lihat cara kerjanya dengan memakai enum generic `Option<T>` dari
pustaka standar:

```rust
let integer = Some(5);
let float = Some(5.0);
```

Ketika Rust mengompilasi kode ini, ia melakukan monomorfisasi. Selama proses
tersebut, kompilator membaca nilai-nilai yang dipakai dalam instans `Option<T>` dan
mengidentifikasi dua jenis `Option<T>`: satu untuk `i32` dan yang lain untuk `f64`.
Oleh karena itu, kompilator memperluas definisi generic `Option<T>` menjadi dua
definisi yang dispesialisasi untuk `i32` dan `f64`, sehingga definisi generic
digantikan dengan definisi spesifik tersebut.

Versi kode hasil monomorfisasi kira-kira terlihat seperti berikut (kompilator
memakai nama yang berbeda dari yang kita gunakan di sini untuk ilustrasi):

<figure class="listing">
<span class="file-name">Nama file: src/main.rs</span>


```rust
enum Option_i32 {
    Some(i32),
    None,
}

enum Option_f64 {
    Some(f64),
    None,
}

fn main() {
    let integer = Option_i32::Some(5);
    let float = Option_f64::Some(5.0);
}
```


</figure>

`Option<T>` generic digantikan dengan definisi spesifik yang dibuat oleh
kompilator. Karena Rust mengompilasi kode generic menjadi kode yang menyatakan
tipe di setiap instans, kita tidak membayar biaya runtime untuk memakai generic.
Ketika kode dijalankan, kode tersebut berjalan persis seperti jika kita
menduplikasi setiap definisi dengan tangan. Proses monomorfisasi membuat generic
Rust sangat efisien saat runtime.
