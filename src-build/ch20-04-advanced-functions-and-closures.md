## Fungsi dan *Closure* Lanjutan

Bagian ini membahas beberapa fitur lanjutan yang berkaitan dengan fungsi dan
*closure*, termasuk *function pointer* dan mengembalikan *closure*.

### *Function Pointer*

Kita sudah membahas cara meneruskan *closure* ke fungsi; kamu juga bisa meneruskan
fungsi biasa ke fungsi! Teknik ini berguna ketika kamu ingin meneruskan fungsi yang
sudah kamu definisikan alih-alih mendefinisikan *closure* baru. Fungsi akan
dikonversi (*coerce*) ke tipe `fn` (dengan huruf _f_ kecil), yang jangan
disamakan dengan trait *closure* `Fn`. Tipe `fn` disebut _function pointer_.
Meneruskan fungsi dengan *function pointer* memungkinkanmu menggunakan fungsi
sebagai argumen untuk fungsi lain.

Sintaks untuk menyatakan bahwa sebuah parameter adalah *function pointer* mirip
dengan sintaks untuk *closure*, seperti yang ditunjukkan pada Kode 20-28, di mana
kita mendefinisikan fungsi `add_one` yang menambahkan 1 ke parameternya. Fungsi
`do_twice` menerima dua parameter: sebuah *function pointer* ke fungsi apa pun yang
menerima parameter `i32` dan mengembalikan `i32`, serta satu nilai `i32`. Fungsi
`do_twice` memanggil fungsi `f` dua kali, dengan meneruskan nilai `arg`, lalu
menjumlahkan kedua hasil pemanggilan fungsi tersebut. Fungsi `main` memanggil
`do_twice` dengan argumen `add_one` dan `5`.

<figure class="listing" id="listing-20-28">
<span class="file-name">Nama file: src/main.rs</span>


```rust
{{#rustdoc_include ../listings/ch20-advanced-features/listing-20-28/src/main.rs}}
```


<figcaption>Kode 20-28: Menggunakan tipe <code>fn</code> untuk menerima <em>function pointer</em> sebagai argumen</figcaption>
</figure>

Kode ini mencetak `The answer is: 12`. Kita menyatakan bahwa parameter `f` pada
`do_twice` adalah `fn` yang menerima satu parameter bertipe `i32` dan mengembalikan
`i32`. Kita kemudian bisa memanggil `f` di dalam badan `do_twice`. Di `main`, kita
bisa meneruskan nama fungsi `add_one` sebagai argumen pertama untuk `do_twice`.

Berbeda dengan *closure*, `fn` adalah sebuah tipe, bukan trait, sehingga kita
menuliskan `fn` langsung sebagai tipe parameter, alih-alih mendeklarasikan parameter
tipe *generic* dengan salah satu trait `Fn` sebagai *trait bound*.

*Function pointer* mengimplementasikan ketiga trait *closure* (`Fn`, `FnMut`, dan
`FnOnce`), yang berarti kamu selalu bisa meneruskan *function pointer* sebagai
argumen untuk fungsi yang mengharapkan *closure*. Cara terbaik adalah menulis fungsi
dengan tipe *generic* dan salah satu trait *closure*, sehingga fungsimu bisa
menerima fungsi maupun *closure*.

Meskipun demikian, salah satu contoh ketika kamu hanya ingin menerima `fn` dan bukan
*closure* adalah ketika berinteraksi dengan kode eksternal yang tidak memiliki
*closure*: Fungsi C bisa menerima fungsi sebagai argumen, tetapi C tidak memiliki
*closure*.

Sebagai contoh tempat kamu bisa menggunakan *closure* yang didefinisikan secara
langsung (*inline*) atau fungsi yang bernama, mari kita lihat penggunaan *method*
`map` yang disediakan oleh trait `Iterator` dari standar library. Untuk menggunakan
*method* `map` guna mengubah *vector* angka menjadi *vector* *string*, kita bisa
menggunakan *closure*, seperti pada Kode 20-29.

<figure class="listing" id="listing-20-29">


```rust
{{#rustdoc_include ../listings/ch20-advanced-features/listing-20-29/src/main.rs:here}}
```


<figcaption>Kode 20-29: Menggunakan <em>closure</em> dengan <em>method</em> <code>map</code> untuk mengubah angka menjadi string</figcaption>
</figure>

Atau, kita bisa menamai sebuah fungsi sebagai argumen untuk `map` alih-alih
*closure*. Kode 20-30 menunjukkan bagaimana bentuknya.

<figure class="listing" id="listing-20-30">


```rust
{{#rustdoc_include ../listings/ch20-advanced-features/listing-20-30/src/main.rs:here}}
```


<figcaption>Kode 20-30: Menggunakan fungsi <code>String::to_string</code> dengan <em>method</em> <code>map</code> untuk mengubah angka menjadi string</figcaption>
</figure>

Perhatikan bahwa kita harus menggunakan sintaks lengkap yang sudah kita bahas di
bagian ["Advanced Traits"][advanced-traits]<!-- ignore -->, karena ada beberapa fungsi
yang tersedia dengan nama `to_string`.

Di sini, kita menggunakan fungsi `to_string` yang didefinisikan dalam trait
`ToString`, yang telah diimplementasikan oleh standar library untuk tipe apa pun yang
mengimplementasikan `Display`.

Ingat dari bagian ["Enum Values"][enum-values]<!-- ignore --> di Bab 6 bahwa nama setiap
varian enum yang kita definisikan juga menjadi fungsi inisialisasi. Kita bisa
menggunakan fungsi inisialisasi ini sebagai *function pointer* yang mengimplementasikan
trait *closure*, yang berarti kita bisa menentukan fungsi inisialisasi sebagai argumen
untuk *method* yang menerima *closure*, seperti terlihat pada Kode 20-31.

<figure class="listing" id="listing-20-31">


```rust
{{#rustdoc_include ../listings/ch20-advanced-features/listing-20-31/src/main.rs:here}}
```


<figcaption>Kode 20-31: Menggunakan inisialisasi enum dengan <em>method</em> <code>map</code> untuk membuat instans <code>Status</code> dari angka</figcaption>
</figure>

Di sini, kita membuat instans `Status::Value` menggunakan setiap nilai `u32` dalam
rentang yang di-*map*, dengan fungsi inisialisasi `Status::Value`. Sebagian orang
lebih menyukai gaya ini dan sebagian lainnya lebih suka menggunakan *closure*. Keduanya
dikompilasi menjadi kode yang sama, jadi gunakan gaya mana pun yang lebih jelas bagimu.

### Mengembalikan *Closure*

*Closure* direpresentasikan oleh trait, yang berarti kamu tidak bisa langsung
mengembalikan *closure*. Dalam sebagian besar kasus ketika kamu ingin mengembalikan
sebuah trait, kamu bisa menggunakan tipe konkret yang mengimplementasikan trait
tersebut sebagai nilai kembalian fungsi. Namun, biasanya kamu tidak bisa melakukan
hal itu dengan *closure* karena *closure* tidak memiliki tipe konkret yang bisa
dikembalikan; misalnya, kamu tidak diizinkan menggunakan *function pointer* `fn`
sebagai tipe kembalian jika *closure* menangkap nilai apa pun dari lingkupnya.

Sebagai gantinya, kamu biasanya akan menggunakan sintaks `impl Trait` yang sudah kita
pelajari di Bab 10. Kamu bisa mengembalikan tipe fungsi apa pun, menggunakan `Fn`,
`FnOnce`, dan `FnMut`. Sebagai contoh, kode pada Kode 20-32 akan terkompilasi dengan
baik.

<figure class="listing" id="listing-20-32">


```rust
{{#rustdoc_include ../listings/ch20-advanced-features/listing-20-32/src/lib.rs}}
```


<figcaption>Kode 20-32: Mengembalikan <em>closure</em> dari fungsi menggunakan sintaks <code>impl Trait</code></figcaption>
</figure>

Namun, seperti yang kita catat di bagian ["Inferring and Annotating Closure
Types"][closure-types]<!-- ignore --> di Bab 13, setiap *closure* juga merupakan tipe
yang unik. Jika kamu perlu bekerja dengan beberapa fungsi yang memiliki tanda tangan
sama tetapi implementasi berbeda, kamu perlu menggunakan *trait object* untuk
fungsi-fungsi tersebut. Perhatikan apa yang terjadi jika kamu menulis kode seperti
yang ditunjukkan pada Kode 20-33.

<figure class="listing" id="listing-20-33">
<span class="file-name">Nama file: src/main.rs</span>


```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch20-advanced-features/listing-20-33/src/main.rs}}
```


<figcaption>Kode 20-33: Membuat <code>Vec&lt;T&gt;</code> dari <em>closure</em> yang didefinisikan oleh fungsi yang mengembalikan tipe <code>impl Fn</code></figcaption>
</figure>

Di sini kita memiliki dua fungsi, `returns_closure` dan `returns_initialized_closure`,
yang keduanya mengembalikan `impl Fn(i32) -> i32`. Perhatikan bahwa *closure* yang
mereka kembalikan berbeda, meskipun mengimplementasikan tipe yang sama. Jika kita
mencoba mengompilasinya, Rust memberi tahu kita bahwa kode ini tidak akan berfungsi:

```text
{{#include ../listings/ch20-advanced-features/listing-20-33/output.txt}}
```

Pesan error tersebut memberi tahu kita bahwa setiap kali kita mengembalikan `impl
Trait`, Rust membuat sebuah _opaque type_ yang unik, yaitu tipe yang detailnya tidak
dapat kita lihat dari hal yang dibangun Rust untuk kita, dan kita juga tidak bisa
menebak tipe yang akan dihasilkan Rust untuk kita tulis sendiri. Jadi, meskipun fungsi-
fungsi ini mengembalikan *closure* yang mengimplementasikan trait yang sama,
yaitu `Fn(i32) -> i32`, tipe opaque yang dihasilkan Rust untuk masing-masing
fungsi itu berbeda. (Ini mirip dengan cara Rust menghasilkan tipe konkret yang
berbeda untuk *async block* yang berbeda meskipun tipe keluarannya sama, seperti yang
kita lihat di bagian ["The `Pin` Type and the `Unpin` Trait"][future-types]<!-- ignore -->
di Bab 17.) Kita sudah beberapa kali melihat solusi untuk masalah ini: Kita bisa
menggunakan *trait object*, seperti pada Kode 20-34.

<figure class="listing" id="listing-20-34">


```rust
{{#rustdoc_include ../listings/ch20-advanced-features/listing-20-34/src/main.rs:here}}
```


<figcaption>Kode 20-34: Membuat <code>Vec&lt;T&gt;</code> dari <em>closure</em> yang didefinisikan oleh fungsi yang mengembalikan <code>Box&lt;dyn Fn&gt;</code> sehingga memiliki tipe yang sama</figcaption>
</figure>

Kode ini akan terkompilasi dengan baik. Untuk informasi lebih lanjut tentang *trait
object*, lihat bagian ["Using Trait Objects To Abstract over Shared
Behavior"][trait-objects]<!-- ignore --> di Bab 18.

Selanjutnya, mari kita lihat makro!

[advanced-traits]: ch20-02-advanced-traits.html#advanced-traits
[enum-values]: ch06-01-defining-an-enum.html#enum-values
[closure-types]: ch13-01-closures.html#closure-type-inference-and-annotation
[future-types]: ch17-03-more-futures.html
[trait-objects]: ch18-02-trait-objects.html
