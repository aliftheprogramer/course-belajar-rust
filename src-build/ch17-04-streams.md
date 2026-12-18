<!-- Old headings. Do not remove or links may break. -->

<a id="streams"></a>

## Stream: Future dalam Urutan

Ingat bagaimana kita menggunakan penerima untuk *channel* async kita sebelumnya di bab ini, di bagian [“Pengiriman Pesan”][17-02-messages]<!-- ignore -->. Metode `recv` yang async menghasilkan urutan item dari waktu ke waktu. Ini adalah contoh dari pola yang jauh lebih umum yang dikenal sebagai _stream_. Banyak konsep secara alami direpresentasikan sebagai stream: item yang menjadi tersedia dalam sebuah antrean, potongan data yang diambil secara bertahap dari sistem file ketika seluruh kumpulan data terlalu besar untuk memori komputer, atau data yang tiba melalui jaringan dari waktu ke waktu. Karena stream adalah future, kita dapat menggunakannya dengan jenis future lainnya dan menggabungkannya dengan cara yang menarik. Misalnya, kita dapat mengelompokkan kejadian agar tidak memicu terlalu banyak pemanggilan jaringan, menetapkan *timeout* pada urutan operasi yang berjalan lama, atau membatasi laju (*throttle*) event antarmuka pengguna agar tidak melakukan pekerjaan yang tidak perlu.

Kita sudah melihat urutan item di Bab 13, ketika kita membahas *trait* Iterator di bagian [“*Trait* Iterator dan Metode `next`”][iterator-trait]<!-- ignore -->, tetapi ada dua perbedaan antara iterator dan penerima *channel* async. Perbedaan pertama adalah waktu: iterator bersifat sinkron, sedangkan penerima *channel* bersifat asinkron. Perbedaan kedua adalah API-nya. Ketika bekerja langsung dengan `Iterator`, kita memanggil metode `next` yang sinkron. Khususnya dengan stream `trpl::Receiver`, kita memanggil metode `recv` yang asinkron sebagai gantinya. Selain itu, API-API ini terasa sangat mirip, dan kemiripan itu bukan kebetulan. Stream seperti bentuk iterasi yang asinkron. Namun, sementara `trpl::Receiver` secara khusus menunggu untuk menerima pesan, API stream yang bersifat umum jauh lebih luas: ia menyediakan item berikutnya seperti `Iterator` lakukan, tetapi secara asinkron.

Kemiripan antara iterator dan stream di Rust berarti kita sebenarnya dapat membuat stream dari iterator mana pun. Seperti halnya iterator, kita dapat bekerja dengan stream dengan memanggil metode `next`-nya lalu menunggu keluarannya, seperti di Kode 17-21, yang belum dapat dikompilasi.

<figure class="listing" id="listing-17-21">
<span class="file-name">Nama file: src/main.rs</span>


```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch17-async-await/listing-17-21/src/main.rs:stream}}
```


<figcaption>Kode 17-21: Membuat stream dari iterator dan mencetak nilainya</figcaption>
</figure>

Kita mulai dengan sebuah array angka, yang kita ubah menjadi iterator lalu panggil `map` untuk menggandakan semua nilainya. Kemudian kita mengubah iterator menjadi stream menggunakan fungsi `trpl::stream_from_iter`. Selanjutnya, kita melakukan perulangan atas item di dalam stream saat item tersebut tiba dengan perulangan `while let`.

Sayangnya, ketika kita mencoba menjalankan kode, kode itu tidak dapat dikompilasi dan malah melaporkan bahwa tidak ada metode `next` yang tersedia:

<!-- manual-regeneration
cd listings/ch17-async-await/listing-17-21
cargo build
copy only the error output
-->

```text
error[E0599]: no method named `next` found for struct `tokio_stream::iter::Iter` in the current scope
  --> src/main.rs:10:40
   |
10 |         while let Some(value) = stream.next().await {
   |                                        ^^^^
   |
   = help: items from traits can only be used if the trait is in scope
help: the following traits which provide `next` are implemented but not in scope; perhaps you want to import one of them
   |
1  + use crate::trpl::StreamExt;
   |
1  + use futures_util::stream::stream::StreamExt;
   |
1  + use std::iter::Iterator;
   |
1  + use std::str::pattern::Searcher;
   |
help: there is a method `try_next` with a similar name
   |
10 |         while let Some(value) = stream.try_next().await {
   |                                        ~~~~~~~~
```

Seperti yang dijelaskan oleh keluaran ini, alasan error kompilator adalah bahwa kita membutuhkan *trait* yang tepat berada dalam lingkup agar dapat menggunakan metode `next`. Mengingat pembahasan kita sejauh ini, kamu mungkin berharap *trait* itu adalah `Stream`, tetapi sebenarnya adalah `StreamExt`. Singkatan dari _extension_ (ekstensi), `Ext` adalah pola umum dalam komunitas Rust untuk memperluas satu *trait* dengan *trait* lain.

*Trait* `Stream` mendefinisikan antarmuka tingkat rendah yang secara efektif menggabungkan *trait* `Iterator` dan `Future`. `StreamExt` menyediakan kumpulan API tingkat lebih tinggi di atas `Stream`, termasuk metode `next` serta metode utilitas lain yang mirip dengan yang disediakan oleh *trait* `Iterator`. `Stream` dan `StreamExt` belum menjadi bagian dari *standard library* Rust, tetapi sebagian besar *crate* di ekosistem menggunakan definisi yang serupa.

Perbaikan untuk error kompilator adalah dengan menambahkan pernyataan `use` untuk `trpl::StreamExt`, seperti di Kode 17-22.

<figure class="listing" id="listing-17-22">
<span class="file-name">Nama file: src/main.rs</span>


```rust
{{#rustdoc_include ../listings/ch17-async-await/listing-17-22/src/main.rs:all}}
```


<figcaption>Kode 17-22: Berhasil menggunakan iterator sebagai dasar untuk stream</figcaption>
</figure>

Dengan semua bagian tersebut disatukan, kode ini bekerja sesuai dengan yang kita inginkan! Selain itu, sekarang setelah kita memiliki `StreamExt` dalam lingkup, kita dapat menggunakan semua metode utilitasnya, sama seperti dengan iterator.

[17-02-messages]: ch17-02-concurrency-with-async.html#message-passing
[iterator-trait]: ch13-02-iterators.html#the-iterator-trait-and-the-next-method
