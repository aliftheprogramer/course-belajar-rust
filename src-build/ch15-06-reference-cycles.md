## Reference Cycle Dapat Menyebabkan Memory Leak

Jaminan keamanan memori Rust membuatnya sulit, tetapi tidak mustahil, untuk secara tidak sengaja membuat memori yang tidak pernah dibersihkan (dikenal sebagai *memory leak*). Mencegah memory leak sepenuhnya bukanlah salah satu jaminan Rust, artinya memory leak itu aman-memori di Rust. Kita bisa melihat bahwa Rust mengizinkan memory leak dengan menggunakan `Rc<T>` dan `RefCell<T>`: dimungkinkan untuk membuat referensi di mana item-item saling merujuk dalam sebuah cycle. Ini menyebabkan memory leak karena hitungan referensi dari setiap item dalam cycle tidak akan pernah mencapai 0, dan nilainya tidak akan pernah di-drop.

### Membuat Reference Cycle

Mari kita lihat bagaimana reference cycle dapat terjadi dan cara mencegahnya, dimulai dengan definisi enum `List` dan metode `tail` di Kode 15-25.

<figure class="listing" id="listing-15-25">
<span class="file-name">Nama file: src/main.rs</span>


```rust
{{#rustdoc_include ../listings/ch15-smart-pointers/listing-15-25/src/main.rs:here}}
```


<figcaption>Kode 15-25: Definisi cons list yang menyimpan <code>RefCell&lt;T&gt;</code> agar kita dapat memodifikasi apa yang dirujuk oleh varian <code>Cons</code></figcaption>
</figure>

Kita menggunakan variasi lain dari definisi `List` dari Kode 15-5. Elemen kedua dalam varian `Cons` sekarang bertipe `RefCell<Rc<List>>`, yang berarti bahwa alih-alih memiliki kemampuan untuk memodifikasi nilai `i32` seperti yang kita lakukan di Kode 15-24, kita ingin memodifikasi nilai `List` yang ditunjuk oleh varian `Cons`. Kita juga menambahkan metode `tail` agar mudah bagi kita mengakses item kedua jika kita memiliki varian `Cons`.

Pada Kode 15-26, kita menambahkan fungsi `main` yang menggunakan definisi di Kode 15-25. Kode ini membuat sebuah daftar di `a` dan sebuah daftar di `b` yang menunjuk ke daftar di `a`. Kemudian, kode ini memodifikasi daftar di `a` agar menunjuk ke `b`, sehingga membuat reference cycle. Ada pernyataan `println!` di sepanjang jalan untuk menunjukkan hitungan referensi pada berbagai titik dalam proses ini.

<figure class="listing" id="listing-15-26">
<span class="file-name">Nama file: src/main.rs</span>


```rust
{{#rustdoc_include ../listings/ch15-smart-pointers/listing-15-26/src/main.rs:here}}
```


<figcaption>Kode 15-26: Membuat reference cycle dari dua nilai <code>List</code> yang saling menunjuk</figcaption>
</figure>

Kita membuat instance `Rc<List>` yang menyimpan nilai `List` di variabel `a` dengan daftar awal `5, Nil`. Kemudian, kita membuat instance `Rc<List>` lain yang menyimpan nilai `List` lain di variabel `b`, yang berisi nilai `10` dan menunjuk ke daftar di `a`.

Kita memodifikasi `a` agar menunjuk ke `b` alih-alih `Nil`, sehingga membuat cycle. Kita melakukannya dengan menggunakan metode `tail` untuk mendapatkan reference ke `RefCell<Rc<List>>` di `a`, yang kita simpan dalam variabel `link`. Kemudian, kita menggunakan metode `borrow_mut` pada `RefCell<Rc<List>>` untuk mengubah nilai di dalamnya dari `Rc<List>` yang menyimpan nilai `Nil` menjadi `Rc<List>` di `b`.

Ketika kita menjalankan kode ini, dengan pernyataan `println!` terakhir masih di-comment untuk saat ini, kita akan mendapatkan output ini:

```console
{{#include ../listings/ch15-smart-pointers/listing-15-26/output.txt}}
```

Hitungan referensi dari instance `Rc<List>` di `a` dan `b` adalah 2 setelah kita mengubah daftar di `a` agar menunjuk ke `b`. Di akhir `main`, Rust men-drop variabel `b`, yang mengurangi hitungan referensi instance `Rc<List>` `b` dari 2 menjadi 1. Memori yang dimiliki `Rc<List>` di heap tidak akan di-drop pada titik ini karena hitungan referensinya adalah 1, bukan 0. Kemudian, Rust men-drop `a`, yang juga mengurangi hitungan referensi instance `Rc<List>` `a` dari 2 menjadi 1. Memori instance ini juga tidak bisa di-drop, karena instance `Rc<List>` lain masih merujuknya. Memori yang dialokasikan untuk daftar tersebut akan tetap tidak dikumpulkan selamanya. Untuk memvisualisasikan reference cycle ini, kita telah membuat diagram pada Gambar 15-4.

<img alt="A rectangle labeled 'a' that points to a rectangle containing the integer 5. A rectangle labeled 'b' that points to a rectangle containing the integer 10. The rectangle containing 5 points to the rectangle containing 10, and the rectangle containing 10 points back to the rectangle containing 5, creating a cycle." src="img/trpl15-04.svg" class="center" />

<span class="caption">Gambar 15-4: Reference cycle dari daftar `a` dan `b` yang saling menunjuk</span>

Jika kamu menghapus komentar pada `println!` terakhir dan menjalankan program, Rust akan mencoba mencetak cycle ini dengan `a` menunjuk ke `b` yang menunjuk ke `a` dan seterusnya, sampai stack meluap.

Dibandingkan dengan program dunia nyata, konsekuensi membuat reference cycle dalam contoh ini tidak terlalu mengerikan: tepat setelah kita membuat reference cycle, program berakhir. Namun, jika program yang lebih kompleks mengalokasikan banyak memori dalam sebuah cycle dan menyimpannya dalam waktu lama, program akan menggunakan lebih banyak memori daripada yang dibutuhkan dan mungkin membebani sistem, sehingga memori yang tersedia habis.

Membuat reference cycle tidak mudah dilakukan, tetapi juga bukan tidak mungkin. Jika kamu memiliki nilai `RefCell<T>` yang berisi nilai `Rc<T>` atau kombinasi tipe bersarang yang serupa dengan interior mutability dan penghitungan referensi, kamu harus memastikan bahwa kamu tidak membuat cycle; kamu tidak bisa mengandalkan Rust untuk menangkapnya. Membuat reference cycle akan menjadi bug logika dalam programmu yang sebaiknya kamu minimalkan dengan menggunakan tes otomatis, code review, dan praktik pengembangan perangkat lunak lainnya.

Solusi lain untuk menghindari reference cycle adalah dengan menata ulang struktur datamu sehingga sebagian reference menyatakan kepemilikan dan sebagian reference tidak. Akibatnya, kamu bisa memiliki cycle yang terdiri dari beberapa relasi kepemilikan dan beberapa relasi non-kepemilikan, dan hanya relasi kepemilikan yang memengaruhi apakah sebuah nilai dapat di-drop atau tidak. Pada Kode 15-25, kita selalu menginginkan varian `Cons` untuk memiliki daftar mereka, sehingga menata ulang struktur data tidak mungkin dilakukan. Mari kita lihat contoh menggunakan graf yang terdiri dari node induk (*parent*) dan node anak (*child*) untuk melihat kapan relasi non-kepemilikan merupakan cara yang tepat untuk mencegah reference cycle.

<!-- Old headings. Do not remove or links may break. -->

<a id="preventing-reference-cycles-turning-an-rct-into-a-weakt"></a>

### Mencegah Reference Cycle Menggunakan `Weak<T>`

Sejauh ini, kita telah mendemonstrasikan bahwa memanggil `Rc::clone` menaikkan `strong_count` dari instance `Rc<T>`, dan instance `Rc<T>` hanya dibersihkan jika `strong_count`-nya adalah 0. Kamu juga bisa membuat weak reference ke nilai di dalam instance `Rc<T>` dengan memanggil `Rc::downgrade` dan memberikan reference ke `Rc<T>`. *Strong reference* adalah cara kamu berbagi kepemilikan instance `Rc<T>`. *Weak reference* tidak menyatakan relasi kepemilikan, dan hitungannya tidak memengaruhi kapan instance `Rc<T>` dibersihkan. Weak reference tidak akan menyebabkan reference cycle, karena cycle apa pun yang melibatkan beberapa weak reference akan terputus setelah hitungan strong reference dari nilai-nilai yang terlibat menjadi 0.

Ketika kamu memanggil `Rc::downgrade`, kamu mendapatkan smart pointer bertipe `Weak<T>`. Alih-alih menaikkan `strong_count` di instance `Rc<T>` sebesar 1, memanggil `Rc::downgrade` menaikkan `weak_count` sebesar 1. Tipe `Rc<T>` menggunakan `weak_count` untuk melacak berapa banyak reference `Weak<T>` yang ada, mirip dengan `strong_count`. Perbedaannya adalah `weak_count` tidak perlu bernilai 0 agar instance `Rc<T>` dapat dibersihkan.

Karena nilai yang dirujuk oleh `Weak<T>` mungkin sudah di-drop, untuk melakukan sesuatu dengan nilai yang ditunjuk oleh `Weak<T>` kamu harus memastikan bahwa nilai tersebut masih ada. Lakukan ini dengan memanggil metode `upgrade` pada instance `Weak<T>`, yang akan mengembalikan `Option<Rc<T>>`. Kamu akan mendapatkan hasil `Some` jika nilai `Rc<T>` belum di-drop, dan hasil `None` jika nilai `Rc<T>` sudah di-drop. Karena `upgrade` mengembalikan `Option<Rc<T>>`, Rust akan memastikan bahwa kasus `Some` dan kasus `None` ditangani, dan tidak akan ada pointer yang tidak valid.

Sebagai contoh, alih-alih menggunakan daftar yang item-itemnya hanya mengetahui item berikutnya, kita akan membuat pohon (*tree*) yang item-itemnya mengetahui item anak *dan* item induk mereka.

<!-- Old headings. Do not remove or links may break. -->

<a id="creating-a-tree-data-structure-a-node-with-child-nodes"></a>

#### Membuat Struktur Data Pohon

Untuk memulai, kita akan membangun pohon dengan node yang mengetahui node anaknya. Kita akan membuat struct bernama `Node` yang menyimpan nilai `i32`-nya sendiri serta reference ke nilai `Node` anaknya:

<span class="filename">Nama file: src/main.rs</span>

```rust
{{#rustdoc_include ../listings/ch15-smart-pointers/listing-15-27/src/main.rs:here}}
```

Kita ingin sebuah `Node` memiliki anak-anaknya, dan kita ingin membagikan kepemilikan itu dengan variabel agar kita bisa mengakses setiap `Node` dalam pohon secara langsung. Untuk itu, kita mendefinisikan item `Vec<T>` sebagai nilai bertipe `Rc<Node>`. Kita juga ingin mengubah node mana yang menjadi anak dari node lain, jadi kita memiliki `RefCell<T>` di `children` yang membungkus `Vec<Rc<Node>>`.

Selanjutnya, kita akan menggunakan definisi struct kita dan membuat satu instance `Node` bernama `leaf` dengan nilai `3` dan tanpa anak, serta instance lain bernama `branch` dengan nilai `5` dan `leaf` sebagai salah satu anaknya, seperti yang ditunjukkan pada Kode 15-27.

<figure class="listing" id="listing-15-27">
<span class="file-name">Nama file: src/main.rs</span>


```rust
{{#rustdoc_include ../listings/ch15-smart-pointers/listing-15-27/src/main.rs:there}}
```


<figcaption>Kode 15-27: Membuat node <code>leaf</code> tanpa anak dan node <code>branch</code> dengan <code>leaf</code> sebagai salah satu anaknya</figcaption>
</figure>

Kita meng-clone `Rc<Node>` di `leaf` dan menyimpannya di `branch`, yang berarti `Node` di `leaf` sekarang memiliki dua pemilik: `leaf` dan `branch`. Kita bisa berpindah dari `branch` ke `leaf` melalui `branch.children`, tetapi tidak ada cara untuk berpindah dari `leaf` ke `branch`. Alasannya adalah `leaf` tidak memiliki referensi ke `branch` dan tidak mengetahui bahwa keduanya saling terkait. Kita ingin `leaf` mengetahui bahwa `branch` adalah induknya. Kita akan melakukannya berikutnya.

#### Menambahkan Referensi dari Anak ke Induknya

Agar node anak menyadari induknya, kita perlu menambahkan field `parent` ke definisi struct `Node` kita. Masalahnya adalah menentukan tipe apa yang seharusnya dimiliki `parent`. Kita tahu bahwa tipe tersebut tidak bisa berisi `Rc<T>`, karena itu akan membuat reference cycle dengan `leaf.parent` menunjuk ke `branch` dan `branch.children` menunjuk ke `leaf`, yang akan menyebabkan nilai `strong_count` mereka tidak pernah 0.

Jika dipikirkan dengan cara lain, sebuah node induk seharusnya memiliki anak-anaknya: jika node induk di-drop, node anaknya juga seharusnya di-drop. Namun, anak tidak seharusnya memiliki induknya: jika kita men-drop node anak, induknya seharusnya tetap ada. Ini adalah kasus untuk weak reference!

Jadi, alih-alih `Rc<T>`, kita akan membuat tipe `parent` menggunakan `Weak<T>`, tepatnya `RefCell<Weak<Node>>`. Sekarang definisi struct `Node` kita terlihat seperti ini:

<span class="filename">Nama file: src/main.rs</span>

```rust
{{#rustdoc_include ../listings/ch15-smart-pointers/listing-15-28/src/main.rs:here}}
```

Sebuah node akan dapat merujuk ke node induknya tetapi tidak memiliki induknya. Pada Kode 15-28, kita memperbarui `main` agar menggunakan definisi baru ini sehingga node `leaf` akan memiliki cara untuk merujuk ke induknya, yaitu `branch`.

<figure class="listing" id="listing-15-28">
<span class="file-name">Nama file: src/main.rs</span>


```rust
{{#rustdoc_include ../listings/ch15-smart-pointers/listing-15-28/src/main.rs:there}}
```


<figcaption>Kode 15-28: Sebuah node <code>leaf</code> dengan weak reference ke node induknya, <code>branch</code></figcaption>
</figure>

Membuat node `leaf` terlihat mirip dengan Kode 15-27 kecuali pada field `parent`: `leaf` mulai tanpa induk, sehingga kita membuat instance referensi `Weak<Node>` yang baru dan kosong.

Pada titik ini, ketika kita mencoba mendapatkan referensi ke induk dari `leaf` dengan menggunakan metode `upgrade`, kita mendapatkan nilai `None`. Kita melihat hal ini dari output pernyataan `println!` pertama:

```text
leaf parent = None
```

Ketika kita membuat node `branch`, node tersebut juga akan memiliki referensi `Weak<Node>` baru di field `parent`, karena `branch` tidak memiliki node induk. Kita masih memiliki `leaf` sebagai salah satu anak dari `branch`. Setelah kita memiliki instance `Node` di `branch`, kita bisa memodifikasi `leaf` untuk memberinya referensi `Weak<Node>` ke induknya. Kita menggunakan metode `borrow_mut` pada `RefCell<Weak<Node>>` di field `parent` milik `leaf`, lalu kita menggunakan fungsi `Rc::downgrade` untuk membuat referensi `Weak<Node>` ke `branch` dari `Rc<Node>` di `branch`.

Ketika kita mencetak induk dari `leaf` lagi, kali ini kita akan mendapatkan varian `Some` yang berisi `branch`: sekarang `leaf` dapat mengakses induknya! Ketika kita mencetak `leaf`, kita juga menghindari cycle yang akhirnya berujung pada stack overflow seperti yang kita alami di Kode 15-26; referensi `Weak<Node>` dicetak sebagai `(Weak)`:

```text
leaf parent = Some(Node { value: 5, parent: RefCell { value: (Weak) },
children: RefCell { value: [Node { value: 3, parent: RefCell { value: (Weak) },
children: RefCell { value: [] } }] } })
```

Tidak adanya output tak terhingga menunjukkan bahwa kode ini tidak membuat reference cycle. Kita juga bisa mengetahuinya dengan melihat nilai yang kita dapatkan dari pemanggilan `Rc::strong_count` dan `Rc::weak_count`.

#### Memvisualisasikan Perubahan pada `strong_count` dan `weak_count`

Mari kita lihat bagaimana nilai `strong_count` dan `weak_count` dari instance `Rc<Node>` berubah dengan membuat scope bagian dalam baru dan memindahkan pembuatan `branch` ke dalam scope tersebut. Dengan begitu, kita bisa melihat apa yang terjadi ketika `branch` dibuat lalu di-drop saat keluar dari scope. Modifikasinya ditunjukkan pada Kode 15-29.

<figure class="listing" id="listing-15-29">
<span class="file-name">Nama file: src/main.rs</span>


```rust
{{#rustdoc_include ../listings/ch15-smart-pointers/listing-15-29/src/main.rs:here}}
```


<figcaption>Kode 15-29: Membuat <code>branch</code> dalam scope bagian dalam dan memeriksa hitungan referensi kuat dan lemah</figcaption>
</figure>

Setelah `leaf` dibuat, `Rc<Node>`-nya memiliki hitungan strong 1 dan hitungan weak 0. Dalam scope bagian dalam, kita membuat `branch` dan mengaitkannya dengan `leaf`. Pada titik ini, ketika kita mencetak hitungannya, `Rc<Node>` di `branch` akan memiliki hitungan strong 1 dan hitungan weak 1 (untuk `leaf.parent` yang menunjuk ke `branch` dengan `Weak<Node>`). Ketika kita mencetak hitungan di `leaf`, kita akan melihat hitungan strong-nya 2 karena `branch` sekarang memiliki clone dari `Rc<Node>` milik `leaf` yang disimpan di `branch.children`, tetapi hitungan weak-nya tetap 0.

Ketika scope bagian dalam berakhir, `branch` keluar dari scope dan hitungan strong dari `Rc<Node>` berkurang menjadi 0, sehingga `Node`-nya di-drop. Hitungan weak 1 dari `leaf.parent` tidak berpengaruh pada apakah `Node` di-drop, jadi kita tidak mendapatkan memory leak apa pun!

Jika kita mencoba mengakses induk dari `leaf` setelah akhir scope, kita akan mendapatkan `None` lagi. Di akhir program, `Rc<Node>` di `leaf` memiliki hitungan strong 1 dan hitungan weak 0 karena variabel `leaf` sekarang kembali menjadi satu-satunya referensi ke `Rc<Node>`.

Semua logika yang mengelola hitungan dan pembersihan nilai dibangun ke dalam `Rc<T>` dan `Weak<T>` beserta implementasi trait `Drop`-nya. Dengan menentukan bahwa relasi dari anak ke induknya harus berupa referensi `Weak<T>` dalam definisi `Node`, kamu dapat membuat node induk menunjuk ke node anak dan sebaliknya tanpa membuat reference cycle dan memory leak.

## Ringkasan

Bab ini membahas cara menggunakan smart pointer untuk memberikan jaminan dan trade-off yang berbeda dari yang diberikan Rust secara default dengan reference biasa. Tipe `Box<T>` memiliki ukuran yang diketahui dan menunjuk ke data yang dialokasikan di heap. Tipe `Rc<T>` melacak jumlah referensi ke data di heap sehingga data tersebut dapat memiliki banyak pemilik. Tipe `RefCell<T>` dengan interior mutability-nya memberi kita tipe yang dapat digunakan ketika kita membutuhkan tipe immutable tetapi perlu mengubah nilai bagian dalam dari tipe tersebut; ia juga menegakkan aturan peminjaman saat runtime alih-alih saat kompilasi.

Juga dibahas trait `Deref` dan `Drop`, yang memungkinkan banyak fungsionalitas smart pointer. Kita telah menjelajahi reference cycle yang dapat menyebabkan memory leak dan cara mencegahnya menggunakan `Weak<T>`.

Jika bab ini telah membangkitkan minatmu dan kamu ingin mengimplementasikan smart pointer sendiri, lihat [“The Rustonomicon”][nomicon] untuk informasi yang lebih berguna.

Selanjutnya, kita akan membahas konkurensi di Rust. Kamu bahkan akan mempelajari beberapa smart pointer baru.

[nomicon]: ../nomicon/index.html
