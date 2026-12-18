<!-- Old headings. Do not remove or links may break. -->

<a id="comparing-performance-loops-vs-iterators"></a>

## Performa pada Loop vs. Iterator

Untuk menentukan apakah sebaiknya menggunakan loop atau iterator, kamu perlu tahu implementasi mana yang lebih cepat: versi fungsi `search` dengan loop `for` eksplisit, atau versi dengan iterator.

Kami menjalankan benchmark dengan memuat seluruh isi _The Adventures of Sherlock Holmes_ karya Sir Arthur Conan Doyle ke dalam sebuah `String`, lalu mencari kata _the_ di dalam isi tersebut. Berikut hasil benchmark untuk versi `search` yang menggunakan loop `for` dan versi yang menggunakan iterator:

```text
test bench_search_for  ... bench:  19,620,300 ns/iter (+/- 915,700)
test bench_search_iter ... bench:  19,234,900 ns/iter (+/- 657,200)
```

Kedua implementasi memiliki performa yang mirip! Kita tidak akan menjelaskan kode benchmark di sini, karena tujuannya bukan untuk membuktikan bahwa kedua versi setara, melainkan untuk mendapatkan gambaran umum tentang bagaimana kedua implementasi ini dibandingkan dari sisi performa.

Untuk benchmark yang lebih komprehensif, kamu sebaiknya memeriksa berbagai teks dengan ukuran berbeda sebagai `contents`, kata-kata dan panjang kata yang berbeda sebagai `query`, serta berbagai variasi lainnya. Intinya adalah ini: iterator, meskipun merupakan abstraksi tingkat tinggi, dikompilasi menjadi kode yang kurang lebih sama dengan kode tingkat rendah yang kamu tulis sendiri. Iterator adalah salah satu *zero-cost abstraction* Rust, yang berarti menggunakan abstraksi tersebut tidak menambah overhead runtime apa pun. Ini mirip dengan cara Bjarne Stroustrup, perancang dan implementator asli C++, mendefinisikan zero-overhead dalam presentasi keynote-nya di ETAPS 2012 yang berjudul “Foundations of C++”:

> Secara umum, implementasi C++ mematuhi prinsip zero-overhead: apa yang tidak kamu gunakan, tidak kamu bayar. Dan lebih jauh lagi: apa yang kamu gunakan, tidak bisa kamu tulis tangan dengan lebih baik.

Dalam banyak kasus, kode Rust yang menggunakan iterator dikompilasi menjadi assembly yang sama dengan yang akan kamu tulis dengan tangan. Optimasi seperti *loop unrolling* dan penghapusan pemeriksaan batas (*bounds checking*) pada akses array berlaku dan membuat kode hasilnya sangat efisien. Sekarang setelah kamu mengetahui hal ini, kamu bisa menggunakan iterator dan closure tanpa rasa takut! Keduanya membuat kode terlihat seperti berada di tingkat yang lebih tinggi, tetapi tidak menimbulkan penalti performa saat runtime.

## Ringkasan

Closure dan iterator adalah fitur Rust yang terinspirasi dari gagasan bahasa pemrograman fungsional. Keduanya berkontribusi pada kemampuan Rust untuk mengekspresikan gagasan tingkat tinggi secara jelas dengan performa tingkat rendah. Implementasi closure dan iterator sedemikian rupa sehingga performa runtime tidak terpengaruh. Ini adalah bagian dari tujuan Rust untuk berusaha menyediakan zero-cost abstraction.

Sekarang setelah kita meningkatkan keekspresifan proyek I/O kita, mari kita lihat beberapa fitur lain dari `cargo` yang akan membantu kita membagikan proyek ini kepada dunia.
