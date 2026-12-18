<!-- Judul lama. Jangan dihapus atau tautan bisa rusak. -->

<a id="traits-defining-shared-behavior"></a>

## Mendefinisikan Perilaku Bersama dengan Trait

Sebuah _trait_ mendefinisikan fungsionalitas yang dimiliki sebuah tipe tertentu
dan yang bisa dibagikan dengan tipe lain. Kita bisa memakai trait untuk
mendefinisikan perilaku bersama secara abstrak. Kita bisa memakai _trait bound_
untuk menyatakan bahwa sebuah tipe generic bisa berupa tipe apa pun yang memiliki
perilaku tertentu.

> Catatan: Trait mirip dengan fitur yang sering disebut _interface_ di bahasa
> lain, meskipun ada beberapa perbedaan.

### Mendefinisikan Trait

Perilaku sebuah tipe terdiri dari method-method yang bisa kita panggil pada tipe
tersebut. Tipe-tipe yang berbeda memiliki perilaku yang sama jika kita bisa
memanggil method yang sama pada semua tipe tersebut. Definisi trait adalah cara
untuk mengelompokkan signature method bersama-sama untuk mendefinisikan sekumpulan
perilaku yang diperlukan untuk mencapai suatu tujuan.

Misalnya, kita punya beberapa struct yang menyimpan berbagai jenis dan jumlah
teks: struct `NewsArticle` yang menyimpan berita yang dikirim dari lokasi tertentu,
dan `SocialPost` yang bisa memiliki paling banyak 280 karakter beserta metadata
yang menunjukkan apakah itu postingan baru, repost, atau balasan atas postingan
lain.

Kita ingin membuat crate pustaka agregator media bernama `aggregator` yang bisa
menampilkan ringkasan data yang mungkin disimpan dalam instans `NewsArticle` atau
`SocialPost`. Untuk itu, kita membutuhkan ringkasan dari setiap tipe, dan kita
akan meminta ringkasan tersebut dengan memanggil method `summarize` pada sebuah
instans. Kode 10-12 menunjukkan definisi trait publik `Summary` yang menyatakan
perilaku ini.

<figure class="listing" id="listing-10-12">
<span class="file-name">Nama file: src/lib.rs</span>


```rust,noplayground
{{#rustdoc_include ../listings/ch10-generic-types-traits-and-lifetimes/listing-10-12/src/lib.rs}}
```


<figcaption>Kode 10-12: Trait <code>Summary</code> yang terdiri dari perilaku yang disediakan oleh method <code>summarize</code></figcaption>
</figure>

Di sini, kita mendeklarasikan trait menggunakan kata kunci `trait`, lalu nama
trait-nya, yaitu `Summary` dalam kasus ini. Kita juga mendeklarasikan trait sebagai
`pub` agar crate yang bergantung pada crate ini juga bisa memakai trait ini, seperti
yang akan kita lihat di beberapa contoh berikutnya. Di dalam kurung kurawal, kita
mendeklarasikan signature method yang menjelaskan perilaku tipe-tipe yang
mengimplementasikan trait ini, yang dalam kasus ini adalah `fn summarize(&self) -> String`.

Setelah signature method, alih-alih memberikan implementasi di dalam kurung kurawal,
kita menggunakan titik koma. Setiap tipe yang mengimplementasikan trait ini harus
menyediakan perilaku khasnya sendiri untuk badan method tersebut. Kompilator akan
memastikan bahwa setiap tipe yang memiliki trait `Summary` akan memiliki method
`summarize` yang didefinisikan persis dengan signature ini.

Sebuah trait bisa memiliki beberapa method di dalam badannya: signature method
dituliskan satu per baris, dan setiap baris diakhiri dengan titik koma.

### Mengimplementasikan Trait pada Sebuah Tipe

Sekarang kita sudah mendefinisikan signature yang diinginkan untuk method-method
trait `Summary`, kita bisa mengimplementasikannya pada tipe-tipe di agregator media
kita. Kode 10-13 menunjukkan implementasi trait `Summary` pada struct `NewsArticle`
yang menggunakan judul, penulis, dan lokasi untuk membuat nilai kembalian dari
`summarize`. Untuk struct `SocialPost`, kita mendefinisikan `summarize` sebagai nama
pengguna diikuti dengan seluruh teks postingan, dengan asumsi bahwa isi postingan
sudah dibatasi hingga 280 karakter.

<figure class="listing" id="listing-10-13">
<span class="file-name">Nama file: src/lib.rs</span>


```rust,noplayground
{{#rustdoc_include ../listings/ch10-generic-types-traits-and-lifetimes/listing-10-13/src/lib.rs:here}}
```


<figcaption>Kode 10-13: Mengimplementasikan trait <code>Summary</code> pada tipe <code>NewsArticle</code> dan <code>SocialPost</code></figcaption>
</figure>

Mengimplementasikan trait pada sebuah tipe mirip dengan mengimplementasikan method
biasa. Perbedaannya adalah setelah `impl`, kita menaruh nama trait yang ingin
diimplementasikan, lalu memakai kata kunci `for`, dan kemudian menyebutkan nama tipe
tempat trait tersebut akan diimplementasikan. Di dalam blok `impl`, kita menaruh
signature method yang telah didefinisikan oleh trait. Alih-alih menambahkan titik
koma setelah setiap signature, kita memakai kurung kurawal dan mengisi badan method
dengan perilaku spesifik yang kita inginkan dari method trait untuk tipe tertentu.

Sekarang setelah pustaka mengimplementasikan trait `Summary` pada `NewsArticle` dan
`SocialPost`, pengguna crate bisa memanggil method trait pada instans `NewsArticle`
dan `SocialPost` dengan cara yang sama seperti memanggil method biasa. Satu-satunya
perbedaan adalah pengguna harus membawa trait ke dalam scope bersama dengan
tipe-tipenya. Berikut contoh bagaimana sebuah binary crate bisa memakai pustaka
crate `aggregator` kita:

```rust,ignore
{{#rustdoc_include ../listings/ch10-generic-types-traits-and-lifetimes/no-listing-01-calling-trait-method/src/main.rs}}
```

Kode ini mencetak `1 new post: horse_ebooks: of course, as you probably already
know, people`.

Crate lain yang bergantung pada crate `aggregator` juga bisa membawa trait
`Summary` ke dalam scope untuk mengimplementasikan `Summary` pada tipe mereka
sendiri. Satu batasan yang perlu diperhatikan adalah kita hanya bisa
mengimplementasikan sebuah trait pada sebuah tipe jika trait atau tipe tersebut,
atau keduanya, bersifat lokal terhadap crate kita. Misalnya, kita bisa
mengimplementasikan trait pustaka standar seperti `Display` pada tipe kustom
seperti `SocialPost` sebagai bagian dari fungsionalitas crate `aggregator` kita,
karena tipe `SocialPost` bersifat lokal terhadap crate `aggregator` kita. Kita juga
bisa mengimplementasikan `Summary` pada `Vec<T>` dalam crate `aggregator` kita,
karena trait `Summary` bersifat lokal terhadap crate `aggregator` kita.

Tetapi kita tidak bisa mengimplementasikan trait eksternal pada tipe eksternal.
Misalnya, kita tidak bisa mengimplementasikan trait `Display` pada `Vec<T>` di dalam
crate `aggregator` kita, karena `Display` dan `Vec<T>` sama-sama didefinisikan di
pustaka standar dan tidak bersifat lokal terhadap crate `aggregator` kita. Batasan
ini merupakan bagian dari properti yang disebut _koherensi_, dan lebih spesifiknya
disebut _orphan rule_ (aturan yatim), dinamai demikian karena tipe induknya tidak
ada. Aturan ini memastikan bahwa kode orang lain tidak dapat merusak kodemu dan
sebaliknya. Tanpa aturan ini, dua crate bisa saja mengimplementasikan trait yang
sama untuk tipe yang sama, dan Rust tidak akan tahu implementasi mana yang harus
dipakai.

<!-- Judul lama. Jangan dihapus atau tautan bisa rusak. -->

<a id="default-implementations"></a>

### Menggunakan Implementasi Default

Kadang berguna untuk memiliki perilaku default untuk beberapa atau semua method
dalam sebuah trait, alih-alih mewajibkan implementasi untuk semua method pada setiap
tipe. Dengan begitu, ketika kita mengimplementasikan trait pada tipe tertentu, kita
bisa mempertahankan atau menimpa perilaku default setiap method.

Pada Kode 10-14, kita menentukan string default untuk method `summarize` dari trait
`Summary`, alih-alih hanya mendefinisikan signature method seperti yang kita lakukan
pada Kode 10-12.

<figure class="listing" id="listing-10-14">
<span class="file-name">Nama file: src/lib.rs</span>


```rust,noplayground
{{#rustdoc_include ../listings/ch10-generic-types-traits-and-lifetimes/listing-10-14/src/lib.rs:here}}
```


<figcaption>Kode 10-14: Mendefinisikan trait <code>Summary</code> dengan implementasi default untuk method <code>summarize</code></figcaption>
</figure>

Untuk memakai implementasi default guna merangkum instans `NewsArticle`, kita
menyatakan blok `impl` kosong dengan `impl Summary for NewsArticle {}`.

Meskipun kita tidak lagi mendefinisikan method `summarize` secara langsung pada
`NewsArticle`, kita sudah menyediakan implementasi default dan menyatakan bahwa
`NewsArticle` mengimplementasikan trait `Summary`. Akibatnya, kita tetap bisa
memanggil method `summarize` pada instans `NewsArticle`, seperti ini:

```rust,ignore
{{#rustdoc_include ../listings/ch10-generic-types-traits-and-lifetimes/no-listing-02-calling-default-impl/src/main.rs:here}}
```

Kode ini mencetak `New article available! (Read more...)`.

Membuat implementasi default tidak mengharuskan kita mengubah apa pun pada
implementasi `Summary` untuk `SocialPost` di Kode 10-13. Alasannya, sintaks untuk
menimpa implementasi default sama dengan sintaks untuk mengimplementasikan method
trait yang tidak memiliki implementasi default.

Implementasi default bisa memanggil method lain dalam trait yang sama, meskipun
method-method lain itu tidak memiliki implementasi default. Dengan cara ini, sebuah
trait bisa menyediakan banyak fungsionalitas yang berguna dan hanya membutuhkan
implementor untuk menentukan sebagian kecil saja. Misalnya, kita bisa
mendefinisikan trait `Summary` dengan method `summarize_author` yang implementasinya
wajib, lalu mendefinisikan method `summarize` yang memiliki implementasi default
dan memanggil method `summarize_author`:

```rust,noplayground
{{#rustdoc_include ../listings/ch10-generic-types-traits-and-lifetimes/no-listing-03-default-impl-calls-other-methods/src/lib.rs:here}}
```

Untuk memakai versi `Summary` ini, kita hanya perlu mendefinisikan `summarize_author`
ketika kita mengimplementasikan trait pada sebuah tipe:

```rust,ignore
{{#rustdoc_include ../listings/ch10-generic-types-traits-and-lifetimes/no-listing-03-default-impl-calls-other-methods/src/lib.rs:impl}}
```

Setelah kita mendefinisikan `summarize_author`, kita bisa memanggil `summarize` pada
instans struct `SocialPost`, dan implementasi default `summarize` akan memanggil
definisi `summarize_author` yang sudah kita berikan. Karena kita sudah
mengimplementasikan `summarize_author`, trait `Summary` memberi kita perilaku method
`summarize` tanpa kita harus menulis kode tambahan. Berikut tampilannya:

```rust,ignore
{{#rustdoc_include ../listings/ch10-generic-types-traits-and-lifetimes/no-listing-03-default-impl-calls-other-methods/src/main.rs:here}}
```

Kode ini mencetak `1 new post: (Read more from @horse_ebooks...)`.

Perlu dicatat bahwa tidak mungkin memanggil implementasi default dari implementasi
method yang sama yang menimpanya.

<!-- Judul lama. Jangan dihapus atau tautan bisa rusak. -->

<a id="traits-as-parameters"></a>

### Menggunakan Trait sebagai Parameter

Sekarang setelah kamu tahu cara mendefinisikan dan mengimplementasikan trait, kita
bisa mengeksplorasi cara memakai trait untuk mendefinisikan fungsi yang menerima
banyak tipe berbeda. Kita akan memakai trait `Summary` yang sudah kita
implementasikan pada tipe `NewsArticle` dan `SocialPost` di Kode 10-13 untuk
mendefinisikan fungsi `notify` yang memanggil method `summarize` pada parameter
`item`-nya, yaitu sebuah tipe yang mengimplementasikan trait `Summary`. Untuk itu,
kita memakai sintaks `impl Trait`, seperti ini:

```rust,ignore
{{#rustdoc_include ../listings/ch10-generic-types-traits-and-lifetimes/no-listing-04-traits-as-parameters/src/lib.rs:here}}
```

Alih-alih tipe konkret untuk parameter `item`, kita menulis kata kunci `impl` diikuti
nama trait. Parameter ini menerima tipe apa pun yang mengimplementasikan trait
yang ditentukan. Di dalam badan `notify`, kita bisa memanggil method apa pun pada
`item` yang berasal dari trait `Summary`, seperti `summarize`. Kita bisa memanggil
`notify` dan memberikan instans `NewsArticle` atau `SocialPost` apa pun. Kode yang
memanggil fungsi dengan tipe lain, seperti `String` atau `i32`, tidak akan bisa
dikompilasi, karena tipe-tipe tersebut tidak mengimplementasikan `Summary`.

<!-- Judul lama. Jangan dihapus atau tautan bisa rusak. -->

<a id="fixing-the-largest-function-with-trait-bounds"></a>

#### Sintaks Trait Bound

Sintaks `impl Trait` bekerja untuk kasus yang sederhana, tetapi sebenarnya merupakan
gula sintaksis (_syntax sugar_) untuk bentuk yang lebih panjang yang dikenal sebagai
_trait bound_; bentuknya seperti ini:

```rust,ignore
pub fn notify<T: Summary>(item: &T) {
    println!("Breaking news! {}", item.summarize());
}
```

Bentuk yang lebih panjang ini setara dengan contoh pada bagian sebelumnya, tetapi
lebih bertele-tele. Kita menaruh trait bound bersama deklarasi parameter tipe generic
setelah tanda titik dua dan di dalam tanda kurung sudut.

Sintaks `impl Trait` praktis dan membuat kode lebih ringkas dalam kasus sederhana,
sedangkan sintaks trait bound yang lengkap bisa mengekspresikan kompleksitas lebih
pada kasus lain. Misalnya, kita bisa memiliki dua parameter yang mengimplementasikan
`Summary`. Melakukannya dengan sintaks `impl Trait` terlihat seperti ini:

```rust,ignore
pub fn notify(item1: &impl Summary, item2: &impl Summary) {
```

Memakai `impl Trait` sesuai jika kita ingin fungsi ini mengizinkan `item1` dan
`item2` memiliki tipe yang berbeda (selama kedua tipe mengimplementasikan `Summary`).
Namun, jika kita ingin memaksa kedua parameter memiliki tipe yang sama, kita harus
memakai trait bound, seperti ini:

```rust,ignore
pub fn notify<T: Summary>(item1: &T, item2: &T) {
```

Tipe generic `T` yang ditentukan sebagai tipe parameter `item1` dan `item2`
membatasi fungsi sedemikian rupa sehingga tipe konkret dari nilai yang diberikan
sebagai argumen untuk `item1` dan `item2` harus sama.

<!-- Judul lama. Jangan dihapus atau tautan bisa rusak. -->

<a id="specifying-multiple-trait-bounds-with-the--syntax"></a>

#### Beberapa Trait Bound dengan Sintaks `+`

Kita juga bisa menentukan lebih dari satu trait bound. Misalnya, kita ingin `notify`
memakai format tampilan (display) serta `summarize` pada `item`: kita menyatakan
dalam definisi `notify` bahwa `item` harus mengimplementasikan `Display` dan
`Summary` sekaligus. Kita bisa melakukannya dengan sintaks `+`:

```rust,ignore
pub fn notify(item: &(impl Summary + Display)) {
```

Sintaks `+` juga valid dengan trait bound pada tipe generic:

```rust,ignore
pub fn notify<T: Summary + Display>(item: &T) {
```

Dengan dua trait bound yang sudah ditentukan, badan `notify` bisa memanggil
`summarize` dan memakai `{}` untuk memformat `item`.

#### Trait Bound yang Lebih Jelas dengan Klausa `where`

Menggunakan terlalu banyak trait bound memiliki kekurangannya. Setiap generic memiliki
trait bound sendiri, sehingga fungsi dengan beberapa parameter tipe generic dapat
berisi banyak informasi trait bound di antara nama fungsi dan daftar parameternya,
sehingga signature fungsi sulit dibaca. Karena itu, Rust memiliki sintaks alternatif
untuk menentukan trait bound di dalam klausa `where` setelah signature fungsi.
Jadi, alih-alih menulis seperti ini:

```rust,ignore
fn some_function<T: Display + Clone, U: Clone + Debug>(t: &T, u: &U) -> i32 {
```

kita bisa memakai klausa `where`, seperti ini:

```rust,ignore
{{#rustdoc_include ../listings/ch10-generic-types-traits-and-lifetimes/no-listing-07-where-clause/src/lib.rs:here}}
```

Signature fungsi ini menjadi lebih rapi: nama fungsi, daftar parameter, dan tipe
kembalian berdekatan, mirip dengan fungsi yang tidak memiliki banyak trait bound.

### Mengembalikan Tipe yang Mengimplementasikan Trait

Kita juga bisa memakai sintaks `impl Trait` di posisi nilai kembalian untuk
mengembalikan nilai dengan tipe apa pun yang mengimplementasikan sebuah trait,
seperti yang ditunjukkan di sini:

```rust,ignore
{{#rustdoc_include ../listings/ch10-generic-types-traits-and-lifetimes/no-listing-05-returning-impl-trait/src/lib.rs:here}}
```

Dengan memakai `impl Summary` sebagai tipe kembalian, kita menyatakan bahwa fungsi
`returns_summarizable` mengembalikan suatu tipe yang mengimplementasikan trait
`Summary` tanpa menyebutkan nama tipe konkretnya. Dalam kasus ini,
`returns_summarizable` mengembalikan `SocialPost`, tetapi kode yang memanggil fungsi
ini tidak perlu tahu hal itu.

Kemampuan untuk menentukan tipe kembalian hanya berdasarkan trait yang
diimplementasikannya sangat berguna dalam konteks closure dan iterator, yang akan
kita bahas di Bab 13. Closure dan iterator menghasilkan tipe yang hanya diketahui
oleh kompilator, atau tipe yang sangat panjang untuk dituliskan. Sintaks `impl Trait`
memungkinkanmu menyatakan secara ringkas bahwa sebuah fungsi mengembalikan suatu
tipe yang mengimplementasikan trait `Iterator`, tanpa perlu menuliskan tipe yang
sangat panjang itu.

Namun, kamu hanya bisa memakai `impl Trait` jika kamu mengembalikan satu tipe saja.
Misalnya, kode ini yang mengembalikan salah satu dari `NewsArticle` atau `SocialPost`
dengan tipe kembalian yang ditentukan sebagai `impl Summary` tidak akan berfungsi:

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch10-generic-types-traits-and-lifetimes/no-listing-06-impl-trait-returns-one-type/src/lib.rs:here}}
```

Mengembalikan salah satu dari `NewsArticle` atau `SocialPost` tidak diizinkan karena
adanya batasan tentang bagaimana sintaks `impl Trait` diimplementasikan di
kompilator. Kita akan membahas cara menulis fungsi dengan perilaku seperti ini di
bagian [“Menggunakan Trait Object untuk Mengabstraksi Perilaku
Bersama”][trait-objects]<!-- ignore --> pada Bab 18.

### Menggunakan Trait Bound untuk Mengimplementasikan Method secara Kondisional

Dengan memakai trait bound pada blok `impl` yang menggunakan parameter tipe generic,
kita bisa mengimplementasikan method secara kondisional untuk tipe yang
mengimplementasikan trait yang ditentukan. Misalnya, tipe `Pair<T>` pada Kode 10-15
selalu mengimplementasikan fungsi `new` untuk mengembalikan instans `Pair<T>` baru
(ingat dari bagian [“Sintaks Method”][methods]<!-- ignore --> di Bab 5 bahwa `Self`
adalah alias tipe untuk tipe blok `impl`, yang dalam kasus ini adalah `Pair<T>`).
Tetapi di blok `impl` berikutnya, `Pair<T>` hanya mengimplementasikan method
`cmp_display` jika tipe di dalamnya, `T`, mengimplementasikan trait `PartialOrd` yang
memungkinkan perbandingan _dan_ trait `Display` yang memungkinkan pencetakan.

<figure class="listing" id="listing-10-15">
<span class="file-name">Nama file: src/lib.rs</span>


```rust,noplayground
{{#rustdoc_include ../listings/ch10-generic-types-traits-and-lifetimes/listing-10-15/src/lib.rs}}
```


<figcaption>Kode 10-15: Mengimplementasikan method secara kondisional pada tipe generic bergantung pada trait bound</figcaption>
</figure>

Kita juga bisa mengimplementasikan sebuah trait secara kondisional untuk tipe apa pun
yang mengimplementasikan trait lain. Implementasi sebuah trait pada tipe mana pun yang
memenuhi trait bound disebut _blanket implementation_ dan banyak dipakai di pustaka
standar Rust. Misalnya, pustaka standar mengimplementasikan trait `ToString` pada tipe
apa pun yang mengimplementasikan trait `Display`. Blok `impl` di pustaka standar
terlihat mirip dengan kode ini:

```rust,ignore
impl<T: Display> ToString for T {
    // --snip--
}
```

Karena pustaka standar memiliki blanket implementation ini, kita bisa memanggil method
`to_string` yang didefinisikan oleh trait `ToString` pada tipe apa pun yang
mengimplementasikan trait `Display`. Misalnya, kita bisa mengubah integer menjadi nilai
`String` yang sesuai seperti ini karena integer mengimplementasikan `Display`:

```rust
let s = 3.to_string();
```

Blanket implementation muncul di dokumentasi trait pada bagian “Implementors”.

Trait dan trait bound memungkinkan kita menulis kode yang memakai parameter tipe
generic untuk mengurangi duplikasi, sekaligus memberi tahu kompilator bahwa kita
menginginkan tipe generic tersebut memiliki perilaku tertentu. Kompilator kemudian
bisa memakai informasi trait bound itu untuk memeriksa bahwa semua tipe konkret yang
dipakai dengan kode kita menyediakan perilaku yang benar. Dalam bahasa dengan tipe
dinamis, kita akan mendapat error saat runtime jika memanggil method pada tipe yang
tidak mendefinisikan method tersebut. Tetapi Rust memindahkan error ini ke waktu
kompilasi sehingga kita dipaksa memperbaiki masalah sebelum kode bahkan bisa
dijalankan. Selain itu, kita tidak perlu menulis kode yang memeriksa perilaku saat
runtime, karena kita sudah memeriksanya pada waktu kompilasi. Hal ini meningkatkan
performa tanpa harus mengorbankan fleksibilitas generic.

[trait-objects]: ch18-02-trait-objects.html#using-trait-objects-to-abstract-over-shared-behavior
[methods]: ch05-03-method-syntax.html#method-syntax
