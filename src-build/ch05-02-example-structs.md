## Contoh Program Menggunakan Struct

Untuk memahami kapan kita mungkin ingin menggunakan *struct*, mari kita tulis sebuah program yang menghitung luas sebuah persegi panjang. Kita akan mulai dengan menggunakan variabel tunggal, lalu merefaktor program sampai kita menggunakan *struct*.

Mari kita buat sebuah *binary project* baru dengan Cargo bernama _rectangles_ yang akan menerima lebar dan tinggi sebuah persegi panjang yang ditentukan dalam piksel, lalu menghitung luas persegi panjang tersebut. Kode 5-8 menunjukkan program singkat dengan satu cara untuk melakukan hal tersebut di dalam _src/main.rs_ proyek kita.

<figure class="listing" id="listing-5-8">
<span class="file-name">Nama file: src/main.rs</span>


```rust
{{#rustdoc_include ../listings/ch05-using-structs-to-structure-related-data/listing-05-08/src/main.rs:all}}
```


<figcaption>Kode 5-8: Menghitung luas persegi panjang yang ditentukan oleh variabel lebar dan tinggi yang terpisah</figcaption>
</figure>

Sekarang, jalankan program ini menggunakan `cargo run`:

```console
{{#include ../listings/ch05-using-structs-to-structure-related-data/listing-05-08/output.txt}}
```

Kode ini berhasil menghitung luas persegi panjang dengan memanggil fungsi `area` dengan setiap dimensi, tetapi kita masih bisa melakukan lebih banyak hal untuk membuat kode ini lebih jelas dan mudah dibaca.

Masalah dari kode ini terlihat jelas pada tanda tangan fungsi `area`:

```rust,ignore
{{#rustdoc_include ../listings/ch05-using-structs-to-structure-related-data/listing-05-08/src/main.rs:here}}
```

Fungsi `area` seharusnya menghitung luas satu persegi panjang, tetapi fungsi yang kita tulis memiliki dua parameter, dan tidak jelas di mana pun dalam program kita bahwa parameter-parameter tersebut saling berhubungan. Akan lebih mudah dibaca dan dikelola jika lebar dan tinggi dikelompokkan bersama. Kita sebenarnya sudah pernah membahas salah satu cara untuk melakukannya di bagian [“Tipe Tuple”][the-tuple-type]<!-- ignore --> pada Bab 3: dengan menggunakan *tuple*.

### Refaktor dengan Tuple

Kode 5-9 menunjukkan versi lain dari program kita yang menggunakan *tuple*.

<figure class="listing" id="listing-5-9">
<span class="file-name">Nama file: src/main.rs</span>


```rust
{{#rustdoc_include ../listings/ch05-using-structs-to-structure-related-data/listing-05-09/src/main.rs}}
```


<figcaption>Kode 5-9: Menentukan lebar dan tinggi persegi panjang dengan sebuah <em>tuple</em></figcaption>
</figure>

Dalam satu sisi, program ini lebih baik. *Tuple* memberi kita sedikit struktur, dan sekarang kita hanya mengirim satu argumen. Tetapi di sisi lain, versi ini kurang jelas: *tuple* tidak memberi nama pada elemennya, sehingga kita harus mengakses bagian-bagian *tuple* menggunakan indeks, yang membuat perhitungan kita menjadi kurang jelas.

Tertukarnya lebar dan tinggi tidak akan berpengaruh pada perhitungan luas, tetapi jika kita ingin menggambar persegi panjang di layar, hal itu akan menjadi masalah! Kita harus ingat bahwa `width` adalah indeks *tuple* `0` dan `height` adalah indeks *tuple* `1`. Hal ini akan lebih sulit lagi dipahami dan diingat oleh orang lain jika mereka menggunakan kode kita. Karena kita belum menyampaikan makna data kita di dalam kode, menjadi lebih mudah untuk memasukkan kesalahan.

<!-- Old headings. Do not remove or links may break. -->

<a id="refactoring-with-structs-adding-more-meaning"></a>

### Refaktor dengan Struct

Kita menggunakan *struct* untuk menambahkan makna dengan memberi label pada data. Kita dapat mengubah *tuple* yang kita gunakan menjadi sebuah *struct* dengan nama untuk keseluruhan data serta nama untuk bagian-bagiannya, seperti ditunjukkan pada Kode 5-10.

<figure class="listing" id="listing-5-10">
<span class="file-name">Nama file: src/main.rs</span>


```rust
{{#rustdoc_include ../listings/ch05-using-structs-to-structure-related-data/listing-05-10/src/main.rs}}
```


<figcaption>Kode 5-10: Mendefinisikan <em>struct</em> <code>Rectangle</code></figcaption>
</figure>

Di sini, kita mendefinisikan sebuah *struct* dan memberinya nama `Rectangle`. Di dalam kurung kurawal, kita mendefinisikan *field* sebagai `width` dan `height`, yang keduanya memiliki tipe `u32`. Kemudian, di dalam `main`, kita membuat sebuah *instance* tertentu dari `Rectangle` yang memiliki lebar `30` dan tinggi `50`.

Fungsi `area` kita sekarang didefinisikan dengan satu parameter, yang kita beri nama `rectangle`, dengan tipe berupa *immutable borrow* dari sebuah *instance* *struct* `Rectangle`. Seperti yang disebutkan di Bab 4, kita ingin meminjam *struct* alih-alih mengambil kepemilikannya. Dengan cara ini, `main` tetap memiliki kepemilikannya dan dapat terus menggunakan `rect1`, itulah alasan kita menggunakan `&` dalam tanda tangan fungsi dan di tempat kita memanggil fungsi tersebut.

Fungsi `area` mengakses *field* `width` dan `height` dari *instance* `Rectangle` (perhatikan bahwa mengakses *field* dari sebuah *instance* *struct* yang dipinjam tidak memindahkan nilai *field*, itulah sebabnya kamu sering melihat peminjaman *struct*). Tanda tangan fungsi `area` kini menyatakan dengan tepat apa yang kita maksud: menghitung luas `Rectangle`, menggunakan *field* `width` dan `height`-nya. Ini menyampaikan bahwa lebar dan tinggi saling berhubungan, dan memberi nama deskriptif pada nilai-nilai tersebut alih-alih menggunakan indeks *tuple* `0` dan `1`. Ini adalah kemenangan untuk kejelasan.

<!-- Old headings. Do not remove or links may break. -->

<a id="adding-useful-functionality-with-derived-traits"></a>

### Menambah Fungsionalitas dengan *Derived Trait*

Akan berguna jika kita bisa mencetak sebuah *instance* `Rectangle` saat sedang men-*debug* program dan melihat nilai dari semua *field*-nya. Kode 5-11 mencoba menggunakan [makro `println!`][println]<!-- ignore --> seperti yang sudah kita gunakan di bab-bab sebelumnya. Namun, ini tidak akan berhasil.

<figure class="listing" id="listing-5-11">
<span class="file-name">Nama file: src/main.rs</span>


```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch05-using-structs-to-structure-related-data/listing-05-11/src/main.rs}}
```


<figcaption>Kode 5-11: Mencoba mencetak sebuah <em>instance</em> <code>Rectangle</code></figcaption>
</figure>

Ketika kita mengompilasi kode ini, kita mendapatkan error dengan pesan inti berikut:

```text
{{#include ../listings/ch05-using-structs-to-structure-related-data/listing-05-11/output.txt:3}}
```

Makro `println!` dapat melakukan banyak jenis pemformatan, dan secara bawaan, kurung kurawal memberi tahu `println!` untuk menggunakan pemformatan yang dikenal sebagai `Display`: keluaran yang dimaksudkan untuk langsung dikonsumsi oleh pengguna akhir. Tipe primitif yang sudah kita lihat sejauh ini mengimplementasikan `Display` secara bawaan karena hanya ada satu cara yang kamu inginkan untuk menampilkan angka `1` atau tipe primitif lainnya kepada pengguna. Tetapi dengan *struct*, cara `println!` seharusnya memformat keluarannya menjadi kurang jelas karena ada lebih banyak kemungkinan tampilan: Apakah kamu ingin menggunakan koma atau tidak? Apakah kamu ingin mencetak kurung kurawal? Apakah semua *field* harus ditampilkan? Karena ambiguitas ini, Rust tidak mencoba menebak apa yang kita inginkan, dan *struct* tidak memiliki implementasi `Display` bawaan untuk digunakan dengan `println!` dan placeholder `{}`.

Jika kita terus membaca error tersebut, kita akan menemukan catatan yang membantu ini:

```text
{{#include ../listings/ch05-using-structs-to-structure-related-data/listing-05-11/output.txt:9:10}}
```

Mari kita coba! Pemanggilan makro `println!` sekarang akan terlihat seperti `println!("rect1 is {rect1:?}");`. Menempatkan penentu `:?` di dalam kurung kurawal memberi tahu `println!` bahwa kita ingin menggunakan format keluaran yang disebut `Debug`. *Trait* `Debug` memungkinkan kita mencetak *struct* kita dengan cara yang berguna bagi developer sehingga kita dapat melihat nilainya saat men-debug kode kita.

Kompilasi kode dengan perubahan ini. Sial! Kita masih mendapatkan error:

```text
{{#include ../listings/ch05-using-structs-to-structure-related-data/output-only-01-debug/output.txt:3}}
```

Tetapi sekali lagi, kompilator memberi kita catatan yang membantu:

```text
{{#include ../listings/ch05-using-structs-to-structure-related-data/output-only-01-debug/output.txt:9:10}}
```

Rust *memang* memiliki fungsionalitas untuk mencetak informasi debugging, tetapi kita harus secara eksplisit memilih agar fungsionalitas itu tersedia untuk *struct* kita. Untuk melakukannya, kita menambahkan *outer attribute* `#[derive(Debug)]` tepat sebelum definisi *struct*, seperti ditunjukkan pada Kode 5-12.

<figure class="listing" id="listing-5-12">
<span class="file-name">Nama file: src/main.rs</span>


```rust
{{#rustdoc_include ../listings/ch05-using-structs-to-structure-related-data/listing-05-12/src/main.rs}}
```


<figcaption>Kode 5-12: Menambahkan atribut untuk men-derive <em>trait</em> <code>Debug</code> dan mencetak <em>instance</em> <code>Rectangle</code> menggunakan format debug</figcaption>
</figure>

Sekarang ketika kita menjalankan program, kita tidak akan mendapatkan error, dan kita akan melihat keluaran berikut:

```console
{{#include ../listings/ch05-using-structs-to-structure-related-data/listing-05-12/output.txt}}
```

Mantap! Keluarannya memang tidak yang paling rapi, tetapi itu menunjukkan nilai dari semua *field* untuk *instance* ini, yang tentunya akan sangat membantu saat debugging. Ketika kita memiliki *struct* yang lebih besar, akan berguna jika keluarannya sedikit lebih mudah dibaca; dalam kasus itu, kita bisa menggunakan `{:#?}` alih-alih `{:?}` dalam string `println!`. Dalam contoh ini, menggunakan gaya `{:#?}` akan menghasilkan keluaran berikut:

```console
{{#include ../listings/ch05-using-structs-to-structure-related-data/output-only-02-pretty-debug/output.txt}}
```

Cara lain untuk mencetak sebuah nilai menggunakan format `Debug` adalah dengan menggunakan [makro `dbg!`][dbg]<!-- ignore -->, yang mengambil kepemilikan dari sebuah ekspresi (berbeda dengan `println!`, yang mengambil referensi), mencetak nomor file dan baris tempat pemanggilan makro `dbg!` tersebut berada di dalam kode kamu beserta nilai hasil dari ekspresi itu, lalu mengembalikan kepemilikan nilai tersebut.

> Catatan: Pemanggilan makro `dbg!` mencetak ke aliran konsol error standar (`stderr`), berbeda dengan `println!`, yang mencetak ke aliran konsol keluaran standar (`stdout`). Kita akan membahas lebih lanjut tentang `stderr` dan `stdout` di bagian [“Mengarahkan Error ke Standard Error” pada Bab 12][err]<!-- ignore -->.

Berikut contoh di mana kita tertarik pada nilai yang diberikan ke *field* `width`, serta nilai keseluruhan *struct* di `rect1`:

```rust
{{#rustdoc_include ../listings/ch05-using-structs-to-structure-related-data/no-listing-05-dbg-macro/src/main.rs}}
```

Kita dapat menempatkan `dbg!` di sekitar ekspresi `30 * scale` dan, karena `dbg!` mengembalikan kepemilikan dari nilai ekspresi tersebut, *field* `width` akan mendapatkan nilai yang sama seperti jika kita tidak memiliki pemanggilan `dbg!` di situ. Kita tidak ingin `dbg!` mengambil kepemilikan `rect1`, sehingga kita menggunakan referensi ke `rect1` di pemanggilan berikutnya. Berikut keluaran dari contoh ini:

```console
{{#include ../listings/ch05-using-structs-to-structure-related-data/no-listing-05-dbg-macro/output.txt}}
```

Kita dapat melihat bahwa keluaran pertama berasal dari baris 10 *src/main.rs* tempat kita men-debug ekspresi `30 * scale`, dan nilai hasilnya adalah `60` (format `Debug` untuk bilangan bulat hanya mencetak nilainya saja). Pemanggilan `dbg!` pada baris 14 *src/main.rs* mengeluarkan nilai dari `&rect1`, yaitu *struct* `Rectangle`. Keluaran ini menggunakan format `Debug` yang rapi untuk tipe `Rectangle`. Makro `dbg!` bisa sangat membantu ketika kamu sedang mencoba mencari tahu apa yang dilakukan kodemu!

Selain *trait* `Debug`, Rust menyediakan sejumlah *trait* untuk kita gunakan bersama atribut `derive` yang dapat menambahkan perilaku berguna ke tipe kustom kita. *Trait* tersebut dan perilakunya tercantum di [Lampiran C][app-c]<!-- ignore -->. Kita akan membahas cara mengimplementasikan *trait* ini dengan perilaku kustom serta cara membuat *trait* kita sendiri di Bab 10. Ada juga banyak atribut selain `derive`; untuk informasi lebih lanjut, lihat [bagian “Attributes” dari Rust Reference][attributes].

Fungsi `area` kita sangat spesifik: ia hanya menghitung luas persegi panjang. Akan membantu jika perilaku ini lebih erat terhubung dengan *struct* `Rectangle` kita, karena fungsi ini tidak akan berfungsi dengan tipe lain. Mari kita lihat bagaimana kita bisa melanjutkan refaktor kode ini dengan mengubah fungsi `area` menjadi sebuah *method* `area` yang didefinisikan pada tipe `Rectangle` kita.

[the-tuple-type]: ch03-02-data-types.html#the-tuple-type
[app-c]: appendix-03-derivable-traits.md
[println]: ../std/macro.println.html
[dbg]: ../std/macro.dbg.html
[err]: ch12-06-writing-to-stderr-instead-of-stdout.html
[attributes]: ../reference/attributes.html
