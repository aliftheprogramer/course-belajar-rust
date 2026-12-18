## Unsafe Rust

Semua kode yang sudah kita bahas sejauh ini dijamin keamanan memorinya oleh Rust
pada saat kompilasi. Namun, di dalam Rust ada bahasa kedua yang tersembunyi dan
tidak menerapkan jaminan keamanan memori tersebut. Bahasa ini disebut _unsafe
Rust_. Cara kerjanya sama seperti Rust biasa, tetapi memberi kita *superpower*
tambahan.

Unsafe Rust ada karena, pada dasarnya, analisis statis bersifat konservatif.
Ketika kompilator mencoba menentukan apakah sebuah kode memenuhi jaminan
tersebut, lebih baik baginya menolak beberapa program yang sebenarnya valid
daripada menerima program yang tidak valid. Meskipun kode tersebut _mungkin_
baik-baik saja, jika kompilator Rust tidak memiliki informasi yang cukup untuk
yakin, ia akan menolak kode itu. Dalam kasus seperti ini, kamu bisa menggunakan
kode unsafe untuk memberi tahu kompilator, "Percayalah padaku, aku tahu apa
yang sedang kulakukan." Namun, perlu diingat bahwa kamu menggunakan unsafe Rust
atas risikomu sendiri: Jika kode unsafe digunakan dengan salah, masalah bisa
terjadi akibat ketidakamanan memori, seperti dereferensi *null pointer*.

Alasan lain mengapa Rust memiliki "alter ego" yang unsafe adalah perangkat keras
komputer pada dasarnya memang tidak aman. Jika Rust tidak mengizinkan operasi
unsafe, kamu tidak akan bisa melakukan tugas-tugas tertentu. Rust perlu
mengizinkanmu melakukan pemrograman sistem tingkat rendah, seperti berinteraksi
langsung dengan sistem operasi, atau bahkan menulis sistem operasimu sendiri.
Bekerja dengan pemrograman sistem tingkat rendah adalah salah satu tujuan bahasa
ini. Mari kita jelajahi apa yang bisa kita lakukan dengan unsafe Rust dan
bagaimana cara melakukannya.

<!-- Old headings. Do not remove or links may break. -->

<a id="unsafe-superpowers"></a>

### Menjalankan *Unsafe Superpowers*

Untuk beralih ke unsafe Rust, gunakan kata kunci `unsafe` lalu mulai blok baru
yang berisi kode unsafe. Ada lima tindakan di unsafe Rust yang tidak bisa kamu
lakukan di Rust aman, yang kita sebut _unsafe superpowers_. Superpower tersebut
meliputi kemampuan untuk:

1. Mendereferensi *raw pointer*.
1. Memanggil fungsi atau *method* unsafe.
1. Mengakses atau mengubah variabel *static* yang *mutable*.
1. Mengimplementasikan *trait* unsafe.
1. Mengakses field dari `union`.

Penting untuk dipahami bahwa `unsafe` tidak mematikan *borrow checker* atau
menonaktifkan pemeriksaan keamanan Rust lainnya: Jika kamu menggunakan referensi
di dalam kode unsafe, referensi tersebut tetap diperiksa. Kata kunci `unsafe`
hanya memberimu akses ke lima fitur ini, yang kemudian tidak diperiksa oleh
kompilator untuk keamanan memori. Kamu tetap mendapatkan tingkat keamanan
tertentu di dalam blok unsafe.

Selain itu, `unsafe` tidak berarti kode di dalam blok tersebut pasti berbahaya
atau pasti akan menimbulkan masalah keamanan memori. Maksudnya adalah sebagai
programmer, kamu yang memastikan bahwa kode di dalam blok `unsafe` mengakses
memori dengan cara yang valid.

Manusia bisa saja melakukan kesalahan. Namun, dengan mewajibkan kelima operasi
unsafe ini berada di dalam blok yang diberi anotasi `unsafe`, kamu akan tahu
bahwa setiap kesalahan terkait keamanan memori pasti berada di dalam blok
`unsafe`. Jaga agar blok `unsafe` tetap kecil. Kamu akan bersyukur nantinya
ketika menyelidiki bug memori.

Untuk mengisolasi kode unsafe sebanyak mungkin, sebaiknya bungkus kode tersebut
dalam *safe abstraction* dan sediakan API yang aman. Ini akan kita bahas nanti
di bab ini ketika kita meninjau fungsi dan *method* unsafe. Sebagian dari
standar library diimplementasikan sebagai *safe abstraction* di atas kode unsafe
yang sudah diaudit. Membungkus kode unsafe dalam *safe abstraction* mencegah
penggunaan `unsafe` bocor ke semua tempat di mana kamu atau penggunamu ingin
memakai fungsionalitas yang diimplementasikan dengan kode unsafe, karena
menggunakan *safe abstraction* itu aman.

Mari kita lihat satu per satu kelima unsafe superpower tersebut. Kita juga akan
melihat beberapa abstraksi yang menyediakan antarmuka aman untuk kode unsafe.

### Mendereferensi *Raw Pointer*

Di Bab 4, di bagian ["Dangling References"][dangling-references]<!-- ignore -->,
kita sudah menyebutkan bahwa kompilator memastikan referensi selalu valid. Unsafe
Rust memiliki dua tipe baru yang disebut _raw pointer_ dan mirip dengan
referensi. Seperti referensi, *raw pointer* bisa bersifat *immutable* atau
*mutable*, dan ditulis masing-masing sebagai `*const T` dan `*mut T`. Tanda
bintang bukanlah operator dereferensi; ia merupakan bagian dari nama tipe. Dalam
konteks *raw pointer*, _immutable_ berarti pointer tersebut tidak bisa langsung
diberi nilai baru setelah didereferensi.

Berbeda dengan referensi dan *smart pointer*, *raw pointer*:

- Diizinkan mengabaikan aturan peminjaman, misalnya dengan memiliki pointer
  *immutable* dan *mutable* sekaligus, atau beberapa pointer *mutable* ke lokasi
  yang sama
- Tidak dijamin menunjuk ke memori yang valid
- Diizinkan bernilai *null*
- Tidak mengimplementasikan pembersihan otomatis

Dengan memilih untuk tidak membiarkan Rust menerapkan jaminan-jaminan ini, kamu
bisa menukar keamanan yang dijamin dengan performa yang lebih baik, atau dengan
kemampuan untuk berinteraksi dengan bahasa lain atau perangkat keras yang tidak
tercakup oleh jaminan Rust.

Kode 20-1 menunjukkan cara membuat *raw pointer* yang *immutable* dan yang
*mutable*.

<figure class="listing" id="listing-20-1">


```rust
{{#rustdoc_include ../listings/ch20-advanced-features/listing-20-01/src/main.rs:here}}
```


<figcaption>Kode 20-1: Membuat raw pointer dengan operator raw borrow</figcaption>
</figure>

Perhatikan bahwa kita tidak menyertakan kata kunci `unsafe` dalam kode ini. Kita
bisa membuat *raw pointer* di dalam kode aman; kita hanya tidak bisa
mendereferensi *raw pointer* di luar blok unsafe, seperti yang akan kamu lihat
sebentar lagi.

Kita sudah membuat *raw pointer* menggunakan operator raw borrow: `&raw const num`
membuat *raw pointer* `*const i32` yang *immutable*, dan `&raw mut num` membuat
*raw pointer* `*mut i32` yang *mutable*. Karena kita membuatnya langsung dari
variabel lokal, kita tahu bahwa *raw pointer* khusus ini valid, tetapi kita tidak
bisa berasumsi seperti itu untuk sembarang *raw pointer*.

Untuk menunjukkannya, selanjutnya kita akan membuat *raw pointer* yang tidak bisa
kita pastikan validitasnya, dengan menggunakan kata kunci `as` untuk melakukan
*cast* nilai alih-alih menggunakan operator raw borrow. Kode 20-2 menunjukkan
cara membuat *raw pointer* ke lokasi sembarang di memori. Mencoba menggunakan
memori sembarang adalah *undefined*: Mungkin ada data di alamat itu atau mungkin
tidak, kompilator mungkin mengoptimalkan kode sehingga tidak ada akses memori,
atau program mungkin berhenti dengan *segmentation fault*. Biasanya tidak ada
alasan bagus untuk menulis kode seperti ini, terutama jika kamu bisa memakai
operator raw borrow, tetapi hal ini memang mungkin dilakukan.

<figure class="listing" id="listing-20-2">


```rust
{{#rustdoc_include ../listings/ch20-advanced-features/listing-20-02/src/main.rs:here}}
```


<figcaption>Kode 20-2: Membuat raw pointer ke alamat memori sembarang</figcaption>
</figure>

Ingat bahwa kita bisa membuat *raw pointer* di dalam kode aman, tetapi kita tidak
bisa mendereferensi *raw pointer* dan membaca data yang ditunjuknya. Pada Kode
20-3, kita menggunakan operator dereferensi `*` pada sebuah *raw pointer*, yang
memerlukan blok `unsafe`.

<figure class="listing" id="listing-20-3">


```rust
{{#rustdoc_include ../listings/ch20-advanced-features/listing-20-03/src/main.rs:here}}
```


<figcaption>Kode 20-3: Mendereferensi raw pointer di dalam blok <code>unsafe</code></figcaption>
</figure>

Membuat pointer tidak menimbulkan bahaya; baru ketika kita mencoba mengakses
nilai yang ditunjuknya, kita mungkin berhadapan dengan nilai yang tidak valid.

Perhatikan juga bahwa pada Kode 20-1 dan 20-3, kita membuat *raw pointer*
`*const i32` dan `*mut i32` yang keduanya menunjuk ke lokasi memori yang sama,
tempat `num` disimpan. Jika kita mencoba membuat referensi *immutable* dan
*mutable* ke `num` sekaligus, kode tersebut tidak akan terkompilasi karena aturan
kepemilikan Rust tidak mengizinkan referensi *mutable* bersamaan dengan referensi
*immutable* mana pun. Dengan *raw pointer*, kita bisa membuat pointer *mutable*
dan pointer *immutable* ke lokasi yang sama, lalu mengubah data melalui pointer
*mutable*, yang berpotensi menyebabkan *data race*. Berhati-hatilah!

Dengan semua bahaya ini, mengapa kamu harus menggunakan *raw pointer*? Salah satu
kegunaan utamanya adalah ketika berinteraksi dengan kode C, seperti yang akan
kamu lihat di bagian berikutnya. Kegunaan lain adalah ketika membangun
*safe abstraction* yang tidak bisa dipahami oleh *borrow checker*. Kita akan
memperkenalkan fungsi unsafe lalu melihat contoh *safe abstraction* yang
menggunakan kode unsafe.

### Memanggil Fungsi atau *Method* Unsafe

Jenis operasi kedua yang bisa kamu lakukan di dalam blok unsafe adalah memanggil
fungsi unsafe. Fungsi dan *method* unsafe terlihat persis seperti fungsi dan
*method* biasa, tetapi mereka memiliki tambahan `unsafe` sebelum bagian lain
dari definisinya. Kata kunci `unsafe` dalam konteks ini menunjukkan bahwa fungsi
tersebut memiliki persyaratan yang harus kita penuhi saat memanggilnya, karena
Rust tidak bisa menjamin kita sudah memenuhi persyaratan tersebut. Dengan
memanggil fungsi unsafe di dalam blok `unsafe`, kita menyatakan bahwa kita sudah
membaca dokumentasi fungsi ini dan kita bertanggung jawab untuk memenuhi kontrak
fungsi tersebut.

Berikut adalah fungsi unsafe bernama `dangerous` yang tidak melakukan apa pun di
dalam badannya:

```rust
{{#rustdoc_include ../listings/ch20-advanced-features/no-listing-01-unsafe-fn/src/main.rs:here}}
```

Kita harus memanggil fungsi `dangerous` di dalam blok `unsafe` yang terpisah.
Jika kita mencoba memanggil `dangerous` tanpa blok `unsafe`, kita akan mendapat
error:

```console
{{#include ../listings/ch20-advanced-features/output-only-01-missing-unsafe/output.txt}}
```

Dengan blok `unsafe`, kita menyatakan kepada Rust bahwa kita sudah membaca
dokumentasi fungsi tersebut, kita memahami cara menggunakannya dengan benar, dan
kita sudah memverifikasi bahwa kita memenuhi kontrak fungsi tersebut.

Untuk melakukan operasi unsafe di dalam badan fungsi unsafe, kamu tetap perlu
menggunakan blok `unsafe`, sama seperti di dalam fungsi biasa, dan kompilator
akan memperingatkanmu jika kamu lupa. Ini membantu kita menjaga blok `unsafe`
tetap sekecil mungkin, karena operasi unsafe mungkin tidak diperlukan di seluruh
badan fungsi.

#### Membuat *Safe Abstraction* di atas Kode Unsafe

Hanya karena sebuah fungsi berisi kode unsafe, bukan berarti kita perlu menandai
seluruh fungsi sebagai unsafe. Faktanya, membungkus kode unsafe dalam fungsi aman
adalah abstraksi yang umum. Sebagai contoh, mari kita pelajari fungsi
`split_at_mut` dari standar library, yang memerlukan sedikit kode unsafe. Kita
akan mengeksplorasi bagaimana kita bisa mengimplementasikannya. *Method* aman ini
didefinisikan pada *mutable slice*: Ia mengambil satu *slice* dan membuatnya
menjadi dua dengan memisahkan *slice* pada indeks yang diberikan sebagai
argumen. Kode 20-4 menunjukkan cara menggunakan `split_at_mut`.

<figure class="listing" id="listing-20-4">


```rust
{{#rustdoc_include ../listings/ch20-advanced-features/listing-20-04/src/main.rs:here}}
```


<figcaption>Kode 20-4: Menggunakan fungsi aman <code>split_at_mut</code></figcaption>
</figure>

Kita tidak bisa mengimplementasikan fungsi ini hanya dengan Rust aman. Sebuah
percobaan mungkin terlihat seperti Kode 20-5, yang tidak akan terkompilasi. Agar
sederhana, kita akan mengimplementasikan `split_at_mut` sebagai fungsi, bukan
sebagai *method*, dan hanya untuk *slice* dengan nilai `i32`, bukan untuk tipe
*generic* `T`.

<figure class="listing" id="listing-20-5">


```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch20-advanced-features/listing-20-05/src/main.rs:here}}
```


<figcaption>Kode 20-5: Percobaan implementasi <code>split_at_mut</code> hanya dengan Rust aman</figcaption>
</figure>

Fungsi ini pertama-tama mendapatkan panjang total *slice*. Kemudian, ia
memastikan bahwa indeks yang diberikan sebagai parameter berada di dalam *slice*
dengan memeriksa apakah indeks tersebut kurang dari atau sama dengan panjangnya.
Pernyataan (*assertion*) ini berarti jika kita memberikan indeks yang lebih besar
dari panjang untuk memisahkan *slice*, fungsi akan mengalami *panic* sebelum
mencoba menggunakan indeks tersebut.

Setelah itu, kita mengembalikan dua *mutable slice* dalam sebuah *tuple*: satu
dari awal *slice* asli sampai indeks `mid`, dan satu lagi dari `mid` sampai akhir
*slice*.

Ketika kita mencoba mengompilasi kode di Kode 20-5, kita akan mendapat error:

```console
{{#include ../listings/ch20-advanced-features/listing-20-05/output.txt}}
```

*Borrow checker* Rust tidak bisa memahami bahwa kita meminjam bagian-bagian
berbeda dari *slice*; ia hanya tahu bahwa kita meminjam dari *slice* yang sama
dua kali. Meminjam bagian-bagian berbeda dari sebuah *slice* pada dasarnya tidak
masalah karena kedua *slice* tersebut tidak saling tumpang-tindih, tetapi Rust
tidak cukup pintar untuk mengetahui hal ini. Ketika kita tahu bahwa kode tersebut
benar, tetapi Rust tidak, saatnya menggunakan kode unsafe.

Kode 20-6 menunjukkan cara menggunakan blok `unsafe`, *raw pointer*, dan beberapa
pemanggilan fungsi unsafe agar implementasi `split_at_mut` dapat berjalan.

<figure class="listing" id="listing-20-6">


```rust
{{#rustdoc_include ../listings/ch20-advanced-features/listing-20-06/src/main.rs:here}}
```


<figcaption>Kode 20-6: Menggunakan kode unsafe dalam implementasi fungsi <code>split_at_mut</code></figcaption>
</figure>

Ingat dari bagian ["The Slice Type"][the-slice-type]<!-- ignore --> di Bab 4
bahwa *slice* adalah pointer ke sejumlah data beserta panjangnya. Kita
menggunakan *method* `len` untuk mendapatkan panjang *slice* dan *method*
`as_mut_ptr` untuk mengakses *raw pointer* dari *slice*. Dalam kasus ini, karena
kita memiliki *mutable slice* dari nilai `i32`, `as_mut_ptr` mengembalikan *raw
pointer* dengan tipe `*mut i32`, yang kita simpan dalam variabel `ptr`.

Kita mempertahankan pernyataan bahwa indeks `mid` berada di dalam *slice*.
Kemudian, kita sampai pada kode unsafe: Fungsi `slice::from_raw_parts_mut`
mengambil sebuah *raw pointer* dan sebuah panjang, lalu membuat sebuah *slice*.
Kita menggunakan fungsi ini untuk membuat *slice* yang dimulai dari `ptr` dan
panjangnya `mid` item. Kemudian, kita memanggil *method* `add` pada `ptr` dengan
`mid` sebagai argumen untuk mendapatkan *raw pointer* yang dimulai dari `mid`,
dan kita membuat *slice* menggunakan pointer tersebut dengan panjang sisa item
setelah `mid`.

Fungsi `slice::from_raw_parts_mut` bersifat unsafe karena ia menerima sebuah
*raw pointer* dan harus mempercayai bahwa pointer tersebut valid. *Method* `add`
pada *raw pointer* juga bersifat unsafe karena ia harus mempercayai bahwa lokasi
offset tersebut juga merupakan pointer yang valid. Oleh karena itu, kita harus
menaruh blok `unsafe` di sekitar pemanggilan `slice::from_raw_parts_mut` dan
`add` agar kita bisa memanggilnya. Dengan melihat kode dan dengan menambahkan
pernyataan bahwa `mid` harus kurang dari atau sama dengan `len`, kita bisa
mengetahui bahwa semua *raw pointer* yang dipakai di dalam blok `unsafe` akan
menjadi pointer valid ke data di dalam *slice*. Ini adalah penggunaan `unsafe`
yang dapat diterima dan tepat.

Perhatikan bahwa kita tidak perlu menandai fungsi `split_at_mut` yang dihasilkan
sebagai `unsafe`, dan kita bisa memanggil fungsi ini dari Rust aman. Kita sudah
membuat *safe abstraction* untuk kode unsafe dengan implementasi fungsi yang
menggunakan kode `unsafe` secara aman, karena fungsi ini hanya membuat pointer
yang valid dari data yang dapat diakses fungsi ini.

Sebaliknya, penggunaan `slice::from_raw_parts_mut` pada Kode 20-7 kemungkinan
besar akan menyebabkan crash ketika *slice* tersebut digunakan. Kode ini
mengambil lokasi memori sembarang dan membuat *slice* sepanjang 10.000 item.

<figure class="listing" id="listing-20-7">


```rust
{{#rustdoc_include ../listings/ch20-advanced-features/listing-20-07/src/main.rs:here}}
```


<figcaption>Kode 20-7: Membuat slice dari lokasi memori sembarang</figcaption>
</figure>

Kita tidak memiliki memori di lokasi sembarang ini, dan tidak ada jaminan bahwa
*slice* yang dibuat kode ini berisi nilai `i32` yang valid. Mencoba menggunakan
`values` seolah-olah itu adalah *slice* yang valid menghasilkan *undefined
behavior*.

#### Menggunakan Fungsi `extern` untuk Memanggil Kode Eksternal

Terkadang kode Rust kamu perlu berinteraksi dengan kode yang ditulis dalam bahasa
lain. Untuk keperluan ini, Rust memiliki kata kunci `extern` yang memudahkan
pembuatan dan penggunaan *Foreign Function Interface (FFI)*, yaitu cara bagi
sebuah bahasa pemrograman untuk mendefinisikan fungsi dan memungkinkan bahasa
pemrograman lain (asing) memanggil fungsi tersebut.

Kode 20-8 menunjukkan cara membuat integrasi dengan fungsi `abs` dari standar
library C. Fungsi yang dideklarasikan di dalam blok `extern` umumnya bersifat
unsafe untuk dipanggil dari kode Rust, sehingga blok `extern` juga harus ditandai
`unsafe`. Alasannya adalah bahasa lain tidak menerapkan aturan dan jaminan Rust,
dan Rust tidak bisa memeriksanya, sehingga tanggung jawab untuk memastikan
keamanan ada pada programmer.

<figure class="listing" id="listing-20-8">
<span class="file-name">Nama file: src/main.rs</span>


```rust
{{#rustdoc_include ../listings/ch20-advanced-features/listing-20-08/src/main.rs}}
```


<figcaption>Kode 20-8: Mendeklarasikan dan memanggil fungsi <code>extern</code> yang didefinisikan di bahasa lain</figcaption>
</figure>

Di dalam blok `unsafe extern "C"`, kita mencantumkan nama dan tanda tangan (*signature*)
fungsi eksternal dari bahasa lain yang ingin kita panggil. Bagian `"C"`
mendefinisikan *application binary interface (ABI)* mana yang digunakan fungsi
eksternal tersebut: ABI menentukan cara memanggil fungsi di tingkat assembly.
ABI `"C"` adalah yang paling umum dan mengikuti ABI dari bahasa pemrograman C.
Informasi tentang semua ABI yang didukung Rust tersedia di [The Rust Reference][ABI].

Setiap item yang dideklarasikan di dalam blok `unsafe extern` secara implisit
bersifat unsafe. Namun, beberapa fungsi FFI *memang* aman untuk dipanggil. Sebagai
contoh, fungsi `abs` dari standar library C tidak memiliki pertimbangan keamanan
memori, dan kita tahu fungsi itu bisa dipanggil dengan `i32` apa pun. Dalam kasus
seperti ini, kita bisa menggunakan kata kunci `safe` untuk menyatakan bahwa fungsi
spesifik ini aman dipanggil meskipun berada di dalam blok `unsafe extern`. Setelah
kita membuat perubahan itu, pemanggilannya tidak lagi memerlukan blok `unsafe`,
seperti yang ditunjukkan pada Kode 20-9.

<figure class="listing" id="listing-20-9">
<span class="file-name">Nama file: src/main.rs</span>


```rust
{{#rustdoc_include ../listings/ch20-advanced-features/listing-20-09/src/main.rs}}
```


<figcaption>Kode 20-9: Menandai secara eksplisit sebuah fungsi sebagai <code>safe</code> di dalam blok <code>unsafe extern</code> dan memanggilnya dengan aman</figcaption>
</figure>

Menandai sebuah fungsi sebagai `safe` tidak otomatis membuatnya aman! Sebaliknya,
itu seperti sebuah janji yang kamu berikan kepada Rust bahwa fungsi tersebut
aman. Tetap menjadi tanggung jawabmu untuk memastikan janji itu ditepati!

#### Memanggil Fungsi Rust dari Bahasa Lain

Kita juga bisa menggunakan `extern` untuk membuat antarmuka yang memungkinkan
bahasa lain memanggil fungsi Rust. Alih-alih membuat satu blok `extern` penuh,
kita menambahkan kata kunci `extern` beserta ABI yang digunakan tepat sebelum
kata kunci `fn` untuk fungsi yang relevan. Kita juga perlu menambahkan anotasi
`#[unsafe(no_mangle)]` untuk memberi tahu kompilator Rust agar tidak melakukan
*mangling* terhadap nama fungsi ini. _Mangling_ adalah ketika kompilator
mengubah nama yang kita berikan pada sebuah fungsi menjadi nama lain yang berisi
informasi lebih banyak untuk digunakan oleh bagian lain dari proses kompilasi,
tetapi kurang mudah dibaca manusia. Setiap kompilator bahasa pemrograman
melakukan *mangling* dengan sedikit berbeda, sehingga agar fungsi Rust bisa
dinamai oleh bahasa lain, kita harus menonaktifkan *name mangling* dari
kompilator Rust. Ini bersifat unsafe karena tanpa *mangling* bawaan bisa terjadi
tabrakan nama antar-*library*, sehingga menjadi tanggung jawab kita untuk
memastikan bahwa nama yang kita pilih aman untuk diekspor tanpa *mangling*.

Dalam contoh berikut, kita membuat fungsi `call_from_c` dapat diakses dari kode C,
setelah dikompilasi menjadi *shared library* dan ditautkan dari C:

```
#[unsafe(no_mangle)]
pub extern "C" fn call_from_c() {
    println!("Just called a Rust function from C!");
}
```

Penggunaan `extern` ini hanya memerlukan `unsafe` pada atribut, bukan pada blok
`extern`.

### Mengakses atau Mengubah Variabel *Static* yang *Mutable*

Dalam buku ini, kita belum membahas variabel global, yang didukung oleh Rust tetapi
bisa menjadi bermasalah dengan aturan kepemilikan Rust. Jika dua *thread* mengakses
variabel global *mutable* yang sama, hal itu bisa menyebabkan *data race*.

Di Rust, variabel global disebut variabel _static_. Kode 20-10 menunjukkan contoh
deklarasi dan penggunaan variabel static dengan *string slice* sebagai nilainya.

<figure class="listing" id="listing-20-10">
<span class="file-name">Nama file: src/main.rs</span>


```rust
{{#rustdoc_include ../listings/ch20-advanced-features/listing-20-10/src/main.rs}}
```


<figcaption>Kode 20-10: Mendefinisikan dan menggunakan variabel static yang <em>immutable</em></figcaption>
</figure>

Variabel static mirip dengan konstanta, yang sudah kita bahas di bagian
["Declaring Constants"][constants]<!-- ignore --> di Bab 3. Berdasarkan konvensi,
nama variabel static ditulis dalam `SCREAMING_SNAKE_CASE`. Variabel static hanya
bisa menyimpan referensi dengan *lifetime* `'static`, yang berarti kompilator Rust
dapat menentukan *lifetime*-nya sendiri dan kita tidak wajib menuliskannya secara
eksplisit. Mengakses variabel static yang *immutable* bersifat aman.

Perbedaan halus antara konstanta dan variabel static *immutable* adalah nilai dalam
variabel static memiliki alamat tetap di dalam memori. Menggunakan nilainya selalu
mengakses data yang sama. Konstanta, di sisi lain, boleh menduplikasi datanya setiap
kali digunakan. Perbedaan lainnya adalah variabel static bisa bersifat *mutable*.
Mengakses dan mengubah variabel static yang *mutable* bersifat _unsafe_. Kode 20-11
menunjukkan cara mendeklarasikan, mengakses, dan mengubah variabel static *mutable*
bernama `COUNTER`.

<figure class="listing" id="listing-20-11">
<span class="file-name">Nama file: src/main.rs</span>


```rust
{{#rustdoc_include ../listings/ch20-advanced-features/listing-20-11/src/main.rs}}
```


<figcaption>Kode 20-11: Membaca atau menulis variabel static yang <em>mutable</em> bersifat unsafe.</figcaption>
</figure>

Seperti variabel biasa, kita menentukan *mutability* dengan kata kunci `mut`. Setiap
kode yang membaca atau menulis `COUNTER` harus berada di dalam blok `unsafe`.
Kode di Kode 20-11 terkompilasi dan mencetak `COUNTER: 3` seperti yang kita
harapkan karena berjalan dalam satu *thread*. Jika beberapa *thread* mengakses
`COUNTER`, kemungkinan besar akan terjadi *data race*, sehingga hal itu menjadi
*undefined behavior*. Oleh karena itu, kita perlu menandai seluruh fungsi sebagai
`unsafe` dan mendokumentasikan batasan keamanannya agar siapa pun yang memanggil
fungsi tersebut tahu apa yang boleh dan tidak boleh mereka lakukan dengan aman.

Setiap kali kita menulis fungsi unsafe, adalah kebiasaan (*idiomatic*) untuk
menulis komentar yang diawali dengan `SAFETY` dan menjelaskan apa yang harus
dilakukan pemanggil agar dapat memanggil fungsi tersebut dengan aman. Demikian
pula, setiap kali kita melakukan operasi unsafe, adalah kebiasaan untuk menulis
komentar yang diawali dengan `SAFETY` guna menjelaskan bagaimana aturan keamanan
tersebut dipenuhi.

Selain itu, kompilator secara default akan menolak setiap upaya membuat referensi
ke variabel static *mutable* melalui *lint* kompilator. Kamu harus secara eksplisit
menonaktifkan perlindungan *lint* tersebut dengan menambahkan anotasi
`#[allow(static_mut_refs)]`, atau mengakses variabel static *mutable* melalui
*raw pointer* yang dibuat dengan salah satu operator raw borrow. Ini juga mencakup
kasus ketika referensi dibuat secara tidak terlihat, seperti ketika digunakan dalam
`println!` pada contoh kode ini. Mewajibkan referensi ke variabel static *mutable*
dibuat melalui *raw pointer* membantu membuat persyaratan keamanan untuk
menggunakannya menjadi lebih jelas.

Dengan data *mutable* yang dapat diakses secara global, sulit untuk memastikan
tidak ada *data race*, itulah sebabnya Rust menganggap variabel static *mutable*
sebagai unsafe. Jika memungkinkan, lebih baik menggunakan teknik konkurensi dan
*smart pointer* yang aman untuk *thread* yang sudah kita bahas di Bab 16, sehingga
kompilator memeriksa bahwa akses data dari berbagai *thread* dilakukan dengan aman.

### Mengimplementasikan *Trait* Unsafe

Kita bisa menggunakan `unsafe` untuk mengimplementasikan *trait* unsafe. Sebuah
*trait* bersifat unsafe ketika setidaknya salah satu *method*-nya memiliki
invarian yang tidak bisa diverifikasi oleh kompilator. Kita mendeklarasikan
sebuah *trait* sebagai `unsafe` dengan menambahkan kata kunci `unsafe` sebelum
`trait`, dan menandai implementasi *trait* tersebut sebagai `unsafe` juga, seperti
yang ditunjukkan pada Kode 20-12.

<figure class="listing" id="listing-20-12">


```rust
{{#rustdoc_include ../listings/ch20-advanced-features/listing-20-12/src/main.rs:here}}
```


<figcaption>Kode 20-12: Mendefinisikan dan mengimplementasikan trait unsafe</figcaption>
</figure>

Dengan menggunakan `unsafe impl`, kita berjanji bahwa kita akan memenuhi invarian
yang tidak bisa diverifikasi oleh kompilator.

Sebagai contoh, ingat *marker trait* `Send` dan `Sync` yang sudah kita bahas di
bagian ["Extensible Concurrency with `Send` and `Sync`"][send-and-sync]<!-- ignore -->
di Bab 16: Kompilator mengimplementasikan trait ini secara otomatis jika tipe kita
seluruhnya tersusun dari tipe lain yang mengimplementasikan `Send` dan `Sync`. Jika
kita membuat tipe yang berisi tipe yang tidak mengimplementasikan `Send` atau
`Sync`, seperti *raw pointer*, dan kita ingin menandai tipe tersebut sebagai `Send`
atau `Sync`, kita harus menggunakan `unsafe`. Rust tidak bisa memverifikasi bahwa
tipe kita memenuhi jaminan bahwa ia aman untuk dikirim antar-*thread* atau diakses
dari banyak *thread*; oleh karena itu, kita perlu melakukan pemeriksaan tersebut
secara manual dan menyatakannya dengan `unsafe`.

### Mengakses Field dari Sebuah *Union*

Tindakan terakhir yang hanya berfungsi dengan `unsafe` adalah mengakses field dari
sebuah *union*. *Union* mirip dengan `struct`, tetapi hanya satu field yang
dideklarasikan yang digunakan pada satu waktu dalam instans tertentu. *Union*
terutama digunakan untuk berinteraksi dengan *union* dalam kode C. Mengakses field
*union* bersifat unsafe karena Rust tidak bisa menjamin tipe data yang sedang
disimpan dalam instans *union*. Kamu bisa mempelajari lebih lanjut tentang *union*
di [The Rust Reference][unions].

### Menggunakan Miri untuk Memeriksa Kode Unsafe

Ketika menulis kode unsafe, kamu mungkin ingin memeriksa bahwa apa yang sudah
kamu tulis benar-benar aman dan benar. Salah satu cara terbaik untuk melakukannya
adalah dengan menggunakan Miri, sebuah alat resmi Rust untuk mendeteksi
*undefined behavior*. Jika *borrow checker* adalah alat *statis* yang bekerja
pada saat kompilasi, Miri adalah alat *dinamis* yang bekerja pada saat *runtime*.
Miri memeriksa kode kamu dengan menjalankan program atau *test suite*-nya, dan
mendeteksi ketika kamu melanggar aturan yang dipahaminya tentang bagaimana Rust
seharusnya bekerja.

Menggunakan Miri membutuhkan build *nightly* dari Rust (yang kita bahas lebih
lanjut di [Lampiran G: Bagaimana Rust Dibuat dan "Nightly Rust"][nightly]<!-- ignore -->).
Kamu bisa memasang Rust *nightly* sekaligus alat Miri dengan mengetik `rustup
+nightly component add miri`. Ini tidak mengubah versi Rust yang digunakan
proyekmu; ia hanya menambahkan alat tersebut ke sistemmu sehingga kamu bisa
menggunakannya ketika diperlukan. Kamu bisa menjalankan Miri pada sebuah proyek
dengan mengetik `cargo +nightly miri run` atau `cargo +nightly miri test`.

Sebagai contoh betapa membantunya alat ini, perhatikan apa yang terjadi ketika
kita menjalankannya terhadap Kode 20-7.

```console
{{#include ../listings/ch20-advanced-features/listing-20-07/output.txt}}
```

Miri dengan tepat memperingatkan bahwa kita melakukan *cast* dari integer ke
pointer, yang mungkin menjadi masalah, tetapi Miri tidak bisa memastikan apakah
memang ada masalah karena ia tidak tahu dari mana pointer tersebut berasal. Lalu,
Miri mengembalikan error di tempat Kode 20-7 memiliki *undefined behavior* karena
kita memiliki *dangling pointer*. Berkat Miri, kita sekarang tahu ada risiko
*undefined behavior*, dan kita bisa memikirkan cara membuat kode tersebut aman. Dalam
beberapa kasus, Miri bahkan bisa memberikan rekomendasi tentang cara memperbaiki
error.

Miri tidak menangkap semua kesalahan yang mungkin kamu buat ketika menulis kode
unsafe. Miri adalah alat *dynamic analysis*, sehingga ia hanya menangkap masalah
pada kode yang benar-benar dijalankan. Artinya, kamu perlu menggunakannya bersama
teknik pengujian yang baik untuk meningkatkan keyakinanmu terhadap kode unsafe yang
sudah kamu tulis. Miri juga tidak mencakup setiap kemungkinan cara kode kamu bisa
tidak sahih (*unsound*).

Dengan kata lain: Jika Miri _memang_ menangkap masalah, kamu tahu ada bug, tetapi
jika Miri _tidak_ menangkap bug, itu tidak berarti tidak ada masalah. Meski
begitu, ia bisa menangkap banyak hal. Cobalah jalankan pada contoh-contoh kode
unsafe lainnya di bab ini dan lihat apa katanya!

Kamu bisa mempelajari lebih lanjut tentang Miri di [repositori GitHub-nya][miri].

<!-- Old headings. Do not remove or links may break. -->

<a id="when-to-use-unsafe-code"></a>

### Menggunakan Kode Unsafe dengan Benar

Menggunakan `unsafe` untuk memakai salah satu dari lima superpower yang baru saja
dibahas bukanlah hal yang salah atau bahkan dicela, tetapi lebih sulit untuk
membuat kode `unsafe` menjadi benar karena kompilator tidak bisa membantu menjaga
keamanan memori. Ketika kamu punya alasan untuk menggunakan kode `unsafe`, kamu
boleh melakukannya, dan keberadaan anotasi `unsafe` yang eksplisit membuat lebih
mudah untuk melacak sumber masalah ketika masalah itu terjadi. Setiap kali kamu
menulis kode unsafe, kamu bisa menggunakan Miri untuk membantumu lebih yakin bahwa
kode yang sudah kamu tulis mematuhi aturan Rust.

Untuk pembahasan yang jauh lebih mendalam tentang cara bekerja secara efektif
dengan unsafe Rust, bacalah panduan resmi Rust untuk `unsafe`, yaitu
[The Rustonomicon][nomicon].

[dangling-references]: ch04-02-references-and-borrowing.html#dangling-references
[ABI]: ../reference/items/external-blocks.html#abi
[constants]: ch03-01-variables-and-mutability.html#declaring-constants
[send-and-sync]: ch16-04-extensible-concurrency-sync-and-send.html
[the-slice-type]: ch04-03-slices.html#the-slice-type
[unions]: ../reference/items/unions.html
[miri]: https://github.com/rust-lang/miri
[editions]: appendix-05-editions.html
[nightly]: appendix-07-nightly-rust.html
[nomicon]: https://doc.rust-lang.org/nomicon/
