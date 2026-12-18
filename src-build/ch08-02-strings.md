## Menyimpan Teks yang Dikodekan UTF-8 dengan String

Kita sudah membicarakan *string* di Bab 4, tetapi sekarang kita akan melihatnya lebih dalam. Para Rustacean pemula sering tersendat pada string karena tiga alasan: kecenderungan Rust untuk menampilkan kemungkinan error, string yang merupakan struktur data lebih rumit daripada yang dibayangkan banyak programmer, dan UTF-8. Faktor-faktor ini saling berpadu dengan cara yang bisa terasa sulit ketika kamu datang dari bahasa pemrograman lain.

Kita membahas string dalam konteks koleksi karena string diimplementasikan sebagai koleksi byte, ditambah beberapa method untuk memberikan fungsionalitas yang berguna ketika byte-byte tersebut diinterpretasikan sebagai teks. Di bagian ini, kita akan membahas operasi pada `String` yang juga dimiliki oleh setiap tipe koleksi, seperti membuat, memperbarui, dan membaca. Kita juga akan membahas cara-cara `String` berbeda dari koleksi lainnya, yaitu bagaimana pengindeksan pada `String` menjadi rumit karena perbedaan cara manusia dan komputer menginterpretasikan data `String`.

<!-- Old headings. Do not remove or links may break. -->

<a id="what-is-a-string"></a>

### Mendefinisikan String

Pertama-tama kita akan mendefinisikan apa yang kita maksud dengan istilah *string*. Rust hanya memiliki satu tipe string dalam bahasa intinya, yaitu *string slice* `str`, yang biasanya terlihat dalam bentuk dipinjamnya, `&str`. Di Bab 4, kita membahas string slice, yaitu referensi ke data string yang dikodekan UTF-8 dan disimpan di tempat lain. Literal string, misalnya, disimpan di dalam binary program sehingga merupakan string slice.

Tipe `String`, yang disediakan oleh pustaka standar Rust alih-alih ditanamkan dalam bahasa inti, adalah tipe string yang dapat bertambah ukurannya, dapat diubah (*mutable*), dimiliki (*owned*), dan dikodekan dengan UTF-8. Ketika para Rustacean menyebut “string” dalam Rust, mereka mungkin merujuk ke tipe `String` maupun tipe string slice `&str`, bukan hanya salah satunya. Meskipun bagian ini sebagian besar membahas `String`, kedua tipe ini banyak digunakan dalam pustaka standar Rust, dan keduanya, baik `String` maupun string slice, dikodekan dengan UTF-8.

### Membuat String Baru

Banyak operasi yang sama yang tersedia untuk `Vec<T>` juga tersedia untuk `String`, karena `String` sebenarnya diimplementasikan sebagai pembungkus di sekitar vector byte dengan beberapa jaminan, batasan, dan kemampuan tambahan. Contoh fungsi yang bekerja dengan cara yang sama pada `Vec<T>` dan `String` adalah fungsi `new` untuk membuat instance, yang ditunjukkan di Kode 8-11.

<figure class="listing" id="listing-8-11">


```rust
{{#rustdoc_include ../listings/ch08-common-collections/listing-08-11/src/main.rs:here}}
```


<figcaption>Kode 8-11: Membuat <code>String</code> baru yang kosong</figcaption>
</figure>

Baris ini membuat string baru yang kosong bernama `s`, ke dalamnya kita kemudian dapat memuat data. Seringkali, kita akan memiliki beberapa data awal yang ingin kita gunakan untuk memulai string. Untuk itu, kita menggunakan method `to_string`, yang tersedia pada tipe apa pun yang mengimplementasikan trait `Display`, seperti halnya literal string. Kode 8-12 menunjukkan dua contoh.

<figure class="listing" id="listing-8-12">


```rust
{{#rustdoc_include ../listings/ch08-common-collections/listing-08-12/src/main.rs:here}}
```


<figcaption>Kode 8-12: Menggunakan method <code>to_string</code> untuk membuat <code>String</code> dari literal string</figcaption>
</figure>

Kode ini membuat string yang berisi `initial contents`.

Kita juga dapat menggunakan fungsi `String::from` untuk membuat `String` dari literal string. Kode di Kode 8-13 setara dengan kode di Kode 8-12 yang menggunakan `to_string`.

<figure class="listing" id="listing-8-13">


```rust
{{#rustdoc_include ../listings/ch08-common-collections/listing-08-13/src/main.rs:here}}
```


<figcaption>Kode 8-13: Menggunakan fungsi <code>String::from</code> untuk membuat <code>String</code> dari literal string</figcaption>
</figure>

Karena string digunakan untuk begitu banyak hal, kita dapat menggunakan banyak API generic yang berbeda untuk string, yang memberi kita banyak pilihan. Beberapa di antaranya mungkin terlihat berlebihan, tetapi semuanya punya tempatnya sendiri! Dalam kasus ini, `String::from` dan `to_string` melakukan hal yang sama, jadi mana yang kamu pilih adalah soal gaya dan keterbacaan.

Ingat bahwa string dikodekan dengan UTF-8, sehingga kita dapat menyertakan data apa pun yang dikodekan dengan benar di dalamnya, seperti ditunjukkan di Kode 8-14.

<figure class="listing" id="listing-8-14">


```rust
{{#rustdoc_include ../listings/ch08-common-collections/listing-08-14/src/main.rs:here}}
```


<figcaption>Kode 8-14: Menyimpan salam dalam berbagai bahasa di dalam string</figcaption>
</figure>

Semua ini adalah nilai `String` yang valid.

### Memperbarui String

Sebuah `String` dapat bertambah ukurannya dan isinya dapat berubah, sama seperti isi dari `Vec<T>`, jika kamu memasukkan lebih banyak data ke dalamnya. Selain itu, kamu dapat dengan mudah menggunakan operator `+` atau makro `format!` untuk menggabungkan nilai `String`.

<!-- Old headings. Do not remove or links may break. -->

<a id="appending-to-a-string-with-push_str-and-push"></a>

#### Menambahkan dengan `push_str` atau `push`

Kita dapat memperbesar `String` dengan menggunakan method `push_str` untuk menambahkan string slice, seperti ditunjukkan di Kode 8-15.

<figure class="listing" id="listing-8-15">


```rust
{{#rustdoc_include ../listings/ch08-common-collections/listing-08-15/src/main.rs:here}}
```


<figcaption>Kode 8-15: Menambahkan string slice ke <code>String</code> menggunakan method <code>push_str</code></figcaption>
</figure>

Setelah kedua baris ini, `s` akan berisi `foobar`. Method `push_str` menerima string slice karena kita tidak selalu ingin mengambil kepemilikan (*ownership*) dari parameter tersebut. Misalnya, pada kode di Kode 8-16, kita ingin dapat menggunakan `s2` setelah isinya ditambahkan ke `s1`.

<figure class="listing" id="listing-8-16">


```rust
{{#rustdoc_include ../listings/ch08-common-collections/listing-08-16/src/main.rs:here}}
```


<figcaption>Kode 8-16: Menggunakan string slice setelah isinya ditambahkan ke <code>String</code></figcaption>
</figure>

Jika method `push_str` mengambil kepemilikan dari `s2`, kita tidak akan bisa mencetak nilainya di baris terakhir. Namun, kode ini bekerja sesuai dengan yang kita harapkan!

Method `push` menerima satu karakter sebagai parameter dan menambahkannya ke `String`. Kode 8-17 menambahkan huruf _l_ ke sebuah `String` menggunakan method `push`.

<figure class="listing" id="listing-8-17">


```rust
{{#rustdoc_include ../listings/ch08-common-collections/listing-08-17/src/main.rs:here}}
```


<figcaption>Kode 8-17: Menambahkan satu karakter ke nilai <code>String</code> menggunakan <code>push</code></figcaption>
</figure>

Akibatnya, `s` akan berisi `lol`.

<!-- Old headings. Do not remove or links may break. -->

<a id="concatenation-with-the--operator-or-the-format-macro"></a>

#### Menggabungkan dengan `+` atau `format!`

Seringkali, kamu ingin menggabungkan dua string yang sudah ada. Salah satu caranya adalah dengan menggunakan operator `+`, seperti ditunjukkan di Kode 8-18.

<figure class="listing" id="listing-8-18">


```rust
{{#rustdoc_include ../listings/ch08-common-collections/listing-08-18/src/main.rs:here}}
```


<figcaption>Kode 8-18: Menggunakan operator <code>+</code> untuk menggabungkan dua nilai <code>String</code> menjadi nilai <code>String</code> baru</figcaption>
</figure>

String `s3` akan berisi `Hello, world!`. Alasan `s1` tidak lagi valid setelah penjumlahan, dan alasan kita menggunakan referensi ke `s2`, berkaitan dengan signature dari method yang dipanggil ketika kita menggunakan operator `+`. Operator `+` menggunakan method `add`, yang signature-nya kurang lebih seperti ini:

```rust,ignore
fn add(self, s: &str) -> String {
```

Di pustaka standar, kamu akan melihat `add` didefinisikan menggunakan generic dan tipe terkait. Di sini, kita telah mengganti dengan tipe konkret, yang terjadi ketika kita memanggil method ini dengan nilai `String`. Kita akan membahas generic di Bab 10. Signature ini memberi kita petunjuk yang kita butuhkan untuk memahami bagian yang rumit dari operator `+`.

Pertama, `s2` memiliki `&`, yang berarti kita menambahkan referensi dari string kedua ke string pertama. Ini karena parameter `s` pada fungsi `add`: Kita hanya bisa menambahkan string slice ke `String`; kita tidak bisa menjumlahkan dua nilai `String` secara langsung. Tetapi tunggu—tipe dari `&s2` adalah `&String`, bukan `&str`, seperti yang ditetapkan pada parameter kedua `add`. Lalu, mengapa Kode 8-18 bisa dikompilasi?

Alasan kita dapat menggunakan `&s2` dalam pemanggilan `add` adalah karena kompilator dapat melakukan coercion argumen `&String` menjadi `&str`. Ketika kita memanggil method `add`, Rust menggunakan *deref coercion*, yang di sini mengubah `&s2` menjadi `&s2[..]`. Kita akan membahas deref coercion lebih dalam di Bab 15. Karena `add` tidak mengambil kepemilikan dari parameter `s`, `s2` akan tetap menjadi `String` yang valid setelah operasi ini.

Kedua, kita dapat melihat dari signature bahwa `add` mengambil kepemilikan dari `self` karena `self` *tidak* memiliki `&`. Ini berarti `s1` pada Kode 8-18 akan dipindahkan (*moved*) ke dalam pemanggilan `add` dan tidak lagi valid setelah itu. Jadi, meskipun `let s3 = s1 + &s2;` terlihat seperti akan menyalin kedua string dan membuat yang baru, pernyataan ini sebenarnya mengambil kepemilikan dari `s1`, menambahkan salinan isi dari `s2`, lalu mengembalikan kepemilikan atas hasilnya. Dengan kata lain, sepertinya banyak salinan yang dibuat, padahal tidak; implementasinya lebih efisien daripada menyalin.

Jika kita perlu menggabungkan beberapa string, perilaku operator `+` menjadi merepotkan:

```rust
{{#rustdoc_include ../listings/ch08-common-collections/no-listing-01-concat-multiple-strings/src/main.rs:here}}
```

Pada titik ini, `s` akan menjadi `tic-tac-toe`. Dengan begitu banyak karakter `+` dan `"`, sulit untuk melihat apa yang sedang terjadi. Untuk menggabungkan string dengan cara yang lebih rumit, kita dapat menggunakan makro `format!` sebagai gantinya:

```rust
{{#rustdoc_include ../listings/ch08-common-collections/no-listing-02-format/src/main.rs:here}}
```

Kode ini juga menjadikan `s` sebagai `tic-tac-toe`. Makro `format!` bekerja seperti `println!`, tetapi alih-alih mencetak keluaran ke layar, ia mengembalikan `String` dengan isinya. Versi kode yang menggunakan `format!` jauh lebih mudah dibaca, dan kode yang dihasilkan oleh makro `format!` menggunakan referensi sehingga pemanggilan ini tidak mengambil kepemilikan dari parameter apa pun.

### Pengindeksan pada String

Di banyak bahasa pemrograman lain, mengakses karakter individual dalam string dengan mereferensikannya melalui indeks adalah operasi yang valid dan umum. Namun, jika kamu mencoba mengakses bagian dari `String` menggunakan sintaks indeks di Rust, kamu akan mendapatkan error. Perhatikan kode yang tidak valid di Kode 8-19.

<figure class="listing" id="listing-8-19">


```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch08-common-collections/listing-08-19/src/main.rs:here}}
```


<figcaption>Kode 8-19: Mencoba menggunakan sintaks indeks dengan <code>String</code></figcaption>
</figure>

Kode ini akan menghasilkan error berikut:

```console
{{#include ../listings/ch08-common-collections/listing-08-19/output.txt}}
```

Error tersebut sudah menceritakan semuanya: String Rust tidak mendukung pengindeksan. Tetapi mengapa tidak? Untuk menjawab pertanyaan itu, kita perlu membahas bagaimana Rust menyimpan string di memori.

#### Representasi Internal

`String` adalah pembungkus di atas `Vec<u8>`. Mari kita lihat beberapa contoh string UTF-8 yang dikodekan dengan benar dari Kode 8-14. Pertama, yang ini:

```rust
{{#rustdoc_include ../listings/ch08-common-collections/listing-08-14/src/main.rs:spanish}}
```

Dalam kasus ini, `len` akan bernilai `4`, yang berarti vector yang menyimpan string `"Hola"` panjangnya 4 byte. Setiap huruf ini membutuhkan 1 byte ketika dikodekan dalam UTF-8. Namun, baris berikut mungkin mengejutkanmu (perhatikan bahwa string ini diawali dengan huruf kapital Sirilik _Ze_, bukan angka 3):

```rust
{{#rustdoc_include ../listings/ch08-common-collections/listing-08-14/src/main.rs:russian}}
```

Jika kamu ditanya berapa panjang string tersebut, kamu mungkin menjawab 12. Padahal, jawaban Rust adalah 24: Itulah jumlah byte yang dibutuhkan untuk mengkodekan “Здравствуйте” dalam UTF-8, karena setiap nilai skalar Unicode dalam string tersebut membutuhkan 2 byte penyimpanan. Oleh karena itu, indeks ke byte string tidak selalu berkorespondensi dengan nilai skalar Unicode yang valid. Untuk mendemonstrasikannya, perhatikan kode Rust yang tidak valid ini:

```rust,ignore,does_not_compile
let hello = "Здравствуйте";
let answer = &hello[0];
```

Kamu sudah tahu bahwa `answer` tidak akan berupa `З`, huruf pertama. Ketika dikodekan dalam UTF-8, byte pertama dari `З` adalah `208` dan byte kedua adalah `151`, jadi kelihatannya `answer` seharusnya memang `208`, tetapi `208` bukanlah karakter yang valid jika berdiri sendiri. Mengembalikan `208` kemungkinan besar bukan yang diinginkan pengguna jika mereka meminta huruf pertama dari string ini; namun, itulah satu-satunya data yang dimiliki Rust pada indeks byte 0. Pengguna umumnya tidak menginginkan nilai byte yang dikembalikan, bahkan jika string hanya berisi huruf Latin: Jika `&"hi"[0]` adalah kode valid yang mengembalikan nilai byte, ia akan mengembalikan `104`, bukan `h`.

Jadi, untuk menghindari pengembalian nilai yang tidak terduga dan menyebabkan bug yang mungkin tidak langsung ditemukan, Rust sama sekali tidak mengompilasi kode ini dan mencegah kesalahpahaman sejak awal proses pengembangan.

<!-- Old headings. Do not remove or links may break. -->

<a id="bytes-and-scalar-values-and-grapheme-clusters-oh-my"></a>

#### Byte, Nilai Skalar, dan Grapheme Cluster

Satu hal lain tentang UTF-8 adalah bahwa sebenarnya ada tiga cara yang relevan untuk melihat string dari sudut pandang Rust: sebagai byte, nilai skalar, dan *grapheme cluster* (hal yang paling mendekati apa yang kita sebut *huruf*).

Jika kita melihat kata bahasa Hindi “नमस्ते” yang ditulis dalam aksara Devanagari, ia disimpan sebagai vector nilai `u8` yang terlihat seperti ini:

```text
[224, 164, 168, 224, 164, 174, 224, 164, 184, 224, 165, 141, 224, 164, 164,
224, 165, 135]
```

Itu ada 18 byte dan begitulah komputer pada akhirnya menyimpan data ini. Jika kita melihatnya sebagai nilai skalar Unicode, yang merupakan tipe `char` di Rust, byte-byte tersebut terlihat seperti ini:

```text
['न', 'म', 'स', '्', 'त', 'े']
```

Ada enam nilai `char` di sini, tetapi yang keempat dan keenam bukanlah huruf: Itu adalah diakritik yang tidak masuk akal jika berdiri sendiri. Terakhir, jika kita melihatnya sebagai grapheme cluster, kita akan mendapatkan apa yang akan disebut orang sebagai empat huruf yang membentuk kata bahasa Hindi tersebut:

```text
["न", "म", "स्", "ते"]
```

Rust menyediakan cara-cara berbeda untuk menginterpretasikan data string mentah yang disimpan komputer sehingga setiap program dapat memilih interpretasi yang dibutuhkannya, tidak peduli bahasa manusia apa yang digunakan data tersebut.

Alasan terakhir mengapa Rust tidak mengizinkan kita mengindeks `String` untuk mendapatkan karakter adalah bahwa operasi pengindeksan diharapkan selalu membutuhkan waktu konstan (O(1)). Tetapi hal itu tidak mungkin dijamin performanya dengan `String`, karena Rust harus menelusuri isi dari awal sampai ke indeks untuk menentukan berapa banyak karakter valid yang ada.

### Mengiris String

Mengindeks string seringkali merupakan ide yang buruk karena tidak jelas apa tipe kembalian dari operasi pengindeksan string seharusnya: nilai byte, karakter, grapheme cluster, atau string slice. Oleh karena itu, jika kamu benar-benar perlu menggunakan indeks untuk membuat string slice, Rust meminta kamu untuk lebih spesifik.

Alih-alih mengindeks menggunakan `[]` dengan satu angka, kamu dapat menggunakan `[]` dengan rentang (*range*) untuk membuat string slice yang berisi byte tertentu:

```rust
let hello = "Здравствуйте";

let s = &hello[0..4];
```

Di sini, `s` akan menjadi `&str` yang berisi 4 byte pertama dari string. Sebelumnya, kita menyebutkan bahwa setiap karakter ini adalah 2 byte, yang berarti `s` akan menjadi `Зд`.

Jika kita mencoba mengiris hanya sebagian dari byte karakter dengan sesuatu seperti `&hello[0..1]`, Rust akan mengalami panic saat runtime dengan cara yang sama seperti ketika indeks yang tidak valid diakses dalam vector:

```console
{{#include ../listings/ch08-common-collections/output-only-01-not-char-boundary/output.txt}}
```

Kamu harus berhati-hati ketika membuat string slice dengan rentang, karena melakukan hal tersebut dapat membuat programmu crash.

<!-- Old headings. Do not remove or links may break. -->

<a id="methods-for-iterating-over-strings"></a>

### Melakukan Iterasi pada String

Cara terbaik untuk mengoperasikan potongan-potongan string adalah dengan eksplisit tentang apakah kamu menginginkan karakter atau byte. Untuk nilai skalar Unicode individual, gunakan method `chars`. Memanggil `chars` pada “Зд” memisahkan dan mengembalikan dua nilai bertipe `char`, dan kamu dapat melakukan iterasi pada hasilnya untuk mengakses setiap elemen:

```rust
for c in "Зд".chars() {
    println!("{c}");
}
```

Kode ini akan mencetak yang berikut:

```text
З
д
```

Sebagai alternatif, method `bytes` mengembalikan setiap byte mentah, yang mungkin sesuai dengan kebutuhan domainmu:

```rust
for b in "Зд".bytes() {
    println!("{b}");
}
```

Kode ini akan mencetak 4 byte yang membentuk string ini:

```text
208
151
208
180
```

Tetapi pastikan kamu ingat bahwa nilai skalar Unicode yang valid mungkin terdiri dari lebih dari 1 byte.

Mendapatkan grapheme cluster dari string, seperti pada aksara Devanagari, itu rumit, sehingga fungsionalitas ini tidak disediakan oleh pustaka standar. Crate tersedia di [crates.io](https://crates.io/)<!-- ignore --> jika fungsionalitas ini yang kamu butuhkan.

<!-- Old headings. Do not remove or links may break. -->

<a id="strings-are-not-so-simple"></a>

### Menangani Kerumitan String

Singkatnya, string itu rumit. Bahasa pemrograman yang berbeda membuat pilihan yang berbeda tentang cara menyajikan kerumitan ini kepada programmer. Rust memilih untuk menjadikan penanganan data `String` yang benar sebagai perilaku default untuk semua program Rust, yang berarti programmer harus lebih berpikir matang dalam menangani data UTF-8 sejak awal. Pilihan ini memperlihatkan lebih banyak kerumitan string dibandingkan yang terlihat di bahasa pemrograman lain, tetapi ini mencegahmu harus menangani error yang melibatkan karakter non-ASCII nantinya dalam siklus pengembangan.

Kabar baiknya, pustaka standar menawarkan banyak fungsionalitas yang dibangun di atas tipe `String` dan `&str` untuk membantu menangani situasi rumit ini dengan benar. Pastikan untuk memeriksa dokumentasi method berguna seperti `contains` untuk mencari dalam string dan `replace` untuk mengganti bagian dari string dengan string lain.

Mari beralih ke sesuatu yang sedikit lebih sederhana: hash map!
