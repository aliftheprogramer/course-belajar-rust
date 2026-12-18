## Karakteristik Bahasa Berorientasi Objek

Tidak ada kesepakatan di komunitas pemrograman tentang fitur apa saja yang
harus dimiliki sebuah bahasa agar dianggap berorientasi objek. Rust dipengaruhi
oleh banyak paradigma pemrograman, termasuk OOP; misalnya, kita sudah membahas
fitur-fitur yang berasal dari pemrograman fungsional di Bab 13. Bisa dibilang,
bahasa OOP memiliki karakteristik umum tertentu, yaitu objek, *encapsulation*,
dan *inheritance*. Mari kita lihat apa arti masing-masing karakteristik itu dan
apakah Rust mendukungnya.

### Objek Berisi Data dan Perilaku

Buku _Design Patterns: Elements of Reusable Object-Oriented Software_ karya
Erich Gamma, Richard Helm, Ralph Johnson, dan John Vlissides (Addison-Wesley,
1994), yang secara populer disebut buku _The Gang of Four_, adalah katalog pola
desain berorientasi objek. Buku itu mendefinisikan OOP sebagai berikut:

> Program berorientasi objek tersusun dari objek. Sebuah **objek** membungkus
> data sekaligus prosedur yang beroperasi pada data tersebut. Prosedur ini
> biasanya disebut **method** atau **operasi**.

Dengan definisi ini, Rust termasuk berorientasi objek: *struct* dan *enum*
memiliki data, dan blok `impl` menyediakan *method* pada *struct* dan *enum*.
Meskipun *struct* dan *enum* yang memiliki *method* tidak _disebut_ objek,
keduanya menyediakan fungsionalitas yang sama, sesuai dengan definisi objek
menurut Gang of Four.

### Encapsulation yang Menyembunyikan Detail Implementasi

Aspek lain yang umum dikaitkan dengan OOP adalah gagasan _encapsulation_, yang
berarti detail implementasi dari sebuah objek tidak dapat diakses oleh kode
yang menggunakan objek tersebut. Oleh karena itu, satu-satunya cara untuk
berinteraksi dengan objek adalah melalui API publiknya; kode yang menggunakan
objek seharusnya tidak bisa masuk ke bagian internal objek dan mengubah data
atau perilaku secara langsung. Hal ini memungkinkan programmer mengubah dan
me-*refactor* bagian internal objek tanpa perlu mengubah kode yang menggunakan
objek tersebut.

Kita sudah membahas cara mengontrol *encapsulation* di Bab 7: Kita bisa
menggunakan kata kunci `pub` untuk memutuskan modul, tipe, fungsi, dan *method*
mana dalam kode kita yang bersifat publik, dan secara default semua yang lain
bersifat privat. Misalnya, kita bisa mendefinisikan *struct* `AveragedCollection`
yang memiliki *field* berisi *vector* dari nilai `i32`. *Struct* tersebut juga
bisa memiliki *field* yang berisi rata-rata dari nilai-nilai di dalam *vector*,
sehingga rata-rata tidak perlu dihitung setiap kali ada yang membutuhkannya.
Dengan kata lain, `AveragedCollection` akan menyimpan (*cache*) rata-rata yang
sudah dihitung untuk kita. Kode 18-1 berisi definisi *struct* `AveragedCollection`.

<figure class="listing" id="listing-18-1">
<span class="file-name">Nama file: src/lib.rs</span>


```rust,noplayground
{{#rustdoc_include ../listings/ch18-oop/listing-18-01/src/lib.rs}}
```


<figcaption>Kode 18-1: Sebuah <em>struct</em> <code>AveragedCollection</code> yang menyimpan daftar bilangan bulat dan rata-rata dari item dalam koleksi tersebut</figcaption>
</figure>

*Struct* tersebut diberi tanda `pub` agar kode lain dapat menggunakannya, tetapi
*field* di dalam *struct* tetap privat. Ini penting dalam kasus ini karena kita
ingin memastikan bahwa setiap kali nilai ditambahkan atau dihapus dari daftar,
rata-rata juga ikut diperbarui. Kita melakukannya dengan mengimplementasikan
*method* `add`, `remove`, dan `average` pada *struct* tersebut, seperti yang
ditunjukkan di Kode 18-2.

<figure class="listing" id="listing-18-2">
<span class="file-name">Nama file: src/lib.rs</span>


```rust,noplayground
{{#rustdoc_include ../listings/ch18-oop/listing-18-02/src/lib.rs:here}}
```


<figcaption>Kode 18-2: Implementasi <em>method</em> publik <code>add</code>, <code>remove</code>, dan <code>average</code> pada <code>AveragedCollection</code></figcaption>
</figure>

*Method* publik `add`, `remove`, dan `average` adalah satu-satunya cara untuk
mengakses atau mengubah data dalam sebuah instance `AveragedCollection`. Ketika
sebuah item ditambahkan ke `list` menggunakan *method* `add` atau dihapus
menggunakan *method* `remove`, implementasi masing-masing memanggil *method*
privat `update_average` yang juga menangani pembaruan *field* `average`.

Kita membiarkan *field* `list` dan `average` tetap privat agar kode eksternal
tidak bisa menambah atau menghapus item dari *field* `list` secara langsung;
jika tidak, *field* `average` bisa menjadi tidak sinkron ketika `list` berubah.
*Method* `average` mengembalikan nilai dari *field* `average`, sehingga kode
eksternal dapat membaca `average` tetapi tidak dapat mengubahnya.

Karena kita sudah meng-*encapsulate* detail implementasi dari *struct*
`AveragedCollection`, kita dapat dengan mudah mengubah aspek-aspeknya di masa
depan, seperti struktur datanya. Misalnya, kita bisa menggunakan `HashSet<i32>`
alih-alih `Vec<i32>` untuk *field* `list`. Selama *signature* dari *method*
publik `add`, `remove`, dan `average` tetap sama, kode yang menggunakan
`AveragedCollection` tidak perlu berubah. Jika kita justru membuat `list`
menjadi publik, hal ini tidak selalu berlaku: `HashSet<i32>` dan `Vec<i32>`
memiliki *method* yang berbeda untuk menambah dan menghapus item, sehingga kode
eksternal kemungkinan besar harus diubah jika memodifikasi `list` secara
langsung.

Jika *encapsulation* merupakan aspek wajib agar sebuah bahasa dianggap
berorientasi objek, maka Rust memenuhi syarat tersebut. Pilihan untuk
menggunakan `pub` atau tidak pada bagian-bagian kode yang berbeda
memungkinkan *encapsulation* dari detail implementasi.

### Inheritance sebagai Sistem Tipe dan sebagai Berbagi Kode

_Inheritance_ adalah mekanisme di mana sebuah objek dapat mewarisi elemen dari
definisi objek lain, sehingga memperoleh data dan perilaku dari objek induk
tanpa kamu harus mendefinisikannya lagi.

Jika sebuah bahasa harus memiliki *inheritance* agar dianggap berorientasi
objek, maka Rust bukan bahasa seperti itu. Tidak ada cara untuk mendefinisikan
*struct* yang mewarisi *field* dan implementasi *method* dari *struct* induknya
tanpa menggunakan makro.

Namun, jika kamu terbiasa memakai *inheritance* dalam perangkat pemrogramanmu,
kamu bisa menggunakan solusi lain di Rust, tergantung pada alasanmu
membutuhkan *inheritance* itu sejak awal.

Ada dua alasan utama untuk memilih *inheritance*. Yang pertama adalah untuk
penggunaan ulang kode: Kamu bisa mengimplementasikan perilaku tertentu untuk
satu tipe, dan *inheritance* memungkinkan kamu menggunakan ulang implementasi
itu untuk tipe yang berbeda. Kamu bisa melakukan ini dengan cara terbatas di
kode Rust menggunakan implementasi *method default* dari *trait*, yang sudah
kamu lihat di Kode 10-14 saat kita menambahkan implementasi *default* untuk
*method* `summarize` pada *trait* `Summary`. Setiap tipe yang mengimplementasikan
*trait* `Summary` akan memiliki *method* `summarize` tanpa perlu kode tambahan.
Ini mirip dengan kelas induk yang memiliki implementasi sebuah *method*, dan
kelas anak yang mewarisinya juga memiliki implementasi *method* tersebut. Kita
juga bisa menimpa (*override*) implementasi *default* dari *method* `summarize`
ketika mengimplementasikan *trait* `Summary`, yang mirip dengan kelas anak yang
menimpa implementasi *method* yang diwarisi dari kelas induk.

Alasan lain untuk menggunakan *inheritance* berkaitan dengan sistem tipe: untuk
memungkinkan tipe anak digunakan di tempat yang sama dengan tipe induk. Ini juga
disebut _polymorphism_, yang berarti kamu dapat mengganti beberapa objek satu
sama lain saat *runtime* jika objek-objek tersebut memiliki karakteristik
tertentu yang sama.

> ### Polymorphism
>
> Bagi banyak orang, *polymorphism* identik dengan *inheritance*. Padahal, ini
> adalah konsep yang lebih umum yang mengacu pada kode yang dapat bekerja dengan
> data dari banyak tipe. Untuk *inheritance*, tipe-tipe tersebut umumnya adalah
> *subclass*.
>
> Sebaliknya, Rust menggunakan *generic* untuk mengabstraksi berbagai tipe yang
> mungkin, dan *trait bound* untuk memberikan batasan tentang apa yang harus
> disediakan oleh tipe-tipe tersebut. Ini kadang disebut _bounded parametric
> polymorphism_.

Rust memilih serangkaian *trade-off* yang berbeda dengan tidak menyediakan
*inheritance*. *Inheritance* sering berisiko membagikan lebih banyak kode dari
yang diperlukan. *Subclass* sebenarnya tidak selalu harus berbagi semua
karakteristik dari kelas induknya, tetapi dengan *inheritance* hal itu tetap
terjadi. Ini dapat membuat desain program menjadi kurang fleksibel. Hal ini juga
membuka kemungkinan memanggil *method* pada *subclass* yang tidak masuk akal
atau menyebabkan *error* karena *method* tersebut tidak berlaku untuk
*subclass* itu. Selain itu, beberapa bahasa hanya mengizinkan _single
inheritance_ (artinya sebuah *subclass* hanya dapat mewarisi dari satu kelas),
yang semakin membatasi fleksibilitas desain program.

Karena alasan-alasan inilah, Rust mengambil pendekatan berbeda dengan
menggunakan *trait object* alih-alih *inheritance* untuk mencapai
*polymorphism* saat *runtime*. Mari kita lihat cara kerja *trait object*.
