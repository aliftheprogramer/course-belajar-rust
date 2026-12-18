
<!-- Old headings. Do not remove or links may break. -->

<a id="yielding"></a>

### Menyerahkan Kendali ke Runtime

Ingat dari bagian [“Program Async Pertama Kita”][async-program]<!-- ignore --> bahwa di setiap titik await, Rust memberi kesempatan kepada *runtime* untuk menjeda task dan beralih ke task lain jika future yang ditunggu belum siap. Kebalikannya juga benar: Rust _hanya_ menjeda blok async dan mengembalikan kendali ke *runtime* di titik await. Semua yang ada di antara titik-titik await bersifat sinkron.

Artinya, jika kamu melakukan banyak pekerjaan di dalam blok async tanpa titik await, future itu akan memblokir future lain agar tidak dapat membuat kemajuan. Kadang-kadang kamu mungkin mendengar ini disebut satu future _membuat kelaparan_ (*starving*) future lainnya. Dalam beberapa kasus, itu mungkin bukan masalah besar. Namun, jika kamu melakukan semacam penyiapan yang mahal atau pekerjaan yang berjalan lama, atau jika kamu memiliki future yang akan terus melakukan tugas tertentu tanpa henti, kamu perlu memikirkan kapan dan di mana harus mengembalikan kendali ke *runtime*.

Mari kita simulasikan operasi yang berjalan lama untuk mengilustrasikan masalah kelaparan, lalu kita jelajahi cara mengatasinya. Kode 17-14 memperkenalkan fungsi `slow`.

<figure class="listing" id="listing-17-14">
<span class="file-name">Nama file: src/main.rs</span>


```rust
{{#rustdoc_include ../listings/ch17-async-await/listing-17-14/src/main.rs:slow}}
```


<figcaption>Kode 17-14: Menggunakan thread::sleep untuk mensimulasikan operasi yang lambat</figcaption>
</figure>

Kode ini menggunakan `std::thread::sleep` alih-alih `trpl::sleep` sehingga memanggil `slow` akan memblokir *thread* saat ini selama sejumlah milidetik. Kita dapat menggunakan `slow` sebagai pengganti operasi dunia nyata yang sekaligus berjalan lama dan memblokir.

Di Kode 17-15, kita menggunakan `slow` untuk meniru pekerjaan terikat CPU semacam ini dalam sepasang future.

<figure class="listing" id="listing-17-15">
<span class="file-name">Nama file: src/main.rs</span>


```rust
{{#rustdoc_include ../listings/ch17-async-await/listing-17-15/src/main.rs:slow-futures}}
```


<figcaption>Kode 17-15: Memanggil fungsi slow untuk mensimulasikan operasi yang lambat</figcaption>
</figure>

Setiap future menyerahkan kendali kembali ke *runtime* hanya _setelah_ menjalankan sejumlah operasi lambat. Jika kamu menjalankan kode ini, kamu akan melihat keluaran berikut:

<!-- manual-regeneration
cd listings/ch17-async-await/listing-17-15/
cargo run
copy just the output
-->

```text
'a' started.
'a' ran for 30ms
'a' ran for 10ms
'a' ran for 20ms
'b' started.
'b' ran for 75ms
'b' ran for 10ms
'b' ran for 15ms
'b' ran for 350ms
'a' finished.
```

Seperti pada Kode 17-5 di mana kita menggunakan `trpl::select` untuk mengadu future yang mengambil dua URL, `select` tetap selesai segera setelah `a` selesai. Namun, tidak ada interleaving di antara pemanggilan `slow` di kedua future tersebut. Future `a` melakukan semua pekerjaannya sampai pemanggilan `trpl::sleep` ditunggu, kemudian future `b` melakukan semua pekerjaannya sampai pemanggilan `trpl::sleep`-nya sendiri ditunggu, dan akhirnya future `a` selesai. Untuk membiarkan kedua future membuat kemajuan di antara tugas-tugas lambat mereka, kita memerlukan titik await sehingga kita dapat menyerahkan kendali kembali ke *runtime*. Itu berarti kita membutuhkan sesuatu yang bisa kita tunggu!

Kita sudah dapat melihat jenis serah terima ini terjadi di Kode 17-15: jika kita menghapus `trpl::sleep` di akhir future `a`, future itu akan selesai tanpa future `b` berjalan _sama sekali_. Mari kita coba menggunakan fungsi `trpl::sleep` sebagai titik awal untuk membiarkan operasi bergantian membuat kemajuan, seperti yang ditunjukkan di Kode 17-16.

<figure class="listing" id="listing-17-16">
<span class="file-name">Nama file: src/main.rs</span>


```rust
{{#rustdoc_include ../listings/ch17-async-await/listing-17-16/src/main.rs:here}}
```


<figcaption>Kode 17-16: Menggunakan trpl::sleep untuk membiarkan operasi bergantian membuat kemajuan</figcaption>
</figure>

Kita telah menambahkan pemanggilan `trpl::sleep` dengan titik await di antara setiap pemanggilan `slow`. Sekarang pekerjaan kedua future saling bergantian:

<!-- manual-regeneration
cd listings/ch17-async-await/listing-17-16
cargo run
copy just the output
-->

```text
'a' started.
'a' ran for 30ms
'b' started.
'b' ran for 75ms
'a' ran for 10ms
'b' ran for 10ms
'a' ran for 20ms
'b' ran for 15ms
'a' finished.
```

Future `a` tetap berjalan sebentar sebelum menyerahkan kendali ke `b`, karena ia memanggil `slow` sebelum pernah memanggil `trpl::sleep`, tetapi setelah itu future-future tersebut bergantian setiap kali salah satunya mencapai titik await. Dalam kasus ini, kita melakukannya setelah setiap pemanggilan `slow`, tetapi kita bisa memecah pekerjaan dengan cara apa pun yang paling masuk akal bagi kita.

Namun, sebenarnya kita tidak benar-benar ingin _tidur_ di sini: kita ingin membuat kemajuan secepat mungkin. Kita hanya perlu mengembalikan kendali ke *runtime*. Kita bisa melakukannya secara langsung, menggunakan fungsi `trpl::yield_now`. Di Kode 17-17, kita mengganti semua pemanggilan `trpl::sleep` tersebut dengan `trpl::yield_now`.

<figure class="listing" id="listing-17-17">
<span class="file-name">Nama file: src/main.rs</span>


```rust
{{#rustdoc_include ../listings/ch17-async-await/listing-17-17/src/main.rs:yields}}
```


<figcaption>Kode 17-17: Menggunakan yield_now untuk membiarkan operasi bergantian membuat kemajuan</figcaption>
</figure>

Kode ini lebih jelas tentang maksud sebenarnya dan bisa jauh lebih cepat dibanding menggunakan `sleep`, karena timer seperti yang digunakan oleh `sleep` sering memiliki batasan seberapa rinci ia bisa bekerja. Versi `sleep` yang kita gunakan, misalnya, akan selalu tidur minimal satu milidetik, bahkan jika kita memberinya `Duration` satu nanodetik. Sekali lagi, komputer modern itu _cepat_: mereka bisa melakukan banyak hal dalam satu milidetik!

Ini berarti async bisa berguna bahkan untuk tugas yang terikat komputasi, bergantung pada hal lain yang dilakukan programmu, karena ia menyediakan alat yang berguna untuk menyusun hubungan antara berbagai bagian program (tetapi dengan biaya overhead dari *state machine* async). Ini adalah bentuk dari _multitasking kooperatif_ (*cooperative multitasking*), di mana setiap future memiliki kekuatan untuk menentukan kapan ia menyerahkan kendali melalui titik await. Oleh karena itu, setiap future juga memiliki tanggung jawab untuk menghindari pemblokiran terlalu lama. Di beberapa sistem operasi tertanam berbasis Rust, ini adalah _satu-satunya_ jenis multitasking!

Dalam kode dunia nyata, tentu saja kamu tidak biasanya akan bergantian memanggil fungsi dengan titik await di setiap baris. Meskipun menyerahkan kendali dengan cara ini relatif murah, itu tidak gratis. Dalam banyak kasus, mencoba memecah tugas yang terikat komputasi mungkin membuatnya jauh lebih lambat, sehingga terkadang lebih baik untuk performa _keseluruhan_ membiarkan sebuah operasi memblokir sebentar. Selalu ukur untuk melihat di mana sebenarnya hambatan performa kodemu. Namun, dinamika dasar ini penting untuk diingat jika kamu _memang_ melihat banyak pekerjaan yang terjadi secara serial padahal kamu mengharapkannya terjadi secara konkuren!

### Membangun Abstraksi Async Kita Sendiri

Kita juga dapat menggabungkan future untuk membuat pola baru. Misalnya, kita bisa membangun fungsi `timeout` dengan blok bangunan async yang sudah kita miliki. Setelah selesai, hasilnya akan menjadi blok bangunan lain yang bisa kita gunakan untuk membuat abstraksi async yang lebih banyak lagi.

Kode 17-18 menunjukkan bagaimana kita mengharapkan `timeout` ini bekerja dengan future yang lambat.

<figure class="listing" id="listing-17-18">
<span class="file-name">Nama file: src/main.rs</span>


```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch17-async-await/listing-17-18/src/main.rs:here}}
```


<figcaption>Kode 17-18: Menggunakan timeout khayalan kita untuk menjalankan operasi lambat dengan batas waktu</figcaption>
</figure>

Mari kita implementasikan ini! Pertama, mari kita pikirkan API untuk `timeout`:

- Ia perlu menjadi fungsi async itu sendiri agar kita dapat menungguinya.
- Parameter pertamanya seharusnya adalah future yang akan dijalankan. Kita dapat membuatnya generik agar bisa bekerja dengan future apa pun.
- Parameter keduanya akan menjadi waktu tunggu maksimum. Jika kita menggunakan `Duration`, itu akan memudahkan untuk meneruskannya ke `trpl::sleep`.
- Ia seharusnya mengembalikan `Result`. Jika future selesai dengan sukses, `Result` akan berupa `Ok` dengan nilai yang dihasilkan oleh future. Jika waktu tunggu habis lebih dulu, `Result` akan berupa `Err` dengan durasi yang ditunggu oleh timeout.

Kode 17-19 menunjukkan deklarasi ini.

<!-- This is not tested because it intentionally does not compile. -->

<figure class="listing" id="listing-17-19">
<span class="file-name">Nama file: src/main.rs</span>


```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch17-async-await/listing-17-19/src/main.rs:declaration}}
```


<figcaption>Kode 17-19: Mendefinisikan signature dari timeout</figcaption>
</figure>

Itu memenuhi tujuan kita untuk tipe-tipenya. Sekarang mari kita pikirkan _perilaku_ yang kita butuhkan: kita ingin mengadu future yang diberikan dengan durasi. Kita bisa menggunakan `trpl::sleep` untuk membuat future timer dari durasi tersebut, dan menggunakan `trpl::select` untuk menjalankan timer itu bersama future yang diberikan oleh pemanggil.

Di Kode 17-20, kita mengimplementasikan `timeout` dengan mencocokkan hasil dari penungguan `trpl::select`.

<figure class="listing" id="listing-17-20">
<span class="file-name">Nama file: src/main.rs</span>


```rust
{{#rustdoc_include ../listings/ch17-async-await/listing-17-20/src/main.rs:implementation}}
```


<figcaption>Kode 17-20: Mendefinisikan timeout dengan select dan sleep</figcaption>
</figure>

Implementasi `trpl::select` tidak adil: ia selalu melakukan polling terhadap argumen sesuai urutan argumen itu diberikan (implementasi `select` lain akan memilih secara acak argumen mana yang di-*poll* lebih dulu). Dengan demikian, kita meneruskan `future_to_try` ke `select` terlebih dahulu sehingga ia memiliki kesempatan untuk selesai bahkan jika `max_time` adalah durasi yang sangat singkat. Jika `future_to_try` selesai lebih dulu, `select` akan mengembalikan `Left` dengan keluaran dari `future_to_try`. Jika `timer` selesai lebih dulu, `select` akan mengembalikan `Right` dengan keluaran timer, yaitu `()`.

Jika `future_to_try` berhasil dan kita mendapatkan `Left(output)`, kita mengembalikan `Ok(output)`. Jika timer sleep yang habis sebagai gantinya dan kita mendapatkan `Right(())`, kita mengabaikan `()` dengan `_` dan mengembalikan `Err(max_time)` sebagai gantinya.

Dengan itu, kita sudah memiliki `timeout` yang berfungsi yang dibangun dari dua helper async lainnya. Jika kita menjalankan kode kita, ia akan mencetak mode kegagalan setelah timeout:

```text
Failed after 2 seconds
```

Karena future dapat digabungkan dengan future lain, kamu dapat membangun alat yang sangat kuat menggunakan blok bangunan async yang lebih kecil. Misalnya, kamu dapat menggunakan pendekatan yang sama ini untuk menggabungkan timeout dengan percobaan ulang (*retry*), dan pada gilirannya menggunakannya dengan operasi seperti pemanggilan jaringan (seperti yang ada di Kode 17-5).

Dalam praktiknya, kamu biasanya akan bekerja langsung dengan `async` dan `await`, dan secara sekunder dengan fungsi seperti `select` dan makro seperti `join!` untuk mengontrol bagaimana future paling luar dieksekusi.

Kita sudah melihat beberapa cara untuk bekerja dengan banyak future pada waktu yang bersamaan. Selanjutnya, kita akan melihat bagaimana kita dapat bekerja dengan banyak future dalam sebuah urutan seiring waktu dengan _stream_.

[async-program]: ch17-01-futures-and-syntax.html#our-first-async-program
