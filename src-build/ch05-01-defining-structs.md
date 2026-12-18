## Mendefinisikan dan Membuat *Instance* Struct

*Struct* mirip dengan *tuple* yang dibahas di bagian [“Tipe Tuple”][tuples]<!-- ignore -->, karena keduanya sama-sama menyimpan beberapa nilai yang terkait. Seperti *tuple*, bagian-bagian dari sebuah *struct* dapat memiliki tipe yang berbeda-beda. Tetapi tidak seperti *tuple*, di dalam *struct* kamu akan memberi nama pada setiap bagian data, sehingga jelas apa arti dari setiap nilai. Dengan menambahkan nama-nama ini, *struct* menjadi lebih fleksibel daripada *tuple*: kamu tidak perlu bergantung pada urutan data untuk menentukan atau mengakses nilai dari sebuah *instance*.

Untuk mendefinisikan sebuah *struct*, kita tulis kata kunci `struct` dan memberi nama pada keseluruhan *struct* tersebut. Nama sebuah *struct* sebaiknya menggambarkan makna dari bagian-bagian data yang dikelompokkan bersama. Kemudian, di dalam kurung kurawal, kita mendefinisikan nama dan tipe dari bagian-bagian data tersebut, yang kita sebut _field_. Sebagai contoh, Kode 5-1 menunjukkan sebuah *struct* yang menyimpan informasi tentang akun pengguna.

<figure class="listing" id="listing-5-1">
<span class="file-name">Nama file: src/main.rs</span>


```rust
{{#rustdoc_include ../listings/ch05-using-structs-to-structure-related-data/listing-05-01/src/main.rs:here}}
```


<figcaption>Kode 5-1: Definisi struct <code>User</code></figcaption>
</figure>

Untuk menggunakan sebuah *struct* setelah kita mendefinisikannya, kita membuat sebuah *instance* dari *struct* tersebut dengan menentukan nilai konkret untuk setiap *field*. Kita membuat *instance* dengan menuliskan nama *struct* lalu menambahkan kurung kurawal yang berisi pasangan _`kunci: nilai`_, di mana kuncinya adalah nama *field* dan nilainya adalah data yang ingin kita simpan di *field* tersebut. Kita tidak harus menuliskan *field* dalam urutan yang sama dengan saat kita mendeklarasikannya di dalam *struct*. Dengan kata lain, definisi *struct* seperti templat umum untuk tipe tersebut, dan *instance* mengisi templat itu dengan data tertentu untuk membuat nilai dari tipe tersebut. Sebagai contoh, kita dapat mendeklarasikan seorang pengguna tertentu seperti ditunjukkan pada Kode 5-2.

<figure class="listing" id="listing-5-2">
<span class="file-name">Nama file: src/main.rs</span>


```rust
{{#rustdoc_include ../listings/ch05-using-structs-to-structure-related-data/listing-05-02/src/main.rs:here}}
```


<figcaption>Kode 5-2: Membuat sebuah <em>instance</em> dari <em>struct</em> <code>User</code></figcaption>
</figure>

Untuk mendapatkan nilai tertentu dari sebuah *struct*, kita menggunakan notasi titik. Sebagai contoh, untuk mengakses alamat email pengguna ini, kita menggunakan `user1.email`. Jika *instance*-nya bersifat *mutable*, kita dapat mengubah nilai dengan menggunakan notasi titik dan menugaskan nilai ke *field* tertentu. Kode 5-3 menunjukkan cara mengubah nilai di *field* `email` dari sebuah *instance* `User` yang *mutable*.

<figure class="listing" id="listing-5-3">
<span class="file-name">Nama file: src/main.rs</span>


```rust
{{#rustdoc_include ../listings/ch05-using-structs-to-structure-related-data/listing-05-03/src/main.rs:here}}
```


<figcaption>Kode 5-3: Mengubah nilai di <em>field</em> <code>email</code> dari sebuah <em>instance</em> <code>User</code></figcaption>
</figure>

Perhatikan bahwa seluruh *instance* harus bersifat *mutable*; Rust tidak mengizinkan kita hanya menandai *field* tertentu sebagai *mutable*. Seperti ekspresi lainnya, kita dapat membangun *instance* baru dari *struct* sebagai ekspresi terakhir dalam badan fungsi untuk mengembalikan *instance* baru tersebut secara implisit.

Kode 5-4 menunjukkan fungsi `build_user` yang mengembalikan *instance* `User` dengan email dan username yang diberikan. *Field* `active` diberi nilai `true`, dan `sign_in_count` diberi nilai `1`.

<figure class="listing" id="listing-5-4">
<span class="file-name">Nama file: src/main.rs</span>


```rust
{{#rustdoc_include ../listings/ch05-using-structs-to-structure-related-data/listing-05-04/src/main.rs:here}}
```


<figcaption>Kode 5-4: Fungsi <code>build_user</code> yang menerima email dan username lalu mengembalikan sebuah <em>instance</em> <code>User</code></figcaption>
</figure>

Masuk akal untuk memberi nama parameter fungsi dengan nama yang sama seperti *field* *struct*, tetapi harus mengulang nama *field* `email` dan `username` serta variabelnya sedikit merepotkan. Jika *struct* memiliki lebih banyak *field*, mengulang setiap nama akan semakin menjengkelkan. Untungnya, ada cara singkat yang praktis!

<!-- Old headings. Do not remove or links may break. -->

<a id="using-the-field-init-shorthand-when-variables-and-fields-have-the-same-name"></a>

### Menggunakan *Field Init Shorthand*

Karena nama parameter dan nama *field* *struct* di Kode 5-4 persis sama, kita bisa menggunakan sintaks *field init shorthand* untuk menulis ulang `build_user` sehingga perilakunya tetap sama tetapi tidak ada pengulangan `username` dan `email`, seperti ditunjukkan pada Kode 5-5.

<figure class="listing" id="listing-5-5">
<span class="file-name">Nama file: src/main.rs</span>


```rust
{{#rustdoc_include ../listings/ch05-using-structs-to-structure-related-data/listing-05-05/src/main.rs:here}}
```


<figcaption>Kode 5-5: Fungsi <code>build_user</code> yang menggunakan <em>field init shorthand</em> karena parameter <code>username</code> dan <code>email</code> memiliki nama yang sama dengan <em>field</em> <em>struct</em></figcaption>
</figure>

Di sini, kita membuat *instance* baru dari *struct* `User`, yang memiliki *field* bernama `email`. Kita ingin mengatur nilai *field* `email` ke nilai dalam parameter `email` dari fungsi `build_user`. Karena *field* `email` dan parameter `email` memiliki nama yang sama, kita hanya perlu menulis `email` alih-alih `email: email`.

<!-- Old headings. Do not remove or links may break. -->

<a id="creating-instances-from-other-instances-with-struct-update-syntax"></a>

### Membuat *Instance* dengan *Struct Update Syntax*

Sering kali berguna untuk membuat *instance* baru dari sebuah *struct* yang sebagian besar nilainya diambil dari *instance* lain dengan tipe yang sama, tetapi mengubah beberapa nilainya. Kamu dapat melakukannya menggunakan *struct update syntax*.

Pertama, di Kode 5-6 kita menunjukkan cara membuat *instance* `User` baru di `user2` dengan cara biasa, tanpa *update syntax*. Kita mengatur nilai baru untuk `email`, tetapi selebihnya menggunakan nilai yang sama dari `user1` yang kita buat di Kode 5-2.

<figure class="listing" id="listing-5-6">
<span class="file-name">Nama file: src/main.rs</span>


```rust
{{#rustdoc_include ../listings/ch05-using-structs-to-structure-related-data/listing-05-06/src/main.rs:here}}
```


<figcaption>Kode 5-6: Membuat <em>instance</em> <code>User</code> baru dengan menggunakan semua nilai dari <code>user1</code> kecuali satu</figcaption>
</figure>

Dengan menggunakan *struct update syntax*, kita bisa mencapai efek yang sama dengan kode yang lebih sedikit, seperti ditunjukkan pada Kode 5-7. Sintaks `..` menentukan bahwa *field* sisanya yang tidak diatur secara eksplisit harus memiliki nilai yang sama dengan *field* dari *instance* yang diberikan.

<figure class="listing" id="listing-5-7">
<span class="file-name">Nama file: src/main.rs</span>


```rust
{{#rustdoc_include ../listings/ch05-using-structs-to-structure-related-data/listing-05-07/src/main.rs:here}}
```


<figcaption>Kode 5-7: Menggunakan <em>struct update syntax</em> untuk mengatur nilai <code>email</code> baru untuk sebuah <em>instance</em> <code>User</code>, tetapi menggunakan sisa nilai dari <code>user1</code></figcaption>
</figure>

Kode di Kode 5-7 juga membuat sebuah *instance* di `user2` yang memiliki nilai `email` yang berbeda, tetapi memiliki nilai yang sama untuk *field* `username`, `active`, dan `sign_in_count` dari `user1`. `..user1` harus ditulis paling akhir untuk menentukan bahwa *field* yang tersisa harus mendapatkan nilainya dari *field* yang sesuai di `user1`. Tetapi kita dapat memilih untuk menentukan nilai untuk sebanyak field yang kita inginkan dalam urutan apa pun, tanpa bergantung pada urutan *field* dalam definisi *struct*.

Perhatikan bahwa *struct update syntax* menggunakan `=` seperti penugasan; ini karena data tersebut dipindahkan, sama seperti yang kita lihat di bagian [“Variabel dan Data yang Berinteraksi dengan *Move*”][move]<!-- ignore -->. Dalam contoh ini, kita tidak bisa lagi menggunakan `user1` setelah membuat `user2`, karena `String` di *field* `username` milik `user1` telah dipindahkan ke `user2`. Jika kita memberi `user2` nilai `String` baru untuk `email` dan `username`, dan dengan demikian hanya menggunakan nilai `active` dan `sign_in_count` dari `user1`, maka `user1` akan tetap valid setelah membuat `user2`. Baik `active` maupun `sign_in_count` adalah tipe yang mengimplementasikan *trait* `Copy`, sehingga perilaku yang kita bahas di bagian [“Data yang Hanya di *Stack*: *Copy*”][copy]<!-- ignore --> akan berlaku. Kita juga masih bisa menggunakan `user1.email` dalam contoh ini, karena nilainya tidak dipindahkan keluar dari `user1`.

<!-- Old headings. Do not remove or links may break. -->

<a id="using-tuple-structs-without-named-fields-to-create-different-types"></a>

### Membuat Tipe Berbeda dengan *Tuple Struct*

Rust juga mendukung *struct* yang tampak mirip dengan *tuple*, yang disebut _tuple struct_. *Tuple struct* memiliki makna tambahan yang diberikan oleh nama *struct*, tetapi *field*-nya tidak memiliki nama; yang ada hanyalah tipe dari setiap *field*. *Tuple struct* berguna ketika kamu ingin memberi nama pada keseluruhan *tuple* dan membuat *tuple* tersebut menjadi tipe yang berbeda dari *tuple* lain, serta ketika memberi nama pada setiap *field* seperti pada *struct* biasa akan terlalu bertele-tele atau berlebihan.

Untuk mendefinisikan *tuple struct*, mulailah dengan kata kunci `struct` dan nama *struct*, diikuti dengan tipe-tipe dalam *tuple*. Sebagai contoh, di sini kita mendefinisikan dan menggunakan dua *tuple struct* bernama `Color` dan `Point`:

<figure class="listing">
<span class="file-name">Nama file: src/main.rs</span>


```rust
{{#rustdoc_include ../listings/ch05-using-structs-to-structure-related-data/no-listing-01-tuple-structs/src/main.rs}}
```


</figure>

Perhatikan bahwa nilai `black` dan `origin` memiliki tipe yang berbeda karena keduanya adalah *instance* dari *tuple struct* yang berbeda. Setiap *struct* yang kamu definisikan adalah tipenya sendiri, meskipun *field* di dalam *struct* tersebut mungkin memiliki tipe yang sama. Sebagai contoh, fungsi yang menerima parameter bertipe `Color` tidak dapat menerima `Point` sebagai argumen, meskipun kedua tipe tersebut sama-sama terdiri dari tiga nilai `i32`. Selain itu, *instance* *tuple struct* mirip dengan *tuple* karena kamu dapat men-destrukturisasinya menjadi bagian-bagian individualnya, dan kamu dapat menggunakan `.` diikuti dengan indeks untuk mengakses nilai individual. Tidak seperti *tuple*, *tuple struct* mengharuskan kamu menyebutkan nama tipe *struct* ketika melakukan destrukturisasi. Sebagai contoh, kita akan menulis `let Point(x, y, z) = origin;` untuk men-destrukturisasi nilai pada titik `origin` ke dalam variabel bernama `x`, `y`, dan `z`.

<!-- Old headings. Do not remove or links may break. -->

<a id="unit-like-structs-without-any-fields"></a>

### Mendefinisikan *Unit-Like Struct*

Kamu juga bisa mendefinisikan *struct* yang tidak memiliki *field* sama sekali! Ini disebut _unit-like struct_ karena perilakunya mirip dengan `()`, tipe *unit* yang kita sebutkan di bagian [“Tipe Tuple”][tuples]<!-- ignore -->. *Unit-like struct* dapat berguna ketika kamu perlu mengimplementasikan sebuah *trait* pada suatu tipe tetapi tidak memiliki data apa pun yang ingin disimpan di dalam tipe itu sendiri. Kita akan membahas *trait* di Bab 10. Berikut contoh mendeklarasikan dan membuat *instance* dari *unit struct* bernama `AlwaysEqual`:

<figure class="listing">
<span class="file-name">Nama file: src/main.rs</span>


```rust
{{#rustdoc_include ../listings/ch05-using-structs-to-structure-related-data/no-listing-04-unit-like-structs/src/main.rs}}
```


</figure>

Untuk mendefinisikan `AlwaysEqual`, kita menggunakan kata kunci `struct`, nama yang kita inginkan, lalu titik koma. Tidak perlu kurung kurawal atau tanda kurung! Kemudian, kita bisa mendapatkan *instance* dari `AlwaysEqual` di variabel `subject` dengan cara yang serupa: menggunakan nama yang sudah kita definisikan, tanpa kurung kurawal atau tanda kurung. Bayangkan bahwa nanti kita akan mengimplementasikan perilaku untuk tipe ini sedemikian rupa sehingga setiap *instance* `AlwaysEqual` selalu sama dengan setiap *instance* dari tipe lain mana pun, mungkin agar memiliki hasil yang sudah diketahui untuk keperluan pengujian. Kita tidak memerlukan data apa pun untuk mengimplementasikan perilaku tersebut! Kamu akan melihat di Bab 10 cara mendefinisikan *trait* dan mengimplementasikannya pada tipe apa pun, termasuk *unit-like struct*.

> ### Kepemilikan Data *Struct*
>
> Dalam definisi *struct* `User` di Kode 5-1, kita menggunakan tipe `String` yang dimiliki, bukan tipe *string slice* `&str`. Ini adalah pilihan yang disengaja karena kita ingin setiap *instance* dari *struct* ini memiliki seluruh datanya sendiri dan data tersebut valid selama seluruh *struct* valid.
>
> Struct juga bisa menyimpan referensi ke data yang dimiliki oleh sesuatu yang lain, tetapi untuk melakukannya dibutuhkan penggunaan _lifetime_, sebuah fitur Rust yang akan kita bahas di Bab 10. *Lifetime* memastikan bahwa data yang direferensikan oleh sebuah *struct* valid selama *struct* tersebut ada. Misalkan kamu mencoba menyimpan referensi di dalam *struct* tanpa menentukan *lifetime*, seperti kode berikut di *src/main.rs*; ini tidak akan berhasil:
>
> <Listing file-name="src/main.rs">
>
> <!-- CAN'T EXTRACT SEE https://github.com/rust-lang/mdBook/issues/1127 -->
>
> ```rust,ignore,does_not_compile
> struct User {
>     active: bool,
>     username: &str,
>     email: &str,
>     sign_in_count: u64,
> }
>
> fn main() {
>     let user1 = User {
>         active: true,
>         username: "someusername123",
>         email: "someone@example.com",
>         sign_in_count: 1,
>     };
> }
> ```
>
> </Listing>
>
> Kompilator akan mengeluhkan bahwa ia membutuhkan *lifetime specifier*:
>
> ```console
> $ cargo run
>    Compiling structs v0.1.0 (file:///projects/structs)
> error[E0106]: missing lifetime specifier
>  --> src/main.rs:3:15
>   |
> 3 |     username: &str,
>   |               ^ expected named lifetime parameter
>   |
> help: consider introducing a named lifetime parameter
>   |
> 1 ~ struct User<'a> {
> 2 |     active: bool,
> 3 ~     username: &'a str,
>   |
>
> error[E0106]: missing lifetime specifier
>  --> src/main.rs:4:12
>   |
> 4 |     email: &str,
>   |            ^ expected named lifetime parameter
>   |
> help: consider introducing a named lifetime parameter
>   |
> 1 ~ struct User<'a> {
> 2 |     active: bool,
> 3 |     username: &str,
> 4 ~     email: &'a str,
>   |
>
> For more information about this error, try `rustc --explain E0106`.
> error: could not compile `structs` (bin "structs") due to 2 previous errors
> ```
>
> Di Bab 10, kita akan membahas cara memperbaiki error ini agar kamu bisa menyimpan referensi di dalam *struct*, tetapi untuk saat ini, kita akan memperbaiki error seperti ini dengan menggunakan tipe yang dimiliki seperti `String` alih-alih referensi seperti `&str`.

<!-- manual-regeneration
for the error above
after running update-rustc.sh:
pbcopy < listings/ch05-using-structs-to-structure-related-data/no-listing-02-reference-in-struct/output.txt
paste above
add `> ` before every line -->

[tuples]: ch03-02-data-types.html#the-tuple-type
[move]: ch04-01-what-is-ownership.html#variables-and-data-interacting-with-move
[copy]: ch04-01-what-is-ownership.html#stack-only-data-copy
