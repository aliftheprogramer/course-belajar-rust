## Alur Kontrol Ringkas dengan `if let` dan `let...else`

Sintaks `if let` memungkinkanmu menggabungkan `if` dan `let` menjadi cara yang lebih ringkas untuk menangani nilai yang cocok dengan satu pola sambil mengabaikan sisanya. Perhatikan program di Kode 6-6 yang melakukan pencocokan pada nilai `Option<u8>` di dalam variabel `config_max`, tetapi hanya ingin menjalankan kode jika nilainya adalah varian `Some`.

<figure class="listing" id="listing-6-6">


```rust
{{#rustdoc_include ../listings/ch06-enums-and-pattern-matching/listing-06-06/src/main.rs:here}}
```


<figcaption>Kode 6-6: Sebuah <code>match</code> yang hanya peduli untuk menjalankan kode ketika nilainya adalah <code>Some</code></figcaption>
</figure>

Jika nilainya adalah `Some`, kita mencetak nilai di dalam varian `Some` dengan mengikat nilai tersebut ke variabel `max` dalam pola. Kita tidak ingin melakukan apa pun dengan nilai `None`. Untuk memenuhi ekspresi `match`, kita harus menambahkan `_ => ()` setelah memproses hanya satu varian, yang merupakan kode *boilerplate* yang menjengkelkan untuk ditambahkan.

Sebagai gantinya, kita bisa menulis ini dengan cara yang lebih singkat menggunakan `if let`. Kode berikut berperilaku sama seperti `match` di Kode 6-6:

```rust
{{#rustdoc_include ../listings/ch06-enums-and-pattern-matching/no-listing-12-if-let/src/main.rs:here}}
```

Sintaks `if let` menerima sebuah pola dan sebuah ekspresi yang dipisahkan oleh tanda sama dengan. Cara kerjanya sama seperti `match`, di mana ekspresi diberikan ke `match` dan pola tersebut menjadi *arm* pertamanya. Dalam kasus ini, polanya adalah `Some(max)`, dan `max` akan terikat ke nilai di dalam `Some`. Kita kemudian dapat menggunakan `max` di dalam badan blok `if let` dengan cara yang sama seperti kita menggunakan `max` di *match arm* yang sesuai. Kode dalam blok `if let` hanya berjalan jika nilainya cocok dengan pola.

Menggunakan `if let` berarti lebih sedikit pengetikan, lebih sedikit indentasi, dan lebih sedikit kode *boilerplate*. Namun, kamu kehilangan pemeriksaan kelengkapan (*exhaustive*) yang diterapkan oleh `match`, yang memastikan bahwa kamu tidak lupa menangani kasus apa pun. Memilih antara `match` dan `if let` bergantung pada apa yang sedang kamu lakukan dalam situasimu dan apakah mendapatkan keringkasan merupakan pertukaran yang tepat untuk kehilangan pemeriksaan kelengkapan.

Dengan kata lain, kamu dapat menganggap `if let` sebagai *syntax sugar* untuk `match` yang menjalankan kode ketika nilai cocok dengan satu pola dan kemudian mengabaikan semua nilai lainnya.

Kita dapat menyertakan `else` dengan `if let`. Blok kode yang menyertai `else` sama dengan blok kode yang akan menyertai kasus `_` dalam ekspresi `match` yang setara dengan `if let` dan `else` tersebut. Ingat definisi *enum* `Coin` di Kode 6-4, di mana varian `Quarter` juga menyimpan nilai `UsState`. Jika kita ingin menghitung semua koin non-*quarter* yang kita temukan sambil tetap mengumumkan negara bagian dari *quarter*, kita bisa melakukannya dengan ekspresi `match`, seperti ini:

```rust
{{#rustdoc_include ../listings/ch06-enums-and-pattern-matching/no-listing-13-count-and-announce-match/src/main.rs:here}}
```

Atau kita bisa menggunakan ekspresi `if let` dan `else`, seperti ini:

```rust
{{#rustdoc_include ../listings/ch06-enums-and-pattern-matching/no-listing-14-count-and-announce-if-let-else/src/main.rs:here}}
```

## Tetap di “Jalur Bahagia” dengan `let...else`

Pola yang umum adalah melakukan beberapa komputasi ketika sebuah nilai ada dan mengembalikan nilai *default* jika tidak. Melanjutkan contoh kita tentang koin dengan nilai `UsState`, jika kita ingin mengatakan sesuatu yang lucu bergantung pada seberapa tua negara bagian pada *quarter* tersebut, kita mungkin memperkenalkan sebuah *method* pada `UsState` untuk memeriksa usia negara bagian, seperti berikut:

```rust
{{#rustdoc_include ../listings/ch06-enums-and-pattern-matching/listing-06-07/src/main.rs:state}}
```

Kemudian, kita mungkin menggunakan `if let` untuk melakukan pencocokan pada jenis koin, dengan memperkenalkan variabel `state` di dalam badan kondisi, seperti pada Kode 6-7.

<figure class="listing" id="listing-6-7">


```rust
{{#rustdoc_include ../listings/ch06-enums-and-pattern-matching/listing-06-07/src/main.rs:describe}}
```


<figcaption>Kode 6-7: Memeriksa apakah sebuah negara bagian sudah ada pada tahun 1900 dengan menggunakan kondisi bertingkat di dalam <code>if let</code></figcaption>
</figure>

Itu berhasil menyelesaikan pekerjaan, tetapi pekerjaan itu sudah dipindahkan ke dalam badan pernyataan `if let`, dan jika pekerjaan yang harus dilakukan lebih rumit, mungkin sulit untuk mengikuti dengan tepat bagaimana cabang-cabang tingkat atas saling berhubungan. Kita juga bisa memanfaatkan fakta bahwa ekspresi menghasilkan sebuah nilai untuk menghasilkan `state` dari `if let` atau untuk kembali lebih awal (*return early*), seperti pada Kode 6-8. (Kamu juga bisa melakukan sesuatu yang serupa dengan `match`.)

<figure class="listing" id="listing-6-8">


```rust
{{#rustdoc_include ../listings/ch06-enums-and-pattern-matching/listing-06-08/src/main.rs:describe}}
```


<figcaption>Kode 6-8: Menggunakan <code>if let</code> untuk menghasilkan sebuah nilai atau kembali lebih awal</figcaption>
</figure>

Namun, ini juga sedikit merepotkan untuk diikuti dengan caranya sendiri! Satu cabang dari `if let` menghasilkan sebuah nilai, dan cabang lainnya kembali dari fungsi sepenuhnya.

Untuk membuat pola umum ini lebih mudah diekspresikan, Rust memiliki `let...else`. Sintaks `let...else` menerima pola di sisi kiri dan sebuah ekspresi di sisi kanan, mirip dengan `if let`, tetapi ia tidak memiliki cabang `if`, hanya cabang `else`. Jika pola cocok, ia akan mengikat nilai dari pola tersebut ke dalam *scope* luar. Jika pola *tidak* cocok, program akan masuk ke *arm* `else`, yang harus mengembalikan nilai dari fungsi.

Pada Kode 6-9, kamu dapat melihat bagaimana Kode 6-8 terlihat ketika menggunakan `let...else` sebagai pengganti `if let`.

<figure class="listing" id="listing-6-9">


```rust
{{#rustdoc_include ../listings/ch06-enums-and-pattern-matching/listing-06-09/src/main.rs:describe}}
```


<figcaption>Kode 6-9: Menggunakan <code>let...else</code> untuk memperjelas alur melalui fungsi</figcaption>
</figure>

Perhatikan bahwa dengan cara ini, kode tetap berada di “jalur bahagia” pada badan utama fungsi, tanpa memiliki alur kontrol yang sangat berbeda untuk dua cabang seperti yang dilakukan oleh `if let`.

Jika kamu memiliki situasi di mana program kamu memiliki logika yang terlalu bertele-tele untuk diekspresikan menggunakan `match`, ingatlah bahwa `if let` dan `let...else` juga ada di perkakas Rust kamu.

## Ringkasan

Kita sekarang telah membahas cara menggunakan *enum* untuk membuat tipe kustom yang dapat berupa salah satu dari sekumpulan nilai yang dienumerasi. Kita telah menunjukkan bagaimana tipe `Option<T>` dari pustaka standar membantumu menggunakan sistem tipe untuk mencegah error. Ketika nilai *enum* memiliki data di dalamnya, kamu dapat menggunakan `match` atau `if let` untuk mengekstrak dan menggunakan nilai-nilai tersebut, tergantung pada berapa banyak kasus yang perlu kamu tangani.

Program Rust kamu sekarang dapat mengekspresikan konsep dalam domainmu menggunakan *struct* dan *enum*. Membuat tipe kustom untuk digunakan dalam API kamu memastikan keamanan tipe: kompilator akan memastikan bahwa fungsimu hanya menerima nilai dari tipe yang diharapkan oleh masing-masing fungsi.

Untuk menyediakan API yang terorganisasi dengan baik bagi penggunamu, yang mudah digunakan dan hanya mengekspos apa yang benar-benar dibutuhkan penggunamu, mari kita beralih ke modul di Rust.
