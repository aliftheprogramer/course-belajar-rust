## Menggunakan `Box<T>` untuk Menunjuk ke Data di Heap

Smart pointer yang paling sederhana adalah *box*, yang tipenya ditulis `Box<T>`. *Box* memungkinkan kamu menyimpan data di *heap* alih-alih di *stack*. Yang tersisa di stack adalah pointer ke data di heap. Lihat Bab 4 untuk mengulang kembali perbedaan antara stack dan heap.

Box tidak memiliki overhead performa, selain menyimpan datanya di heap alih-alih di stack. Tetapi box juga tidak memiliki banyak kemampuan tambahan. Kamu paling sering menggunakannya dalam situasi berikut:

- Ketika kamu memiliki tipe yang ukurannya tidak dapat diketahui saat kompilasi, dan kamu ingin menggunakan nilai dari tipe tersebut dalam konteks yang membutuhkan ukuran pasti
- Ketika kamu memiliki data dalam jumlah besar dan ingin memindahkan kepemilikannya, tetapi memastikan data tersebut tidak disalin ketika dipindahkan
- Ketika kamu ingin memiliki sebuah nilai dan kamu hanya peduli bahwa nilai itu adalah tipe yang mengimplementasikan trait tertentu, bukan tipe spesifik

Kita akan mendemonstrasikan situasi pertama di [“Mengaktifkan Tipe Rekursif dengan Box”](#enabling-recursive-types-with-boxes)<!-- ignore -->. Pada kasus kedua, memindahkan kepemilikan data dalam jumlah besar bisa memakan waktu lama karena data tersebut disalin berpindah-pindah di stack. Untuk meningkatkan performa dalam situasi ini, kita bisa menyimpan data dalam jumlah besar tersebut di heap di dalam box. Dengan begitu, hanya data pointer yang kecil yang disalin di stack, sementara data yang ditunjuknya tetap berada di satu tempat di heap. Kasus ketiga dikenal sebagai *trait object*, dan [“Menggunakan Trait Object untuk Mengabstraksi Perilaku Bersama”][trait-objects]<!-- ignore --> di Bab 18 membahas topik tersebut secara khusus. Jadi, apa yang kamu pelajari di sini akan kamu terapkan lagi di bagian itu!

<!-- Old headings. Do not remove or links may break. -->

<a id="using-boxt-to-store-data-on-the-heap"></a>

### Menyimpan Data di Heap

Sebelum kita membahas kasus penggunaan penyimpanan di heap untuk `Box<T>`, kita akan membahas sintaksnya dan cara berinteraksi dengan nilai yang disimpan di dalam `Box<T>`.

Kode 15-1 menunjukkan cara menggunakan box untuk menyimpan nilai `i32` di heap.

<figure class="listing" id="listing-15-1">
<span class="file-name">Nama file: src/main.rs</span>


```rust
{{#rustdoc_include ../listings/ch15-smart-pointers/listing-15-01/src/main.rs}}
```


<figcaption>Kode 15-1: Menyimpan nilai <code>i32</code> di heap menggunakan box</figcaption>
</figure>

Kita mendefinisikan variabel `b` dengan nilai sebuah `Box` yang menunjuk ke nilai `5`, yang dialokasikan di heap. Program ini akan mencetak `b = 5`; dalam kasus ini, kita dapat mengakses data di dalam box dengan cara yang mirip seperti jika data ini berada di stack. Sama seperti nilai *owned* lainnya, ketika sebuah box keluar dari scope, seperti `b` di akhir `main`, box tersebut akan dibebaskan (*deallocated*). Pembebasan terjadi baik untuk box itu sendiri (yang disimpan di stack) maupun untuk data yang ditunjuknya (yang disimpan di heap).

Menaruh satu nilai saja di heap tidak terlalu berguna, jadi kamu tidak akan sering menggunakan box sendirian seperti ini. Menyimpan nilai seperti satu `i32` di stack, tempat nilai tersebut disimpan secara default, lebih sesuai untuk sebagian besar situasi. Mari kita lihat sebuah kasus di mana box memungkinkan kita mendefinisikan tipe yang tidak akan bisa kita definisikan tanpa box.

<a id="enabling-recursive-types-with-boxes"></a>

### Mengaktifkan Tipe Rekursif dengan Box

Nilai dari *tipe rekursif* dapat memiliki nilai lain dengan tipe yang sama sebagai bagian dari dirinya sendiri. Tipe rekursif menimbulkan masalah karena Rust perlu mengetahui saat kompilasi berapa banyak ruang yang dibutuhkan sebuah tipe. Namun, penumpukan nilai dari tipe rekursif secara teoritis bisa berlanjut tanpa batas, sehingga Rust tidak dapat mengetahui berapa banyak ruang yang dibutuhkan nilai tersebut. Karena box memiliki ukuran yang sudah diketahui, kita bisa mengaktifkan tipe rekursif dengan menyisipkan box dalam definisi tipe rekursif tersebut.

Sebagai contoh tipe rekursif, mari kita jelajahi *cons list*. Ini adalah tipe data yang umum ditemukan di bahasa pemrograman fungsional. Tipe cons list yang akan kita definisikan cukup sederhana kecuali bagian rekursifnya; oleh karena itu, konsep dalam contoh yang akan kita kerjakan akan berguna kapan pun kamu menghadapi situasi yang lebih kompleks yang melibatkan tipe rekursif.

<!-- Old headings. Do not remove or links may break. -->

<a id="more-information-about-the-cons-list"></a>

#### Memahami Cons List

*Cons list* adalah struktur data yang berasal dari bahasa pemrograman Lisp dan turunannya, tersusun dari pasangan-pasangan bersarang, dan merupakan versi Lisp dari *linked list*. Namanya berasal dari fungsi `cons` (singkatan dari *construct function*) di Lisp yang membentuk pasangan baru dari dua argumennya. Dengan memanggil `cons` pada sebuah pasangan yang terdiri dari sebuah nilai dan pasangan lain, kita dapat membangun cons list yang tersusun dari pasangan-pasangan rekursif.

Misalnya, berikut adalah representasi pseudokode dari cons list yang berisi daftar `1, 2, 3` dengan setiap pasangan di dalam tanda kurung:

```text
(1, (2, (3, Nil)))
```

Setiap item dalam cons list berisi dua elemen: nilai dari item saat ini dan nilai dari item berikutnya. Item terakhir dalam daftar hanya berisi sebuah nilai yang disebut `Nil` tanpa item berikutnya. Cons list dihasilkan dengan memanggil fungsi `cons` secara rekursif. Nama kanonik untuk menandai kasus dasar dari rekursi adalah `Nil`. Perlu dicatat bahwa ini tidak sama dengan konsep "null" atau "nil" yang dibahas di Bab 6, yaitu nilai yang tidak valid atau tidak ada.

Cons list bukanlah struktur data yang umum digunakan di Rust. Sebagian besar waktu, jika kamu memiliki daftar item di Rust, `Vec<T>` adalah pilihan yang lebih baik. Tipe data rekursif lain yang lebih kompleks *memang* berguna dalam berbagai situasi, tetapi dengan memulai dari cons list di bab ini, kita dapat menjelajahi bagaimana box memungkinkan kita mendefinisikan tipe data rekursif tanpa terlalu banyak gangguan.

Kode 15-2 berisi definisi enum untuk cons list. Perhatikan bahwa kode ini belum akan terkompilasi, karena tipe `List` tidak memiliki ukuran yang diketahui, yang akan kita demonstrasikan.

<figure class="listing" id="listing-15-2">
<span class="file-name">Nama file: src/main.rs</span>


```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch15-smart-pointers/listing-15-02/src/main.rs:here}}
```


<figcaption>Kode 15-2: Percobaan pertama mendefinisikan enum untuk merepresentasikan struktur data cons list dengan nilai <code>i32</code></figcaption>
</figure>

> Catatan: Kita mengimplementasikan cons list yang hanya menyimpan nilai `i32` untuk keperluan contoh ini. Kita sebenarnya bisa mengimplementasikannya menggunakan *generic*, seperti yang sudah kita bahas di Bab 10, untuk mendefinisikan tipe cons list yang dapat menyimpan nilai dengan tipe apa pun.

Menggunakan tipe `List` untuk menyimpan daftar `1, 2, 3` akan terlihat seperti kode di Kode 15-3.

<figure class="listing" id="listing-15-3">
<span class="file-name">Nama file: src/main.rs</span>


```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch15-smart-pointers/listing-15-03/src/main.rs:here}}
```


<figcaption>Kode 15-3: Menggunakan enum <code>List</code> untuk menyimpan daftar <code>1, 2, 3</code></figcaption>
</figure>

Nilai `Cons` pertama menyimpan `1` dan nilai `List` lain. Nilai `List` ini adalah nilai `Cons` lain yang menyimpan `2` dan nilai `List` lain. Nilai `List` ini adalah satu lagi nilai `Cons` yang menyimpan `3` dan nilai `List`, yang akhirnya adalah `Nil`, varian non-rekursif yang menandakan akhir dari daftar.

Jika kita mencoba mengompilasi kode di Kode 15-3, kita mendapatkan error yang ditunjukkan pada Kode 15-4.

<figure class="listing" id="listing-15-4">


```console
{{#include ../listings/ch15-smart-pointers/listing-15-03/output.txt}}
```


<figcaption>Kode 15-4: Error yang kita dapatkan ketika mencoba mendefinisikan enum rekursif</figcaption>
</figure>

Error tersebut menunjukkan bahwa tipe ini "memiliki ukuran tak terhingga" (*infinite size*). Alasannya adalah kita mendefinisikan `List` dengan sebuah varian yang bersifat rekursif: varian itu menyimpan nilai lain dari dirinya sendiri secara langsung. Akibatnya, Rust tidak dapat mengetahui berapa banyak ruang yang dibutuhkan untuk menyimpan nilai `List`. Mari kita uraikan mengapa kita mendapatkan error ini. Pertama, kita akan melihat bagaimana Rust menentukan berapa banyak ruang yang dibutuhkan untuk menyimpan nilai dari tipe non-rekursif.

#### Menghitung Ukuran Tipe Non-Rekursif

Ingat kembali enum `Message` yang kita definisikan di Kode 6-2 ketika kita membahas definisi enum di Bab 6:

```rust
{{#rustdoc_include ../listings/ch06-enums-and-pattern-matching/listing-06-02/src/main.rs:here}}
```

Untuk menentukan berapa banyak ruang yang dialokasikan untuk sebuah nilai `Message`, Rust memeriksa setiap varian untuk melihat varian mana yang membutuhkan ruang paling banyak. Rust melihat bahwa `Message::Quit` tidak membutuhkan ruang apa pun, `Message::Move` membutuhkan ruang yang cukup untuk menyimpan dua nilai `i32`, dan seterusnya. Karena hanya satu varian yang akan digunakan, ruang terbanyak yang dibutuhkan nilai `Message` adalah ruang yang dibutuhkan untuk menyimpan varian terbesarnya.

Bandingkan dengan apa yang terjadi ketika Rust mencoba menentukan berapa banyak ruang yang dibutuhkan tipe rekursif seperti enum `List` di Kode 15-2. Kompilator dimulai dengan melihat varian `Cons`, yang menyimpan nilai bertipe `i32` dan nilai bertipe `List`. Oleh karena itu, `Cons` membutuhkan ruang sebesar ukuran `i32` ditambah ukuran `List`. Untuk mengetahui berapa banyak memori yang dibutuhkan tipe `List`, kompilator melihat varian-variannya, dimulai dari varian `Cons`. Varian `Cons` menyimpan nilai bertipe `i32` dan nilai bertipe `List`, dan proses ini berlanjut tanpa henti, seperti yang ditunjukkan pada Gambar 15-1.

<img alt="An infinite Cons list: a rectangle labeled 'Cons' split into two smaller rectangles. The first smaller rectangle holds the label 'i32', and the second smaller rectangle holds the label 'Cons' and a smaller version of the outer 'Cons' rectangle. The 'Cons' rectangles continue to hold smaller and smaller versions of themselves until the smallest comfortably sized rectangle holds an infinity symbol, indicating that this repetition goes on forever." src="img/trpl15-01.svg" class="center" />

<span class="caption">Gambar 15-1: Sebuah `List` tak terhingga yang terdiri dari varian `Cons` tak terhingga</span>

<!-- Old headings. Do not remove or links may break. -->

<a id="using-boxt-to-get-a-recursive-type-with-a-known-size"></a>

#### Mendapatkan Tipe Rekursif dengan Ukuran yang Diketahui

Karena Rust tidak dapat menentukan berapa banyak ruang yang harus dialokasikan untuk tipe yang didefinisikan secara rekursif, kompilator memberikan error dengan saran yang membantu ini:

<!-- manual-regeneration
after doing automatic regeneration, look at listings/ch15-smart-pointers/listing-15-03/output.txt and copy the relevant line
-->

```text
help: insert some indirection (e.g., a `Box`, `Rc`, or `&`) to break the cycle
  |
2 |     Cons(i32, Box<List>),
  |               ++++    +
```

Dalam saran ini, *indirection* berarti bahwa alih-alih menyimpan nilai secara langsung, kita sebaiknya mengubah struktur data agar menyimpan nilai secara tidak langsung, yaitu dengan menyimpan pointer ke nilai tersebut.

Karena `Box<T>` adalah pointer, Rust selalu mengetahui berapa banyak ruang yang dibutuhkan `Box<T>`: ukuran sebuah pointer tidak berubah berdasarkan jumlah data yang ditunjuknya. Ini berarti kita bisa menaruh `Box<T>` di dalam varian `Cons` alih-alih menaruh nilai `List` lain secara langsung. `Box<T>` akan menunjuk ke nilai `List` berikutnya yang berada di heap, bukan di dalam varian `Cons`. Secara konsep, kita tetap memiliki sebuah daftar, yang dibuat dengan daftar yang berisi daftar lain, tetapi implementasi ini sekarang lebih mirip dengan menempatkan item-item berdampingan daripada saling berada di dalam satu sama lain.

Kita dapat mengubah definisi enum `List` di Kode 15-2 dan penggunaan `List` di Kode 15-3 menjadi kode di Kode 15-5, yang akan terkompilasi.

<figure class="listing" id="listing-15-5">
<span class="file-name">Nama file: src/main.rs</span>


```rust
{{#rustdoc_include ../listings/ch15-smart-pointers/listing-15-05/src/main.rs}}
```


<figcaption>Kode 15-5: Definisi <code>List</code> yang menggunakan <code>Box&lt;T&gt;</code> agar memiliki ukuran yang diketahui</figcaption>
</figure>

Varian `Cons` membutuhkan ukuran sebuah `i32` ditambah ruang untuk menyimpan data pointer box. Varian `Nil` tidak menyimpan nilai apa pun, sehingga membutuhkan lebih sedikit ruang di stack dibanding varian `Cons`. Sekarang kita tahu bahwa nilai `List` apa pun akan membutuhkan ukuran sebuah `i32` ditambah ukuran data pointer box. Dengan menggunakan box, kita telah memutus rantai rekursif yang tak terhingga, sehingga kompilator dapat menentukan ukuran yang dibutuhkan untuk menyimpan nilai `List`. Gambar 15-2 menunjukkan seperti apa varian `Cons` sekarang.

<img alt="A rectangle labeled 'Cons' split into two smaller rectangles. The first smaller rectangle holds the label 'i32', and the second smaller rectangle holds the label 'Box' with one inner rectangle that contains the label 'usize', representing the finite size of the box's pointer." src="img/trpl15-02.svg" class="center" />

<span class="caption">Gambar 15-2: Sebuah `List` yang tidak berukuran tak terhingga, karena `Cons` menyimpan sebuah `Box`</span>

Box hanya menyediakan indirection dan alokasi di heap; mereka tidak memiliki kemampuan khusus lain, seperti yang akan kita lihat pada tipe smart pointer lainnya. Box juga tidak memiliki overhead performa yang ditimbulkan oleh kemampuan khusus tersebut, sehingga box bisa berguna dalam kasus seperti cons list di mana indirection adalah satu-satunya fitur yang kita butuhkan. Kita akan melihat lebih banyak kasus penggunaan box di Bab 18.

Tipe `Box<T>` adalah smart pointer karena mengimplementasikan trait `Deref`, yang memungkinkan nilai `Box<T>` diperlakukan seperti reference. Ketika nilai `Box<T>` keluar dari scope, data di heap yang ditunjuk oleh box juga dibersihkan karena implementasi trait `Drop`. Kedua trait ini akan menjadi lebih penting lagi bagi fungsionalitas yang disediakan oleh tipe smart pointer lain yang akan kita bahas di sisa bab ini. Mari kita telusuri kedua trait ini lebih detail.

[trait-objects]: ch18-02-trait-objects.html#using-trait-objects-to-abstract-over-shared-behavior
