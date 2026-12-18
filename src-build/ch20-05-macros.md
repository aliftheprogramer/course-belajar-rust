## Makro

Kita sudah menggunakan makro seperti `println!` di sepanjang buku ini, tetapi kita
belum membahas secara menyeluruh apa itu makro dan bagaimana cara kerjanya. Istilah
_makro_ merujuk pada sekumpulan fitur di Rust: makro deklaratif dengan `macro_rules!`
dan tiga jenis makro prosedural:

- Makro `#[derive]` kustom yang menentukan kode yang ditambahkan dengan atribut
  `derive` pada *struct* dan *enum*
- Makro seperti atribut yang mendefinisikan atribut kustom yang bisa digunakan pada
  item apa pun
- Makro seperti fungsi yang terlihat seperti pemanggilan fungsi tetapi beroperasi pada
  token yang ditentukan sebagai argumennya

Kita akan membahas masing-masing secara bergantian, tetapi pertama-tama, mari kita
lihat mengapa kita memerlukan makro ketika kita sudah memiliki fungsi.

### Perbedaan antara Makro dan Fungsi

Pada dasarnya, makro adalah cara menulis kode yang menulis kode lain, yang dikenal
sebagai _metaprogramming_. Di Lampiran C, kita membahas atribut `derive`, yang
menghasilkan implementasi berbagai trait untukmu. Kita juga sudah menggunakan makro
`println!` dan `vec!` di sepanjang buku ini. Semua makro ini _diekspansi_ untuk
menghasilkan lebih banyak kode daripada kode yang kamu tulis secara manual.

*Metaprogramming* berguna untuk mengurangi jumlah kode yang harus kamu tulis dan
pelihara, yang juga merupakan salah satu peran fungsi. Namun, makro memiliki beberapa
kemampuan tambahan yang tidak dimiliki fungsi.

Tanda tangan fungsi harus mendeklarasikan jumlah dan tipe parameter yang dimiliki
fungsi tersebut. Makro, di sisi lain, dapat menerima jumlah parameter yang bervariasi:
Kita bisa memanggil `println!("hello")` dengan satu argumen atau
`println!("hello {}", name)` dengan dua argumen. Selain itu, makro diekspansi sebelum
kompilator menafsirkan makna kode, sehingga makro, misalnya, dapat mengimplementasikan
trait pada tipe tertentu. Fungsi tidak bisa melakukan hal itu, karena fungsi dipanggil
saat runtime sedangkan trait harus diimplementasikan saat kompilasi.

Kekurangan dari mengimplementasikan makro alih-alih fungsi adalah definisi makro lebih
rumit daripada definisi fungsi karena kamu menulis kode Rust yang menulis kode Rust.
Karena tidak langsung seperti ini, definisi makro umumnya lebih sulit dibaca, dipahami,
dan dipelihara dibandingkan definisi fungsi.

Perbedaan penting lainnya antara makro dan fungsi adalah kamu harus mendefinisikan
makro atau membawanya ke dalam lingkup _sebelum_ kamu memanggilnya dalam sebuah file,
berbeda dengan fungsi yang bisa didefinisikan di mana saja dan dipanggil di mana saja.

<!-- Old headings. Do not remove or links may break. -->

<a id="declarative-macros-with-macro_rules-for-general-metaprogramming"></a>

### Makro Deklaratif untuk *Metaprogramming* Umum

Bentuk makro yang paling banyak digunakan di Rust adalah _makro deklaratif_. Makro ini
terkadang juga disebut "macros by example," "makro `macro_rules!`," atau sekadar
"makro." Pada intinya, makro deklaratif memungkinkanmu menulis sesuatu yang mirip
dengan ekspresi `match` di Rust. Seperti yang dibahas di Bab 6, ekspresi `match` adalah
struktur kendali yang menerima sebuah ekspresi, membandingkan nilai hasil ekspresi
tersebut dengan pola, lalu menjalankan kode yang terkait dengan pola yang cocok. Makro
juga membandingkan sebuah nilai dengan pola yang terkait dengan kode tertentu: Dalam
situasi ini, nilainya adalah kode sumber Rust literal yang diteruskan ke makro; pola
dibandingkan dengan struktur kode sumber tersebut; dan kode yang terkait dengan setiap
pola, ketika cocok, menggantikan kode yang diteruskan ke makro. Semua ini terjadi
selama kompilasi.

Untuk mendefinisikan makro, kamu menggunakan konstruksi `macro_rules!`. Mari kita
jelajahi cara menggunakan `macro_rules!` dengan melihat bagaimana makro `vec!`
didefinisikan. Bab 8 membahas bagaimana kita bisa menggunakan makro `vec!` untuk
membuat *vector* baru dengan nilai tertentu. Sebagai contoh, makro berikut membuat
*vector* baru yang berisi tiga integer:

```rust
let v: Vec<u32> = vec![1, 2, 3];
```

Kita juga bisa menggunakan makro `vec!` untuk membuat *vector* dengan dua integer atau
*vector* dengan lima *string slice*. Kita tidak bisa melakukan hal yang sama dengan
fungsi karena kita tidak akan mengetahui jumlah atau tipe nilai di awal.

Kode 20-35 menunjukkan definisi makro `vec!` yang sedikit disederhanakan.

<figure class="listing" id="listing-20-35">
<span class="file-name">Nama file: src/lib.rs</span>


```rust,noplayground
{{#rustdoc_include ../listings/ch20-advanced-features/listing-20-35/src/lib.rs}}
```


<figcaption>Kode 20-35: Versi sederhana dari definisi makro <code>vec!</code></figcaption>
</figure>

> Catatan: Definisi sebenarnya dari makro `vec!` di standar library menyertakan kode
> untuk mengalokasikan memori dengan jumlah yang tepat di awal. Kode itu adalah
> optimisasi yang tidak kita sertakan di sini, agar contohnya lebih sederhana.

Anotasi `#[macro_export]` menunjukkan bahwa makro ini harus tersedia setiap kali *crate*
tempat makro tersebut didefinisikan dibawa ke dalam lingkup. Tanpa anotasi ini, makro
tidak dapat dibawa ke dalam lingkup.

Kita kemudian memulai definisi makro dengan `macro_rules!` dan nama makro yang sedang
kita definisikan _tanpa_ tanda seru. Nama tersebut, dalam kasus ini `vec`, diikuti oleh
kurung kurawal yang menandai badan definisi makro.

Struktur dalam badan `vec!` mirip dengan struktur ekspresi `match`. Di sini kita memiliki
satu cabang dengan pola `( $( $x:expr ),* )`, diikuti oleh `=>` dan blok kode yang
terkait dengan pola ini. Jika pola cocok, blok kode yang terkait akan dihasilkan. Karena
ini adalah satu-satunya pola dalam makro ini, hanya ada satu cara yang valid untuk
mencocokkan; pola lain apa pun akan menghasilkan error. Makro yang lebih kompleks akan
memiliki lebih dari satu cabang.

Sintaks pola yang valid dalam definisi makro berbeda dengan sintaks pola yang dibahas di
Bab 19 karena pola makro dicocokkan dengan struktur kode Rust, bukan nilai. Mari kita
telusuri arti bagian-bagian pola pada Kode 20-29; untuk sintaks pola makro yang lengkap,
lihat [Rust Reference][ref].

Pertama, kita menggunakan sepasang tanda kurung untuk menyelubungi seluruh pola. Kita
menggunakan tanda dolar (`$`) untuk mendeklarasikan variabel dalam sistem makro yang
akan berisi kode Rust yang cocok dengan pola. Tanda dolar membuat jelas bahwa ini adalah
variabel makro, bukan variabel Rust biasa. Berikutnya ada sepasang tanda kurung yang
menangkap nilai-nilai yang cocok dengan pola di dalam tanda kurung tersebut untuk
digunakan dalam kode pengganti. Di dalam `$()` terdapat `$x:expr`, yang mencocokkan
ekspresi Rust apa pun dan memberi nama ekspresi tersebut `$x`.

Koma setelah `$()` menunjukkan bahwa karakter pemisah koma literal harus muncul di antara
setiap kemunculan kode yang cocok dengan kode di dalam `$()`. Tanda `*` menentukan bahwa
pola cocok dengan nol atau lebih dari apa pun yang mendahului `*`.

Ketika kita memanggil makro ini dengan `vec![1, 2, 3];`, pola `$x` cocok tiga kali dengan
tiga ekspresi `1`, `2`, dan `3`.

Sekarang mari kita lihat pola dalam badan kode yang terkait dengan cabang ini:
`temp_vec.push()` di dalam `$()*` dihasilkan untuk setiap bagian yang cocok dengan
`$()` dalam pola nol atau lebih kali, tergantung berapa kali pola tersebut cocok. `$x`
digantikan dengan setiap ekspresi yang cocok. Ketika kita memanggil makro ini dengan
`vec![1, 2, 3];`, kode yang dihasilkan untuk menggantikan pemanggilan makro ini adalah
sebagai berikut:

```rust,ignore
{
    let mut temp_vec = Vec::new();
    temp_vec.push(1);
    temp_vec.push(2);
    temp_vec.push(3);
    temp_vec
}
```

Kita sudah mendefinisikan makro yang dapat menerima jumlah argumen berapa pun dengan tipe
apa pun dan dapat menghasilkan kode untuk membuat *vector* yang berisi elemen-elemen
yang ditentukan.

Untuk mempelajari lebih lanjut tentang cara menulis makro, lihat dokumentasi online atau
sumber lain, seperti [“The Little Book of Rust Macros”][tlborm] yang dimulai oleh Daniel
Keep dan dilanjutkan oleh Lukas Wirth.

### Makro Prosedural untuk Menghasilkan Kode dari Atribut

Bentuk makro kedua adalah makro prosedural, yang lebih mirip dengan fungsi (dan
merupakan salah satu jenis prosedur). _Makro prosedural_ menerima beberapa kode sebagai
input, memprosesnya, dan menghasilkan beberapa kode sebagai output, alih-alih mencocokkan
pola dan menggantikan kode dengan kode lain seperti yang dilakukan makro deklaratif. Tiga
jenis makro prosedural adalah `derive` kustom, seperti atribut, dan seperti fungsi, dan
ketiganya bekerja dengan cara yang serupa.

Ketika membuat makro prosedural, definisinya harus berada dalam *crate* tersendiri dengan
jenis *crate* khusus. Ini karena alasan teknis yang rumit yang kita harapkan dapat
dihilangkan di masa depan. Pada Kode 20-36, kita menunjukkan cara mendefinisikan makro
prosedural, di mana `some_attribute` adalah *placeholder* untuk menggunakan jenis makro
tertentu.

<figure class="listing" id="listing-20-36">
<span class="file-name">Nama file: src/lib.rs</span>


```rust,ignore
use proc_macro::TokenStream;

#[some_attribute]
pub fn some_name(input: TokenStream) -> TokenStream {
}
```


<figcaption>Kode 20-36: Contoh mendefinisikan makro prosedural</figcaption>
</figure>

Fungsi yang mendefinisikan makro prosedural menerima `TokenStream` sebagai input dan
menghasilkan `TokenStream` sebagai output. Tipe `TokenStream` didefinisikan oleh *crate*
`proc_macro` yang disertakan dengan Rust dan merepresentasikan urutan token. Ini adalah
inti dari makro: Kode sumber yang diproses makro membentuk `TokenStream` input, dan kode
yang dihasilkan makro adalah `TokenStream` output. Fungsi tersebut juga memiliki atribut
yang melekat padanya yang menentukan jenis makro prosedural yang sedang kita buat. Kita
bisa memiliki beberapa jenis makro prosedural dalam *crate* yang sama.

Mari kita lihat berbagai jenis makro prosedural. Kita akan mulai dengan makro `derive`
kustom dan kemudian menjelaskan perbedaan kecil yang membuat bentuk lainnya berbeda.

<!-- Old headings. Do not remove or links may break. -->

<a id="how-to-write-a-custom-derive-macro"></a>

### Makro `derive` Kustom

Mari kita buat *crate* bernama `hello_macro` yang mendefinisikan trait bernama
`HelloMacro` dengan satu fungsi asosiasi bernama `hello_macro`. Alih-alih membuat
pengguna kami mengimplementasikan trait `HelloMacro` untuk setiap tipe mereka, kita akan
menyediakan makro prosedural sehingga pengguna dapat memberi anotasi pada tipe mereka
dengan `#[derive(HelloMacro)]` untuk mendapatkan implementasi default dari fungsi
`hello_macro`. Implementasi default akan mencetak `Hello, Macro! My name is
TypeName!` di mana `TypeName` adalah nama tipe tempat trait ini didefinisikan. Dengan
kata lain, kita akan menulis sebuah *crate* yang memungkinkan programmer lain menulis
kode seperti Kode 20-37 menggunakan *crate* kita.

<figure class="listing" id="listing-20-37">
<span class="file-name">Nama file: src/main.rs</span>


```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch20-advanced-features/listing-20-37/src/main.rs}}
```


<figcaption>Kode 20-37: Kode yang bisa ditulis pengguna <em>crate</em> kita ketika menggunakan makro prosedural kita</figcaption>
</figure>

Kode ini akan mencetak `Hello, Macro! My name is Pancakes!` ketika kita selesai. Langkah
pertama adalah membuat *crate* library baru, seperti ini:

```console
$ cargo new hello_macro --lib
```

Selanjutnya, pada Kode 20-38, kita akan mendefinisikan trait `HelloMacro` beserta fungsi
asosiasinya.

<figure class="listing" id="listing-20-38">
<span class="file-name">Nama file: src/lib.rs</span>


```rust,noplayground
{{#rustdoc_include ../listings/ch20-advanced-features/listing-20-38/hello_macro/src/lib.rs}}
```


<figcaption>Kode 20-38: Sebuah trait sederhana yang akan kita gunakan dengan makro <code>derive</code></figcaption>
</figure>

Kita sudah memiliki trait dan fungsinya. Pada titik ini, pengguna *crate* kita bisa
mengimplementasikan trait tersebut untuk mencapai fungsionalitas yang diinginkan, seperti
pada Kode 20-39.

<figure class="listing" id="listing-20-39">
<span class="file-name">Nama file: src/main.rs</span>


```rust,ignore
{{#rustdoc_include ../listings/ch20-advanced-features/listing-20-39/pancakes/src/main.rs}}
```


<figcaption>Kode 20-39: Tampilan jika pengguna menulis implementasi manual dari trait <code>HelloMacro</code></figcaption>
</figure>

Namun, mereka harus menulis blok implementasi untuk setiap tipe yang ingin mereka gunakan
dengan `hello_macro`; kita ingin menghindarkan mereka dari pekerjaan ini.

Selain itu, kita belum bisa memberikan fungsi `hello_macro` dengan implementasi default
yang akan mencetak nama tipe tempat trait tersebut diimplementasikan: Rust tidak memiliki
kemampuan *reflection*, sehingga ia tidak bisa mencari nama tipe saat runtime. Kita
membutuhkan makro untuk menghasilkan kode saat kompilasi.

Langkah berikutnya adalah mendefinisikan makro prosedural. Pada saat tulisan ini dibuat,
makro prosedural harus berada dalam *crate* tersendiri. Suatu saat, batasan ini mungkin
dihapus. Konvensi untuk menyusun *crate* dan *crate* makro adalah sebagai berikut: Untuk
*crate* bernama `foo`, *crate* makro prosedural `derive` kustom disebut `foo_derive`.
Mari kita mulai *crate* baru bernama `hello_macro_derive` di dalam proyek `hello_macro`
kita:

```console
$ cargo new hello_macro_derive --lib
```

Kedua *crate* kita sangat terkait, jadi kita membuat *crate* makro prosedural di dalam
direktori *crate* `hello_macro` kita. Jika kita mengubah definisi trait di `hello_macro`,
kita juga harus mengubah implementasi makro prosedural di `hello_macro_derive`. Kedua
*crate* perlu dipublikasikan secara terpisah, dan programmer yang menggunakan *crate* ini
perlu menambahkan keduanya sebagai dependensi dan membawanya keduanya ke dalam lingkup.
Kita bisa saja membuat *crate* `hello_macro` menggunakan `hello_macro_derive` sebagai
dependensi dan me-*re-export* kode makro prosedural tersebut. Namun, cara kita menyusun
proyek ini memungkinkan programmer menggunakan `hello_macro` meskipun mereka tidak
menginginkan fungsionalitas `derive`.

Kita perlu mendeklarasikan *crate* `hello_macro_derive` sebagai *crate* makro prosedural.
Kita juga akan membutuhkan fungsionalitas dari *crate* `syn` dan `quote`, seperti yang
akan kamu lihat sebentar lagi, sehingga kita perlu menambahkannya sebagai dependensi.
Tambahkan hal berikut ke file _Cargo.toml_ untuk `hello_macro_derive`:

<figure class="listing">
<span class="file-name">Nama file: hello_macro_derive/Cargo.toml</span>


```toml
{{#include ../listings/ch20-advanced-features/listing-20-40/hello_macro/hello_macro_derive/Cargo.toml:6:12}}
```


</figure>

Untuk mulai mendefinisikan makro prosedural, letakkan kode pada Kode 20-40 ke dalam file
_src/lib.rs_ untuk *crate* `hello_macro_derive`. Perhatikan bahwa kode ini tidak akan
terkompilasi sampai kita menambahkan definisi untuk fungsi `impl_hello_macro`.

<figure class="listing" id="listing-20-40">
<span class="file-name">Nama file: hello_macro_derive/src/lib.rs</span>


```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch20-advanced-features/listing-20-40/hello_macro/hello_macro_derive/src/lib.rs}}
```


<figcaption>Kode 20-40: Kode yang akan dibutuhkan sebagian besar <em>crate</em> makro prosedural untuk memproses kode Rust</figcaption>
</figure>

Perhatikan bahwa kita telah membagi kode menjadi fungsi `hello_macro_derive`, yang
bertanggung jawab untuk mem-parsing `TokenStream`, dan fungsi `impl_hello_macro`, yang
bertanggung jawab untuk mentransformasi *syntax tree*: Ini membuat penulisan makro
prosedural menjadi lebih mudah. Kode di fungsi luar (dalam kasus ini `hello_macro_derive`)
akan sama untuk hampir setiap *crate* makro prosedural yang kamu lihat atau buat. Kode
yang kamu tentukan di badan fungsi dalam (dalam kasus ini `impl_hello_macro`) akan berbeda
tergantung tujuan makro prosedural kamu.

Kita telah memperkenalkan tiga *crate* baru: `proc_macro`, [`syn`][syn]<!-- ignore -->,
dan [`quote`][quote]<!-- ignore -->. *Crate* `proc_macro` disertakan dengan Rust, sehingga
kita tidak perlu menambahkannya ke dependensi di _Cargo.toml_. *Crate* `proc_macro` adalah
API kompilator yang memungkinkan kita membaca dan memanipulasi kode Rust dari kode kita.

*Crate* `syn` mem-parsing kode Rust dari string menjadi struktur data yang dapat kita
lakukan operasi di atasnya. *Crate* `quote` mengubah struktur data `syn` kembali menjadi
kode Rust. *Crate-crate* ini membuat pemrosesan kode Rust apa pun yang ingin kita tangani
jauh lebih sederhana: Menulis parser lengkap untuk kode Rust bukanlah tugas yang mudah.

Fungsi `hello_macro_derive` akan dipanggil ketika pengguna *library* kita menentukan
`#[derive(HelloMacro)]` pada sebuah tipe. Ini dimungkinkan karena kita sudah memberi
anotasi fungsi `hello_macro_derive` di sini dengan `proc_macro_derive` dan menentukan
nama `HelloMacro`, yang sesuai dengan nama trait kita; ini adalah konvensi yang diikuti
sebagian besar makro prosedural.

Fungsi `hello_macro_derive` pertama-tama mengubah `input` dari `TokenStream` menjadi
struktur data yang kemudian dapat kita interpretasikan dan lakukan operasi di atasnya. Di
sinilah `syn` berperan. Fungsi `parse` di `syn` menerima `TokenStream` dan
mengembalikan *struct* `DeriveInput` yang merepresentasikan kode Rust yang sudah di-parse.
Kode 20-41 menunjukkan bagian-bagian penting dari *struct* `DeriveInput` yang kita
dapatkan dari hasil parsing string `struct Pancakes;`.

<figure class="listing" id="listing-20-41">


```rust,ignore
DeriveInput {
    // --snip--

    ident: Ident {
        ident: "Pancakes",
        span: #0 bytes(95..103)
    },
    data: Struct(
        DataStruct {
            struct_token: Struct,
            fields: Unit,
            semi_token: Some(
                Semi
            )
        }
    )
}
```


<figcaption>Kode 20-41: Instans <code>DeriveInput</code> yang kita dapatkan ketika mem-parsing kode yang memiliki atribut makro di Kode 20-37</figcaption>
</figure>

Field-field dari *struct* ini menunjukkan bahwa kode Rust yang sudah kita parse adalah
*unit struct* dengan `ident` (_identifier_, artinya nama) `Pancakes`. Ada lebih banyak
field pada *struct* ini untuk mendeskripsikan berbagai jenis kode Rust; lihat [dokumentasi
`syn` untuk `DeriveInput`][syn-docs] untuk informasi lebih lanjut.

Sebentar lagi kita akan mendefinisikan fungsi `impl_hello_macro`, yaitu tempat kita
membangun kode Rust baru yang ingin kita sertakan. Namun sebelum itu, perhatikan bahwa
output dari makro `derive` kita juga berupa `TokenStream`. `TokenStream` yang
dikembalikan akan ditambahkan ke kode yang ditulis pengguna *crate* kita, sehingga ketika
mereka mengompilasi *crate* mereka, mereka akan mendapatkan fungsionalitas tambahan yang
kita sediakan dalam `TokenStream` yang telah dimodifikasi.

Mungkin kamu sudah memperhatikan bahwa kita memanggil `unwrap` agar fungsi
`hello_macro_derive` mengalami *panic* jika pemanggilan fungsi `syn::parse` gagal di sini.
Makro prosedural kita perlu mengalami *panic* saat terjadi error karena fungsi
`proc_macro_derive` harus mengembalikan `TokenStream` alih-alih `Result` agar sesuai
dengan API makro prosedural. Kita telah menyederhanakan contoh ini dengan menggunakan
`unwrap`; dalam kode produksi, kamu sebaiknya memberikan pesan error yang lebih spesifik
tentang apa yang salah dengan menggunakan `panic!` atau `expect`.

Sekarang setelah kita memiliki kode untuk mengubah kode Rust yang diberi anotasi dari
`TokenStream` menjadi instans `DeriveInput`, mari kita hasilkan kode yang mengimplementasikan
trait `HelloMacro` pada tipe yang diberi anotasi, seperti yang ditunjukkan pada Kode 20-42.

<figure class="listing" id="listing-20-42">
<span class="file-name">Nama file: hello_macro_derive/src/lib.rs</span>


```rust,ignore
{{#rustdoc_include ../listings/ch20-advanced-features/listing-20-42/hello_macro/hello_macro_derive/src/lib.rs:here}}
```


<figcaption>Kode 20-42: Mengimplementasikan trait <code>HelloMacro</code> menggunakan kode Rust yang sudah di-parse</figcaption>
</figure>

Kita mendapatkan instans *struct* `Ident` yang berisi nama (identifier) dari tipe yang
diberi anotasi menggunakan `ast.ident`. *Struct* pada Kode 20-41 menunjukkan bahwa ketika
kita menjalankan fungsi `impl_hello_macro` pada kode di Kode 20-37, `ident` yang kita
dapatkan akan memiliki field `ident` dengan nilai `"Pancakes"`. Dengan demikian, variabel
`name` pada Kode 20-42 akan berisi instans *struct* `Ident` yang, ketika dicetak, akan
menjadi string `"Pancakes"`, yaitu nama *struct* pada Kode 20-37.

Makro `quote!` memungkinkan kita mendefinisikan kode Rust yang ingin kita kembalikan.
Kompilator mengharapkan sesuatu yang berbeda dari hasil langsung eksekusi makro `quote!`,
sehingga kita perlu mengonversinya menjadi `TokenStream`. Kita melakukannya dengan
memanggil *method* `into`, yang mengonsumsi representasi antara ini dan mengembalikan nilai
dengan tipe `TokenStream` yang dibutuhkan.

Makro `quote!` juga menyediakan mekanisme *templating* yang sangat keren: Kita bisa
menulis `#name`, dan `quote!` akan menggantinya dengan nilai dalam variabel `name`. Kamu
bahkan bisa melakukan pengulangan yang mirip dengan cara kerja makro biasa. Lihat
[dokumentasi *crate* `quote`][quote-docs] untuk pengenalan yang menyeluruh.

Kita ingin makro prosedural kita menghasilkan implementasi trait `HelloMacro` kita untuk
tipe yang diberi anotasi oleh pengguna, yang bisa kita dapatkan dengan menggunakan `#name`.
Implementasi trait tersebut memiliki satu fungsi `hello_macro`, yang badannya berisi
fungsionalitas yang ingin kita sediakan: mencetak `Hello, Macro! My name is` lalu nama tipe
yang diberi anotasi.

Makro `stringify!` yang digunakan di sini sudah tersedia di dalam Rust. Ia menerima
ekspresi Rust, seperti `1 + 2`, dan pada saat kompilasi mengubah ekspresi tersebut menjadi
string literal, seperti `"1 + 2"`. Ini berbeda dengan `format!` atau `println!`, yang
merupakan makro yang mengevaluasi ekspresi lalu mengubah hasilnya menjadi `String`. Ada
kemungkinan input `#name` adalah sebuah ekspresi yang harus dicetak secara harfiah, jadi
kita menggunakan `stringify!`. Menggunakan `stringify!` juga menghemat alokasi karena
mengubah `#name` menjadi string literal pada saat kompilasi.

Pada titik ini, `cargo build` seharusnya berhasil dijalankan di kedua *crate*, yaitu
`hello_macro` dan `hello_macro_derive`. Mari kita hubungkan *crate-crate* ini dengan kode
di Kode 20-37 untuk melihat makro prosedural beraksi! Buat proyek biner baru di direktori
_projects_-mu menggunakan `cargo new pancakes`. Kita perlu menambahkan `hello_macro` dan
`hello_macro_derive` sebagai dependensi di _Cargo.toml_ milik *crate* `pancakes`. Jika
kamu mempublikasikan versimu dari `hello_macro` dan `hello_macro_derive` ke
[crates.io](https://crates.io/)<!-- ignore -->, keduanya akan menjadi dependensi biasa;
jika tidak, kamu bisa menentukannya sebagai dependensi `path` seperti berikut:

```toml
{{#include ../listings/ch20-advanced-features/no-listing-21-pancakes/pancakes/Cargo.toml:6:8}}
```

Letakkan kode dari Kode 20-37 ke dalam _src/main.rs_, lalu jalankan `cargo run`: Seharusnya
ia mencetak `Hello, Macro! My name is Pancakes!`. Implementasi trait `HelloMacro` dari
makro prosedural disertakan tanpa *crate* `pancakes` perlu mengimplementasikannya sendiri;
atribut `#[derive(HelloMacro)]` yang menambahkan implementasi trait tersebut.

Selanjutnya, mari kita jelajahi bagaimana jenis makro prosedural lainnya berbeda dari makro
`derive` kustom.

### Makro Seperti Atribut

Makro seperti atribut mirip dengan makro `derive` kustom, tetapi alih-alih menghasilkan
kode untuk atribut `derive`, mereka memungkinkanmu membuat atribut baru. Mereka juga lebih
fleksibel: `derive` hanya berfungsi untuk *struct* dan *enum*; atribut dapat diterapkan pada
item lain juga, seperti fungsi. Berikut adalah contoh penggunaan makro seperti atribut.
Misalkan kamu memiliki atribut bernama `route` yang memberi anotasi pada fungsi ketika
menggunakan *framework* aplikasi web:

```rust,ignore
#[route(GET, "/")]
fn index() {
```

Atribut `#[route]` ini akan didefinisikan oleh *framework* sebagai makro prosedural. Tanda
tangan fungsi definisi makro tersebut akan terlihat seperti ini:

```rust,ignore
#[proc_macro_attribute]
pub fn route(attr: TokenStream, item: TokenStream) -> TokenStream {
```

Di sini, kita memiliki dua parameter bertipe `TokenStream`. Yang pertama untuk isi atribut:
bagian `GET, "/"`. Yang kedua adalah badan dari item yang dilekatkan atribut tersebut: dalam
kasus ini, `fn index() {}` dan sisa badan fungsi.

Selain itu, makro seperti atribut bekerja dengan cara yang sama seperti makro `derive`
kustom: Kamu membuat *crate* dengan jenis *crate* `proc-macro` dan mengimplementasikan
fungsi yang menghasilkan kode yang kamu inginkan!

### Makro Seperti Fungsi

Makro seperti fungsi mendefinisikan makro yang terlihat seperti pemanggilan fungsi.
Serupa dengan makro `macro_rules!`, mereka lebih fleksibel daripada fungsi; misalnya, mereka
dapat menerima jumlah argumen yang tidak diketahui. Namun, makro `macro_rules!` hanya bisa
didefinisikan menggunakan sintaks mirip `match` yang sudah kita bahas di bagian ["Declarative
Macros for General Metaprogramming"][decl]<!-- ignore --> sebelumnya. Makro seperti fungsi
menerima parameter `TokenStream`, dan definisinya memanipulasi `TokenStream` tersebut
menggunakan kode Rust seperti dua jenis makro prosedural lainnya. Contoh makro seperti
fungsi adalah makro `sql!` yang dapat dipanggil seperti berikut:

```rust,ignore
let sql = sql!(SELECT * FROM posts WHERE id=1);
```

Makro ini akan mem-parsing pernyataan SQL di dalamnya dan memeriksa apakah sintaksnya
benar, yang merupakan pemrosesan jauh lebih kompleks daripada yang bisa dilakukan makro
`macro_rules!`. Makro `sql!` akan didefinisikan seperti ini:

```rust,ignore
#[proc_macro]
pub fn sql(input: TokenStream) -> TokenStream {
```

Definisi ini mirip dengan tanda tangan makro `derive` kustom: Kita menerima token yang
berada di dalam tanda kurung dan mengembalikan kode yang ingin kita hasilkan.

## Ringkasan

Wah! Sekarang kamu memiliki beberapa fitur Rust di dalam kotak perkakasmu yang kemungkinan
besar tidak akan sering kamu gunakan, tetapi kamu akan tahu bahwa fitur-fitur itu tersedia
dalam situasi yang sangat spesifik. Kita sudah memperkenalkan beberapa topik kompleks
sehingga ketika kamu menemuinya dalam saran pesan error atau dalam kode orang lain, kamu
akan bisa mengenali konsep dan sintaks ini. Gunakan bab ini sebagai referensi untuk
membimbingmu menuju solusi.

Selanjutnya, kita akan menerapkan semua yang sudah kita bahas di sepanjang buku ini dalam
praktik dan mengerjakan satu proyek lagi!

[ref]: ../reference/macros-by-example.html
[tlborm]: https://veykril.github.io/tlborm/
[syn]: https://crates.io/crates/syn
[quote]: https://crates.io/crates/quote
[syn-docs]: https://docs.rs/syn/2.0/syn/struct.DeriveInput.html
[quote-docs]: https://docs.rs/quote
[decl]: #declarative-macros-with-macro_rules-for-general-metaprogramming
