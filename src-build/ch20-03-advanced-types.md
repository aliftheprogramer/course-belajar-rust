## Tipe Lanjutan

Sistem tipe Rust memiliki beberapa fitur yang sudah kita sebutkan sebelumnya tetapi
belum kita bahas secara mendalam. Kita akan mulai dengan membahas *newtype* secara
umum saat kita meninjau mengapa ia berguna sebagai tipe. Kemudian, kita akan beralih
ke *type alias*, fitur yang mirip dengan *newtype* tetapi dengan semantik yang sedikit
berbeda. Kita juga akan membahas tipe `!` dan *dynamically sized types*.

<!-- Old headings. Do not remove or links may break. -->

<a id="using-the-newtype-pattern-for-type-safety-and-abstraction"></a>

### Keamanan Tipe dan Abstraksi dengan *Newtype Pattern*

Bagian ini mengasumsikan kamu sudah membaca bagian sebelumnya, ["Implementing External
Traits with the Newtype Pattern"][newtype]<!-- ignore -->. *Newtype pattern* juga
berguna untuk tugas-tugas di luar yang sudah kita bahas, termasuk memastikan secara
statis bahwa nilai tidak pernah tertukar, dan untuk menunjukkan satuan dari sebuah
nilai. Kamu sudah melihat contoh penggunaan *newtype* untuk menunjukkan satuan pada
Kode 20-16: Ingat bahwa *struct* `Millimeters` dan `Meters` membungkus nilai `u32`
dalam sebuah *newtype*. Jika kita menulis fungsi dengan parameter bertipe
`Millimeters`, kita tidak akan bisa mengompilasi program yang secara tidak sengaja
mencoba memanggil fungsi tersebut dengan nilai bertipe `Meters` atau `u32` biasa.

Kita juga bisa menggunakan *newtype pattern* untuk mengabstraksi sebagian detail
implementasi dari sebuah tipe: Tipe baru tersebut dapat mengekspos API publik yang
berbeda dari API tipe dalam yang bersifat privat.

*Newtype* juga bisa menyembunyikan implementasi internal. Sebagai contoh, kita bisa
menyediakan tipe `People` untuk membungkus `HashMap<i32, String>` yang menyimpan ID
seseorang yang dikaitkan dengan namanya. Kode yang menggunakan `People` hanya akan
berinteraksi dengan API publik yang kita sediakan, seperti *method* untuk menambahkan
string nama ke koleksi `People`; kode tersebut tidak perlu mengetahui bahwa kita
secara internal memberikan ID bertipe `i32` untuk nama-nama tersebut. *Newtype
pattern* adalah cara yang ringan untuk mencapai enkapsulasi guna menyembunyikan detail
implementasi, yang sudah kita bahas di bagian ["Encapsulation that Hides Implementation
Details"][encapsulation-that-hides-implementation-details]<!-- ignore --> di Bab 18.

<!-- Old headings. Do not remove or links may break. -->

<a id="creating-type-synonyms-with-type-aliases"></a>

### Sinonim Tipe dan *Type Alias*

Rust menyediakan kemampuan untuk mendeklarasikan _type alias_ guna memberi nama lain
pada tipe yang sudah ada. Untuk ini kita menggunakan kata kunci `type`. Sebagai contoh,
kita bisa membuat alias `Kilometers` untuk `i32` seperti berikut:

```rust
{{#rustdoc_include ../listings/ch20-advanced-features/no-listing-04-kilometers-alias/src/main.rs:here}}
```

Sekarang alias `Kilometers` adalah _sinonim_ untuk `i32`; tidak seperti tipe
`Millimeters` dan `Meters` yang kita buat pada Kode 20-16, `Kilometers` bukanlah tipe
baru yang terpisah. Nilai yang bertipe `Kilometers` akan diperlakukan sama seperti
nilai bertipe `i32`:

```rust
{{#rustdoc_include ../listings/ch20-advanced-features/no-listing-04-kilometers-alias/src/main.rs:there}}
```

Karena `Kilometers` dan `i32` adalah tipe yang sama, kita bisa menjumlahkan nilai dari
kedua tipe tersebut dan bisa meneruskan nilai `Kilometers` ke fungsi yang menerima
parameter `i32`. Namun, dengan metode ini, kita tidak mendapatkan manfaat pemeriksaan
tipe seperti yang kita dapatkan dari *newtype pattern* yang dibahas sebelumnya. Dengan
kata lain, jika kita tertukar antara nilai `Kilometers` dan `i32` di suatu tempat,
kompilator tidak akan memberi kita error.

Kegunaan utama dari sinonim tipe adalah untuk mengurangi pengulangan. Sebagai contoh,
kita mungkin memiliki tipe yang panjang seperti ini:

```rust,ignore
Box<dyn Fn() + Send + 'static>
```

Menulis tipe panjang ini di tanda tangan fungsi dan sebagai anotasi tipe di seluruh
kode bisa melelahkan dan rawan kesalahan. Bayangkan sebuah proyek yang penuh dengan
kode seperti pada Kode 20-25.

<figure class="listing" id="listing-20-25">


```rust
{{#rustdoc_include ../listings/ch20-advanced-features/listing-20-25/src/main.rs:here}}
```


<figcaption>Kode 20-25: Menggunakan tipe panjang di banyak tempat</figcaption>
</figure>

*Type alias* membuat kode ini lebih mudah dikelola dengan mengurangi pengulangan. Pada
Kode 20-26, kita memperkenalkan alias bernama `Thunk` untuk tipe yang panjang tersebut
dan dapat mengganti semua penggunaan tipe itu dengan alias `Thunk` yang lebih pendek.

<figure class="listing" id="listing-20-26">


```rust
{{#rustdoc_include ../listings/ch20-advanced-features/listing-20-26/src/main.rs:here}}
```


<figcaption>Kode 20-26: Memperkenalkan <em>type alias</em>, <code>Thunk</code>, untuk mengurangi pengulangan</figcaption>
</figure>

Kode ini jauh lebih mudah dibaca dan ditulis! Memilih nama yang bermakna untuk sebuah
*type alias* juga dapat membantu mengomunikasikan maksudmu (_thunk_ adalah kata untuk
kode yang dievaluasi di kemudian hari, sehingga ini adalah nama yang tepat untuk
*closure* yang disimpan).

*Type alias* juga umum digunakan dengan tipe `Result<T, E>` untuk mengurangi
pengulangan. Perhatikan modul `std::io` di standar library. Operasi I/O sering
mengembalikan `Result<T, E>` untuk menangani situasi ketika operasi gagal. Library ini
memiliki *struct* `std::io::Error` yang merepresentasikan semua kemungkinan error I/O.
Banyak fungsi di `std::io` akan mengembalikan `Result<T, E>` dengan `E` berupa
`std::io::Error`, seperti fungsi-fungsi pada trait `Write` berikut:

```rust,noplayground
{{#rustdoc_include ../listings/ch20-advanced-features/no-listing-05-write-trait/src/lib.rs}}
```

Bentuk `Result<..., Error>` sangat sering diulang. Karena itu, `std::io` memiliki
deklarasi *type alias* berikut:

```rust,noplayground
{{#rustdoc_include ../listings/ch20-advanced-features/no-listing-06-result-alias/src/lib.rs:here}}
```

Karena deklarasi ini berada di dalam modul `std::io`, kita bisa menggunakan alias
lengkapnya `std::io::Result<T>`; yaitu `Result<T, E>` dengan `E` yang telah diisi
sebagai `std::io::Error`. Tanda tangan fungsi pada trait `Write` pada akhirnya terlihat
seperti ini:

```rust,noplayground
{{#rustdoc_include ../listings/ch20-advanced-features/no-listing-06-result-alias/src/lib.rs:there}}
```

*Type alias* membantu dengan dua cara: Ia membuat kode lebih mudah ditulis _dan_ ia
memberi kita antarmuka yang konsisten di seluruh `std::io`. Karena ini adalah alias,
ia tetap merupakan `Result<T, E>` biasa, yang berarti kita bisa menggunakan *method*
apa pun yang berlaku untuk `Result<T, E>` padanya, serta sintaks khusus seperti
operator `?`.

### Tipe Never yang Tidak Pernah Mengembalikan Nilai

Rust memiliki tipe khusus bernama `!` yang dalam istilah teori tipe dikenal sebagai
_empty type_ (tipe kosong) karena ia tidak memiliki nilai. Kita lebih suka menyebutnya
_never type_ (tipe never) karena ia menggantikan tipe kembalian ketika sebuah fungsi
tidak akan pernah kembali. Berikut contohnya:

```rust,noplayground
{{#rustdoc_include ../listings/ch20-advanced-features/no-listing-07-never-type/src/lib.rs:here}}
```

Kode ini dibaca sebagai "fungsi `bar` tidak pernah mengembalikan nilai." Fungsi yang
tidak pernah mengembalikan nilai disebut _diverging functions_. Kita tidak bisa membuat
nilai bertipe `!`, sehingga `bar` tidak akan pernah bisa mengembalikan nilai.

Tapi apa gunanya tipe yang tidak pernah bisa kita buat nilainya? Ingat kode dari Kode
2-5, bagian dari permainan tebak angka; kita menyalin sebagian kodenya di sini sebagai
Kode 20-27.

<figure class="listing" id="listing-20-27">


```rust,ignore
{{#rustdoc_include ../listings/ch02-guessing-game-tutorial/listing-02-05/src/main.rs:ch19}}
```


<figcaption>Kode 20-27: Sebuah <code>match</code> dengan cabang yang diakhiri dengan <code>continue</code></figcaption>
</figure>

Pada saat itu, kita melewatkan beberapa detail dalam kode ini. Di bagian ["The `match`
Control Flow Construct"][the-match-control-flow-construct]<!-- ignore --> di Bab 6, kita
membahas bahwa cabang-cabang `match` harus semuanya mengembalikan tipe yang sama.
Jadi, misalnya, kode berikut tidak berfungsi:

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch20-advanced-features/no-listing-08-match-arms-different-types/src/main.rs:here}}
```

Tipe `guess` dalam kode ini harus berupa integer _dan_ string, sedangkan Rust
mengharuskan `guess` hanya memiliki satu tipe. Jadi, apa yang dikembalikan oleh
`continue`? Bagaimana kita bisa mengembalikan `u32` dari satu cabang dan memiliki cabang
lain yang diakhiri dengan `continue` pada Kode 20-27?

Seperti yang mungkin sudah kamu tebak, `continue` memiliki nilai bertipe `!`. Artinya,
ketika Rust menghitung tipe dari `guess`, ia melihat kedua cabang `match`, yang pertama
bernilai `u32` dan yang kedua bernilai `!`. Karena `!` tidak pernah bisa memiliki nilai,
Rust memutuskan bahwa tipe `guess` adalah `u32`.

Cara formal untuk menjelaskan perilaku ini adalah bahwa ekspresi bertipe `!` dapat
dipaksa (*coerced*) menjadi tipe lain mana pun. Kita diizinkan mengakhiri cabang `match`
ini dengan `continue` karena `continue` tidak mengembalikan nilai; sebaliknya, ia
memindahkan kendali kembali ke awal perulangan, sehingga pada kasus `Err`, kita tidak
pernah memberikan nilai ke `guess`.

Tipe never juga berguna dengan makro `panic!`. Ingat fungsi `unwrap` yang kita panggil
pada nilai `Option<T>` untuk menghasilkan sebuah nilai atau *panic*, dengan definisi
berikut:

```rust,ignore
{{#rustdoc_include ../listings/ch20-advanced-features/no-listing-09-unwrap-definition/src/lib.rs:here}}
```

Pada kode ini, hal yang sama terjadi seperti pada `match` di Kode 20-27: Rust melihat
bahwa `val` bertipe `T` dan `panic!` bertipe `!`, sehingga hasil dari keseluruhan
ekspresi `match` adalah `T`. Kode ini berfungsi karena `panic!` tidak menghasilkan
nilai; ia mengakhiri program. Pada kasus `None`, kita tidak akan mengembalikan nilai
dari `unwrap`, sehingga kode ini valid.

Satu ekspresi terakhir yang bertipe `!` adalah perulangan `loop`:

```rust,ignore
{{#rustdoc_include ../listings/ch20-advanced-features/no-listing-10-loop-returns-never/src/main.rs:here}}
```

Di sini, perulangan tidak pernah berakhir, sehingga `!` adalah tipe dari ekspresi
tersebut. Namun, hal ini tidak akan benar jika kita menyertakan `break`, karena
perulangan akan berhenti ketika mencapai `break`.

### *Dynamically Sized Types* dan Trait `Sized`

Rust perlu mengetahui detail tertentu tentang tipenya, seperti berapa banyak ruang yang
harus dialokasikan untuk sebuah nilai dari tipe tertentu. Hal ini membuat satu sudut
dari sistem tipenya terasa sedikit membingungkan pada awalnya: konsep _dynamically sized
types_. Kadang disebut _DST_ atau _unsized types_, tipe-tipe ini memungkinkan kita
menulis kode yang menggunakan nilai yang ukurannya hanya bisa kita ketahui saat
_runtime_.

Mari kita selami detail dari *dynamically sized type* bernama `str`, yang sudah kita
gunakan sepanjang buku ini. Benar, bukan `&str`, melainkan `str` sendiri adalah sebuah
DST. Dalam banyak kasus, seperti ketika menyimpan teks yang dimasukkan pengguna, kita
tidak bisa mengetahui panjang string hingga saat runtime. Artinya, kita tidak bisa
membuat variabel bertipe `str`, dan kita juga tidak bisa menerima argumen bertipe `str`.
Perhatikan kode berikut, yang tidak berfungsi:

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch20-advanced-features/no-listing-11-cant-create-str/src/main.rs:here}}
```

Rust perlu mengetahui berapa banyak memori yang harus dialokasikan untuk setiap nilai
dari tipe tertentu, dan semua nilai dari sebuah tipe harus menggunakan jumlah memori yang
sama. Jika Rust mengizinkan kita menulis kode ini, kedua nilai `str` ini harus memakan
ruang yang sama. Padahal panjangnya berbeda: `s1` membutuhkan 12 byte penyimpanan dan
`s2` membutuhkan 15. Inilah alasan mengapa tidak mungkin membuat variabel yang menyimpan
*dynamically sized type*.

Jadi, apa yang harus kita lakukan? Dalam kasus ini, kamu sebenarnya sudah tahu
jawabannya: Kita membuat tipe `s1` dan `s2` menjadi *string slice* (`&str`) alih-alih
`str`. Ingat dari bagian ["String Slices"][string-slices]<!-- ignore --> di Bab 4 bahwa
struktur data *slice* hanya menyimpan posisi awal dan panjang dari *slice*. Jadi,
meskipun `&T` adalah satu nilai yang menyimpan alamat memori tempat `T` berada, sebuah
*string slice* adalah _dua_ nilai: alamat dari `str` dan panjangnya. Dengan demikian, kita
bisa mengetahui ukuran nilai *string slice* saat kompilasi: Ukurannya adalah dua kali
ukuran `usize`. Artinya, kita selalu tahu ukuran sebuah *string slice*, tidak peduli
seberapa panjang string yang diacunya. Secara umum, begitulah cara *dynamically sized
types* digunakan di Rust: Mereka memiliki sedikit metadata tambahan yang menyimpan ukuran
informasi dinamis tersebut. Aturan emas dari *dynamically sized types* adalah kita harus
selalu menempatkan nilai dari *dynamically sized types* di belakang sejenis pointer.

Kita bisa menggabungkan `str` dengan berbagai jenis pointer: misalnya, `Box<str>` atau
`Rc<str>`. Sebenarnya, kamu sudah pernah melihat hal ini tetapi dengan *dynamically sized
type* yang berbeda: trait. Setiap trait adalah *dynamically sized type* yang bisa kita
rujuk dengan menggunakan nama trait tersebut. Di bagian ["Using Trait Objects to Abstract
over Shared Behavior"][using-trait-objects-to-abstract-over-shared-behavior]<!--
ignore --> di Bab 18, kita menyebutkan bahwa untuk menggunakan trait sebagai *trait
object*, kita harus menempatkannya di belakang pointer, seperti `&dyn Trait` atau
`Box<dyn Trait>` (`Rc<dyn Trait>` juga bisa).

Untuk bekerja dengan DST, Rust menyediakan trait `Sized` untuk menentukan apakah ukuran
sebuah tipe diketahui saat kompilasi. Trait ini secara otomatis diimplementasikan untuk
semua hal yang ukurannya diketahui saat kompilasi. Selain itu, Rust secara implisit
menambahkan *bound* `Sized` pada setiap fungsi *generic*. Artinya, definisi fungsi
*generic* seperti ini:

```rust,ignore
{{#rustdoc_include ../listings/ch20-advanced-features/no-listing-12-generic-fn-definition/src/lib.rs}}
```

sebenarnya diperlakukan seolah-olah kita menulis seperti ini:

```rust,ignore
{{#rustdoc_include ../listings/ch20-advanced-features/no-listing-13-generic-implicit-sized-bound/src/lib.rs}}
```

Secara bawaan, fungsi *generic* hanya akan bekerja pada tipe yang ukurannya diketahui
saat kompilasi. Namun, kamu bisa menggunakan sintaks khusus berikut untuk melonggarkan
batasan ini:

```rust,ignore
{{#rustdoc_include ../listings/ch20-advanced-features/no-listing-14-generic-maybe-sized/src/lib.rs}}
```

*Trait bound* pada `?Sized` berarti "`T` mungkin `Sized` atau mungkin tidak," dan notasi
ini menimpa aturan bawaan bahwa tipe *generic* harus memiliki ukuran yang diketahui saat
kompilasi. Sintaks `?Trait` dengan makna ini hanya tersedia untuk `Sized`, bukan untuk
trait lain mana pun.

Perhatikan juga bahwa kita mengubah tipe dari parameter `t` dari `T` menjadi `&T`.
Karena tipe tersebut mungkin tidak `Sized`, kita perlu menggunakannya di belakang
semacam pointer. Dalam kasus ini, kita memilih referensi.

Selanjutnya, kita akan membahas fungsi dan *closure*!

[encapsulation-that-hides-implementation-details]: ch18-01-what-is-oo.html#encapsulation-that-hides-implementation-details
[string-slices]: ch04-03-slices.html#string-slices
[the-match-control-flow-construct]: ch06-02-match.html#the-match-control-flow-construct
[using-trait-objects-to-abstract-over-shared-behavior]: ch18-02-trait-objects.html#using-trait-objects-to-abstract-over-shared-behavior
[newtype]: ch20-02-advanced-traits.html#implementing-external-traits-with-the-newtype-pattern
