## Memproses Serangkaian Item dengan Iterator

Pola iterator memungkinkanmu melakukan suatu tugas pada serangkaian item secara bergiliran. Iterator bertanggung jawab atas logika untuk melakukan iterasi pada setiap item dan menentukan kapan rangkaian tersebut selesai. Ketika kamu menggunakan iterator, kamu tidak perlu menulis ulang logika itu sendiri.

Di Rust, iterator bersifat *lazy*, yang berarti mereka tidak memiliki efek apa pun sampai kamu memanggil method yang mengonsumsi iterator untuk menghabiskannya. Misalnya, kode di Kode 13-10 membuat iterator atas item dalam vector `v1` dengan memanggil method `iter` yang didefinisikan pada `Vec<T>`. Kode ini sendiri tidak melakukan apa pun yang berguna.

<figure class="listing" id="listing-13-10">
<span class="file-name">Nama file: src/main.rs</span>


```rust
{{#rustdoc_include ../listings/ch13-functional-features/listing-13-10/src/main.rs:here}}
```


<figcaption>Kode 13-10: Membuat sebuah iterator</figcaption>
</figure>

Iterator disimpan di dalam variabel `v1_iter`. Setelah kita membuat iterator, kita bisa menggunakannya dengan berbagai cara. Di Kode 3-5, kita melakukan iterasi atas sebuah array menggunakan loop `for` untuk menjalankan kode pada setiap item di dalamnya. Secara implisit, itu membuat dan kemudian mengonsumsi sebuah iterator, tetapi kita belum membahas secara detail bagaimana cara kerjanya hingga sekarang.

Dalam contoh di Kode 13-11, kita memisahkan pembuatan iterator dari penggunaan iterator di dalam loop `for`. Ketika loop `for` dipanggil dengan menggunakan iterator di `v1_iter`, setiap elemen dalam iterator dipakai pada satu iterasi loop, yang mencetak setiap nilai.

<figure class="listing" id="listing-13-11">
<span class="file-name">Nama file: src/main.rs</span>


```rust
{{#rustdoc_include ../listings/ch13-functional-features/listing-13-11/src/main.rs:here}}
```


<figcaption>Kode 13-11: Menggunakan iterator dalam loop <code>for</code></figcaption>
</figure>

Dalam bahasa pemrograman yang tidak memiliki iterator yang disediakan pustaka standarnya, kamu mungkin akan menulis fungsionalitas yang sama ini dengan memulai variabel di indeks 0, menggunakan variabel tersebut untuk mengindeks vector guna mendapatkan nilai, dan menaikkan nilai variabel dalam sebuah loop sampai mencapai jumlah total item dalam vector.

Iterator menangani semua logika itu untukmu, sehingga mengurangi kode berulang yang berpotensi membuat kesalahan. Iterator memberimu fleksibilitas lebih untuk menggunakan logika yang sama pada banyak jenis urutan yang berbeda, bukan hanya struktur data yang bisa diindeks, seperti vector. Mari kita lihat bagaimana iterator melakukan itu.

### Trait `Iterator` dan Method `next`

Semua iterator mengimplementasikan sebuah trait bernama `Iterator` yang didefinisikan di pustaka standar. Definisi trait ini terlihat seperti ini:

```rust
pub trait Iterator {
    type Item;

    fn next(&mut self) -> Option<Self::Item>;

    // methods with default implementations elided
}
```

Perhatikan bahwa definisi ini menggunakan sintaks baru: `type Item` dan `Self::Item`, yang mendefinisikan sebuah *associated type* dengan trait ini. Kita akan membahas associated type secara mendalam di Bab 20. Untuk sekarang, yang perlu kamu ketahui adalah kode ini menyatakan bahwa mengimplementasikan trait `Iterator` mengharuskanmu juga mendefinisikan tipe `Item`, dan tipe `Item` ini digunakan dalam tipe kembalian method `next`. Dengan kata lain, tipe `Item` akan menjadi tipe yang dikembalikan dari iterator.

Trait `Iterator` hanya mewajibkan implementornya mendefinisikan satu method: method `next`, yang mengembalikan satu item dari iterator pada satu waktu, dibungkus dalam `Some`, dan ketika iterasi selesai, mengembalikan `None`.

Kita bisa memanggil method `next` pada iterator secara langsung; Kode 13-12 mendemonstrasikan nilai apa saja yang dikembalikan dari pemanggilan `next` berulang kali pada iterator yang dibuat dari vector.

<figure class="listing" id="listing-13-12">
<span class="file-name">Nama file: src/lib.rs</span>


```rust,noplayground
{{#rustdoc_include ../listings/ch13-functional-features/listing-13-12/src/lib.rs:here}}
```


<figcaption>Kode 13-12: Memanggil method <code>next</code> pada sebuah iterator</figcaption>
</figure>

Perhatikan bahwa kita perlu membuat `v1_iter` *mutable*: memanggil method `next` pada sebuah iterator mengubah state internal yang digunakan iterator untuk melacak posisinya dalam urutan. Dengan kata lain, kode ini *mengonsumsi*, atau menghabiskan, iterator tersebut. Setiap pemanggilan `next` memakan satu item dari iterator. Kita tidak perlu membuat `v1_iter` *mutable* ketika menggunakan loop `for`, karena loop tersebut mengambil kepemilikan atas `v1_iter` dan membuatnya *mutable* di balik layar.

Perhatikan juga bahwa nilai yang kita dapatkan dari pemanggilan `next` adalah referensi *immutable* ke nilai-nilai dalam vector. Method `iter` menghasilkan iterator atas referensi *immutable*. Jika kita ingin membuat iterator yang mengambil kepemilikan atas `v1` dan mengembalikan nilai yang dimiliki, kita bisa memanggil `into_iter` alih-alih `iter`. Demikian pula, jika kita ingin melakukan iterasi atas referensi *mutable*, kita bisa memanggil `iter_mut` alih-alih `iter`.

### Method yang Mengonsumsi Iterator

Trait `Iterator` memiliki sejumlah method berbeda dengan implementasi default yang disediakan oleh pustaka standar; kamu bisa mengetahui tentang method-method ini dengan membaca dokumentasi API pustaka standar untuk trait `Iterator`. Beberapa method ini memanggil method `next` di dalam definisinya, itulah sebabnya kamu diwajibkan mengimplementasikan method `next` ketika mengimplementasikan trait `Iterator`.

Method yang memanggil `next` disebut *consuming adapter*, karena memanggilnya akan menghabiskan iterator. Salah satu contohnya adalah method `sum`, yang mengambil kepemilikan atas iterator dan melakukan iterasi pada item-itemnya dengan memanggil `next` berulang kali, sehingga mengonsumsi iterator tersebut. Saat melakukan iterasi, ia menambahkan setiap item ke total yang berjalan dan mengembalikan total ketika iterasi selesai. Kode 13-13 memiliki tes yang mengilustrasikan penggunaan method `sum`.

<figure class="listing" id="listing-13-13">
<span class="file-name">Nama file: src/lib.rs</span>


```rust,noplayground
{{#rustdoc_include ../listings/ch13-functional-features/listing-13-13/src/lib.rs:here}}
```


<figcaption>Kode 13-13: Memanggil method <code>sum</code> untuk mendapatkan total dari semua item dalam iterator</figcaption>
</figure>

Kita tidak diperbolehkan menggunakan `v1_iter` setelah pemanggilan `sum`, karena `sum` mengambil kepemilikan atas iterator tempat kita memanggilnya.

### Method yang Menghasilkan Iterator Lain

*Iterator adapter* adalah method yang didefinisikan pada trait `Iterator` yang tidak mengonsumsi iterator. Sebaliknya, mereka menghasilkan iterator yang berbeda dengan mengubah beberapa aspek dari iterator asli.

Kode 13-14 menunjukkan contoh pemanggilan iterator adapter method `map`, yang menerima sebuah closure untuk dipanggil pada setiap item saat item-item tersebut diiterasi. Method `map` mengembalikan iterator baru yang menghasilkan item yang sudah dimodifikasi. Closure di sini membuat iterator baru di mana setiap item dari vector akan ditambah 1.

<figure class="listing" id="listing-13-14">
<span class="file-name">Nama file: src/main.rs</span>


```rust,not_desired_behavior
{{#rustdoc_include ../listings/ch13-functional-features/listing-13-14/src/main.rs:here}}
```


<figcaption>Kode 13-14: Memanggil iterator adapter <code>map</code> untuk membuat iterator baru</figcaption>
</figure>

Namun, kode ini menghasilkan peringatan:

```console
{{#include ../listings/ch13-functional-features/listing-13-14/output.txt}}
```

Kode di Kode 13-14 tidak melakukan apa pun; closure yang kita tentukan tidak pernah dipanggil. Peringatan ini mengingatkan kita alasannya: iterator adapter bersifat lazy, dan kita perlu mengonsumsi iterator di sini.

Untuk memperbaiki peringatan ini dan mengonsumsi iterator, kita akan menggunakan method `collect`, yang kita gunakan dengan `env::args` di Kode 12-1. Method ini mengonsumsi iterator dan mengumpulkan nilai-nilai hasilnya ke dalam tipe koleksi data.

Di Kode 13-15, kita mengumpulkan hasil dari iterasi atas iterator yang dikembalikan dari pemanggilan `map` ke dalam sebuah vector. Vector ini akan berisi setiap item dari vector asli, yang sudah ditambah 1.

<figure class="listing" id="listing-13-15">
<span class="file-name">Nama file: src/main.rs</span>


```rust
{{#rustdoc_include ../listings/ch13-functional-features/listing-13-15/src/main.rs:here}}
```


<figcaption>Kode 13-15: Memanggil method <code>map</code> untuk membuat iterator baru, lalu memanggil method <code>collect</code> untuk mengonsumsi iterator baru dan membuat vector</figcaption>
</figure>

Karena `map` menerima sebuah closure, kita bisa menentukan operasi apa pun yang ingin kita lakukan pada setiap item. Ini adalah contoh yang bagus tentang bagaimana closure memungkinkanmu menyesuaikan suatu perilaku sambil tetap menggunakan kembali perilaku iterasi yang disediakan oleh trait `Iterator`.

Kamu bisa merangkai (*chain*) beberapa pemanggilan iterator adapter untuk melakukan tindakan yang kompleks dengan cara yang mudah dibaca. Tetapi karena semua iterator bersifat lazy, kamu harus memanggil salah satu method consuming adapter untuk mendapatkan hasil dari pemanggilan iterator adapter.

<!-- Old headings. Do not remove or links may break. -->

<a id="using-closures-that-capture-their-environment"></a>

### Closure yang Menangkap Lingkungannya

Banyak iterator adapter menerima closure sebagai argumen, dan biasanya closure yang kita tentukan sebagai argumen untuk iterator adapter adalah closure yang menangkap lingkungannya.

Untuk contoh ini, kita akan menggunakan method `filter` yang menerima sebuah closure. Closure menerima satu item dari iterator dan mengembalikan `bool`. Jika closure mengembalikan `true`, nilai tersebut akan disertakan dalam iterator yang dihasilkan oleh `filter`. Jika closure mengembalikan `false`, nilai tersebut tidak akan disertakan.

Di Kode 13-16, kita menggunakan `filter` dengan sebuah closure yang menangkap variabel `shoe_size` dari lingkungannya untuk melakukan iterasi pada kumpulan instance struct `Shoe`. Ia hanya akan mengembalikan sepatu yang berukuran sesuai yang ditentukan.

<figure class="listing" id="listing-13-16">
<span class="file-name">Nama file: src/lib.rs</span>


```rust,noplayground
{{#rustdoc_include ../listings/ch13-functional-features/listing-13-16/src/lib.rs}}
```


<figcaption>Kode 13-16: Menggunakan method <code>filter</code> dengan sebuah closure yang menangkap <code>shoe_size</code></figcaption>
</figure>

Fungsi `shoes_in_size` mengambil kepemilikan atas sebuah vector sepatu dan ukuran sepatu sebagai parameter. Ia mengembalikan vector yang hanya berisi sepatu dengan ukuran yang ditentukan.

Di dalam body `shoes_in_size`, kita memanggil `into_iter` untuk membuat iterator yang mengambil kepemilikan atas vector. Kemudian, kita memanggil `filter` untuk mengadaptasi iterator tersebut menjadi iterator baru yang hanya berisi elemen-elemen yang closure-nya mengembalikan `true`.

Closure menangkap parameter `shoe_size` dari lingkungan dan membandingkan nilainya dengan ukuran setiap sepatu, hanya menyimpan sepatu yang berukuran sesuai yang ditentukan. Terakhir, memanggil `collect` mengumpulkan nilai-nilai yang dikembalikan oleh iterator hasil adaptasi ke dalam sebuah vector yang dikembalikan oleh fungsi.

Tes menunjukkan bahwa ketika kita memanggil `shoes_in_size`, kita hanya mendapatkan sepatu yang memiliki ukuran sama dengan nilai yang kita tentukan.
