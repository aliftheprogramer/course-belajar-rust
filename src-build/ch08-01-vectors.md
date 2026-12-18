## Menyimpan Daftar Nilai dengan Vector

Tipe koleksi pertama yang akan kita lihat adalah `Vec<T>`, yang juga dikenal sebagai vector. Vector memungkinkanmu menyimpan lebih dari satu nilai dalam satu struktur data yang menempatkan semua nilai berdampingan di memori. Vector hanya dapat menyimpan nilai dengan tipe yang sama. Vector berguna ketika kamu memiliki daftar item, seperti baris teks dalam sebuah file atau harga barang dalam keranjang belanja.

### Membuat Vector Baru

Untuk membuat vector baru yang kosong, kita memanggil fungsi `Vec::new`, seperti ditunjukkan di Kode 8-1.

<figure class="listing" id="listing-8-1">


```rust
{{#rustdoc_include ../listings/ch08-common-collections/listing-08-01/src/main.rs:here}}
```


<figcaption>Kode 8-1: Membuat vector baru yang kosong untuk menampung nilai bertipe <code>i32</code></figcaption>
</figure>

Perhatikan bahwa kita menambahkan anotasi tipe di sini. Karena kita tidak memasukkan nilai apa pun ke dalam vector ini, Rust tidak tahu jenis elemen apa yang akan kita simpan. Ini adalah poin penting. Vector diimplementasikan menggunakan *generic*; kita akan membahas cara menggunakan generic dengan tipe kita sendiri di Bab 10. Untuk saat ini, ketahuilah bahwa tipe `Vec<T>` yang disediakan pustaka standar dapat menampung tipe apa pun. Ketika kita membuat vector untuk menampung tipe tertentu, kita dapat menentukan tipenya di dalam tanda kurung sudut. Di Kode 8-1, kita memberi tahu Rust bahwa `Vec<T>` di `v` akan menampung elemen bertipe `i32`.

Lebih sering, kamu akan membuat `Vec<T>` dengan nilai awal, dan Rust akan menyimpulkan tipe nilai yang ingin kamu simpan, sehingga kamu jarang perlu melakukan anotasi tipe ini. Rust menyediakan makro `vec!` yang praktis, yang akan membuat vector baru yang berisi nilai-nilai yang kamu berikan. Kode 8-2 membuat `Vec<i32>` baru yang berisi nilai `1`, `2`, dan `3`. Tipe integernya adalah `i32` karena itu adalah tipe integer default, seperti yang kita bahas di bagian [“Tipe Data”][data-types]<!-- ignore --> pada Bab 3.

<figure class="listing" id="listing-8-2">


```rust
{{#rustdoc_include ../listings/ch08-common-collections/listing-08-02/src/main.rs:here}}
```


<figcaption>Kode 8-2: Membuat vector baru yang berisi nilai</figcaption>
</figure>

Karena kita telah memberikan nilai awal bertipe `i32`, Rust dapat menyimpulkan bahwa tipe `v` adalah `Vec<i32>`, dan anotasi tipe tidak diperlukan. Selanjutnya, kita akan melihat cara memodifikasi vector.

### Memperbarui Vector

Untuk membuat vector lalu menambahkan elemen ke dalamnya, kita dapat menggunakan method `push`, seperti ditunjukkan di Kode 8-3.

<figure class="listing" id="listing-8-3">


```rust
{{#rustdoc_include ../listings/ch08-common-collections/listing-08-03/src/main.rs:here}}
```


<figcaption>Kode 8-3: Menggunakan method <code>push</code> untuk menambahkan nilai ke vector</figcaption>
</figure>

Seperti variabel apa pun, jika kita ingin dapat mengubah nilainya, kita perlu membuatnya *mutable* menggunakan kata kunci `mut`, seperti yang dibahas di Bab 3. Angka-angka yang kita letakkan di dalamnya semuanya bertipe `i32`, dan Rust menyimpulkan hal ini dari datanya, jadi kita tidak memerlukan anotasi `Vec<i32>`.

### Membaca Elemen Vector

Ada dua cara untuk mereferensikan nilai yang disimpan dalam vector: melalui indeks atau dengan menggunakan method `get`. Dalam contoh berikut, kita telah memberi anotasi tipe dari nilai yang dikembalikan oleh fungsi-fungsi ini agar lebih jelas.

Kode 8-4 menunjukkan kedua metode untuk mengakses nilai dalam vector, dengan sintaks indeks dan method `get`.

<figure class="listing" id="listing-8-4">


```rust
{{#rustdoc_include ../listings/ch08-common-collections/listing-08-04/src/main.rs:here}}
```


<figcaption>Kode 8-4: Menggunakan sintaks indeks dan method <code>get</code> untuk mengakses item dalam vector</figcaption>
</figure>

Perhatikan beberapa detail di sini. Kita menggunakan nilai indeks `2` untuk mendapatkan elemen ketiga karena vector diindeks dengan angka, dimulai dari nol. Menggunakan `&` dan `[]` memberi kita referensi ke elemen pada nilai indeks tersebut. Ketika kita menggunakan method `get` dengan indeks yang diberikan sebagai argumen, kita mendapatkan `Option<&T>` yang dapat kita gunakan dengan `match`.

Rust menyediakan dua cara untuk mereferensikan elemen ini agar kamu dapat memilih bagaimana program berperilaku ketika kamu mencoba menggunakan nilai indeks di luar rentang elemen yang ada. Sebagai contoh, mari kita lihat apa yang terjadi ketika kita memiliki vector berisi lima elemen lalu mencoba mengakses elemen pada indeks 100 dengan masing-masing teknik, seperti ditunjukkan di Kode 8-5.

<figure class="listing" id="listing-8-5">


```rust,should_panic,panics
{{#rustdoc_include ../listings/ch08-common-collections/listing-08-05/src/main.rs:here}}
```


<figcaption>Kode 8-5: Mencoba mengakses elemen pada indeks 100 dalam vector yang berisi lima elemen</figcaption>
</figure>

Ketika kita menjalankan kode ini, method `[]` pertama akan menyebabkan program mengalami *panic* karena ia mereferensikan elemen yang tidak ada. Metode ini paling baik digunakan ketika kamu ingin program crash jika ada upaya mengakses elemen di luar akhir vector.

Ketika method `get` diberi indeks yang berada di luar vector, ia mengembalikan `None` tanpa panic. Kamu akan menggunakan metode ini jika mengakses elemen di luar rentang vector kadang bisa terjadi dalam keadaan normal. Kodemu kemudian akan memiliki logika untuk menangani `Some(&element)` atau `None`, seperti yang dibahas di Bab 6. Misalnya, indeks bisa berasal dari seseorang yang memasukkan angka. Jika mereka tidak sengaja memasukkan angka yang terlalu besar dan program mendapatkan nilai `None`, kamu bisa memberi tahu pengguna berapa banyak item yang ada di vector saat ini dan memberi mereka kesempatan lain untuk memasukkan nilai yang valid. Itu akan lebih ramah pengguna daripada membuat program crash karena salah ketik!

Ketika program memiliki referensi yang valid, *borrow checker* menerapkan aturan *ownership* dan *borrowing* (dibahas di Bab 4) untuk memastikan bahwa referensi ini dan referensi lain ke isi vector tetap valid. Ingat aturan yang menyatakan bahwa kamu tidak boleh memiliki referensi mutable dan immutable dalam scope yang sama. Aturan itu berlaku di Kode 8-6, di mana kita memegang referensi immutable ke elemen pertama dalam vector dan mencoba menambahkan elemen ke bagian akhir. Program ini tidak akan berfungsi jika kita juga mencoba mereferensikan elemen tersebut nanti di dalam fungsi.

<figure class="listing" id="listing-8-6">


```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch08-common-collections/listing-08-06/src/main.rs:here}}
```


<figcaption>Kode 8-6: Mencoba menambahkan elemen ke vector sambil memegang referensi ke sebuah item</figcaption>
</figure>

Mengompilasi kode ini akan menghasilkan error berikut:

```console
{{#include ../listings/ch08-common-collections/listing-08-06/output.txt}}
```

Kode di Kode 8-6 mungkin terlihat seharusnya berfungsi: Mengapa referensi ke elemen pertama peduli terhadap perubahan di bagian akhir vector? Error ini disebabkan oleh cara kerja vector: Karena vector menempatkan nilai-nilai secara berdampingan di memori, menambahkan elemen baru di akhir vector mungkin memerlukan alokasi memori baru dan menyalin elemen lama ke ruang yang baru, jika tidak ada cukup ruang untuk menempatkan semua elemen secara berdampingan di tempat vector saat ini disimpan. Dalam kasus itu, referensi ke elemen pertama akan menunjuk ke memori yang sudah dibebaskan. Aturan peminjaman mencegah program berakhir dalam situasi seperti itu.

> Catatan: Untuk informasi lebih lanjut tentang detail implementasi tipe `Vec<T>`, lihat [“The Rustonomicon”][nomicon].

### Melakukan Iterasi pada Nilai dalam Vector

Untuk mengakses setiap elemen dalam vector secara bergantian, kita dapat melakukan iterasi melalui semua elemen alih-alih menggunakan indeks untuk mengakses satu per satu. Kode 8-7 menunjukkan cara menggunakan loop `for` untuk mendapatkan referensi immutable ke setiap elemen dalam vector nilai `i32` dan mencetaknya.

<figure class="listing" id="listing-8-7">


```rust
{{#rustdoc_include ../listings/ch08-common-collections/listing-08-07/src/main.rs:here}}
```


<figcaption>Kode 8-7: Mencetak setiap elemen dalam vector dengan melakukan iterasi pada elemen-elemen tersebut menggunakan loop <code>for</code></figcaption>
</figure>

Kita juga dapat melakukan iterasi pada referensi mutable ke setiap elemen dalam vector mutable untuk membuat perubahan pada semua elemen. Loop `for` di Kode 8-8 akan menambahkan `50` ke setiap elemen.

<figure class="listing" id="listing-8-8">


```rust
{{#rustdoc_include ../listings/ch08-common-collections/listing-08-08/src/main.rs:here}}
```


<figcaption>Kode 8-8: Melakukan iterasi pada referensi mutable ke elemen dalam vector</figcaption>
</figure>

Untuk mengubah nilai yang dirujuk oleh referensi mutable, kita harus menggunakan operator dereferensi `*` untuk mencapai nilai di `i` sebelum kita dapat menggunakan operator `+=`. Kita akan membahas lebih banyak tentang operator dereferensi di bagian [“Mengikuti Referensi ke Nilainya”][deref]<!-- ignore --> pada Bab 15.

Melakukan iterasi pada vector, baik secara immutable maupun mutable, aman karena aturan dari borrow checker. Jika kita mencoba menyisipkan atau menghapus item di dalam badan loop `for` pada Kode 8-7 dan Kode 8-8, kita akan mendapatkan error kompilator yang mirip dengan yang kita dapatkan pada kode di Kode 8-6. Referensi ke vector yang dipegang oleh loop `for` mencegah modifikasi serentak terhadap seluruh vector.

### Menggunakan Enum untuk Menyimpan Banyak Tipe

Vector hanya dapat menyimpan nilai yang bertipe sama. Ini bisa merepotkan; pasti ada kasus penggunaan ketika kita perlu menyimpan daftar item dengan tipe yang berbeda. Untungnya, varian dari sebuah enum didefinisikan di bawah tipe enum yang sama, sehingga ketika kita membutuhkan satu tipe untuk merepresentasikan elemen dengan tipe yang berbeda, kita dapat mendefinisikan dan menggunakan enum!

Misalnya, katakanlah kita ingin mendapatkan nilai dari satu baris dalam spreadsheet di mana beberapa kolom dalam baris tersebut berisi integer, beberapa berisi bilangan floating-point, dan beberapa berisi string. Kita dapat mendefinisikan sebuah enum yang varian-variannya akan menampung berbagai tipe nilai tersebut, dan semua varian enum akan dianggap sebagai tipe yang sama: yaitu tipe enum itu sendiri. Kemudian, kita dapat membuat vector untuk menampung enum tersebut dan, pada akhirnya, menampung tipe yang berbeda. Kita telah mendemonstrasikan ini di Kode 8-9.

<figure class="listing" id="listing-8-9">


```rust
{{#rustdoc_include ../listings/ch08-common-collections/listing-08-09/src/main.rs:here}}
```


<figcaption>Kode 8-9: Mendefinisikan enum untuk menyimpan nilai dengan tipe berbeda dalam satu vector</figcaption>
</figure>

Rust perlu tahu tipe apa saja yang akan ada di dalam vector pada saat kompilasi agar ia tahu persis berapa banyak memori di heap yang dibutuhkan untuk menyimpan setiap elemen. Kita juga harus eksplisit tentang tipe apa saja yang diizinkan dalam vector ini. Jika Rust mengizinkan vector menampung tipe apa pun, ada kemungkinan bahwa satu atau lebih tipe tersebut akan menyebabkan error dengan operasi yang dilakukan pada elemen-elemen vector. Menggunakan enum ditambah ekspresi `match` berarti Rust akan memastikan saat kompilasi bahwa setiap kemungkinan kasus ditangani, seperti yang dibahas di Bab 6.

Jika kamu tidak mengetahui kumpulan lengkap tipe yang akan diterima program saat runtime untuk disimpan dalam vector, teknik enum tidak akan berhasil. Sebagai gantinya, kamu dapat menggunakan *trait object*, yang akan kita bahas di Bab 18.

Sekarang kita telah membahas beberapa cara paling umum untuk menggunakan vector, pastikan untuk meninjau [dokumentasi API][vec-api]<!-- ignore --> untuk semua method berguna yang didefinisikan pada `Vec<T>` oleh pustaka standar. Misalnya, selain `push`, method `pop` menghapus dan mengembalikan elemen terakhir.

### Menghapus Vector Juga Menghapus Elemennya

Seperti `struct` lainnya, vector akan dibebaskan ketika keluar dari scope, seperti yang dianotasikan di Kode 8-10.

<figure class="listing" id="listing-8-10">


```rust
{{#rustdoc_include ../listings/ch08-common-collections/listing-08-10/src/main.rs:here}}
```


<figcaption>Kode 8-10: Menunjukkan di mana vector dan elemennya dihapus</figcaption>
</figure>

Ketika vector dihapus, semua isinya juga ikut dihapus, yang berarti integer yang ada di dalamnya akan dibersihkan. Borrow checker memastikan bahwa setiap referensi ke isi vector hanya digunakan selama vector itu sendiri masih valid.

Mari kita lanjut ke tipe koleksi berikutnya: `String`!

[data-types]: ch03-02-data-types.html#data-types
[nomicon]: ../nomicon/vec/vec.html
[vec-api]: ../std/vec/struct.Vec.html
[deref]: ch15-02-deref.html#following-the-pointer-to-the-value-with-the-dereference-operator
