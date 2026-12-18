## Method

*Method* mirip dengan fungsi: kita mendeklarasikannya dengan kata kunci `fn` dan sebuah nama, mereka dapat memiliki parameter dan nilai kembalian, serta berisi beberapa kode yang dijalankan ketika *method* tersebut dipanggil dari tempat lain. Tidak seperti fungsi, *method* didefinisikan dalam konteks sebuah *struct* (atau sebuah *enum* atau *trait object*, yang masing-masing kita bahas di [Bab 6][enums]<!-- ignore --> dan [Bab 18][trait-objects]<!-- ignore -->), dan parameter pertamanya selalu `self`, yang merepresentasikan *instance* dari *struct* tempat *method* itu dipanggil.

<!-- Old headings. Do not remove or links may break. -->

<a id="defining-methods"></a>

### Sintaks *Method*

Mari kita ubah fungsi `area` yang memiliki *instance* `Rectangle` sebagai parameter, dan sebagai gantinya buat sebuah *method* `area` yang didefinisikan pada *struct* `Rectangle`, seperti ditunjukkan pada Kode 5-13.

<figure class="listing" id="listing-5-13">
<span class="file-name">Nama file: src/main.rs</span>


```rust
{{#rustdoc_include ../listings/ch05-using-structs-to-structure-related-data/listing-05-13/src/main.rs}}
```


<figcaption>Kode 5-13: Mendefinisikan <em>method</em> <code>area</code> pada <em>struct</em> <code>Rectangle</code></figcaption>
</figure>

Untuk mendefinisikan fungsi dalam konteks `Rectangle`, kita memulai sebuah blok `impl` (*implementation*) untuk `Rectangle`. Semua yang berada di dalam blok `impl` ini akan terkait dengan tipe `Rectangle`. Kemudian, kita memindahkan fungsi `area` ke dalam kurung kurawal `impl` dan mengubah parameter pertama (dan dalam kasus ini, satu-satunya parameter) menjadi `self` di dalam tanda tangan maupun di mana pun dalam badan fungsi. Di `main`, tempat kita sebelumnya memanggil fungsi `area` dan mengirim `rect1` sebagai argumen, kita sekarang bisa menggunakan *sintaks method* untuk memanggil *method* `area` pada *instance* `Rectangle` kita. Sintaks *method* ditulis setelah sebuah *instance*: kita menambahkan titik, diikuti nama *method*, tanda kurung, dan argumen apa pun.

Dalam tanda tangan untuk `area`, kita menggunakan `&self` alih-alih `rectangle: &Rectangle`. `&self` sebenarnya singkatan dari `self: &Self`. Di dalam blok `impl`, tipe `Self` adalah alias untuk tipe yang menjadi target blok `impl` tersebut. *Method* harus memiliki parameter bernama `self` bertipe `Self` sebagai parameter pertamanya, sehingga Rust memungkinkan kamu menyingkatnya dengan hanya menulis nama `self` di posisi parameter pertama. Perhatikan bahwa kita tetap perlu menggunakan `&` di depan singkatan `self` untuk menunjukkan bahwa *method* ini meminjam *instance* `Self`, sama seperti yang kita lakukan pada `rectangle: &Rectangle`. *Method* dapat mengambil kepemilikan `self`, meminjam `self` secara *immutable* seperti yang kita lakukan di sini, atau meminjam `self` secara *mutable*, sama seperti mereka dapat melakukannya pada parameter lain.

Kita memilih `&self` di sini karena alasan yang sama dengan kita menggunakan `&Rectangle` pada versi fungsi: kita tidak ingin mengambil kepemilikan, dan kita hanya ingin membaca data di dalam *struct*, bukan menulisnya. Jika kita ingin mengubah *instance* tempat kita memanggil *method* sebagai bagian dari apa yang dilakukan *method* tersebut, kita akan menggunakan `&mut self` sebagai parameter pertama. Memiliki *method* yang mengambil kepemilikan *instance* dengan hanya menggunakan `self` sebagai parameter pertama itu jarang terjadi; teknik ini biasanya digunakan ketika *method* mengubah `self` menjadi sesuatu yang lain dan kamu ingin mencegah pemanggil menggunakan *instance* asli setelah transformasi tersebut.

Alasan utama menggunakan *method* alih-alih fungsi, selain menyediakan sintaks *method* dan tidak perlu mengulang tipe `self` di setiap tanda tangan *method*, adalah untuk organisasi. Kita telah menempatkan semua hal yang bisa kita lakukan dengan sebuah *instance* dari suatu tipe dalam satu blok `impl`, daripada membiarkan pengguna kode kita di masa depan mencari kemampuan `Rectangle` di berbagai tempat dalam pustaka yang kita sediakan.

Perhatikan bahwa kita boleh memberi sebuah *method* nama yang sama dengan salah satu *field* *struct*. Sebagai contoh, kita dapat mendefinisikan sebuah *method* pada `Rectangle` yang juga bernama `width`:

<figure class="listing">
<span class="file-name">Nama file: src/main.rs</span>


```rust
{{#rustdoc_include ../listings/ch05-using-structs-to-structure-related-data/no-listing-06-method-field-interaction/src/main.rs:here}}
```


</figure>

Di sini, kita memilih untuk membuat *method* `width` mengembalikan `true` jika nilai di *field* `width` dari *instance* lebih besar dari `0` dan `false` jika nilainya `0`: kita bisa menggunakan sebuah *field* di dalam *method* dengan nama yang sama untuk tujuan apa pun. Di `main`, ketika kita menulis `rect1.width` diikuti tanda kurung, Rust tahu bahwa yang kita maksud adalah *method* `width`. Ketika kita tidak menggunakan tanda kurung, Rust tahu bahwa yang kita maksud adalah *field* `width`.

Seringkali, tetapi tidak selalu, ketika kita memberi sebuah *method* nama yang sama dengan sebuah *field*, kita ingin *method* tersebut hanya mengembalikan nilai di dalam *field* dan tidak melakukan apa pun lagi. *Method* seperti ini disebut _getter_, dan Rust tidak mengimplementasikannya secara otomatis untuk *field* *struct* seperti yang dilakukan beberapa bahasa lain. *Getter* berguna karena kamu bisa membuat *field* bersifat *private* tetapi *method*-nya *public*, sehingga memungkinkan akses hanya-baca ke *field* tersebut sebagai bagian dari API publik tipe itu. Kita akan membahas apa itu *public* dan *private* serta cara menandai *field* atau *method* sebagai *public* atau *private* di [Bab 7][public]<!-- ignore -->.

> ### Di Mana Operator `->`?
>
> Di C dan C++, dua operator berbeda digunakan untuk memanggil *method*: kamu menggunakan `.` jika kamu memanggil *method* langsung pada objek, dan `->` jika kamu memanggil *method* pada sebuah *pointer* ke objek dan perlu men-*dereference* *pointer* tersebut terlebih dahulu. Dengan kata lain, jika `object` adalah sebuah *pointer*, `object->something()` mirip dengan `(*object).something()`.
>
> Rust tidak memiliki padanan dari operator `->`; sebagai gantinya, Rust memiliki fitur yang disebut _automatic referencing and dereferencing_ (referensi dan dereferensi otomatis). Pemanggilan *method* adalah salah satu dari sedikit tempat di Rust yang memiliki perilaku ini.
>
> Berikut cara kerjanya: ketika kamu memanggil *method* dengan `object.something()`, Rust secara otomatis menambahkan `&`, `&mut`, atau `*` sehingga `object` cocok dengan tanda tangan *method* tersebut. Dengan kata lain, berikut ini sama:
>
> <!-- CAN'T EXTRACT SEE BUG https://github.com/rust-lang/mdBook/issues/1127 -->
>
> ```rust
> # #[derive(Debug,Copy,Clone)]
> # struct Point {
> #     x: f64,
> #     y: f64,
> # }
> #
> # impl Point {
> #    fn distance(&self, other: &Point) -> f64 {
> #        let x_squared = f64::powi(other.x - self.x, 2);
> #        let y_squared = f64::powi(other.y - self.y, 2);
> #
> #        f64::sqrt(x_squared + y_squared)
> #    }
> # }
> # let p1 = Point { x: 0.0, y: 0.0 };
> # let p2 = Point { x: 5.0, y: 6.5 };
> p1.distance(&p2);
> (&p1).distance(&p2);
> ```
>
> Yang pertama terlihat jauh lebih bersih. Perilaku referensi otomatis ini bekerja karena *method* memiliki penerima (*receiver*) yang jelas, yaitu tipe dari `self`. Dengan receiver dan nama sebuah *method*, Rust dapat menentukan secara pasti apakah *method* itu membaca (`&self`), memutasi (`&mut self`), atau mengonsumsi (`self`). Fakta bahwa Rust membuat peminjaman bersifat implisit untuk receiver *method* adalah bagian besar dari upaya membuat kepemilikan mudah digunakan dalam praktik.

### *Method* dengan Lebih Banyak Parameter

Mari kita latih penggunaan *method* dengan mengimplementasikan *method* kedua pada *struct* `Rectangle`. Kali ini kita ingin sebuah *instance* `Rectangle` menerima *instance* `Rectangle` lain dan mengembalikan `true` jika `Rectangle` kedua dapat muat sepenuhnya di dalam `self` (`Rectangle` pertama); jika tidak, ia harus mengembalikan `false`. Artinya, setelah kita mendefinisikan *method* `can_hold`, kita ingin dapat menulis program seperti yang ditunjukkan pada Kode 5-14.

<figure class="listing" id="listing-5-14">
<span class="file-name">Nama file: src/main.rs</span>


```rust,ignore
{{#rustdoc_include ../listings/ch05-using-structs-to-structure-related-data/listing-05-14/src/main.rs}}
```


<figcaption>Kode 5-14: Menggunakan <em>method</em> <code>can_hold</code> yang belum ditulis</figcaption>
</figure>

Keluaran yang diharapkan akan terlihat seperti berikut, karena kedua dimensi `rect2` lebih kecil daripada dimensi `rect1`, tetapi `rect3` lebih lebar daripada `rect1`:

```text
Can rect1 hold rect2? true
Can rect1 hold rect3? false
```

Kita tahu bahwa kita ingin mendefinisikan sebuah *method*, jadi *method* tersebut akan berada di dalam blok `impl Rectangle`. Nama *method* akan menjadi `can_hold`, dan ia akan menerima *immutable borrow* dari `Rectangle` lain sebagai parameter. Kita dapat mengetahui tipe parameter tersebut dengan melihat kode yang memanggil *method*: `rect1.can_hold(&rect2)` mengirimkan `&rect2`, yaitu *immutable borrow* ke `rect2`, sebuah *instance* dari `Rectangle`. Ini masuk akal karena kita hanya perlu membaca `rect2` (bukan menulis, yang berarti kita membutuhkan *mutable borrow*), dan kita ingin `main` tetap memiliki kepemilikan atas `rect2` sehingga kita dapat menggunakannya lagi setelah memanggil *method* `can_hold`. Nilai kembalian dari `can_hold` akan berupa Boolean, dan implementasinya akan memeriksa apakah lebar dan tinggi dari `self` masing-masing lebih besar daripada lebar dan tinggi dari `Rectangle` lain. Mari kita tambahkan *method* `can_hold` yang baru ke blok `impl` dari Kode 5-13, seperti ditunjukkan pada Kode 5-15.

<figure class="listing" id="listing-5-15">
<span class="file-name">Nama file: src/main.rs</span>


```rust
{{#rustdoc_include ../listings/ch05-using-structs-to-structure-related-data/listing-05-15/src/main.rs:here}}
```


<figcaption>Kode 5-15: Mengimplementasikan <em>method</em> <code>can_hold</code> pada <code>Rectangle</code> yang menerima <em>instance</em> <code>Rectangle</code> lain sebagai parameter</figcaption>
</figure>

Ketika kita menjalankan kode ini dengan fungsi `main` dari Kode 5-14, kita akan mendapatkan keluaran yang diinginkan. *Method* dapat menerima beberapa parameter yang kita tambahkan ke dalam tanda tangan setelah parameter `self`, dan parameter-parameter tersebut bekerja seperti parameter pada fungsi.

### *Associated Function*

Semua fungsi yang didefinisikan di dalam blok `impl` disebut _associated function_ karena terkait dengan tipe yang namanya ditulis setelah `impl`. Kita dapat mendefinisikan *associated function* yang tidak memiliki `self` sebagai parameter pertamanya (sehingga bukan *method*) karena mereka tidak memerlukan *instance* dari tipe tersebut untuk bekerja. Kita sudah pernah menggunakan satu fungsi seperti ini: fungsi `String::from` yang didefinisikan pada tipe `String`.

*Associated function* yang bukan *method* sering digunakan sebagai konstruktor yang mengembalikan *instance* baru dari *struct*. Fungsi-fungsi ini sering dinamai `new`, tetapi `new` bukanlah nama khusus dan tidak tertanam dalam bahasa. Sebagai contoh, kita bisa memilih untuk menyediakan *associated function* bernama `square` yang menerima satu parameter dimensi dan menggunakannya sebagai lebar dan tinggi sekaligus, sehingga memudahkan pembuatan `Rectangle` berbentuk persegi daripada harus menuliskan nilai yang sama dua kali:

<span class="filename">Nama file: src/main.rs</span>

```rust
{{#rustdoc_include ../listings/ch05-using-structs-to-structure-related-data/no-listing-03-associated-functions/src/main.rs:here}}
```

Kata kunci `Self` di tipe kembalian dan di dalam badan fungsi adalah alias untuk tipe yang muncul setelah kata kunci `impl`, yang dalam kasus ini adalah `Rectangle`.

Untuk memanggil *associated function* ini, kita menggunakan sintaks `::` dengan nama *struct*; `let sq = Rectangle::square(3);` adalah contohnya. Fungsi ini berada dalam *namespace* milik *struct* tersebut: sintaks `::` digunakan baik untuk *associated function* maupun untuk *namespace* yang dibuat oleh modul. Kita akan membahas modul di [Bab 7][modules]<!-- ignore -->.

### Beberapa Blok `impl`

Setiap *struct* diizinkan memiliki beberapa blok `impl`. Sebagai contoh, Kode 5-15 setara dengan kode yang ditunjukkan pada Kode 5-16, yang memiliki setiap *method* dalam blok `impl`-nya sendiri.

<figure class="listing" id="listing-5-16">


```rust
{{#rustdoc_include ../listings/ch05-using-structs-to-structure-related-data/listing-05-16/src/main.rs:here}}
```


<figcaption>Kode 5-16: Menulis ulang Kode 5-15 menggunakan beberapa blok <code>impl</code></figcaption>
</figure>

Tidak ada alasan untuk memisahkan *method* ini ke dalam beberapa blok `impl` di sini, tetapi sintaks ini valid. Kita akan melihat kasus di mana beberapa blok `impl` berguna di Bab 10, ketika kita membahas tipe generik dan *trait*.

## Ringkasan

*Struct* memungkinkanmu membuat tipe kustom yang bermakna untuk domain kamu. Dengan menggunakan *struct*, kamu dapat menjaga agar bagian-bagian data yang terkait tetap terhubung satu sama lain dan memberi nama pada setiap bagian untuk membuat kodemu jelas. Di dalam blok `impl`, kamu dapat mendefinisikan fungsi yang terkait dengan tipemu, dan *method* adalah jenis *associated function* yang memungkinkanmu menentukan perilaku yang dimiliki oleh *instance* dari *struct*-mu.

Tetapi *struct* bukan satu-satunya cara untuk membuat tipe kustom: mari beralih ke fitur *enum* di Rust untuk menambahkan alat lain ke dalam kotak perkakasmu.

[enums]: ch06-00-enums.html
[trait-objects]: ch18-02-trait-objects.md
[public]: ch07-03-paths-for-referring-to-an-item-in-the-module-tree.html#exposing-paths-with-the-pub-keyword
[modules]: ch07-02-defining-modules-to-control-scope-and-privacy.html
