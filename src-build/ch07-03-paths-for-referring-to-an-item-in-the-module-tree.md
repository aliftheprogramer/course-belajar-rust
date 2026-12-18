## Path untuk Merujuk ke Item di dalam Module Tree

Untuk menunjukkan kepada Rust di mana menemukan sebuah item dalam module tree, kita menggunakan path dengan cara yang sama seperti kita menggunakan path saat menelusuri sistem berkas. Untuk memanggil sebuah fungsi, kita perlu tahu path-nya.

Sebuah path dapat berbentuk dua macam:

- *Absolute path* adalah path lengkap yang dimulai dari crate root; untuk kode dari crate eksternal, absolute path dimulai dengan nama crate, dan untuk kode dari crate saat ini, ia dimulai dengan kata literal `crate`.
- *Relative path* dimulai dari modul saat ini dan menggunakan `self`, `super`, atau sebuah identifier di modul saat ini.

Baik absolute maupun relative path diikuti oleh satu atau lebih identifier yang dipisahkan oleh dua titik dua (`::`).

Kembali ke Kode 7-1, misalkan kita ingin memanggil fungsi `add_to_waitlist`. Ini sama dengan bertanya: Apa path dari fungsi `add_to_waitlist`? Kode 7-3 berisi Kode 7-1 dengan beberapa modul dan fungsi dihapus.

Kita akan menunjukkan dua cara untuk memanggil fungsi `add_to_waitlist` dari fungsi baru, `eat_at_restaurant`, yang didefinisikan di crate root. Path-path ini sudah benar, tetapi masih ada masalah lain yang akan mencegah contoh ini dikompilasi apa adanya. Kita akan menjelaskan alasannya sebentar lagi.

Fungsi `eat_at_restaurant` adalah bagian dari API publik library crate kita, jadi kita menandainya dengan kata kunci `pub`. Di bagian [“Mengekspos Path dengan Kata Kunci `pub`”][pub]<!-- ignore -->, kita akan membahas `pub` lebih detail.

<figure class="listing" id="listing-7-3">
<span class="file-name">Nama file: src/lib.rs</span>


```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch07-managing-growing-projects/listing-07-03/src/lib.rs}}
```


<figcaption>Kode 7-3: Memanggil fungsi <code>add_to_waitlist</code> menggunakan absolute dan relative path</figcaption>
</figure>

Pertama kali kita memanggil fungsi `add_to_waitlist` di `eat_at_restaurant`, kita menggunakan absolute path. Fungsi `add_to_waitlist` didefinisikan di crate yang sama dengan `eat_at_restaurant`, yang berarti kita dapat menggunakan kata kunci `crate` untuk memulai absolute path. Kemudian kita menyertakan setiap modul berturut-turut sampai kita sampai ke `add_to_waitlist`. Bayangkan sistem berkas dengan struktur yang sama: Kita akan menentukan path `/front_of_house/hosting/add_to_waitlist` untuk menjalankan program `add_to_waitlist`; menggunakan nama `crate` untuk memulai dari crate root seperti menggunakan `/` untuk memulai dari root sistem berkas di shell kamu.

Kedua kali kita memanggil `add_to_waitlist` di `eat_at_restaurant`, kita menggunakan relative path. Path tersebut dimulai dengan `front_of_house`, yaitu nama modul yang didefinisikan pada level yang sama di module tree dengan `eat_at_restaurant`. Di sistem berkas, padanannya adalah menggunakan path `front_of_house/hosting/add_to_waitlist`. Memulai dengan nama modul berarti path tersebut bersifat relatif.

Memilih apakah akan menggunakan relative atau absolute path adalah keputusan yang akan kamu buat berdasarkan proyekmu, dan itu bergantung pada apakah kamu lebih mungkin memindahkan kode definisi item secara terpisah dari atau bersama dengan kode yang menggunakan item tersebut. Misalnya, jika kita memindahkan modul `front_of_house` dan fungsi `eat_at_restaurant` ke dalam modul bernama `customer_experience`, kita perlu memperbarui absolute path ke `add_to_waitlist`, tetapi relative path-nya tetap valid. Namun, jika kita memindahkan fungsi `eat_at_restaurant` secara terpisah ke dalam modul bernama `dining`, absolute path ke pemanggilan `add_to_waitlist` akan tetap sama, tetapi relative path-nya perlu diperbarui. Preferensi kami secara umum adalah menentukan absolute path karena kemungkinan besar kita akan ingin memindahkan definisi kode dan pemanggilan item secara independen satu sama lain.

Mari kita coba mengompilasi Kode 7-3 dan cari tahu mengapa ia belum bisa dikompilasi! Error yang kita dapatkan ditunjukkan di Kode 7-4.

<figure class="listing" id="listing-7-4">


```console
{{#include ../listings/ch07-managing-growing-projects/listing-07-03/output.txt}}
```


<figcaption>Kode 7-4: Error kompilator dari membangun kode di Kode 7-3</figcaption>
</figure>

Pesan error tersebut mengatakan bahwa modul `hosting` bersifat privat. Dengan kata lain, kita memiliki path yang benar untuk modul `hosting` dan fungsi `add_to_waitlist`, tetapi Rust tidak mengizinkan kita menggunakannya karena Rust tidak memiliki akses ke bagian-bagian yang privat. Di Rust, semua item (fungsi, method, struct, enum, modul, dan konstanta) bersifat privat terhadap modul induk secara default. Jika kamu ingin membuat item seperti fungsi atau struct bersifat privat, kamu menempatkannya di dalam sebuah modul.

Item di dalam modul induk tidak dapat menggunakan item privat di dalam modul anak, tetapi item di dalam modul anak dapat menggunakan item di dalam modul leluhurnya. Ini karena modul anak membungkus dan menyembunyikan detail implementasinya, tetapi modul anak dapat melihat konteks tempat mereka didefinisikan. Untuk melanjutkan metafora kita, bayangkan aturan privasi seperti kantor belakang restoran: Apa yang terjadi di dalamnya bersifat privat bagi pelanggan restoran, tetapi manajer kantor dapat melihat dan melakukan segala sesuatu di restoran yang mereka kelola.

Rust memilih agar sistem modul berfungsi dengan cara ini supaya menyembunyikan detail implementasi internal menjadi perilaku default. Dengan begitu, kamu tahu bagian mana dari kode internal yang bisa kamu ubah tanpa merusak kode luar. Namun, Rust tetap memberi kamu opsi untuk mengekspos bagian dalam dari kode modul anak kepada modul leluhur di luarnya, dengan menggunakan kata kunci `pub` untuk membuat item bersifat publik.

### Mengekspos Path dengan Kata Kunci `pub`

Mari kembali ke error di Kode 7-4 yang memberi tahu kita bahwa modul `hosting` bersifat privat. Kita ingin fungsi `eat_at_restaurant` di modul induk memiliki akses ke fungsi `add_to_waitlist` di modul anak, jadi kita menandai modul `hosting` dengan kata kunci `pub`, seperti ditunjukkan di Kode 7-5.

<figure class="listing" id="listing-7-5">
<span class="file-name">Nama file: src/lib.rs</span>


```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch07-managing-growing-projects/listing-07-05/src/lib.rs:here}}
```


<figcaption>Kode 7-5: Mendeklarasikan modul <code>hosting</code> sebagai <code>pub</code> untuk menggunakannya dari <code>eat_at_restaurant</code></figcaption>
</figure>

Sayangnya, kode di Kode 7-5 tetap menghasilkan error kompilator, seperti ditunjukkan di Kode 7-6.

<figure class="listing" id="listing-7-6">


```console
{{#include ../listings/ch07-managing-growing-projects/listing-07-05/output.txt}}
```


<figcaption>Kode 7-6: Error kompilator dari membangun kode di Kode 7-5</figcaption>
</figure>

Apa yang terjadi? Menambahkan kata kunci `pub` di depan `mod hosting` membuat modul tersebut bersifat publik. Dengan perubahan ini, jika kita dapat mengakses `front_of_house`, kita dapat mengakses `hosting`. Tetapi *isi* dari `hosting` tetap privat; membuat modulnya publik tidak membuat isinya ikut publik. Kata kunci `pub` pada modul hanya memungkinkan kode di modul leluhurnya untuk merujuk modul tersebut, bukan mengakses kode di dalamnya. Karena modul adalah wadah, tidak banyak yang bisa kita lakukan hanya dengan membuat modulnya publik; kita perlu melangkah lebih jauh dan memilih untuk membuat satu atau lebih item di dalam modul tersebut juga bersifat publik.

Error di Kode 7-6 mengatakan bahwa fungsi `add_to_waitlist` bersifat privat. Aturan privasi berlaku untuk struct, enum, fungsi, dan method, serta juga untuk modul.

Mari kita juga membuat fungsi `add_to_waitlist` bersifat publik dengan menambahkan kata kunci `pub` sebelum definisinya, seperti di Kode 7-7.

<figure class="listing" id="listing-7-7">
<span class="file-name">Nama file: src/lib.rs</span>


```rust,noplayground,test_harness
{{#rustdoc_include ../listings/ch07-managing-growing-projects/listing-07-07/src/lib.rs:here}}
```


<figcaption>Kode 7-7: Menambahkan kata kunci <code>pub</code> ke <code>mod hosting</code> dan <code>fn add_to_waitlist</code> memungkinkan kita memanggil fungsi dari <code>eat_at_restaurant</code>.</figcaption>
</figure>

Sekarang kodenya akan dapat dikompilasi! Untuk melihat mengapa menambahkan kata kunci `pub` memungkinkan kita menggunakan path ini di `eat_at_restaurant` sesuai aturan privasi, mari kita lihat absolute dan relative path-nya.

Di absolute path, kita mulai dengan `crate`, yaitu root dari module tree crate kita. Modul `front_of_house` didefinisikan di crate root. Meskipun `front_of_house` tidak bersifat publik, karena fungsi `eat_at_restaurant` didefinisikan di modul yang sama dengan `front_of_house` (yaitu, `eat_at_restaurant` dan `front_of_house` adalah saudara), kita dapat merujuk `front_of_house` dari `eat_at_restaurant`. Berikutnya adalah modul `hosting` yang ditandai dengan `pub`. Kita dapat mengakses modul induk dari `hosting`, jadi kita dapat mengakses `hosting`. Terakhir, fungsi `add_to_waitlist` ditandai dengan `pub`, dan kita dapat mengakses modul induknya, jadi pemanggilan fungsi ini berhasil!

Di relative path, logikanya sama dengan absolute path kecuali pada langkah pertama: Alih-alih dimulai dari crate root, path dimulai dari `front_of_house`. Modul `front_of_house` didefinisikan di dalam modul yang sama dengan `eat_at_restaurant`, jadi relative path yang dimulai dari modul tempat `eat_at_restaurant` didefinisikan berhasil. Kemudian, karena `hosting` dan `add_to_waitlist` ditandai dengan `pub`, sisa path-nya juga berhasil, dan pemanggilan fungsi ini valid!

Jika kamu berencana membagikan library crate kamu agar proyek lain dapat menggunakan kodemu, API publik kamu adalah kontrak dengan pengguna crate kamu yang menentukan bagaimana mereka dapat berinteraksi dengan kodemu. Ada banyak pertimbangan seputar mengelola perubahan pada API publik kamu agar lebih mudah bagi orang untuk bergantung pada crate kamu. Pertimbangan-pertimbangan ini berada di luar cakupan buku ini; jika kamu tertarik dengan topik ini, lihat [the Rust API Guidelines][api-guidelines].

> #### Praktik Terbaik untuk Package dengan Binary dan Library
>
> Kita telah menyebutkan bahwa sebuah package dapat berisi baik crate root binary _src/main.rs_ maupun crate root library _src/lib.rs_, dan kedua crate tersebut secara default akan memiliki nama package. Biasanya, package dengan pola yang berisi library dan binary crate sekaligus hanya akan memiliki cukup kode di binary crate untuk memulai executable yang memanggil kode yang didefinisikan di library crate. Dengan cara ini, proyek lain dapat memperoleh manfaat dari sebagian besar fungsionalitas yang disediakan package karena kode library crate dapat dibagikan.
>
> Module tree sebaiknya didefinisikan di _src/lib.rs_. Kemudian, item publik apa pun dapat digunakan di binary crate dengan memulai path menggunakan nama package. Binary crate menjadi pengguna library crate sama seperti crate eksternal sepenuhnya akan menggunakan library crate: Ia hanya dapat menggunakan API publik. Ini membantu kamu merancang API yang baik; kamu bukan hanya penulisnya, tetapi juga klien!
>
> Di [Bab 12][ch12]<!-- ignore -->, kita akan mendemonstrasikan praktik pengorganisasian ini dengan program command line yang akan berisi binary crate dan library crate sekaligus.

### Memulai Relative Path dengan `super`

Kita dapat membuat relative path yang dimulai dari modul induk, alih-alih dari modul saat ini atau crate root, dengan menggunakan `super` di awal path. Ini seperti memulai path sistem berkas dengan sintaks `..` yang berarti pindah ke direktori induk. Menggunakan `super` memungkinkan kita merujuk ke item yang kita tahu ada di modul induk, yang dapat membuat pengaturan ulang module tree lebih mudah ketika modul tersebut sangat terkait dengan induknya tetapi induknya suatu hari nanti mungkin dipindahkan ke tempat lain di module tree.

Perhatikan kode di Kode 7-8 yang memodelkan situasi ketika seorang koki memperbaiki pesanan yang salah dan membawanya sendiri ke pelanggan. Fungsi `fix_incorrect_order` yang didefinisikan di modul `back_of_house` memanggil fungsi `deliver_order` yang didefinisikan di modul induk dengan menentukan path ke `deliver_order`, dimulai dengan `super`.

<figure class="listing" id="listing-7-8">
<span class="file-name">Nama file: src/lib.rs</span>


```rust,noplayground,test_harness
{{#rustdoc_include ../listings/ch07-managing-growing-projects/listing-07-08/src/lib.rs}}
```


<figcaption>Kode 7-8: Memanggil fungsi menggunakan relative path yang dimulai dengan <code>super</code></figcaption>
</figure>

Fungsi `fix_incorrect_order` berada di modul `back_of_house`, jadi kita dapat menggunakan `super` untuk pergi ke modul induk dari `back_of_house`, yang dalam kasus ini adalah `crate`, root. Dari sana, kita mencari `deliver_order` dan menemukannya. Berhasil! Kita berpikir bahwa modul `back_of_house` dan fungsi `deliver_order` kemungkinan besar akan tetap memiliki hubungan yang sama satu sama lain dan akan dipindahkan bersama jika kita memutuskan untuk menyusun ulang module tree crate. Oleh karena itu, kita menggunakan `super` sehingga kita akan memiliki lebih sedikit tempat untuk memperbarui kode di masa depan jika kode ini dipindahkan ke modul lain.

### Membuat Struct dan Enum Bersifat Publik

Kita juga dapat menggunakan `pub` untuk menandai struct dan enum sebagai publik, tetapi ada beberapa detail tambahan dalam penggunaan `pub` dengan struct dan enum. Jika kita menggunakan `pub` sebelum definisi struct, kita membuat struct tersebut publik, tetapi field-field struct tetap akan privat. Kita dapat memutuskan untuk membuat setiap field publik atau tidak, secara kasus per kasus. Di Kode 7-9, kita mendefinisikan struct `back_of_house::Breakfast` yang publik dengan field `toast` yang publik tetapi field `seasonal_fruit` yang privat. Ini memodelkan kasus di restoran di mana pelanggan dapat memilih jenis roti yang disajikan bersama makanan, tetapi koki yang memutuskan buah apa yang menyertai makanan berdasarkan apa yang sedang musim dan tersedia. Buah yang tersedia berubah dengan cepat, jadi pelanggan tidak bisa memilih buahnya atau bahkan melihat buah apa yang akan mereka dapatkan.

<figure class="listing" id="listing-7-9">
<span class="file-name">Nama file: src/lib.rs</span>


```rust,noplayground
{{#rustdoc_include ../listings/ch07-managing-growing-projects/listing-07-09/src/lib.rs}}
```


<figcaption>Kode 7-9: Sebuah struct dengan beberapa field publik dan beberapa field privat</figcaption>
</figure>

Karena field `toast` di struct `back_of_house::Breakfast` bersifat publik, di `eat_at_restaurant` kita dapat menulis dan membaca field `toast` menggunakan notasi titik. Perhatikan bahwa kita tidak dapat menggunakan field `seasonal_fruit` di `eat_at_restaurant`, karena `seasonal_fruit` bersifat privat. Coba hapus komentar pada baris yang mengubah nilai field `seasonal_fruit` untuk melihat error apa yang muncul!

Juga, perhatikan bahwa karena `back_of_house::Breakfast` memiliki field privat, struct tersebut perlu menyediakan fungsi asosiasi publik yang membuat instance dari `Breakfast` (kita menamainya `summer` di sini). Jika `Breakfast` tidak memiliki fungsi seperti itu, kita tidak akan bisa membuat instance `Breakfast` di `eat_at_restaurant`, karena kita tidak bisa mengatur nilai field privat `seasonal_fruit` di `eat_at_restaurant`.

Sebaliknya, jika kita membuat enum bersifat publik, maka semua varian-nya juga menjadi publik. Kita hanya perlu `pub` sebelum kata kunci `enum`, seperti ditunjukkan di Kode 7-10.

<figure class="listing" id="listing-7-10">
<span class="file-name">Nama file: src/lib.rs</span>


```rust,noplayground
{{#rustdoc_include ../listings/ch07-managing-growing-projects/listing-07-10/src/lib.rs}}
```


<figcaption>Kode 7-10: Menandai enum sebagai publik membuat semua varian-nya publik.</figcaption>
</figure>

Karena kita membuat enum `Appetizer` bersifat publik, kita dapat menggunakan varian `Soup` dan `Salad` di `eat_at_restaurant`.

Enum tidak terlalu berguna kecuali varian-nya bersifat publik; akan merepotkan jika harus memberi anotasi `pub` pada semua varian enum di setiap kasus, jadi default untuk varian enum adalah publik. Struct sering berguna tanpa field-nya bersifat publik, jadi field struct mengikuti aturan umum bahwa segala sesuatu bersifat privat secara default kecuali diberi anotasi `pub`.

Ada satu situasi lagi yang melibatkan `pub` yang belum kita bahas, yaitu fitur sistem modul terakhir kita: kata kunci `use`. Kita akan membahas `use` secara terpisah terlebih dahulu, lalu kita akan menunjukkan cara menggabungkan `pub` dan `use`.

[pub]: ch07-03-paths-for-referring-to-an-item-in-the-module-tree.html#exposing-paths-with-the-pub-keyword
[api-guidelines]: https://rust-lang.github.io/api-guidelines/
[ch12]: ch12-00-an-io-project.html
