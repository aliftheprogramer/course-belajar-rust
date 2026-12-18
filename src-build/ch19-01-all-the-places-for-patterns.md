## Semua Tempat Pola Dapat Digunakan

Pola muncul di berbagai tempat dalam Rust, dan kamu sudah sering menggunakannya
tanpa menyadarinya! Bagian ini membahas semua tempat di mana pola valid.

### Arm `match`

Seperti yang sudah dibahas di Bab 6, kita menggunakan pola di dalam *arm* ekspresi
`match`. Secara formal, ekspresi `match` didefinisikan sebagai kata kunci `match`,
sebuah nilai yang dicocokkan, dan satu atau lebih *arm* `match` yang terdiri dari
sebuah pola dan ekspresi yang dijalankan jika nilai cocok dengan pola *arm* tersebut,
seperti ini:

<!--
  Manually formatted rather than using Markdown intentionally: Markdown does not
  support italicizing code in the body of a block like this!
-->

<pre><code>match <em>VALUE</em> {
    <em>PATTERN</em> => <em>EXPRESSION</em>,
    <em>PATTERN</em> => <em>EXPRESSION</em>,
    <em>PATTERN</em> => <em>EXPRESSION</em>,
}</code></pre>

Sebagai contoh, berikut ini ekspresi `match` dari Kode 6-5 yang mencocokkan nilai
`Option<i32>` dalam variabel `x`:

```rust,ignore
match x {
    None => None,
    Some(i) => Some(i + 1),
}
```

Pola dalam ekspresi `match` ini adalah `None` dan `Some(i)` di sebelah kiri setiap
panah.

Salah satu syarat untuk ekspresi `match` adalah bahwa ia harus *exhaustive*, dalam
arti bahwa semua kemungkinan untuk nilai dalam ekspresi `match` harus tercakup.
Salah satu cara untuk memastikan kamu sudah mencakup setiap kemungkinan adalah
dengan memiliki pola penangkap-semua (*catch-all*) untuk *arm* terakhir: Misalnya,
sebuah nama variabel yang cocok dengan nilai apa pun tidak akan pernah gagal dan
dengan demikian mencakup semua kasus yang tersisa.

Pola khusus `_` akan cocok dengan apa pun, tetapi ia tidak pernah terikat ke sebuah
variabel, sehingga sering digunakan di *arm* `match` terakhir. Pola `_` bisa berguna
ketika kamu ingin mengabaikan nilai apa pun yang tidak disebutkan, misalnya. Kita
akan membahas pola `_` lebih detail di bagian [“Mengabaikan Nilai dalam Pola”][ignoring-values-in-a-pattern]<!-- ignore -->
nanti di bab ini.

### Pernyataan `let`

Sebelum bab ini, kita hanya membahas secara eksplisit penggunaan pola dengan `match`
dan `if let`, tetapi sebenarnya kita juga sudah menggunakan pola di tempat lain,
termasuk dalam pernyataan `let`. Misalnya, perhatikan penugasan variabel sederhana
dengan `let` ini:

```rust
let x = 5;
```

Setiap kali kamu menggunakan pernyataan `let` seperti ini, kamu sebenarnya sedang
menggunakan pola, meskipun mungkin kamu tidak menyadarinya! Secara lebih formal,
pernyataan `let` terlihat seperti ini:

<!--
  Manually formatted rather than using Markdown intentionally: Markdown does not
  support italicizing code in the body of a block like this!
-->

<pre>
<code>let <em>PATTERN</em> = <em>EXPRESSION</em>;</code>
</pre>

Dalam pernyataan seperti `let x = 5;` dengan nama variabel di posisi PATTERN, nama
variabel itu hanyalah bentuk pola yang paling sederhana. Rust membandingkan ekspresi
dengan pola dan menugaskan nama apa pun yang ditemukannya. Jadi, dalam contoh
`let x = 5;`, `x` adalah pola yang berarti "ikat apa pun yang cocok di sini ke
variabel `x`." Karena nama `x` adalah seluruh pola, pola ini secara efektif berarti
"ikat semuanya ke variabel `x`, apa pun nilainya."

Untuk melihat aspek pencocokan pola pada `let` dengan lebih jelas, perhatikan Kode
19-1, yang menggunakan pola dengan `let` untuk men-*destructure* sebuah *tuple*.

<figure class="listing" id="listing-19-1">


```rust
{{#rustdoc_include ../listings/ch19-patterns-and-matching/listing-19-01/src/main.rs:here}}
```


<figcaption>Kode 19-1: Menggunakan pola untuk men-<em>destructure</em> sebuah <em>tuple</em> dan membuat tiga variabel sekaligus</figcaption>
</figure>

Di sini, kita mencocokkan sebuah *tuple* dengan sebuah pola. Rust membandingkan
nilai `(1, 2, 3)` dengan pola `(x, y, z)` dan melihat bahwa nilai tersebut cocok
dengan pola—yaitu, ia melihat bahwa jumlah elemen di keduanya sama—sehingga Rust
mengikat `1` ke `x`, `2` ke `y`, dan `3` ke `z`. Kamu bisa membayangkan pola *tuple*
ini sebagai menyimpan tiga pola variabel individual di dalamnya.

Jika jumlah elemen dalam pola tidak sama dengan jumlah elemen dalam *tuple*, tipe
secara keseluruhan tidak akan cocok dan kita akan mendapat *error* kompilator.
Misalnya, Kode 19-2 menunjukkan upaya men-*destructure* sebuah *tuple* dengan tiga
elemen ke dalam dua variabel, yang tidak akan berhasil.

<figure class="listing" id="listing-19-2">


```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch19-patterns-and-matching/listing-19-02/src/main.rs:here}}
```


<figcaption>Kode 19-2: Membuat pola secara tidak benar yang variabelnya tidak sesuai dengan jumlah elemen dalam <em>tuple</em></figcaption>
</figure>

Mencoba mengompilasi kode ini menghasilkan *error* tipe berikut:

```console
{{#include ../listings/ch19-patterns-and-matching/listing-19-02/output.txt}}
```

Untuk memperbaiki *error* ini, kita bisa mengabaikan satu atau lebih nilai dalam
*tuple* menggunakan `_` atau `..`, seperti yang akan kamu lihat di bagian [“Mengabaikan Nilai dalam Pola”][ignoring-values-in-a-pattern]<!-- ignore -->.
Jika masalahnya adalah kita memiliki terlalu banyak variabel dalam pola, solusinya
adalah membuat tipenya cocok dengan menghapus variabel sehingga jumlah variabel
sama dengan jumlah elemen dalam *tuple*.

### Ekspresi Kondisional `if let`

Di Bab 6, kita membahas penggunaan ekspresi `if let` terutama sebagai cara yang lebih
singkat untuk menulis setara dari `match` yang hanya mencocokkan satu kasus.
Secara opsional, `if let` dapat memiliki `else` yang berpasangan berisi kode yang
dijalankan jika pola di `if let` tidak cocok.

Kode 19-3 menunjukkan bahwa kita juga bisa mencampur dan menggabungkan ekspresi `if
let`, `else if`, dan `else if let`. Dengan melakukan ini, kita mendapatkan
fleksibilitas yang lebih besar dibandingkan ekspresi `match`, yang hanya dapat
mengekspresikan satu nilai untuk dibandingkan dengan pola. Selain itu, Rust tidak
mensyaratkan bahwa kondisi dalam serangkaian *arm* `if let`, `else if`, dan
`else if let` saling berhubungan satu sama lain.

Kode dalam Kode 19-3 menentukan warna apa yang akan dijadikan latar belakangmu
berdasarkan serangkaian pemeriksaan untuk beberapa kondisi. Untuk contoh ini, kita
membuat variabel dengan nilai yang sudah ditentukan yang mungkin diterima program
nyata dari masukan pengguna.

<figure class="listing" id="listing-19-3">
<span class="file-name">Nama file: src/main.rs</span>


```rust
{{#rustdoc_include ../listings/ch19-patterns-and-matching/listing-19-03/src/main.rs}}
```


<figcaption>Kode 19-3: Mencampur <code>if let</code>, <code>else if</code>, <code>else if let</code>, dan <code>else</code></figcaption>
</figure>

Jika pengguna menentukan warna favorit, warna tersebut digunakan sebagai latar
belakang. Jika tidak ada warna favorit yang ditentukan dan hari ini adalah Selasa,
warna latar belakangnya adalah hijau. Jika tidak, jika pengguna menentukan usianya
sebagai *string* dan kita berhasil mengurainya menjadi angka, warnanya adalah ungu
atau oranye tergantung pada nilai angka tersebut. Jika tidak ada kondisi di atas
yang berlaku, warna latar belakangnya adalah biru.

Struktur kondisional ini memungkinkan kita mendukung kebutuhan yang kompleks. Dengan
nilai yang sudah ditentukan di sini, contoh ini akan mencetak `Using purple as the
background color`.

Kamu bisa melihat bahwa `if let` juga dapat memperkenalkan variabel baru yang
menutupi (*shadow*) variabel yang sudah ada, dengan cara yang sama seperti *arm*
`match` dapat: Baris `if let Ok(age) = age` memperkenalkan variabel `age` baru yang
berisi nilai di dalam varian `Ok`, yang menutupi variabel `age` yang sudah ada. Ini
berarti kita perlu menempatkan kondisi `if age > 30` di dalam blok tersebut: Kita
tidak bisa menggabungkan kedua kondisi ini menjadi `if let Ok(age) = age && age > 30`.
`age` baru yang ingin kita bandingkan dengan 30 belum valid sampai ruang lingkup
baru dimulai dengan kurung kurawal.

Kekurangan menggunakan ekspresi `if let` adalah kompilator tidak memeriksa
*exhaustiveness*, sedangkan dengan ekspresi `match` ia memeriksanya. Jika kita
menghilangkan blok `else` terakhir dan dengan demikian melewatkan penanganan
beberapa kasus, kompilator tidak akan memberi tahu kita tentang kemungkinan bug logika
tersebut.

### Perulangan Kondisional `while let`

Mirip dengan `if let` dalam bentuknya, perulangan kondisional `while let`
memungkinkan perulangan `while` berjalan selama pola terus cocok. Pada Kode 19-4,
kita menunjukkan perulangan `while let` yang menunggu pesan yang dikirim antar-*thread*,
tetapi dalam kasus ini memeriksa `Result` alih-alih `Option`.

<figure class="listing" id="listing-19-4">


```rust
{{#rustdoc_include ../listings/ch19-patterns-and-matching/listing-19-04/src/main.rs:here}}
```


<figcaption>Kode 19-4: Menggunakan perulangan <code>while let</code> untuk mencetak nilai selama <code>rx.recv()</code> mengembalikan <code>Ok</code></figcaption>
</figure>

Contoh ini mencetak `1`, `2`, lalu `3`. Method `recv` mengambil pesan pertama dari
sisi penerima (*receiver*) *channel* dan mengembalikan `Ok(value)`. Ketika pertama kali
kita melihat `recv` di Bab 16, kita langsung meng-*unwrap* *error*-nya, atau kita
berinteraksi dengannya sebagai *iterator* menggunakan perulangan `for`. Namun, seperti
yang ditunjukkan Kode 19-4, kita juga bisa menggunakan `while let`, karena method
`recv` mengembalikan `Ok` setiap kali sebuah pesan tiba, selama pengirim (*sender*)
masih ada, dan kemudian menghasilkan `Err` setelah sisi pengirim terputus.

### Perulangan `for`

Dalam perulangan `for`, nilai yang langsung mengikuti kata kunci `for` adalah sebuah
pola. Misalnya, dalam `for x in y`, `x` adalah polanya. Kode 19-5 menunjukkan cara
menggunakan pola dalam perulangan `for` untuk men-*destructure*, atau memecah,
sebuah *tuple* sebagai bagian dari perulangan `for`.

<figure class="listing" id="listing-19-5">


```rust
{{#rustdoc_include ../listings/ch19-patterns-and-matching/listing-19-05/src/main.rs:here}}
```


<figcaption>Kode 19-5: Menggunakan pola dalam perulangan <code>for</code> untuk men-<em>destructure</em> sebuah <em>tuple</em></figcaption>
</figure>

Kode dalam Kode 19-5 akan mencetak hasil berikut:

```console
{{#include ../listings/ch19-patterns-and-matching/listing-19-05/output.txt}}
```

Kita mengadaptasi sebuah *iterator* menggunakan method `enumerate` sehingga ia
menghasilkan sebuah nilai beserta indeksnya untuk nilai tersebut, yang ditempatkan
dalam sebuah *tuple*. Nilai pertama yang dihasilkan adalah *tuple* `(0, 'a')`. Ketika
nilai ini dicocokkan dengan pola `(index, value)`, `index` akan bernilai `0` dan
`value` akan bernilai `'a'`, sehingga mencetak baris pertama dari keluaran.

### Parameter Fungsi

Parameter fungsi juga bisa berupa pola. Kode 19-6, yang mendeklarasikan fungsi
bernama `foo` yang menerima satu parameter bernama `x` bertipe `i32`, seharusnya
sudah terasa familiar sekarang.

<figure class="listing" id="listing-19-6">


```rust
{{#rustdoc_include ../listings/ch19-patterns-and-matching/listing-19-06/src/main.rs:here}}
```


<figcaption>Kode 19-6: Signature fungsi yang menggunakan pola pada parameternya</figcaption>
</figure>

Bagian `x` adalah sebuah pola! Seperti yang kita lakukan dengan `let`, kita bisa
mencocokkan sebuah *tuple* dalam argumen fungsi dengan pola. Kode 19-7 memisahkan
nilai-nilai dalam sebuah *tuple* ketika kita meneruskannya ke sebuah fungsi.

<figure class="listing" id="listing-19-7">
<span class="file-name">Nama file: src/main.rs</span>


```rust
{{#rustdoc_include ../listings/ch19-patterns-and-matching/listing-19-07/src/main.rs}}
```


<figcaption>Kode 19-7: Sebuah fungsi dengan parameter yang men-<em>destructure</em> sebuah <em>tuple</em></figcaption>
</figure>

Kode ini mencetak `Current location: (3, 5)`. Nilai `&(3, 5)` cocok dengan pola
`&(x, y)`, sehingga `x` bernilai `3` dan `y` bernilai `5`.

Kita juga bisa menggunakan pola dalam daftar parameter *closure* dengan cara yang
sama seperti dalam daftar parameter fungsi, karena *closure* mirip dengan fungsi,
seperti yang dibahas di Bab 13.

Sampai di sini, kamu sudah melihat beberapa cara menggunakan pola, tetapi pola tidak
bekerja dengan cara yang sama di setiap tempat yang bisa kita gunakan. Di beberapa
tempat, pola harus berupa *irrefutable*; dalam keadaan lain, pola boleh *refutable*.
Kita akan membahas dua konsep ini selanjutnya.

[ignoring-values-in-a-pattern]: ch19-03-pattern-syntax.html#ignoring-values-in-a-pattern
