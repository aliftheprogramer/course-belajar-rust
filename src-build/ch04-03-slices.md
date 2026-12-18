## Tipe *Slice*

*Slice* memungkinkanmu merujuk ke urutan elemen yang berdampingan dalam sebuah [koleksi](ch08-00-common-collections.md)<!-- ignore -->. *Slice* adalah sejenis referensi, sehingga ia tidak memiliki kepemilikan.

Berikut sebuah masalah pemrograman kecil: tulis sebuah fungsi yang menerima sebuah string berisi kata-kata yang dipisahkan oleh spasi dan mengembalikan kata pertama yang ditemukannya di dalam string tersebut. Jika fungsi tidak menemukan spasi di dalam string, berarti seluruh string adalah satu kata, sehingga seluruh string harus dikembalikan.

> Catatan: Untuk keperluan memperkenalkan *slice*, kita mengasumsikan hanya ASCII di bagian ini; pembahasan yang lebih lengkap tentang penanganan UTF-8 ada di bagian [“Menyimpan Teks yang Dikodekan UTF-8 dengan String”][strings]<!-- ignore --> pada Bab 8.

Mari kita kerjakan bagaimana kita akan menulis tanda tangan fungsi ini tanpa menggunakan *slice*, untuk memahami masalah yang akan diselesaikan oleh *slice*:

```rust,ignore
fn first_word(s: &String) -> ?
```

Fungsi `first_word` memiliki parameter bertipe `&String`. Kita tidak memerlukan kepemilikan, jadi ini baik-baik saja. (Dalam Rust yang idiomatis, fungsi tidak mengambil kepemilikan atas argumennya kecuali jika memang diperlukan, dan alasannya akan menjadi jelas saat kita terus melanjutkan.) Tetapi apa yang harus kita kembalikan? Kita tidak punya cara yang benar-benar tepat untuk menyebut *sebagian* dari sebuah string. Namun, kita bisa mengembalikan indeks dari akhir kata, yang ditandai dengan spasi. Mari kita coba itu, seperti ditunjukkan pada Kode 4-7.

<figure class="listing" id="listing-4-7">
<span class="file-name">Nama file: src/main.rs</span>


```rust
{{#rustdoc_include ../listings/ch04-understanding-ownership/listing-04-07/src/main.rs:here}}
```


<figcaption>Kode 4-7: Fungsi <code>first_word</code> yang mengembalikan nilai indeks byte ke parameter <code>String</code></figcaption>
</figure>

Karena kita perlu melalui `String` elemen demi elemen dan memeriksa apakah suatu nilai adalah spasi, kita akan mengubah `String` menjadi sebuah array byte menggunakan metode `as_bytes`.

```rust,ignore
{{#rustdoc_include ../listings/ch04-understanding-ownership/listing-04-07/src/main.rs:as_bytes}}
```

Selanjutnya, kita membuat *iterator* atas array byte tersebut menggunakan metode `iter`:

```rust,ignore
{{#rustdoc_include ../listings/ch04-understanding-ownership/listing-04-07/src/main.rs:iter}}
```

Kita akan membahas *iterator* lebih detail di [Bab 13][ch13]<!-- ignore -->. Untuk saat ini, ketahuilah bahwa `iter` adalah metode yang mengembalikan setiap elemen dalam sebuah koleksi, dan `enumerate` membungkus hasil dari `iter` dan mengembalikan setiap elemen sebagai bagian dari sebuah *tuple* sebagai gantinya. Elemen pertama dari *tuple* yang dikembalikan dari `enumerate` adalah indeksnya, dan elemen kedua adalah referensi ke elemen tersebut. Ini sedikit lebih praktis daripada menghitung indeksnya sendiri.

Karena metode `enumerate` mengembalikan sebuah *tuple*, kita dapat menggunakan *pola* untuk men-destrukturisasi *tuple* tersebut. Kita akan membahas *pola* lebih lanjut di [Bab 6][ch6]<!-- ignore -->. Di dalam *loop* `for`, kita menentukan sebuah pola yang memiliki `i` untuk indeks dalam *tuple* dan `&item` untuk satu byte dalam *tuple*. Karena kita mendapatkan referensi ke elemen dari `.iter().enumerate()`, kita menggunakan `&` dalam pola tersebut.

Di dalam *loop* `for`, kita mencari byte yang merepresentasikan spasi dengan menggunakan sintaks *byte literal*. Jika kita menemukan spasi, kita mengembalikan posisinya. Jika tidak, kita mengembalikan panjang string dengan menggunakan `s.len()`.

```rust,ignore
{{#rustdoc_include ../listings/ch04-understanding-ownership/listing-04-07/src/main.rs:inside_for}}
```

Sekarang kita punya cara untuk mengetahui indeks dari akhir kata pertama dalam string, tetapi ada masalah. Kita mengembalikan `usize` sendirian, tetapi itu hanya angka yang bermakna dalam konteks `&String`. Dengan kata lain, karena itu adalah nilai yang terpisah dari `String`, tidak ada jaminan bahwa nilai itu akan tetap valid di masa depan. Perhatikan program di Kode 4-8 yang menggunakan fungsi `first_word` dari Kode 4-7.

<figure class="listing" id="listing-4-8">
<span class="file-name">Nama file: src/main.rs</span>


```rust
{{#rustdoc_include ../listings/ch04-understanding-ownership/listing-04-08/src/main.rs:here}}
```


<figcaption>Kode 4-8: Menyimpan hasil dari pemanggilan fungsi <code>first_word</code> lalu mengubah isi <code>String</code></figcaption>
</figure>

Program ini dikompilasi tanpa error dan juga akan tetap demikian jika kita menggunakan `word` setelah memanggil `s.clear()`. Karena `word` sama sekali tidak terhubung dengan keadaan `s`, `word` tetap berisi nilai `5`. Kita bisa menggunakan nilai `5` itu bersama variabel `s` untuk mencoba mengekstrak kata pertama, tetapi ini akan menjadi bug karena isi `s` sudah berubah sejak kita menyimpan `5` di `word`.

Harus khawatir indeks di `word` menjadi tidak sinkron dengan data di `s` itu merepotkan dan rawan kesalahan! Mengelola indeks ini menjadi lebih rapuh jika kita menulis fungsi `second_word`. Tanda tangannya akan terlihat seperti ini:

```rust,ignore
fn second_word(s: &String) -> (usize, usize) {
```

Sekarang kita melacak indeks awal *dan* indeks akhir, dan kita memiliki lebih banyak nilai yang dihitung dari data dalam keadaan tertentu tetapi tidak terikat pada keadaan itu sama sekali. Kita punya tiga variabel tak terkait yang berkeliaran dan harus dijaga agar tetap sinkron.

Untungnya, Rust punya solusi untuk masalah ini: *string slice*.

### String Slices

*String slice* adalah sebuah referensi ke urutan elemen yang berdampingan dari sebuah `String`, dan bentuknya seperti ini:

```rust
{{#rustdoc_include ../listings/ch04-understanding-ownership/no-listing-17-slice/src/main.rs:here}}
```

Alih-alih merujuk ke seluruh `String`, `hello` adalah referensi ke sebagian dari `String`, yang ditentukan oleh bagian tambahan `[0..5]`. Kita membuat *slice* menggunakan rentang di dalam kurung siku dengan menentukan `[indeks_awal..indeks_akhir]`, di mana _`indeks_awal`_ adalah posisi pertama dalam *slice* dan _`indeks_akhir`_ adalah satu lebih dari posisi terakhir dalam *slice*. Secara internal, struktur data *slice* menyimpan posisi awal dan panjang *slice*, yang sama dengan _`indeks_akhir`_ dikurangi _`indeks_awal`_. Jadi, dalam kasus `let world = &s[6..11];`, `world` akan menjadi *slice* yang berisi *pointer* ke byte pada indeks 6 dari `s` dengan nilai panjang `5`.

Gambar 4-7 menunjukkan ini dalam sebuah diagram.

<img alt="Three tables: a table representing the stack data of s, which points
to the byte at index 0 in a table of the string data &quot;hello world&quot; on
the heap. The third table represents the stack data of the slice world, which
has a length value of 5 and points to byte 6 of the heap data table."
src="img/trpl04-07.svg" class="center" style="width: 50%;" />

<span class="caption">Gambar 4-7: Sebuah *string slice* yang merujuk ke sebagian dari sebuah `String`</span>

Dengan sintaks rentang `..` dari Rust, jika kamu ingin mulai dari indeks 0, kamu bisa menghilangkan nilai sebelum dua titik. Dengan kata lain, berikut ini sama:

```rust
let s = String::from("hello");

let slice = &s[0..2];
let slice = &s[..2];
```

Dengan cara yang sama, jika *slice* kamu mencakup byte terakhir dari `String`, kamu bisa menghilangkan angka di bagian akhir. Itu berarti berikut ini sama:

```rust
let s = String::from("hello");

let len = s.len();

let slice = &s[3..len];
let slice = &s[3..];
```

Kamu juga bisa menghilangkan kedua nilai untuk mengambil *slice* dari seluruh string. Jadi, berikut ini sama:

```rust
let s = String::from("hello");

let len = s.len();

let slice = &s[0..len];
let slice = &s[..];
```

> Catatan: Indeks rentang *string slice* harus berada pada batas karakter UTF-8 yang valid. Jika kamu mencoba membuat *string slice* di tengah sebuah karakter multibyte, programmu akan keluar dengan error.

Dengan semua informasi ini di benak kita, mari kita tulis ulang `first_word` agar mengembalikan sebuah *slice*. Tipe yang menandakan “*string slice*” ditulis sebagai `&str`:

<figure class="listing">
<span class="file-name">Nama file: src/main.rs</span>


```rust
{{#rustdoc_include ../listings/ch04-understanding-ownership/no-listing-18-first-word-slice/src/main.rs:here}}
```


</figure>

Kita mendapatkan indeks akhir kata dengan cara yang sama seperti di Kode 4-7, yaitu dengan mencari kemunculan pertama spasi. Ketika kita menemukan spasi, kita mengembalikan sebuah *string slice* dengan menggunakan awal dari string dan indeks spasi sebagai indeks awal dan akhir.

Sekarang saat kita memanggil `first_word`, kita mendapatkan kembali satu nilai yang terikat pada data yang mendasarinya. Nilai tersebut terdiri dari sebuah referensi ke titik awal *slice* dan jumlah elemen dalam *slice*.

Mengembalikan *slice* juga akan berfungsi untuk fungsi `second_word`:

```rust,ignore
fn second_word(s: &String) -> &str {
```

Sekarang kita memiliki API yang sederhana dan jauh lebih sulit disalahgunakan, karena kompilator akan memastikan bahwa referensi ke `String` tetap valid. Ingat bug pada program di Kode 4-8, ketika kita mendapatkan indeks ke akhir kata pertama tetapi kemudian menghapus string sehingga indeks kita menjadi tidak valid? Kode itu secara logika salah tetapi tidak menunjukkan error langsung. Masalahnya akan muncul nanti jika kita terus mencoba menggunakan indeks kata pertama dengan string yang sudah kosong. *Slice* membuat bug ini mustahil dan membuat kita mengetahui masalah pada kode kita jauh lebih awal. Menggunakan versi *slice* dari `first_word` akan menghasilkan error waktu kompilasi:

<figure class="listing">
<span class="file-name">Nama file: src/main.rs</span>


```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch04-understanding-ownership/no-listing-19-slice-error/src/main.rs:here}}
```


</figure>

Berikut error kompilatornya:

```console
{{#include ../listings/ch04-understanding-ownership/no-listing-19-slice-error/output.txt}}
```

Ingat kembali dari aturan peminjaman bahwa jika kita memiliki *immutable reference* ke sesuatu, kita juga tidak bisa mengambil *mutable reference*. Karena `clear` perlu memotong `String`, ia membutuhkan *mutable reference*. `println!` setelah pemanggilan `clear` menggunakan referensi di `word`, sehingga *immutable reference* harus masih aktif pada titik itu. Rust tidak memperbolehkan *mutable reference* di `clear` dan *immutable reference* di `word` ada pada saat yang bersamaan, sehingga kompilasi pun gagal. Rust tidak hanya membuat API kita lebih mudah digunakan, tetapi juga telah menghilangkan seluruh kelas error pada waktu kompilasi!

<!-- Old headings. Do not remove or links may break. -->

<a id="string-literals-are-slices"></a>

#### *String Literal* sebagai *Slice*

Ingat bahwa kita pernah membahas bahwa *string literal* disimpan di dalam *binary*. Sekarang setelah kita mengetahui tentang *slice*, kita bisa memahami *string literal* dengan benar:

```rust
let s = "Hello, world!";
```

Tipe dari `s` di sini adalah `&str`: ia adalah *slice* yang menunjuk ke titik spesifik di dalam *binary* tersebut. Inilah juga alasan mengapa *string literal* bersifat *immutable*; `&str` adalah referensi yang *immutable*.

#### *String Slice* sebagai Parameter

Mengetahui bahwa kamu bisa mengambil *slice* dari *literal* dan nilai `String` membawa kita ke satu perbaikan lagi pada `first_word`, yaitu tanda tangannya:

```rust,ignore
fn first_word(s: &String) -> &str {
```

Rustacean yang lebih berpengalaman akan menulis tanda tangan yang ditunjukkan di Kode 4-9 sebagai gantinya, karena itu memungkinkan kita menggunakan fungsi yang sama baik pada nilai `&String` maupun nilai `&str`:

<figure class="listing" id="listing-4-9">


```rust,ignore
{{#rustdoc_include ../listings/ch04-understanding-ownership/listing-04-09/src/main.rs:here}}
```


<figcaption>Kode 4-9: Memperbaiki fungsi <code>first_word</code> dengan menggunakan <em>string slice</em> sebagai tipe parameter <code>s</code></figcaption>
</figure>

Jika kita memiliki *string slice*, kita bisa langsung mengirimkannya. Jika kita memiliki `String`, kita bisa mengirimkan sebuah *slice* dari `String` atau sebuah referensi ke `String`. Fleksibilitas ini memanfaatkan *deref coercions*, sebuah fitur yang akan kita bahas di bagian [“Menggunakan Deref Coercions pada Fungsi dan Method”][deref-coercions]<!-- ignore --> di Bab 15.

Mendefinisikan fungsi untuk menerima *string slice* alih-alih referensi ke `String` membuat API kita lebih umum dan berguna tanpa kehilangan fungsionalitas apa pun:

<figure class="listing">
<span class="file-name">Nama file: src/main.rs</span>


```rust
{{#rustdoc_include ../listings/ch04-understanding-ownership/listing-04-09/src/main.rs:usage}}
```


</figure>

### Slice Lainnya

*String slice*, seperti yang mungkin kamu bayangkan, khusus untuk string. Tetapi ada juga tipe *slice* yang lebih umum. Perhatikan array ini:

```rust
let a = [1, 2, 3, 4, 5];
```

Sama seperti kita mungkin ingin merujuk ke sebagian dari string, kita mungkin ingin merujuk ke sebagian dari sebuah array. Kita melakukannya seperti ini:

```rust
let a = [1, 2, 3, 4, 5];

let slice = &a[1..3];

assert_eq!(slice, &[2, 3]);
```

*Slice* ini memiliki tipe `&[i32]`. Ia bekerja dengan cara yang sama seperti *string slice*, yaitu dengan menyimpan referensi ke elemen pertama dan sebuah panjang. Kamu akan menggunakan jenis *slice* ini untuk berbagai koleksi lainnya. Kita akan membahas koleksi-koleksi ini secara mendetail ketika membahas *vector* di Bab 8.

## Ringkasan

Konsep kepemilikan, peminjaman, dan *slice* memastikan keamanan memori dalam program Rust pada waktu kompilasi. Bahasa Rust memberimu kontrol atas penggunaan memorimu dengan cara yang sama seperti bahasa pemrograman sistem lainnya. Tetapi dengan membiarkan pemilik data membersihkan data tersebut secara otomatis ketika pemilik keluar dari *scope*, kamu tidak perlu menulis dan men-debug kode tambahan untuk mendapatkan kontrol ini.

Kepemilikan memengaruhi cara banyak bagian lain dari Rust bekerja, jadi kita akan membahas konsep-konsep ini lebih lanjut di sepanjang sisa buku ini. Mari lanjut ke Bab 5 dan melihat cara mengelompokkan bagian-bagian data bersama dalam sebuah `struct`.

[ch13]: ch13-02-iterators.html
[ch6]: ch06-02-match.html#patterns-that-bind-to-values
[strings]: ch08-02-strings.html#storing-utf-8-encoded-text-with-strings
[deref-coercions]: ch15-02-deref.html#using-deref-coercions-in-functions-and-methods
