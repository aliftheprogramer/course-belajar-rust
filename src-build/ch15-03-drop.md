## Menjalankan Kode saat Pembersihan dengan Trait `Drop`

Trait kedua yang penting bagi pola smart pointer adalah `Drop`, yang memungkinkanmu menyesuaikan apa yang terjadi ketika sebuah nilai akan keluar dari scope. Kamu dapat menyediakan implementasi trait `Drop` pada tipe apa pun, dan kode tersebut dapat digunakan untuk melepaskan resource seperti file atau koneksi jaringan.

Kita memperkenalkan `Drop` dalam konteks smart pointer karena fungsionalitas trait `Drop` hampir selalu digunakan ketika mengimplementasikan smart pointer. Misalnya, ketika sebuah `Box<T>` di-*drop*, ia akan membebaskan ruang di heap yang ditunjuk oleh box tersebut.

Di beberapa bahasa, untuk beberapa tipe, programmer harus memanggil kode untuk membebaskan memori atau resource setiap kali mereka selesai menggunakan instance dari tipe tersebut. Contohnya termasuk file handle, socket, dan lock. Jika programmer lupa, sistem bisa menjadi kelebihan beban dan crash. Di Rust, kamu dapat menentukan bahwa potongan kode tertentu dijalankan setiap kali sebuah nilai keluar dari scope, dan kompilator akan menyisipkan kode ini secara otomatis. Akibatnya, kamu tidak perlu berhati-hati menaruh kode pembersihan di setiap tempat dalam program tempat instance dari tipe tertentu sudah selesai digunakan, dan kamu tetap tidak akan membocorkan resource!

Kamu menentukan kode yang dijalankan ketika sebuah nilai keluar dari scope dengan mengimplementasikan trait `Drop`. Trait `Drop` mengharuskan kamu mengimplementasikan satu metode bernama `drop` yang menerima mutable reference ke `self`. Untuk melihat kapan Rust memanggil `drop`, mari kita implementasikan `drop` dengan pernyataan `println!` untuk saat ini.

Kode 15-14 menunjukkan sebuah struct `CustomSmartPointer` yang satu-satunya fungsionalitas kustomnya adalah mencetak `Dropping CustomSmartPointer!` ketika instance-nya keluar dari scope, untuk menunjukkan kapan Rust menjalankan metode `drop`.

<figure class="listing" id="listing-15-14">
<span class="file-name">Nama file: src/main.rs</span>


```rust
{{#rustdoc_include ../listings/ch15-smart-pointers/listing-15-14/src/main.rs}}
```


<figcaption>Kode 15-14: Sebuah struct <code>CustomSmartPointer</code> yang mengimplementasikan trait <code>Drop</code> tempat kita akan menaruh kode pembersihan</figcaption>
</figure>

Trait `Drop` sudah termasuk dalam prelude, jadi kita tidak perlu membawanya ke dalam scope. Kita mengimplementasikan trait `Drop` pada `CustomSmartPointer` dan menyediakan implementasi untuk metode `drop` yang memanggil `println!`. Isi dari metode `drop` adalah tempat kamu menaruh logika apa pun yang ingin dijalankan ketika instance dari tipemu keluar dari scope. Di sini kita mencetak beberapa teks untuk mendemonstrasikan secara visual kapan Rust akan memanggil `drop`.

Di `main`, kita membuat dua instance `CustomSmartPointer` lalu mencetak `CustomSmartPointers created`. Di akhir `main`, instance `CustomSmartPointer` kita akan keluar dari scope, dan Rust akan memanggil kode yang kita tulis di metode `drop`, sambil mencetak pesan terakhir kita. Perlu dicatat bahwa kita tidak perlu memanggil metode `drop` secara eksplisit.

Ketika kita menjalankan program ini, kita akan melihat output berikut:

```console
{{#include ../listings/ch15-smart-pointers/listing-15-14/output.txt}}
```

Rust secara otomatis memanggil `drop` untuk kita ketika instance-instance kita keluar dari scope, dengan menjalankan kode yang kita tentukan. Variabel di-*drop* dalam urutan terbalik dari pembuatannya, sehingga `d` di-drop sebelum `c`. Contoh ini bertujuan memberimu panduan visual tentang cara kerja metode `drop`; biasanya, kamu akan menentukan kode pembersihan yang dibutuhkan tipemu alih-alih pesan cetak.

<!-- Old headings. Do not remove or links may break. -->

<a id="dropping-a-value-early-with-std-mem-drop"></a>

Sayangnya, tidak mudah untuk menonaktifkan fungsionalitas `drop` otomatis. Menonaktifkan `drop` biasanya tidak diperlukan; seluruh tujuan trait `Drop` adalah bahwa hal itu ditangani secara otomatis. Namun, sesekali kamu mungkin ingin membersihkan sebuah nilai lebih awal. Salah satu contohnya adalah ketika menggunakan smart pointer yang mengelola lock: kamu mungkin ingin memaksa metode `drop` yang melepaskan lock agar kode lain dalam scope yang sama dapat memperoleh lock tersebut. Rust tidak membiarkanmu memanggil metode `drop` dari trait `Drop` secara manual; sebagai gantinya, jika kamu ingin memaksa sebuah nilai di-drop sebelum akhir scope-nya, kamu harus memanggil fungsi `std::mem::drop` yang disediakan oleh library standar.

Mencoba memanggil metode `drop` dari trait `Drop` secara manual dengan memodifikasi fungsi `main` dari Kode 15-14 tidak akan berhasil, seperti yang ditunjukkan pada Kode 15-15.

<figure class="listing" id="listing-15-15">
<span class="file-name">Nama file: src/main.rs</span>


```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch15-smart-pointers/listing-15-15/src/main.rs:here}}
```


<figcaption>Kode 15-15: Mencoba memanggil metode <code>drop</code> dari trait <code>Drop</code> secara manual untuk membersihkan lebih awal</figcaption>
</figure>

Ketika kita mencoba mengompilasi kode ini, kita akan mendapatkan error berikut:

```console
{{#include ../listings/ch15-smart-pointers/listing-15-15/output.txt}}
```

Pesan error ini menyatakan bahwa kita tidak diperbolehkan memanggil `drop` secara eksplisit. Pesan error tersebut menggunakan istilah *destructor*, yang merupakan istilah umum dalam pemrograman untuk fungsi yang membersihkan sebuah instance. *Destructor* analog dengan *constructor*, yang membuat instance. Fungsi `drop` di Rust adalah salah satu destructor tertentu.

Rust tidak membiarkan kita memanggil `drop` secara eksplisit, karena Rust tetap akan secara otomatis memanggil `drop` pada nilai tersebut di akhir `main`. Ini akan menyebabkan error *double free* karena Rust mencoba membersihkan nilai yang sama dua kali.

Kita tidak bisa menonaktifkan penyisipan `drop` otomatis ketika sebuah nilai keluar dari scope, dan kita juga tidak bisa memanggil metode `drop` secara eksplisit. Jadi, jika kita perlu memaksa sebuah nilai dibersihkan lebih awal, kita menggunakan fungsi `std::mem::drop`.

Fungsi `std::mem::drop` berbeda dari metode `drop` dalam trait `Drop`. Kita memanggilnya dengan memberikan sebagai argumen nilai yang ingin kita paksa di-drop. Fungsi ini sudah termasuk dalam prelude, jadi kita bisa memodifikasi `main` di Kode 15-15 untuk memanggil fungsi `drop`, seperti yang ditunjukkan pada Kode 15-16.

<figure class="listing" id="listing-15-16">
<span class="file-name">Nama file: src/main.rs</span>


```rust
{{#rustdoc_include ../listings/ch15-smart-pointers/listing-15-16/src/main.rs:here}}
```


<figcaption>Kode 15-16: Memanggil <code>std::mem::drop</code> untuk men-drop sebuah nilai secara eksplisit sebelum keluar dari scope</figcaption>
</figure>

Menjalankan kode ini akan mencetak output berikut:

```console
{{#include ../listings/ch15-smart-pointers/listing-15-16/output.txt}}
```

Teks ``Dropping CustomSmartPointer with data `some data`!`` dicetak di antara teks `CustomSmartPointer created` dan `CustomSmartPointer dropped before the end of main`, yang menunjukkan bahwa kode metode `drop` dipanggil untuk men-drop `c` pada titik tersebut.

Kamu dapat menggunakan kode yang ditentukan dalam implementasi trait `Drop` dengan berbagai cara untuk membuat pembersihan menjadi mudah dan aman: misalnya, kamu bisa menggunakannya untuk membuat alokator memorimu sendiri! Dengan trait `Drop` dan sistem ownership Rust, kamu tidak perlu ingat untuk membersihkan, karena Rust melakukannya secara otomatis.

Kamu juga tidak perlu khawatir tentang masalah yang timbul dari membersihkan nilai yang masih digunakan secara tidak sengaja: sistem ownership yang memastikan reference selalu valid juga memastikan bahwa `drop` hanya dipanggil sekali ketika nilai tidak lagi digunakan.

Sekarang kita sudah mengkaji `Box<T>` dan beberapa karakteristik smart pointer, mari kita lihat beberapa smart pointer lain yang didefinisikan di library standar.
