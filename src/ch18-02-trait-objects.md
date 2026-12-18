<!-- Old headings. Do not remove or links may break. -->

<a id="using-trait-objects-that-allow-for-values-of-different-types"></a>

## Menggunakan Trait Object untuk Mengabstraksi Perilaku Bersama

Di Bab 8, kita menyebutkan bahwa salah satu keterbatasan *vector* adalah ia
hanya dapat menyimpan elemen dengan satu tipe. Kita membuat solusi alternatif
di Kode 8-9 dengan mendefinisikan *enum* `SpreadsheetCell` yang memiliki varian
untuk menampung bilangan bulat, bilangan desimal, dan teks. Ini berarti kita
bisa menyimpan berbagai jenis data di setiap sel dan tetap memiliki *vector*
yang merepresentasikan satu baris sel. Ini adalah solusi yang sangat baik ketika
item yang dapat saling dipertukarkan merupakan kumpulan tipe tetap yang sudah
kita ketahui saat kode dikompilasi.

Namun, terkadang kita ingin pengguna *library* dapat memperluas kumpulan tipe
yang valid dalam situasi tertentu. Untuk menunjukkan bagaimana hal ini dapat
dicapai, kita akan membuat contoh alat *graphical user interface* (GUI) yang
melakukan iterasi melalui daftar item, memanggil *method* `draw` pada masing-
masing item untuk menggambarnya di layar—sebuah teknik yang umum untuk alat
GUI. Kita akan membuat *library crate* bernama `gui` yang berisi struktur
*library* GUI. *Crate* ini mungkin menyertakan beberapa tipe untuk digunakan
orang lain, seperti `Button` atau `TextField`. Selain itu, pengguna `gui` akan
ingin membuat tipe mereka sendiri yang dapat digambar: Misalnya, satu
programmer mungkin menambahkan `Image`, dan programmer lain menambahkan
`SelectBox`.

Pada saat menulis *library* ini, kita tidak bisa mengetahui dan mendefinisikan
semua tipe yang mungkin ingin dibuat oleh programmer lain. Namun, kita tahu
bahwa `gui` perlu melacak banyak nilai dari tipe yang berbeda, dan ia perlu
memanggil *method* `draw` pada setiap nilai dengan tipe yang berbeda tersebut.
Ia tidak perlu tahu persis apa yang akan terjadi ketika *method* `draw`
dipanggil, cukup bahwa nilai tersebut memiliki *method* itu untuk kita panggil.

Untuk melakukan ini dalam bahasa yang memiliki *inheritance*, kita mungkin
mendefinisikan kelas bernama `Component` yang memiliki *method* bernama `draw`.
Kelas-kelas lain, seperti `Button`, `Image`, dan `SelectBox`, akan mewarisi dari
`Component` dan dengan demikian mewarisi *method* `draw`. Masing-masing bisa
menimpa *method* `draw` untuk mendefinisikan perilaku khusus mereka, tetapi
*framework* tetap dapat memperlakukan semua tipe tersebut seolah-olah mereka
adalah instance `Component` dan memanggil `draw` pada mereka. Namun, karena Rust
tidak memiliki *inheritance*, kita membutuhkan cara lain untuk menyusun
*library* `gui` agar pengguna dapat membuat tipe baru yang kompatibel dengan
*library* tersebut.

### Mendefinisikan Trait untuk Perilaku Umum

Untuk mengimplementasikan perilaku yang kita inginkan pada `gui`, kita akan
mendefinisikan *trait* bernama `Draw` yang memiliki satu *method* bernama
`draw`. Kemudian, kita dapat mendefinisikan *vector* yang menerima *trait
object*. Sebuah _trait object_ menunjuk ke sebuah instance dari tipe yang
mengimplementasikan *trait* yang kita tentukan, sekaligus ke sebuah tabel yang
digunakan untuk mencari *method* *trait* pada tipe tersebut saat *runtime*.
Kita membuat *trait object* dengan menentukan semacam *pointer*, seperti
*reference* atau *smart pointer* `Box<T>`, kemudian kata kunci `dyn`, lalu
menentukan *trait* yang relevan. (Kita akan membahas alasan mengapa *trait
object* harus menggunakan *pointer* di [“Dynamically Sized Types dan
Trait `Sized`”][dynamically-sized]<!-- ignore --> di Bab 20.) Kita dapat
menggunakan *trait object* sebagai pengganti tipe *generic* atau tipe konkret.
Di mana pun kita menggunakan *trait object*, sistem tipe Rust akan memastikan
saat kompilasi bahwa setiap nilai yang digunakan dalam konteks tersebut
mengimplementasikan *trait* dari *trait object* tersebut. Akibatnya, kita tidak
perlu mengetahui semua kemungkinan tipe saat kompilasi.

Kita telah menyebutkan bahwa di Rust, kita menghindari menyebut *struct* dan
*enum* sebagai "objek" untuk membedakannya dari objek di bahasa lain. Di dalam
*struct* atau *enum*, data pada *field* dan perilaku di blok `impl` dipisahkan,
sedangkan di bahasa lain, data dan perilaku yang digabungkan menjadi satu konsep
sering disebut objek. *Trait object* berbeda dari objek di bahasa lain karena
kita tidak dapat menambahkan data ke *trait object*. *Trait object* tidak
seumum objek di bahasa lain: Tujuan khususnya adalah untuk memungkinkan abstraksi
atas perilaku bersama.

Kode 18-3 menunjukkan cara mendefinisikan *trait* bernama `Draw` dengan satu
*method* bernama `draw`.

<Listing number="18-3" file-name="src/lib.rs" caption="Definisi *trait* `Draw`">

```rust,noplayground
{{#rustdoc_include ../listings/ch18-oop/listing-18-03/src/lib.rs}}
```

</Listing>

Sintaks ini seharusnya sudah tidak asing dari pembahasan kita tentang cara
mendefinisikan *trait* di Bab 10. Selanjutnya ada sintaks baru: Kode 18-4
mendefinisikan *struct* bernama `Screen` yang menyimpan sebuah *vector* bernama
`components`. *Vector* ini bertipe `Box<dyn Draw>`, yang merupakan *trait
object*; ia menjadi pengganti untuk tipe apa pun di dalam `Box` yang
mengimplementasikan *trait* `Draw`.

<Listing number="18-4" file-name="src/lib.rs" caption="Definisi *struct* `Screen` dengan *field* `components` yang berisi *vector* dari *trait object* yang mengimplementasikan *trait* `Draw`">

```rust,noplayground
{{#rustdoc_include ../listings/ch18-oop/listing-18-04/src/lib.rs:here}}
```

</Listing>

Pada *struct* `Screen`, kita akan mendefinisikan *method* bernama `run` yang
akan memanggil *method* `draw` pada setiap `components`-nya, seperti yang
ditunjukkan di Kode 18-5.

<Listing number="18-5" file-name="src/lib.rs" caption="Sebuah *method* `run` pada `Screen` yang memanggil *method* `draw` pada setiap komponen">

```rust,noplayground
{{#rustdoc_include ../listings/ch18-oop/listing-18-05/src/lib.rs:here}}
```

</Listing>

Cara ini bekerja berbeda dari mendefinisikan *struct* yang menggunakan parameter
tipe *generic* dengan *trait bound*. Parameter tipe *generic* hanya dapat
digantikan oleh satu tipe konkret pada satu waktu, sedangkan *trait object*
memungkinkan beberapa tipe konkret mengisi *trait object* tersebut saat
*runtime*. Sebagai contoh, kita bisa mendefinisikan *struct* `Screen` menggunakan
tipe *generic* dan *trait bound*, seperti pada Kode 18-6.

<Listing number="18-6" file-name="src/lib.rs" caption="Implementasi alternatif dari *struct* `Screen` dan *method* `run`-nya menggunakan *generic* dan *trait bound*">

```rust,noplayground
{{#rustdoc_include ../listings/ch18-oop/listing-18-06/src/lib.rs:here}}
```

</Listing>

Ini membatasi kita pada instance `Screen` yang daftar komponennya semuanya
bertipe `Button` atau semuanya bertipe `TextField`. Jika kamu hanya akan
memiliki kumpulan yang homogen, menggunakan *generic* dan *trait bound* lebih
disarankan karena definisinya akan di-*monomorphize* pada saat kompilasi untuk
menggunakan tipe konkret.

Di sisi lain, dengan *method* yang menggunakan *trait object*, satu instance
`Screen` dapat menampung `Vec<T>` yang berisi `Box<Button>` sekaligus
`Box<TextField>`. Mari kita lihat cara kerjanya, lalu kita akan membahas
implikasi terhadap performa saat *runtime*.

### Mengimplementasikan Trait

Sekarang kita akan menambahkan beberapa tipe yang mengimplementasikan *trait*
`Draw`. Kita akan menyediakan tipe `Button`. Sekali lagi, mengimplementasikan
*library* GUI sebenarnya berada di luar cakupan buku ini, jadi *method* `draw`
tidak akan memiliki implementasi yang berguna di dalam badannya. Untuk
membayangkan seperti apa implementasinya, sebuah *struct* `Button` mungkin
memiliki *field* untuk `width`, `height`, dan `label`, seperti yang ditunjukkan
di Kode 18-7.

<Listing number="18-7" file-name="src/lib.rs" caption="Sebuah *struct* `Button` yang mengimplementasikan *trait* `Draw`">

```rust,noplayground
{{#rustdoc_include ../listings/ch18-oop/listing-18-07/src/lib.rs:here}}
```

</Listing>

*Field* `width`, `height`, dan `label` pada `Button` akan berbeda dari *field*
pada komponen lain; misalnya, tipe `TextField` mungkin memiliki *field* yang sama
ditambah *field* `placeholder`. Setiap tipe yang ingin kita gambar di layar akan
mengimplementasikan *trait* `Draw`, tetapi akan menggunakan kode yang berbeda di
dalam *method* `draw` untuk mendefinisikan cara menggambar tipe tertentu itu,
seperti yang dilakukan `Button` di sini (tanpa kode GUI yang sebenarnya, seperti
yang sudah disebutkan). Tipe `Button`, misalnya, mungkin memiliki blok `impl`
tambahan yang berisi *method* terkait apa yang terjadi ketika pengguna mengklik
tombol. *Method* semacam ini tidak akan berlaku untuk tipe seperti `TextField`.

Jika seseorang yang menggunakan *library* kita memutuskan untuk mengimplementasikan
*struct* `SelectBox` yang memiliki *field* `width`, `height`, dan `options`, mereka
juga akan mengimplementasikan *trait* `Draw` pada tipe `SelectBox`, seperti yang
ditunjukkan di Kode 18-8.

<Listing number="18-8" file-name="src/main.rs" caption="*Crate* lain yang menggunakan `gui` dan mengimplementasikan *trait* `Draw` pada *struct* `SelectBox`">

```rust,ignore
{{#rustdoc_include ../listings/ch18-oop/listing-18-08/src/main.rs:here}}
```

</Listing>

Pengguna *library* kita sekarang dapat menulis fungsi `main` mereka untuk membuat
instance `Screen`. Ke instance `Screen` tersebut, mereka dapat menambahkan
`SelectBox` dan `Button` dengan memasukkan masing-masing ke dalam `Box<T>` agar
menjadi *trait object*. Mereka kemudian dapat memanggil *method* `run` pada
instance `Screen`, yang akan memanggil `draw` pada setiap komponen. Kode 18-9
menunjukkan implementasi ini.

<Listing number="18-9" file-name="src/main.rs" caption="Menggunakan *trait object* untuk menyimpan nilai dengan tipe berbeda yang mengimplementasikan *trait* yang sama">

```rust,ignore
{{#rustdoc_include ../listings/ch18-oop/listing-18-09/src/main.rs:here}}
```

</Listing>

Ketika kita menulis *library* ini, kita tidak tahu bahwa seseorang mungkin akan
menambahkan tipe `SelectBox`, tetapi implementasi `Screen` kita tetap dapat
beroperasi pada tipe baru tersebut dan menggambarnya karena `SelectBox`
mengimplementasikan *trait* `Draw`, yang berarti ia mengimplementasikan *method*
`draw`.

Konsep ini—hanya memedulikan pesan yang dapat direspons oleh sebuah nilai,
bukan tipe konkret dari nilai tersebut—mirip dengan konsep _duck typing_ pada
bahasa dengan pengetikan dinamis: Jika ia berjalan seperti bebek dan bersuara
seperti bebek, maka ia pasti bebek! Dalam implementasi `run` pada `Screen` di
Kode 18-5, `run` tidak perlu tahu tipe konkret dari setiap komponen. Ia tidak
memeriksa apakah sebuah komponen adalah instance dari `Button` atau `SelectBox`,
ia hanya memanggil *method* `draw` pada komponen tersebut. Dengan menentukan
`Box<dyn Draw>` sebagai tipe nilai dalam *vector* `components`, kita telah
mendefinisikan bahwa `Screen` membutuhkan nilai yang dapat kita panggil *method*
`draw`-nya.

Keuntungan menggunakan *trait object* dan sistem tipe Rust untuk menulis kode
yang mirip dengan kode *duck typing* adalah kita tidak perlu pernah memeriksa
saat *runtime* apakah sebuah nilai mengimplementasikan *method* tertentu, atau
khawatir mendapatkan *error* jika sebuah nilai tidak mengimplementasikan *method*
tetapi kita tetap memanggilnya. Rust tidak akan mengompilasi kode kita jika nilai
tidak mengimplementasikan *trait* yang dibutuhkan oleh *trait object*.

Misalnya, Kode 18-10 menunjukkan apa yang terjadi jika kita mencoba membuat
`Screen` dengan `String` sebagai komponennya.

<Listing number="18-10" file-name="src/main.rs" caption="Mencoba menggunakan tipe yang tidak mengimplementasikan *trait* dari *trait object*">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch18-oop/listing-18-10/src/main.rs}}
```

</Listing>

Kita akan mendapatkan *error* ini karena `String` tidak mengimplementasikan
*trait* `Draw`:

```console
{{#include ../listings/ch18-oop/listing-18-10/output.txt}}
```

*Error* ini memberi tahu kita bahwa entah kita memberikan sesuatu ke `Screen`
yang tidak kita maksudkan sehingga seharusnya memberikan tipe yang berbeda, atau
kita perlu mengimplementasikan `Draw` pada `String` agar `Screen` dapat
memanggil `draw` padanya.

<!-- Old headings. Do not remove or links may break. -->

<a id="trait-objects-perform-dynamic-dispatch"></a>

### Melakukan Dynamic Dispatch

Ingat kembali di [“Performa Kode yang Menggunakan
Generic”][performance-of-code-using-generics]<!-- ignore --> di Bab 10 pembahasan
kita tentang proses monomorphization yang dilakukan kompilator pada *generic*:
Kompilator menghasilkan implementasi non-*generic* dari fungsi dan *method* untuk
setiap tipe konkret yang kita gunakan sebagai pengganti parameter tipe *generic*.
Kode hasil monomorphization melakukan _static dispatch_, yaitu ketika kompilator
mengetahui *method* apa yang kamu panggil saat kompilasi. Ini berlawanan dengan
_dynamic dispatch_, yaitu ketika kompilator tidak dapat mengetahui saat kompilasi
*method* mana yang kamu panggil. Dalam kasus dynamic dispatch, kompilator
menghasilkan kode yang saat *runtime* akan mengetahui *method* mana yang harus
dipanggil.

Ketika kita menggunakan *trait object*, Rust harus menggunakan dynamic dispatch.
Kompilator tidak mengetahui semua tipe yang mungkin digunakan dengan kode yang
memakai *trait object*, sehingga ia tidak tahu *method* yang diimplementasikan
pada tipe mana yang harus dipanggil. Sebaliknya, saat *runtime*, Rust menggunakan
*pointer* di dalam *trait object* untuk mengetahui *method* mana yang harus
dipanggil. Pencarian ini menimbulkan biaya *runtime* yang tidak terjadi pada
static dispatch. Dynamic dispatch juga mencegah kompilator memilih untuk
melakukan *inline* pada kode sebuah *method*, yang pada gilirannya mencegah
beberapa optimisasi, dan Rust memiliki beberapa aturan tentang di mana kamu boleh
dan tidak boleh menggunakan dynamic dispatch, yang disebut _dyn compatibility_.
Aturan-aturan tersebut berada di luar cakupan pembahasan ini, tetapi kamu bisa
membaca lebih lanjut [di referensi][dyn-compatibility]<!-- ignore -->. Namun,
kita memang mendapatkan fleksibilitas tambahan pada kode yang kita tulis di Kode
18-5 dan yang berhasil kita dukung di Kode 18-9, jadi ini adalah *trade-off* yang
perlu dipertimbangkan.

[performance-of-code-using-generics]: ch10-01-syntax.html#performance-of-code-using-generics
[dynamically-sized]: ch20-03-advanced-types.html#dynamically-sized-types-and-the-sized-trait
[dyn-compatibility]: https://doc.rust-lang.org/reference/items/traits.html#dyn-compatibility
