## Referensi dan Peminjaman (*Borrowing*)

Masalah dengan kode *tuple* di Kode 4-5 adalah kita harus mengembalikan `String` ke fungsi pemanggil agar kita tetap bisa menggunakan `String` setelah pemanggilan `calculate_length`, karena `String` telah dipindahkan ke `calculate_length`. Sebagai gantinya, kita dapat memberikan sebuah referensi (*reference*) ke nilai `String`. Referensi seperti pointer karena ia adalah alamat yang bisa kita ikuti untuk mengakses data yang tersimpan di alamat tersebut; data itu dimiliki oleh variabel lain. Berbeda dengan pointer, referensi dijamin selalu menunjuk ke nilai yang valid dengan tipe tertentu selama masa hidup referensi tersebut.

Berikut cara kamu mendefinisikan dan menggunakan fungsi `calculate_length` yang menerima referensi ke sebuah objek sebagai parameter, alih-alih mengambil kepemilikan nilainya:

<figure class="listing">
<span class="file-name">Nama file: src/main.rs</span>


```rust
{{#rustdoc_include ../listings/ch04-understanding-ownership/no-listing-07-reference/src/main.rs:all}}
```


</figure>

Pertama, perhatikan bahwa semua kode *tuple* di deklarasi variabel dan nilai kembalian fungsi sudah dihapus. Kedua, perhatikan bahwa kita mengirim `&s1` ke `calculate_length`, dan dalam definisinya, kita menerima `&String` alih-alih `String`. Tanda `&` ini merepresentasikan referensi, dan memungkinkanmu merujuk ke suatu nilai tanpa mengambil kepemilikannya. Gambar 4-6 menggambarkan konsep ini.

<img alt="Three tables: the table for s contains only a pointer to the table
for s1. The table for s1 contains the stack data for s1 and points to the
string data on the heap." src="img/trpl04-06.svg" class="center" />

<span class="caption">Gambar 4-6: Diagram dari `&String` `s` yang menunjuk ke `String` `s1`</span>

> Catatan: Kebalikan dari referensi menggunakan `&` adalah _dereferencing_, yang dilakukan dengan operator *dereference*, `*`. Kita akan melihat beberapa penggunaan operator *dereference* di Bab 8 dan membahas detail *dereferencing* di Bab 15.

Mari kita lihat lebih dekat pemanggilan fungsi di sini:

```rust
{{#rustdoc_include ../listings/ch04-understanding-ownership/no-listing-07-reference/src/main.rs:here}}
```

Sintaks `&s1` memungkinkan kita membuat referensi yang *merujuk* ke nilai `s1` tetapi tidak memilikinya. Karena referensi tersebut tidak memilikinya, nilai yang ditunjuknya tidak akan di-*drop* ketika referensi itu berhenti digunakan.

Demikian pula, tanda tangan fungsi menggunakan `&` untuk menunjukkan bahwa tipe parameter `s` adalah sebuah referensi. Mari kita tambahkan beberapa anotasi penjelas:

```rust
{{#rustdoc_include ../listings/ch04-understanding-ownership/no-listing-08-reference-with-annotations/src/main.rs:here}}
```

*Scope* tempat variabel `s` valid sama dengan *scope* parameter fungsi mana pun, tetapi nilai yang ditunjuk oleh referensi tidak di-*drop* ketika `s` berhenti digunakan, karena `s` tidak memiliki kepemilikan. Ketika fungsi memiliki referensi sebagai parameter alih-alih nilai sebenarnya, kita tidak perlu mengembalikan nilai untuk memberikan kembali kepemilikan, karena kita memang tidak pernah memilikinya.

Kita menyebut tindakan membuat referensi sebagai *peminjaman* (*borrowing*). Seperti dalam kehidupan nyata, jika seseorang memiliki sesuatu, kamu bisa meminjamnya dari mereka. Ketika kamu sudah selesai, kamu harus mengembalikannya. Kamu tidak memilikinya.

Jadi, apa yang terjadi jika kita mencoba memodifikasi sesuatu yang sedang kita pinjam? Coba kode di Kode 4-6. Peringatan spoiler: itu tidak berhasil!

<figure class="listing" id="listing-4-6">
<span class="file-name">Nama file: src/main.rs</span>


```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch04-understanding-ownership/listing-04-06/src/main.rs}}
```


<figcaption>Kode 4-6: Mencoba memodifikasi nilai yang dipinjam</figcaption>
</figure>

Ini errornya:

```console
{{#include ../listings/ch04-understanding-ownership/listing-04-06/output.txt}}
```

Sama seperti variabel yang *immutable* secara default, begitu pula referensi. Kita tidak diizinkan untuk memodifikasi sesuatu yang kita miliki referensinya.

### Referensi yang Dapat Dimutasi (*Mutable References*)

Kita dapat memperbaiki kode dari Kode 4-6 agar memungkinkan kita memodifikasi nilai yang dipinjam hanya dengan sedikit perubahan kecil, yaitu dengan menggunakan sebuah *mutable reference*:

<figure class="listing">
<span class="file-name">Nama file: src/main.rs</span>


```rust
{{#rustdoc_include ../listings/ch04-understanding-ownership/no-listing-09-fixes-listing-04-06/src/main.rs}}
```


</figure>

Pertama, kita ubah `s` menjadi `mut`. Kemudian, kita membuat *mutable reference* dengan `&mut s` di tempat kita memanggil fungsi `change`, dan memperbarui tanda tangan fungsi agar menerima *mutable reference* dengan `some_string: &mut String`. Ini membuat sangat jelas bahwa fungsi `change` akan memutasi nilai yang dipinjamnya.

*Mutable reference* memiliki satu batasan besar: jika kamu memiliki *mutable reference* ke sebuah nilai, kamu tidak boleh memiliki referensi lain ke nilai tersebut. Kode ini yang mencoba membuat dua *mutable reference* ke `s` akan gagal:

<figure class="listing">
<span class="file-name">Nama file: src/main.rs</span>


```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch04-understanding-ownership/no-listing-10-multiple-mut-not-allowed/src/main.rs:here}}
```


</figure>

Ini errornya:

```console
{{#include ../listings/ch04-understanding-ownership/no-listing-10-multiple-mut-not-allowed/output.txt}}
```

Error ini menyatakan bahwa kode ini tidak valid karena kita tidak dapat meminjam `s` sebagai *mutable* lebih dari sekali dalam satu waktu. Peminjaman *mutable* pertama ada di `r1` dan harus bertahan hingga digunakan di `println!`, tetapi di antara pembuatan *mutable reference* tersebut dan penggunaannya, kita mencoba membuat *mutable reference* lain di `r2` yang meminjam data yang sama dengan `r1`.

Pembatasan yang mencegah beberapa *mutable reference* ke data yang sama pada saat yang bersamaan memungkinkan mutasi, tetapi dengan cara yang sangat terkendali. Ini adalah hal yang sulit bagi para Rustacean pemula, karena kebanyakan bahasa memungkinkanmu melakukan mutasi kapan saja kamu mau. Manfaat dari pembatasan ini adalah Rust dapat mencegah *data race* pada waktu kompilasi. *Data race* mirip dengan *race condition* dan terjadi ketika tiga perilaku ini muncul:

- Dua atau lebih pointer mengakses data yang sama pada saat yang bersamaan.
- Setidaknya salah satu pointer digunakan untuk menulis data.
- Tidak ada mekanisme yang digunakan untuk menyinkronkan akses ke data.

*Data race* menyebabkan *undefined behavior* dan bisa sulit didiagnosis serta diperbaiki ketika kamu mencoba melacaknya saat *runtime*; Rust mencegah masalah ini dengan menolak mengompilasi kode yang mengandung *data race*!

Seperti biasa, kita dapat menggunakan kurung kurawal untuk membuat *scope* baru, sehingga memungkinkan beberapa *mutable reference*, hanya saja tidak secara *bersamaan*:

```rust
{{#rustdoc_include ../listings/ch04-understanding-ownership/no-listing-11-muts-in-separate-scopes/src/main.rs:here}}
```

Rust menerapkan aturan serupa untuk mengombinasikan referensi yang *mutable* dan *immutable*. Kode ini menghasilkan error:

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch04-understanding-ownership/no-listing-12-immutable-and-mutable-not-allowed/src/main.rs:here}}
```

Ini errornya:

```console
{{#include ../listings/ch04-understanding-ownership/no-listing-12-immutable-and-mutable-not-allowed/output.txt}}
```

Wah! Kita *juga* tidak boleh memiliki *mutable reference* selagi ada *immutable reference* ke nilai yang sama.

Pengguna dari *immutable reference* tidak berharap nilainya tiba-tiba berubah di bawah mereka! Namun, beberapa *immutable reference* diperbolehkan karena tidak ada seorang pun yang hanya membaca data yang memiliki kemampuan untuk memengaruhi pembacaan data oleh orang lain.

Perhatikan bahwa *scope* sebuah referensi dimulai dari tempat ia diperkenalkan dan berlanjut hingga terakhir kali referensi tersebut digunakan. Misalnya, kode ini akan dikompilasi karena penggunaan terakhir dari *immutable reference* ada di `println!`, sebelum *mutable reference* diperkenalkan:

```rust
{{#rustdoc_include ../listings/ch04-understanding-ownership/no-listing-13-reference-scope-ends/src/main.rs:here}}
```

*Scope* dari *immutable reference* `r1` dan `r2` berakhir setelah `println!` tempat keduanya terakhir digunakan, yaitu sebelum *mutable reference* `r3` dibuat. *Scope* ini tidak tumpang tindih, sehingga kode ini diizinkan: kompilator dapat mengetahui bahwa referensi tersebut tidak lagi digunakan pada titik sebelum akhir *scope*.

Meskipun error peminjaman terkadang membuat frustrasi, ingatlah bahwa itu adalah kompilator Rust yang menunjukkan potensi bug sejak dini (pada waktu kompilasi, bukan saat *runtime*) dan menunjukkan dengan tepat di mana masalahnya. Dengan begitu, kamu tidak perlu melacak mengapa datamu tidak seperti yang kamu harapkan.

### Dangling References

Dalam bahasa yang memiliki pointer, mudah sekali secara tidak sengaja membuat *dangling pointer*, yaitu pointer yang merujuk ke lokasi memori yang mungkin sudah diberikan kepada orang lain, dengan membebaskan beberapa memori sambil tetap menyimpan pointer ke memori tersebut. Sebaliknya, di Rust, kompilator menjamin bahwa referensi tidak akan pernah menjadi *dangling reference*: jika kamu memiliki referensi ke suatu data, kompilator akan memastikan bahwa data tersebut tidak keluar dari *scope* sebelum referensi ke data itu melakukannya.

Mari kita coba membuat *dangling reference* untuk melihat bagaimana Rust mencegahnya dengan error waktu kompilasi:

<figure class="listing">
<span class="file-name">Nama file: src/main.rs</span>


```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch04-understanding-ownership/no-listing-14-dangling-reference/src/main.rs}}
```


</figure>

Ini errornya:

```console
{{#include ../listings/ch04-understanding-ownership/no-listing-14-dangling-reference/output.txt}}
```

Pesan error ini merujuk ke sebuah fitur yang belum kita bahas: *lifetime*. Kita akan membahas *lifetime* secara mendetail di Bab 10. Tetapi, jika kamu mengabaikan bagian tentang *lifetime*, pesan tersebut sebenarnya memuat kunci mengapa kode ini bermasalah:

```text
this function's return type contains a borrowed value, but there is no value
for it to be borrowed from
```

Mari kita lihat lebih dekat apa yang terjadi di setiap tahap kode `dangle` kita:

<figure class="listing">
<span class="file-name">Nama file: src/main.rs</span>


```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch04-understanding-ownership/no-listing-15-dangling-reference-annotated/src/main.rs:here}}
```


</figure>

Karena `s` dibuat di dalam `dangle`, ketika kode `dangle` selesai, `s` akan dibebaskan. Tetapi kita mencoba mengembalikan referensi ke sana. Itu berarti referensi ini akan menunjuk ke `String` yang tidak valid. Itu tidak boleh! Rust tidak akan membiarkan kita melakukan ini.

Solusinya di sini adalah mengembalikan `String` secara langsung:

```rust
{{#rustdoc_include ../listings/ch04-understanding-ownership/no-listing-16-no-dangle/src/main.rs:here}}
```

Ini berjalan tanpa masalah. Kepemilikan dipindahkan keluar, dan tidak ada yang dibebaskan.

### Aturan Referensi

Mari kita rangkum apa yang telah kita bahas tentang referensi:

- Pada waktu tertentu, kamu dapat memiliki *salah satu* dari: satu *mutable reference* *atau* sejumlah *immutable reference* apa pun.
- Referensi harus selalu valid.

Selanjutnya, kita akan melihat jenis referensi yang berbeda: *slice*.
