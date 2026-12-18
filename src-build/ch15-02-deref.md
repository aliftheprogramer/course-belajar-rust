<!-- Old headings. Do not remove or links may break. -->

<a id="treating-smart-pointers-like-regular-references-with-the-deref-trait"></a>
<a id="treating-smart-pointers-like-regular-references-with-deref"></a>

## Memperlakukan Smart Pointer Seperti Reference Biasa

Mengimplementasikan trait `Deref` memungkinkan kamu menyesuaikan perilaku *operator dereference* `*` (jangan tertukar dengan operator perkalian atau operator glob). Dengan mengimplementasikan `Deref` sedemikian rupa sehingga smart pointer dapat diperlakukan seperti reference biasa, kamu bisa menulis kode yang beroperasi pada reference dan menggunakan kode tersebut juga dengan smart pointer.

Pertama-tama, mari kita lihat cara kerja operator dereference dengan reference biasa. Kemudian, kita akan mencoba mendefinisikan tipe kustom yang berperilaku seperti `Box<T>` dan melihat mengapa operator dereference tidak bekerja seperti reference pada tipe baru yang kita definisikan. Kita akan menjelajahi bagaimana mengimplementasikan trait `Deref` membuat smart pointer dapat bekerja dengan cara yang mirip dengan reference. Lalu, kita akan melihat fitur *deref coercion* di Rust dan bagaimana fitur ini memungkinkan kita bekerja dengan reference maupun smart pointer.

<!-- Old headings. Do not remove or links may break. -->

<a id="following-the-pointer-to-the-value-with-the-dereference-operator"></a>
<a id="following-the-pointer-to-the-value"></a>

### Mengikuti Reference ke Nilainya

Reference biasa adalah salah satu jenis pointer, dan salah satu cara untuk memahami pointer adalah sebagai panah yang menunjuk ke sebuah nilai yang disimpan di tempat lain. Pada Kode 15-6, kita membuat reference ke sebuah nilai `i32` lalu menggunakan operator dereference untuk mengikuti reference tersebut ke nilainya.

<figure class="listing" id="listing-15-6">
<span class="file-name">Nama file: src/main.rs</span>


```rust
{{#rustdoc_include ../listings/ch15-smart-pointers/listing-15-06/src/main.rs}}
```


<figcaption>Kode 15-6: Menggunakan operator dereference untuk mengikuti reference ke nilai <code>i32</code></figcaption>
</figure>

Variabel `x` menyimpan nilai `i32` yaitu `5`. Kita mengatur `y` sama dengan reference ke `x`. Kita bisa memastikan bahwa `x` sama dengan `5`. Namun, jika kita ingin membuat asersi tentang nilai di dalam `y`, kita harus menggunakan `*y` untuk mengikuti reference ke nilai yang ditunjuknya (karena itulah disebut *dereference*) agar kompilator bisa membandingkan nilai sebenarnya. Setelah kita men-dereference `y`, kita mendapatkan akses ke nilai integer yang ditunjuk `y`, yang bisa kita bandingkan dengan `5`.

Jika kita mencoba menulis `assert_eq!(5, y);` sebagai gantinya, kita akan mendapatkan error kompilasi berikut:

```console
{{#include ../listings/ch15-smart-pointers/output-only-01-comparing-to-reference/output.txt}}
```

Membandingkan angka dengan reference ke angka tidak diizinkan karena keduanya adalah tipe yang berbeda. Kita harus menggunakan operator dereference untuk mengikuti reference ke nilai yang ditunjuknya.

### Menggunakan `Box<T>` Seperti Reference

Kita bisa menulis ulang kode di Kode 15-6 untuk menggunakan `Box<T>` alih-alih reference. Operator dereference yang digunakan pada `Box<T>` di Kode 15-7 berfungsi dengan cara yang sama seperti operator dereference yang digunakan pada reference di Kode 15-6.

<figure class="listing" id="listing-15-7">
<span class="file-name">Nama file: src/main.rs</span>


```rust
{{#rustdoc_include ../listings/ch15-smart-pointers/listing-15-07/src/main.rs}}
```


<figcaption>Kode 15-7: Menggunakan operator dereference pada <code>Box&lt;i32&gt;</code></figcaption>
</figure>

Perbedaan utama antara Kode 15-7 dan Kode 15-6 adalah di sini kita mengatur `y` menjadi instance box yang menunjuk ke salinan nilai `x`, bukan reference yang menunjuk ke nilai `x`. Pada asersi terakhir, kita bisa menggunakan operator dereference untuk mengikuti pointer box dengan cara yang sama seperti ketika `y` berupa reference. Selanjutnya, kita akan menjelajahi apa yang istimewa dari `Box<T>` yang memungkinkan kita menggunakan operator dereference dengan cara mendefinisikan tipe box kita sendiri.

### Mendefinisikan Smart Pointer Kita Sendiri

Mari kita bangun tipe pembungkus (*wrapper*) yang mirip dengan tipe `Box<T>` yang disediakan oleh library standar, untuk merasakan bagaimana tipe smart pointer berperilaku secara berbeda dari reference secara default. Setelah itu, kita akan melihat cara menambahkan kemampuan untuk menggunakan operator dereference.

> Catatan: Ada satu perbedaan besar antara tipe `MyBox<T>` yang akan kita buat dan `Box<T>` yang sebenarnya: versi kita tidak akan menyimpan datanya di heap. Kita memfokuskan contoh ini pada `Deref`, jadi di mana data sebenarnya disimpan kurang penting dibanding perilaku seperti pointer-nya.

Tipe `Box<T>` pada akhirnya didefinisikan sebagai tuple struct dengan satu elemen, jadi Kode 15-8 mendefinisikan tipe `MyBox<T>` dengan cara yang sama. Kita juga akan mendefinisikan fungsi `new` agar sesuai dengan fungsi `new` yang didefinisikan pada `Box<T>`.

<figure class="listing" id="listing-15-8">
<span class="file-name">Nama file: src/main.rs</span>


```rust
{{#rustdoc_include ../listings/ch15-smart-pointers/listing-15-08/src/main.rs:here}}
```


<figcaption>Kode 15-8: Mendefinisikan tipe <code>MyBox&lt;T&gt;</code></figcaption>
</figure>

Kita mendefinisikan struct bernama `MyBox` dan mendeklarasikan parameter generic `T` karena kita ingin tipe kita dapat menyimpan nilai dengan tipe apa pun. Tipe `MyBox` adalah tuple struct dengan satu elemen bertipe `T`. Fungsi `MyBox::new` menerima satu parameter bertipe `T` dan mengembalikan instance `MyBox` yang menyimpan nilai yang diberikan.

Mari kita coba menambahkan fungsi `main` dari Kode 15-7 ke Kode 15-8 dan mengubahnya agar menggunakan tipe `MyBox<T>` yang sudah kita definisikan alih-alih `Box<T>`. Kode di Kode 15-9 tidak akan terkompilasi, karena Rust tidak tahu cara men-dereference `MyBox`.

<figure class="listing" id="listing-15-9">
<span class="file-name">Nama file: src/main.rs</span>


```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch15-smart-pointers/listing-15-09/src/main.rs:here}}
```


<figcaption>Kode 15-9: Mencoba menggunakan <code>MyBox&lt;T&gt;</code> dengan cara yang sama seperti kita menggunakan reference dan <code>Box&lt;T&gt;</code></figcaption>
</figure>

Berikut adalah error kompilasi yang dihasilkan:

```console
{{#include ../listings/ch15-smart-pointers/listing-15-09/output.txt}}
```

Tipe `MyBox<T>` kita tidak bisa di-dereference karena kita belum mengimplementasikan kemampuan tersebut pada tipe kita. Untuk mengaktifkan dereference dengan operator `*`, kita mengimplementasikan trait `Deref`.

<!-- Old headings. Do not remove or links may break. -->

<a id="treating-a-type-like-a-reference-by-implementing-the-deref-trait"></a>

### Mengimplementasikan Trait `Deref`

Seperti yang sudah dibahas di [“Mengimplementasikan Trait pada Tipe”][impl-trait]<!-- ignore --> di Bab 10, untuk mengimplementasikan sebuah trait kita perlu menyediakan implementasi untuk metode-metode yang diwajibkan oleh trait tersebut. Trait `Deref`, yang disediakan oleh library standar, mengharuskan kita mengimplementasikan satu metode bernama `deref` yang meminjam `self` dan mengembalikan reference ke data di dalamnya. Kode 15-10 berisi implementasi `Deref` yang ditambahkan ke definisi `MyBox<T>`.

<figure class="listing" id="listing-15-10">
<span class="file-name">Nama file: src/main.rs</span>


```rust
{{#rustdoc_include ../listings/ch15-smart-pointers/listing-15-10/src/main.rs:here}}
```


<figcaption>Kode 15-10: Mengimplementasikan <code>Deref</code> pada <code>MyBox&lt;T&gt;</code></figcaption>
</figure>

Sintaks `type Target = T;` mendefinisikan tipe asosiasi (*associated type*) yang digunakan oleh trait `Deref`. Tipe asosiasi adalah cara yang sedikit berbeda untuk mendeklarasikan parameter generic, tetapi kamu tidak perlu khawatir tentangnya untuk saat ini; kita akan membahasnya lebih detail di Bab 20.

Kita mengisi badan metode `deref` dengan `&self.0` sehingga `deref` mengembalikan reference ke nilai yang ingin kita akses dengan operator `*`; ingat dari [“Membuat Tipe Berbeda dengan Tuple Struct”][tuple-structs]<!-- ignore --> di Bab 5 bahwa `.0` mengakses nilai pertama dalam tuple struct. Fungsi `main` di Kode 15-9 yang memanggil `*` pada nilai `MyBox<T>` sekarang bisa terkompilasi, dan asersinya berhasil!

Tanpa trait `Deref`, kompilator hanya bisa men-dereference reference `&`. Metode `deref` memberi kompilator kemampuan untuk mengambil nilai dengan tipe apa pun yang mengimplementasikan `Deref` dan memanggil metode `deref` untuk mendapatkan reference yang dapat ia dereference.

Ketika kita menulis `*y` di Kode 15-9, di balik layar Rust sebenarnya menjalankan kode ini:

```rust,ignore
*(y.deref())
```

Rust menggantikan operator `*` dengan pemanggilan metode `deref` dan kemudian dereference biasa, sehingga kita tidak perlu memikirkan apakah kita perlu memanggil metode `deref` atau tidak. Fitur Rust ini memungkinkan kita menulis kode yang berfungsi sama persis, baik kita memiliki reference biasa maupun tipe yang mengimplementasikan `Deref`.

Alasan mengapa metode `deref` mengembalikan reference ke sebuah nilai, dan dereference biasa di luar tanda kurung dalam `*(y.deref())` tetap diperlukan, berkaitan dengan sistem ownership. Jika metode `deref` mengembalikan nilai secara langsung alih-alih reference ke nilai tersebut, nilai itu akan dipindahkan keluar dari `self`. Kita tidak ingin mengambil ownership dari nilai di dalam `MyBox<T>` dalam kasus ini, atau dalam sebagian besar kasus ketika kita menggunakan operator dereference.

Perlu dicatat bahwa operator `*` diganti dengan pemanggilan metode `deref` lalu pemanggilan operator `*` hanya sekali, setiap kali kita menggunakan `*` dalam kode kita. Karena penggantian operator `*` tidak berulang tanpa henti, kita berakhir dengan data bertipe `i32`, yang cocok dengan `5` dalam `assert_eq!` di Kode 15-9.

<!-- Old headings. Do not remove or links may break. -->

<a id="implicit-deref-coercions-with-functions-and-methods"></a>
<a id="using-deref-coercions-in-functions-and-methods"></a>

### Menggunakan Deref Coercion pada Fungsi dan Metode

*Deref coercion* mengubah reference ke tipe yang mengimplementasikan trait `Deref` menjadi reference ke tipe lain. Misalnya, deref coercion dapat mengubah `&String` menjadi `&str` karena `String` mengimplementasikan trait `Deref` sedemikian rupa sehingga mengembalikan `&str`. Deref coercion adalah kemudahan yang dilakukan Rust pada argumen fungsi dan metode, dan hanya bekerja pada tipe yang mengimplementasikan trait `Deref`. Ini terjadi secara otomatis ketika kita memberikan reference ke nilai dari tipe tertentu sebagai argumen ke fungsi atau metode yang tipe parameternya tidak sesuai dengan definisi fungsi atau metode tersebut. Rangkaian pemanggilan metode `deref` mengubah tipe yang kita berikan menjadi tipe yang dibutuhkan oleh parameter.

Deref coercion ditambahkan ke Rust agar programmer yang menulis pemanggilan fungsi dan metode tidak perlu menambahkan terlalu banyak reference dan dereference eksplisit dengan `&` dan `*`. Fitur deref coercion juga memungkinkan kita menulis lebih banyak kode yang dapat bekerja baik untuk reference maupun smart pointer.

Untuk melihat deref coercion beraksi, mari kita gunakan tipe `MyBox<T>` yang sudah kita definisikan di Kode 15-8 serta implementasi `Deref` yang kita tambahkan di Kode 15-10. Kode 15-11 menunjukkan definisi sebuah fungsi yang memiliki parameter berupa string slice.

<figure class="listing" id="listing-15-11">
<span class="file-name">Nama file: src/main.rs</span>


```rust
{{#rustdoc_include ../listings/ch15-smart-pointers/listing-15-11/src/main.rs:here}}
```


<figcaption>Kode 15-11: Sebuah fungsi <code>hello</code> yang memiliki parameter <code>name</code> bertipe <code>&amp;str</code></figcaption>
</figure>

Kita bisa memanggil fungsi `hello` dengan string slice sebagai argumen, misalnya `hello("Rust");`. Deref coercion memungkinkan kita memanggil `hello` dengan reference ke nilai bertipe `MyBox<String>`, seperti yang ditunjukkan pada Kode 15-12.

<figure class="listing" id="listing-15-12">
<span class="file-name">Nama file: src/main.rs</span>


```rust
{{#rustdoc_include ../listings/ch15-smart-pointers/listing-15-12/src/main.rs:here}}
```


<figcaption>Kode 15-12: Memanggil <code>hello</code> dengan reference ke nilai <code>MyBox&lt;String&gt;</code>, yang berfungsi berkat deref coercion</figcaption>
</figure>

Di sini kita memanggil fungsi `hello` dengan argumen `&m`, yaitu reference ke nilai `MyBox<String>`. Karena kita mengimplementasikan trait `Deref` pada `MyBox<T>` di Kode 15-10, Rust dapat mengubah `&MyBox<String>` menjadi `&String` dengan memanggil `deref`. Library standar menyediakan implementasi `Deref` pada `String` yang mengembalikan string slice, dan ini ada di dokumentasi API untuk `Deref`. Rust memanggil `deref` lagi untuk mengubah `&String` menjadi `&str`, yang cocok dengan definisi fungsi `hello`.

Jika Rust tidak mengimplementasikan deref coercion, kita harus menulis kode di Kode 15-13 alih-alih kode di Kode 15-12 untuk memanggil `hello` dengan nilai bertipe `&MyBox<String>`.

<figure class="listing" id="listing-15-13">
<span class="file-name">Nama file: src/main.rs</span>


```rust
{{#rustdoc_include ../listings/ch15-smart-pointers/listing-15-13/src/main.rs:here}}
```


<figcaption>Kode 15-13: Kode yang harus kita tulis jika Rust tidak memiliki deref coercion</figcaption>
</figure>

`(*m)` men-dereference `MyBox<String>` menjadi `String`. Kemudian, `&` dan `[..]` mengambil string slice dari `String` yang sama dengan keseluruhan string untuk mencocokkan signature `hello`. Kode tanpa deref coercion ini lebih sulit dibaca, ditulis, dan dipahami karena melibatkan banyak simbol. Deref coercion memungkinkan Rust menangani konversi-konversi ini untuk kita secara otomatis.

Ketika trait `Deref` didefinisikan untuk tipe-tipe yang terlibat, Rust akan menganalisis tipe-tipe tersebut dan menggunakan `Deref::deref` sebanyak yang diperlukan untuk mendapatkan reference yang cocok dengan tipe parameter. Jumlah kali `Deref::deref` perlu disisipkan diselesaikan saat kompilasi, sehingga tidak ada penalti runtime untuk memanfaatkan deref coercion!

<!-- Old headings. Do not remove or links may break. -->

<a id="how-deref-coercion-interacts-with-mutability"></a>

### Menangani Deref Coercion dengan Reference Mutable

Mirip dengan cara kamu menggunakan trait `Deref` untuk menimpa operator `*` pada reference immutable, kamu bisa menggunakan trait `DerefMut` untuk menimpa operator `*` pada reference mutable.

Rust melakukan deref coercion ketika menemukan tipe dan implementasi trait dalam tiga kasus:

1. Dari `&T` ke `&U` ketika `T: Deref<Target=U>`
2. Dari `&mut T` ke `&mut U` ketika `T: DerefMut<Target=U>`
3. Dari `&mut T` ke `&U` ketika `T: Deref<Target=U>`

Kasus pertama dan kedua sama, kecuali bahwa kasus kedua mengimplementasikan mutabilitas. Kasus pertama menyatakan bahwa jika kamu memiliki `&T`, dan `T` mengimplementasikan `Deref` ke tipe `U` tertentu, kamu bisa mendapatkan `&U` secara transparan. Kasus kedua menyatakan bahwa deref coercion yang sama terjadi untuk reference mutable.

Kasus ketiga lebih rumit: Rust juga akan mengubah reference mutable menjadi reference immutable. Tetapi kebalikannya *tidak* mungkin: reference immutable tidak akan pernah diubah menjadi reference mutable. Karena aturan peminjaman, jika kamu memiliki reference mutable, reference mutable itu harus menjadi satu-satunya reference ke data tersebut (jika tidak, program tidak akan terkompilasi). Mengubah satu reference mutable menjadi satu reference immutable tidak akan pernah melanggar aturan peminjaman. Mengubah reference immutable menjadi reference mutable akan mensyaratkan bahwa reference immutable awal itu adalah satu-satunya reference immutable ke data tersebut, sementara aturan peminjaman tidak menjamin hal itu. Oleh karena itu, Rust tidak bisa berasumsi bahwa mengubah reference immutable menjadi reference mutable itu mungkin.

[impl-trait]: ch10-02-traits.html#implementing-a-trait-on-a-type
[tuple-structs]: ch05-01-defining-structs.html#creating-different-types-with-tuple-structs
