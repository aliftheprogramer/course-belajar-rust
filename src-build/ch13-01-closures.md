<!-- Old headings. Do not remove or links may break. -->

<a id="closures-anonymous-functions-that-can-capture-their-environment"></a>
<a id="closures-anonymous-functions-that-capture-their-environment"></a>

## Closure

Closure di Rust adalah fungsi anonim yang bisa kamu simpan di dalam variabel atau teruskan sebagai argumen ke fungsi lain. Kamu bisa membuat closure di satu tempat, lalu memanggilnya di tempat lain untuk dievaluasi dalam konteks yang berbeda. Tidak seperti fungsi, closure bisa menangkap nilai dari scope tempat ia didefinisikan. Kita akan mendemonstrasikan bagaimana fitur-fitur closure ini memungkinkan penggunaan ulang kode dan kustomisasi perilaku.

<!-- Old headings. Do not remove or links may break. -->

<a id="creating-an-abstraction-of-behavior-with-closures"></a>
<a id="refactoring-using-functions"></a>
<a id="refactoring-with-closures-to-store-code"></a>
<a id="capturing-the-environment-with-closures"></a>

### Menangkap Lingkungan (*Environment*)

Pertama, kita akan memeriksa bagaimana closure bisa digunakan untuk menangkap nilai dari lingkungan (*environment*) tempat ia didefinisikan untuk digunakan nanti. Berikut skenarionya: setiap beberapa waktu, perusahaan kaos kita memberikan kaos edisi terbatas yang eksklusif kepada seseorang di daftar email kita sebagai promosi. Orang-orang di daftar email boleh menambahkan warna favorit mereka ke profil. Jika orang yang terpilih untuk mendapat kaos gratis memiliki warna favorit yang diatur, mereka akan mendapatkan kaos dengan warna itu. Jika orang tersebut belum menentukan warna favorit, mereka akan mendapatkan warna apa pun yang saat ini paling banyak stoknya di perusahaan.

Ada banyak cara untuk mengimplementasikan ini. Untuk contoh ini, kita akan menggunakan sebuah enum bernama `ShirtColor` yang memiliki varian `Red` dan `Blue` (membatasi jumlah warna yang tersedia agar sederhana). Kita merepresentasikan inventaris perusahaan dengan struct `Inventory` yang memiliki field bernama `shirts`, yang berisi `Vec<ShirtColor>` yang mewakili warna kaos yang saat ini tersedia. Method `giveaway` yang didefinisikan pada `Inventory` menerima preferensi warna kaos opsional dari pemenang kaos gratis, dan mengembalikan warna kaos yang akan didapatkan orang tersebut. Pengaturan ini ditunjukkan di Kode 13-1.

<figure class="listing" id="listing-13-1">
<span class="file-name">Nama file: src/main.rs</span>


```rust,noplayground
{{#rustdoc_include ../listings/ch13-functional-features/listing-13-01/src/main.rs}}
```


<figcaption>Kode 13-1: Situasi pembagian kaos perusahaan</figcaption>
</figure>

`store` yang didefinisikan di `main` memiliki dua kaos biru dan satu kaos merah yang tersisa untuk dibagikan dalam promosi edisi terbatas ini. Kita memanggil method `giveaway` untuk seorang pengguna yang memiliki preferensi kaos merah, dan untuk pengguna yang tidak memiliki preferensi apa pun.

Sekali lagi, kode ini bisa diimplementasikan dengan banyak cara. Di sini, untuk fokus pada closure, kita tetap menggunakan konsep yang sudah kamu pelajari, kecuali pada body method `giveaway` yang menggunakan closure. Di dalam method `giveaway`, kita menerima preferensi pengguna sebagai parameter bertipe `Option<ShirtColor>` dan memanggil method `unwrap_or_else` pada `user_preference`. [Method `unwrap_or_else` pada `Option<T>`][unwrap-or-else]<!-- ignore --> didefinisikan oleh pustaka standar. Method ini menerima satu argumen: sebuah closure tanpa argumen yang mengembalikan nilai `T` (tipe yang sama dengan yang disimpan di varian `Some` dari `Option<T>`, dalam kasus ini `ShirtColor`). Jika `Option<T>` berupa varian `Some`, `unwrap_or_else` mengembalikan nilai dari dalam `Some`. Jika `Option<T>` berupa varian `None`, `unwrap_or_else` memanggil closure dan mengembalikan nilai yang dikembalikan oleh closure tersebut.

Kita menentukan ekspresi closure `|| self.most_stocked()` sebagai argumen untuk `unwrap_or_else`. Ini adalah closure yang tidak menerima parameter sama sekali (jika closure memiliki parameter, parameter itu akan muncul di antara dua pipa vertikal). Body closure memanggil `self.most_stocked()`. Kita mendefinisikan closure di sini, dan implementasi `unwrap_or_else` akan mengevaluasi closure tersebut nanti jika hasilnya dibutuhkan.

Menjalankan kode ini akan mencetak hasil berikut:

```console
{{#include ../listings/ch13-functional-features/listing-13-01/output.txt}}
```

Salah satu aspek yang menarik di sini adalah kita meneruskan sebuah closure yang memanggil `self.most_stocked()` pada instance `Inventory` saat ini. Pustaka standar tidak perlu tahu apa pun tentang tipe `Inventory` atau `ShirtColor` yang kita definisikan, ataupun logika yang ingin kita gunakan dalam skenario ini. Closure menangkap referensi yang tidak bisa diubah (*immutable*) ke instance `Inventory` `self` dan meneruskannya bersama kode yang kita tentukan ke method `unwrap_or_else`. Fungsi, di sisi lain, tidak bisa menangkap lingkungannya dengan cara seperti ini.

<!-- Old headings. Do not remove or links may break. -->

<a id="closure-type-inference-and-annotation"></a>

### Inferensi dan Anotasi Tipe Closure

Ada perbedaan lain antara fungsi dan closure. Closure biasanya tidak mengharuskanmu menulis anotasi tipe untuk parameter atau nilai kembalian seperti pada fungsi `fn`. Anotasi tipe wajib untuk fungsi karena tipe-tipenya merupakan bagian dari antarmuka eksplisit yang diekspos kepada pengguna. Mendefinisikan antarmuka ini secara kaku penting untuk memastikan bahwa semua orang sepakat tentang tipe nilai apa yang digunakan dan dikembalikan oleh sebuah fungsi. Closure, di sisi lain, tidak digunakan dalam antarmuka yang diekspos seperti ini: mereka disimpan di dalam variabel, dan digunakan tanpa diberi nama serta tanpa diekspos kepada pengguna library kita.

Closure biasanya pendek dan hanya relevan dalam konteks yang sempit, bukan dalam skenario sembarang. Dalam konteks terbatas tersebut, kompilator bisa menginferensi tipe parameter dan tipe kembalian, mirip dengan cara ia menginferensi tipe sebagian besar variabel (ada beberapa kasus langka ketika kompilator juga memerlukan anotasi tipe pada closure).

Seperti pada variabel, kita bisa menambahkan anotasi tipe jika ingin menambah kejelasan dan eksplisitas, dengan konsekuensi kode menjadi lebih panjang daripada yang sebenarnya diperlukan. Menambahkan anotasi tipe pada closure akan terlihat seperti definisi yang ditunjukkan di Kode 13-2. Dalam contoh ini, kita mendefinisikan sebuah closure dan menyimpannya di dalam variabel, alih-alih mendefinisikan closure di tempat kita meneruskannya sebagai argumen, seperti yang kita lakukan di Kode 13-1.

<figure class="listing" id="listing-13-2">
<span class="file-name">Nama file: src/main.rs</span>


```rust
{{#rustdoc_include ../listings/ch13-functional-features/listing-13-02/src/main.rs:here}}
```


<figcaption>Kode 13-2: Menambahkan anotasi tipe opsional untuk tipe parameter dan nilai kembalian di closure</figcaption>
</figure>

Dengan anotasi tipe, sintaks closure menjadi lebih mirip dengan sintaks fungsi. Di sini, kita mendefinisikan sebuah fungsi yang menambahkan 1 ke parameter-nya dan sebuah closure yang memiliki perilaku yang sama, untuk perbandingan. Kita telah menambahkan beberapa spasi agar bagian-bagian yang relevan sejajar. Ini menggambarkan bahwa sintaks closure mirip dengan sintaks fungsi, kecuali penggunaan pipa dan banyaknya sintaks yang bersifat opsional:

```rust,ignore
fn  add_one_v1   (x: u32) -> u32 { x + 1 }
let add_one_v2 = |x: u32| -> u32 { x + 1 };
let add_one_v3 = |x|             { x + 1 };
let add_one_v4 = |x|               x + 1  ;
```

Baris pertama menunjukkan definisi fungsi dan baris kedua menunjukkan definisi closure yang dianotasi sepenuhnya. Di baris ketiga, kita menghapus anotasi tipe dari definisi closure. Di baris keempat, kita menghapus kurung kurawal, yang bersifat opsional karena body closure hanya berisi satu ekspresi. Semua ini adalah definisi yang valid dan akan menghasilkan perilaku yang sama ketika dipanggil. Baris `add_one_v3` dan `add_one_v4` memerlukan closure untuk dievaluasi agar bisa dikompilasi, karena tipenya akan diinferensi dari penggunaannya. Ini mirip dengan `let v = Vec::new();` yang memerlukan anotasi tipe atau nilai dari suatu tipe yang dimasukkan ke dalam `Vec` agar Rust bisa menginferensi tipenya.

Untuk definisi closure, kompilator akan menginferensi satu tipe konkret untuk setiap parameternya dan untuk nilai kembaliannya. Misalnya, Kode 13-3 menunjukkan definisi closure pendek yang hanya mengembalikan nilai yang diterimanya sebagai parameter. Closure ini tidak terlalu berguna selain untuk tujuan contoh ini. Perhatikan bahwa kita tidak menambahkan anotasi tipe apa pun pada definisinya. Karena tidak ada anotasi tipe, kita bisa memanggil closure dengan tipe apa pun, yang kita lakukan di sini dengan `String` pada pemanggilan pertama. Jika kemudian kita mencoba memanggil `example_closure` dengan integer, kita akan mendapatkan error.

<figure class="listing" id="listing-13-3">
<span class="file-name">Nama file: src/main.rs</span>


```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch13-functional-features/listing-13-03/src/main.rs:here}}
```


<figcaption>Kode 13-3: Mencoba memanggil closure yang tipenya diinferensi dengan dua tipe berbeda</figcaption>
</figure>

Kompilator memberi kita error ini:

```console
{{#include ../listings/ch13-functional-features/listing-13-03/output.txt}}
```

Saat pertama kali kita memanggil `example_closure` dengan nilai `String`, kompilator menginferensi tipe `x` dan tipe kembalian closure sebagai `String`. Tipe-tipe tersebut kemudian terkunci pada closure di `example_closure`, dan kita akan mendapatkan error tipe jika selanjutnya mencoba menggunakan tipe yang berbeda dengan closure yang sama.

### Menangkap Referensi atau Memindahkan Kepemilikan

Closure dapat menangkap nilai dari lingkungannya dengan tiga cara, yang secara langsung sesuai dengan tiga cara sebuah fungsi dapat menerima parameter: meminjam secara *immutable*, meminjam secara *mutable*, dan mengambil kepemilikan. Closure akan memutuskan salah satu dari cara ini berdasarkan apa yang dilakukan body fungsinya terhadap nilai yang ditangkap.

Di Kode 13-4, kita mendefinisikan sebuah closure yang menangkap referensi *immutable* ke vector bernama `list` karena ia hanya membutuhkan referensi *immutable* untuk mencetak nilainya.

<figure class="listing" id="listing-13-4">
<span class="file-name">Nama file: src/main.rs</span>


```rust
{{#rustdoc_include ../listings/ch13-functional-features/listing-13-04/src/main.rs}}
```


<figcaption>Kode 13-4: Mendefinisikan dan memanggil closure yang menangkap referensi <em>immutable</em></figcaption>
</figure>

Contoh ini juga mengilustrasikan bahwa sebuah variabel bisa diikat (*bind*) ke definisi closure, dan kita bisa memanggil closure nanti dengan menggunakan nama variabel diikuti tanda kurung, seolah-olah nama variabel itu adalah nama fungsi.

Karena kita bisa memiliki beberapa referensi *immutable* ke `list` secara bersamaan, `list` tetap bisa diakses dari kode sebelum definisi closure, setelah definisi closure tetapi sebelum closure dipanggil, dan setelah closure dipanggil. Kode ini dikompilasi, dijalankan, dan mencetak:

```console
{{#include ../listings/ch13-functional-features/listing-13-04/output.txt}}
```

Selanjutnya, di Kode 13-5, kita mengubah body closure sehingga ia menambahkan elemen ke vector `list`. Sekarang closure menangkap referensi *mutable*.

<figure class="listing" id="listing-13-5">
<span class="file-name">Nama file: src/main.rs</span>


```rust
{{#rustdoc_include ../listings/ch13-functional-features/listing-13-05/src/main.rs}}
```


<figcaption>Kode 13-5: Mendefinisikan dan memanggil closure yang menangkap referensi <em>mutable</em></figcaption>
</figure>

Kode ini dikompilasi, dijalankan, dan mencetak:

```console
{{#include ../listings/ch13-functional-features/listing-13-05/output.txt}}
```

Perhatikan bahwa tidak ada lagi `println!` di antara definisi dan pemanggilan closure `borrows_mutably`: ketika `borrows_mutably` didefinisikan, ia menangkap referensi *mutable* ke `list`. Kita tidak menggunakan closure lagi setelah closure dipanggil, sehingga peminjaman *mutable* berakhir. Di antara definisi closure dan pemanggilan closure, peminjaman *immutable* untuk mencetak tidak diizinkan, karena tidak ada peminjaman lain yang diizinkan ketika ada peminjaman *mutable*. Cobalah tambahkan `println!` di sana untuk melihat pesan error apa yang kamu dapatkan!

Jika kamu ingin memaksa closure untuk mengambil kepemilikan atas nilai-nilai yang dipakainya dari lingkungan, meskipun body closure sebenarnya tidak memerlukan kepemilikan, kamu bisa menggunakan kata kunci `move` sebelum daftar parameter.

Teknik ini sebagian besar berguna saat meneruskan closure ke *thread* baru untuk memindahkan data sehingga dimiliki oleh thread baru. Kita akan membahas thread dan alasan mengapa kamu ingin menggunakannya secara mendetail di Bab 16 ketika kita membahas konkurensi, tetapi untuk sekarang, mari kita secara singkat mengeksplorasi membuat thread baru menggunakan closure yang membutuhkan kata kunci `move`. Kode 13-6 menunjukkan Kode 13-4 yang dimodifikasi agar mencetak vector di thread baru, bukan di thread utama.

<figure class="listing" id="listing-13-6">
<span class="file-name">Nama file: src/main.rs</span>


```rust
{{#rustdoc_include ../listings/ch13-functional-features/listing-13-06/src/main.rs}}
```


<figcaption>Kode 13-6: Menggunakan <code>move</code> untuk memaksa closure bagi thread mengambil kepemilikan atas <code>list</code></figcaption>
</figure>

Kita membuat thread baru, dengan memberikan thread tersebut sebuah closure untuk dijalankan sebagai argumen. Body closure mencetak daftar tersebut. Di Kode 13-4, closure hanya menangkap `list` menggunakan referensi *immutable* karena itulah akses paling minimal ke `list` yang dibutuhkan untuk mencetaknya. Dalam contoh ini, meskipun body closure masih hanya membutuhkan referensi *immutable*, kita perlu menentukan bahwa `list` harus dipindahkan ke dalam closure dengan menaruh kata kunci `move` di awal definisi closure. Jika thread utama melakukan lebih banyak operasi sebelum memanggil `join` pada thread baru, thread baru mungkin selesai sebelum sisa thread utama selesai, atau thread utama mungkin selesai lebih dulu. Jika thread utama tetap memiliki kepemilikan atas `list` tetapi berakhir sebelum thread baru dan melepaskan (*drop*) `list`, referensi *immutable* di dalam thread akan menjadi tidak valid. Oleh karena itu, kompilator mewajibkan `list` dipindahkan ke dalam closure yang diberikan kepada thread baru agar referensinya tetap valid. Cobalah hapus kata kunci `move` atau gunakan `list` di thread utama setelah closure didefinisikan untuk melihat error kompilator apa yang kamu dapatkan!

<!-- Old headings. Do not remove or links may break. -->

<a id="storing-closures-using-generic-parameters-and-the-fn-traits"></a>
<a id="limitations-of-the-cacher-implementation"></a>
<a id="moving-captured-values-out-of-the-closure-and-the-fn-traits"></a>
<a id="moving-captured-values-out-of-closures-and-the-fn-traits"></a>

### Memindahkan Nilai yang Ditangkap Keluar dari Closure

Setelah sebuah closure menangkap referensi atau kepemilikan atas sebuah nilai dari lingkungan tempat closure didefinisikan (sehingga memengaruhi apa, jika ada, yang dipindahkan *ke dalam* closure), kode di dalam body closure menentukan apa yang terjadi pada referensi atau nilai tersebut ketika closure dievaluasi nanti (sehingga memengaruhi apa, jika ada, yang dipindahkan *keluar dari* closure).

Body closure dapat melakukan salah satu hal berikut: memindahkan nilai yang ditangkap keluar dari closure, memodifikasi nilai yang ditangkap, tidak memindahkan maupun memodifikasi nilai, atau tidak menangkap apa pun dari lingkungan sejak awal.

Cara closure menangkap dan menangani nilai dari lingkungan memengaruhi trait mana yang diimplementasikan closure tersebut, dan trait adalah cara fungsi serta struct dapat menentukan jenis closure apa yang bisa mereka gunakan. Closure akan secara otomatis mengimplementasikan satu, dua, atau ketiga trait `Fn` ini secara bertumpuk (*additive*), tergantung pada bagaimana body closure menangani nilai-nilai tersebut:

* `FnOnce` berlaku untuk closure yang bisa dipanggil sekali. Semua closure mengimplementasikan setidaknya trait ini karena semua closure bisa dipanggil. Closure yang memindahkan nilai yang ditangkap keluar dari body-nya hanya akan mengimplementasikan `FnOnce` dan tidak ada trait `Fn` lainnya, karena closure tersebut hanya bisa dipanggil sekali.
* `FnMut` berlaku untuk closure yang tidak memindahkan nilai yang ditangkap keluar dari body-nya, tetapi mungkin memodifikasi nilai yang ditangkap. Closure ini bisa dipanggil lebih dari sekali.
* `Fn` berlaku untuk closure yang tidak memindahkan nilai yang ditangkap keluar dari body-nya dan tidak memodifikasi nilai yang ditangkap, serta closure yang tidak menangkap apa pun dari lingkungannya. Closure ini bisa dipanggil lebih dari sekali tanpa memodifikasi lingkungannya, yang penting dalam kasus seperti memanggil closure secara bersamaan (*concurrent*) beberapa kali.

Mari kita lihat definisi method `unwrap_or_else` pada `Option<T>` yang kita gunakan di Kode 13-1:

```rust,ignore
impl<T> Option<T> {
    pub fn unwrap_or_else<F>(self, f: F) -> T
    where
        F: FnOnce() -> T
    {
        match self {
            Some(x) => x,
            None => f(),
        }
    }
}
```

Ingat bahwa `T` adalah tipe generik yang merepresentasikan tipe nilai di dalam varian `Some` dari `Option`. Tipe `T` tersebut juga merupakan tipe kembalian dari fungsi `unwrap_or_else`: kode yang memanggil `unwrap_or_else` pada `Option<String>`, misalnya, akan mendapatkan `String`.

Selanjutnya, perhatikan bahwa fungsi `unwrap_or_else` memiliki parameter tipe generik tambahan `F`. Tipe `F` adalah tipe dari parameter bernama `f`, yaitu closure yang kita berikan saat memanggil `unwrap_or_else`.

Trait bound yang ditentukan pada tipe generik `F` adalah `FnOnce() -> T`, yang berarti `F` harus bisa dipanggil sekali, tidak menerima argumen, dan mengembalikan `T`. Menggunakan `FnOnce` dalam trait bound mengekspresikan batasan bahwa `unwrap_or_else` tidak akan memanggil `f` lebih dari sekali. Di dalam body `unwrap_or_else`, kita bisa melihat bahwa jika `Option` berupa `Some`, `f` tidak akan dipanggil. Jika `Option` berupa `None`, `f` akan dipanggil sekali. Karena semua closure mengimplementasikan `FnOnce`, `unwrap_or_else` menerima ketiga jenis closure dan fleksibel sebisa mungkin.

> Catatan: Jika apa yang ingin kita lakukan tidak memerlukan penangkapan nilai dari lingkungan, kita bisa menggunakan nama fungsi alih-alih closure di tempat kita membutuhkan sesuatu yang mengimplementasikan salah satu trait `Fn`. Misalnya, pada nilai `Option<Vec<T>>`, kita bisa memanggil `unwrap_or_else(Vec::new)` untuk mendapatkan vector kosong baru jika nilainya `None`. Kompilator secara otomatis mengimplementasikan trait `Fn` mana pun yang berlaku untuk definisi fungsi.

Sekarang mari kita lihat method pustaka standar `sort_by_key`, yang didefinisikan pada slice, untuk melihat bagaimana perbedaannya dengan `unwrap_or_else` dan mengapa `sort_by_key` menggunakan `FnMut` alih-alih `FnOnce` untuk trait bound-nya. Closure menerima satu argumen berupa referensi ke item saat ini dalam slice yang sedang diproses, dan mengembalikan nilai bertipe `K` yang dapat diurutkan. Fungsi ini berguna ketika kamu ingin mengurutkan slice berdasarkan atribut tertentu dari setiap item. Di Kode 13-7, kita memiliki daftar instance `Rectangle`, dan kita menggunakan `sort_by_key` untuk mengurutkannya berdasarkan atribut `width` dari yang terkecil ke yang terbesar.

<figure class="listing" id="listing-13-7">
<span class="file-name">Nama file: src/main.rs</span>


```rust
{{#rustdoc_include ../listings/ch13-functional-features/listing-13-07/src/main.rs}}
```


<figcaption>Kode 13-7: Menggunakan <code>sort_by_key</code> untuk mengurutkan persegi panjang berdasarkan lebar</figcaption>
</figure>

Kode ini mencetak:

```console
{{#include ../listings/ch13-functional-features/listing-13-07/output.txt}}
```

Alasan `sort_by_key` didefinisikan untuk menerima closure `FnMut` adalah karena ia memanggil closure beberapa kali: sekali untuk setiap item dalam slice. Closure `|r| r.width` tidak menangkap, memodifikasi, atau memindahkan apa pun dari lingkungannya, sehingga memenuhi persyaratan trait bound.

Sebagai kontras, Kode 13-8 menunjukkan contoh closure yang hanya mengimplementasikan trait `FnOnce`, karena ia memindahkan sebuah nilai keluar dari lingkungan. Kompilator tidak akan membiarkan kita menggunakan closure ini dengan `sort_by_key`.

<figure class="listing" id="listing-13-8">
<span class="file-name">Nama file: src/main.rs</span>


```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch13-functional-features/listing-13-08/src/main.rs}}
```


<figcaption>Kode 13-8: Mencoba menggunakan closure <code>FnOnce</code> dengan <code>sort_by_key</code></figcaption>
</figure>

Ini adalah cara yang dibuat-buat dan berbelit-belit (dan memang tidak berfungsi) untuk mencoba menghitung berapa kali `sort_by_key` memanggil closure saat mengurutkan `list`. Kode ini mencoba melakukan penghitungan tersebut dengan memasukkan `value`, yaitu sebuah `String` dari lingkungan closure, ke dalam vector `sort_operations`. Closure menangkap `value` lalu memindahkan `value` keluar dari closure dengan mentransfer kepemilikan `value` ke vector `sort_operations`. Closure ini hanya bisa dipanggil sekali; mencoba memanggilnya untuk kedua kalinya tidak akan berhasil, karena `value` tidak lagi berada di lingkungan untuk dimasukkan kembali ke `sort_operations`! Oleh karena itu, closure ini hanya mengimplementasikan `FnOnce`. Ketika kita mencoba mengompilasi kode ini, kita mendapatkan error berikut yang menyatakan bahwa `value` tidak bisa dipindahkan keluar dari closure karena closure harus mengimplementasikan `FnMut`:

```console
{{#include ../listings/ch13-functional-features/listing-13-08/output.txt}}
```

Error tersebut menunjuk ke baris di body closure yang memindahkan `value` keluar dari lingkungan. Untuk memperbaikinya, kita perlu mengubah body closure sehingga tidak memindahkan nilai keluar dari lingkungan. Menyimpan penghitung di lingkungan dan menaikkan nilainya di body closure adalah cara yang lebih langsung untuk menghitung berapa kali closure dipanggil. Closure di Kode 13-9 bekerja dengan `sort_by_key` karena hanya menangkap referensi *mutable* ke penghitung `num_sort_operations` dan karena itu bisa dipanggil lebih dari sekali.

<figure class="listing" id="listing-13-9">
<span class="file-name">Nama file: src/main.rs</span>


```rust
{{#rustdoc_include ../listings/ch13-functional-features/listing-13-09/src/main.rs}}
```


<figcaption>Kode 13-9: Menggunakan closure <code>FnMut</code> dengan <code>sort_by_key</code> diperbolehkan.</figcaption>
</figure>

Trait `Fn` penting ketika mendefinisikan atau menggunakan fungsi atau tipe yang memanfaatkan closure. Di bagian berikutnya, kita akan membahas iterator. Banyak method iterator menerima argumen closure, jadi ingatlah detail closure ini saat kita melanjutkan!

[unwrap-or-else]: ../std/option/enum.Option.html#method.unwrap_or_else
