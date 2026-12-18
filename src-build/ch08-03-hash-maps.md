## Menyimpan Kunci dengan Nilai Terkait dalam Hash Map

Koleksi umum terakhir kita adalah hash map. Tipe `HashMap<K, V>` menyimpan pemetaan dari kunci bertipe `K` ke nilai bertipe `V` menggunakan *fungsi hashing*, yang menentukan bagaimana ia menempatkan kunci dan nilai tersebut di memori. Banyak bahasa pemrograman mendukung jenis struktur data ini, tetapi sering menggunakan nama yang berbeda, seperti *hash*, *map*, *object*, *hash table*, *dictionary*, atau *associative array*, untuk menyebut beberapa di antaranya.

Hash map berguna ketika kamu ingin mencari data bukan dengan menggunakan indeks, seperti yang bisa kamu lakukan dengan vector, melainkan dengan menggunakan kunci yang bisa bertipe apa pun. Misalnya, dalam sebuah game, kamu dapat melacak skor setiap tim dalam hash map di mana setiap kuncinya adalah nama tim dan nilainya adalah skor masing-masing tim. Dengan diberikan nama tim, kamu dapat mengambil skornya.

Kita akan membahas API dasar hash map di bagian ini, tetapi masih banyak fitur menarik yang tersembunyi dalam fungsi-fungsi yang didefinisikan pada `HashMap<K, V>` oleh pustaka standar. Seperti biasa, periksa dokumentasi pustaka standar untuk informasi lebih lanjut.

### Membuat Hash Map Baru

Salah satu cara untuk membuat hash map yang kosong adalah dengan menggunakan `new` dan menambahkan elemen dengan `insert`. Di Kode 8-20, kita melacak skor dua tim yang namanya adalah _Blue_ dan _Yellow_. Tim Blue dimulai dengan 10 poin, dan tim Yellow dimulai dengan 50.

<figure class="listing" id="listing-8-20">


```rust
{{#rustdoc_include ../listings/ch08-common-collections/listing-08-20/src/main.rs:here}}
```


<figcaption>Kode 8-20: Membuat hash map baru dan memasukkan beberapa kunci dan nilai</figcaption>
</figure>

Perhatikan bahwa kita perlu terlebih dahulu melakukan `use` terhadap `HashMap` dari bagian collections pustaka standar. Dari ketiga koleksi umum kita, yang ini adalah yang paling jarang digunakan, sehingga tidak termasuk dalam fitur yang otomatis dibawa ke dalam scope di prelude. Hash map juga mendapat dukungan yang lebih sedikit dari pustaka standar; misalnya, tidak ada makro bawaan untuk membuatnya.

Sama seperti vector, hash map menyimpan datanya di heap. `HashMap` ini memiliki kunci bertipe `String` dan nilai bertipe `i32`. Seperti vector, hash map bersifat homogen: Semua kunci harus memiliki tipe yang sama, dan semua nilai harus memiliki tipe yang sama.

<a id="accessing-values-in-a-hash-map"></a>

### Mengakses Nilai dalam Hash Map

Kita dapat mengambil nilai dari hash map dengan memberikan kuncinya ke method `get`, seperti ditunjukkan di Kode 8-21.

<figure class="listing" id="listing-8-21">


```rust
{{#rustdoc_include ../listings/ch08-common-collections/listing-08-21/src/main.rs:here}}
```


<figcaption>Kode 8-21: Mengakses skor tim Blue yang disimpan dalam hash map</figcaption>
</figure>

Di sini, `score` akan memiliki nilai yang terkait dengan tim Blue, dan hasilnya adalah `10`. Method `get` mengembalikan `Option<&V>`; jika tidak ada nilai untuk kunci tersebut dalam hash map, `get` akan mengembalikan `None`. Program ini menangani `Option` dengan memanggil `copied` untuk mendapatkan `Option<i32>` alih-alih `Option<&i32>`, lalu `unwrap_or` untuk mengatur `score` menjadi nol jika `scores` tidak memiliki entri untuk kunci tersebut.

Kita dapat melakukan iterasi pada setiap pasangan kunci-nilai dalam hash map dengan cara yang mirip seperti yang kita lakukan pada vector, menggunakan loop `for`:

```rust
{{#rustdoc_include ../listings/ch08-common-collections/no-listing-03-iterate-over-hashmap/src/main.rs:here}}
```

Kode ini akan mencetak setiap pasangan dalam urutan yang acak:

```text
Yellow: 50
Blue: 10
```

<!-- Old headings. Do not remove or links may break. -->

<a id="hash-maps-and-ownership"></a>

### Mengelola Kepemilikan dalam Hash Map

Untuk tipe yang mengimplementasikan trait `Copy`, seperti `i32`, nilainya akan disalin ke dalam hash map. Untuk nilai yang dimiliki seperti `String`, nilainya akan dipindahkan (*moved*) dan hash map akan menjadi pemilik dari nilai-nilai tersebut, seperti didemonstrasikan di Kode 8-22.

<figure class="listing" id="listing-8-22">


```rust
{{#rustdoc_include ../listings/ch08-common-collections/listing-08-22/src/main.rs:here}}
```


<figcaption>Kode 8-22: Menunjukkan bahwa kunci dan nilai dimiliki oleh hash map setelah dimasukkan</figcaption>
</figure>

Kita tidak dapat menggunakan variabel `field_name` dan `field_value` setelah keduanya dipindahkan ke dalam hash map dengan pemanggilan `insert`.

Jika kita memasukkan referensi ke nilai ke dalam hash map, nilainya tidak akan dipindahkan ke dalam hash map. Nilai yang ditunjuk oleh referensi tersebut harus valid setidaknya selama hash map masih valid. Kita akan membahas masalah ini lebih lanjut di [“Memvalidasi Referensi dengan Lifetime”][validating-references-with-lifetimes]<!-- ignore --> pada Bab 10.

### Memperbarui Hash Map

Meskipun jumlah pasangan kunci dan nilai dapat bertambah, setiap kunci yang unik hanya dapat memiliki satu nilai yang terkait dengannya pada satu waktu (tetapi tidak sebaliknya: Misalnya, tim Blue dan tim Yellow sama-sama bisa memiliki nilai `10` yang tersimpan dalam hash map `scores`).

Ketika kamu ingin mengubah data dalam hash map, kamu harus memutuskan bagaimana menangani kasus ketika sebuah kunci sudah memiliki nilai yang ditetapkan. Kamu bisa menggantikan nilai lama dengan nilai baru, sepenuhnya mengabaikan nilai lama. Kamu bisa mempertahankan nilai lama dan mengabaikan nilai baru, hanya menambahkan nilai baru jika kunci *belum* memiliki nilai. Atau kamu bisa menggabungkan nilai lama dan nilai baru. Mari kita lihat cara melakukan masing-masing hal ini!

#### Menimpa Nilai

Jika kita memasukkan sebuah kunci dan nilai ke dalam hash map lalu memasukkan kunci yang sama dengan nilai yang berbeda, nilai yang terkait dengan kunci tersebut akan diganti. Meskipun kode di Kode 8-23 memanggil `insert` dua kali, hash map hanya akan berisi satu pasangan kunci-nilai karena kita memasukkan nilai untuk kunci tim Blue sebanyak dua kali.

<figure class="listing" id="listing-8-23">


```rust
{{#rustdoc_include ../listings/ch08-common-collections/listing-08-23/src/main.rs:here}}
```


<figcaption>Kode 8-23: Mengganti nilai yang disimpan dengan kunci tertentu</figcaption>
</figure>

Kode ini akan mencetak `{"Blue": 25}`. Nilai awal `10` telah tertimpa.

<!-- Old headings. Do not remove or links may break. -->

<a id="only-inserting-a-value-if-the-key-has-no-value"></a>

#### Menambahkan Kunci dan Nilai Hanya Jika Kunci Belum Ada

Sudah umum untuk memeriksa apakah kunci tertentu sudah ada di hash map dengan sebuah nilai, lalu melakukan tindakan berikut: Jika kunci memang ada di hash map, nilai yang ada harus tetap seperti semula; jika kunci tidak ada, masukkan kunci beserta nilainya.

Hash map memiliki API khusus untuk ini yang disebut `entry`, yang menerima kunci yang ingin kamu periksa sebagai parameter. Nilai kembalian dari method `entry` adalah enum bernama `Entry` yang merepresentasikan nilai yang mungkin ada atau mungkin tidak ada. Katakanlah kita ingin memeriksa apakah kunci untuk tim Yellow memiliki nilai yang terkait dengannya. Jika tidak, kita ingin memasukkan nilai `50`, dan demikian pula untuk tim Blue. Dengan menggunakan API `entry`, kodenya terlihat seperti Kode 8-24.

<figure class="listing" id="listing-8-24">


```rust
{{#rustdoc_include ../listings/ch08-common-collections/listing-08-24/src/main.rs:here}}
```


<figcaption>Kode 8-24: Menggunakan method <code>entry</code> untuk hanya memasukkan jika kunci belum memiliki nilai</figcaption>
</figure>

Method `or_insert` pada `Entry` didefinisikan untuk mengembalikan referensi mutable ke nilai untuk kunci `Entry` yang sesuai jika kunci tersebut ada, dan jika tidak, ia memasukkan parameter sebagai nilai baru untuk kunci ini dan mengembalikan referensi mutable ke nilai baru tersebut. Teknik ini jauh lebih rapi daripada menulis logikanya sendiri dan, selain itu, lebih cocok dengan borrow checker.

Menjalankan kode di Kode 8-24 akan mencetak `{"Yellow": 50, "Blue": 10}`. Pemanggilan `entry` pertama akan memasukkan kunci untuk tim Yellow dengan nilai `50` karena tim Yellow belum memiliki nilai. Pemanggilan `entry` kedua tidak akan mengubah hash map, karena tim Blue sudah memiliki nilai `10`.

#### Memperbarui Nilai Berdasarkan Nilai Lama

Kasus penggunaan umum lainnya untuk hash map adalah mencari nilai sebuah kunci lalu memperbaruinya berdasarkan nilai lama. Misalnya, Kode 8-25 menunjukkan kode yang menghitung berapa kali setiap kata muncul dalam sebuah teks. Kita menggunakan hash map dengan kata-kata sebagai kunci dan menaikkan nilainya untuk melacak berapa kali kita telah melihat kata tersebut. Jika ini adalah kali pertama kita melihat sebuah kata, kita akan memasukkan nilai `0` terlebih dahulu.

<figure class="listing" id="listing-8-25">


```rust
{{#rustdoc_include ../listings/ch08-common-collections/listing-08-25/src/main.rs:here}}
```


<figcaption>Kode 8-25: Menghitung kemunculan kata menggunakan hash map yang menyimpan kata dan jumlahnya</figcaption>
</figure>

Kode ini akan mencetak `{"world": 2, "hello": 1, "wonderful": 1}`. Kamu mungkin melihat pasangan kunci-nilai yang sama dicetak dalam urutan yang berbeda: Ingat dari [“Mengakses Nilai dalam Hash Map”][access]<!-- ignore --> bahwa iterasi pada hash map terjadi dalam urutan yang acak.

Method `split_whitespace` mengembalikan iterator atas subslice dari nilai dalam `text`, yang dipisahkan oleh spasi kosong. Method `or_insert` mengembalikan referensi mutable (`&mut V`) ke nilai untuk kunci yang ditentukan. Di sini, kita menyimpan referensi mutable tersebut dalam variabel `count`, sehingga untuk menetapkan nilai ke sana, kita harus terlebih dahulu melakukan dereferensi `count` menggunakan tanda bintang (`*`). Referensi mutable tersebut keluar dari scope di akhir loop `for`, sehingga semua perubahan ini aman dan diizinkan oleh aturan peminjaman.

### Fungsi Hashing

Secara default, `HashMap` menggunakan fungsi hashing bernama *SipHash* yang dapat memberikan ketahanan terhadap serangan *denial-of-service* (DoS) yang melibatkan tabel hash[^siphash]<!-- ignore -->. Ini bukan algoritma hashing tercepat yang tersedia, tetapi pertukaran kinerja yang sedikit menurun demi keamanan yang lebih baik ini sepadan. Jika kamu melakukan profiling pada kodemu dan mendapati bahwa fungsi hash default terlalu lambat untuk kebutuhanmu, kamu dapat beralih ke fungsi lain dengan menentukan hasher yang berbeda. *Hasher* adalah tipe yang mengimplementasikan trait `BuildHasher`. Kita akan membahas trait dan cara mengimplementasikannya di [Bab 10][traits]<!-- ignore -->. Kamu tidak harus selalu mengimplementasikan hasher sendiri dari nol; [crates.io](https://crates.io/)<!-- ignore --> memiliki pustaka yang dibagikan oleh pengguna Rust lain yang menyediakan hasher yang mengimplementasikan banyak algoritma hashing umum.

[^siphash]: [https://en.wikipedia.org/wiki/SipHash](https://en.wikipedia.org/wiki/SipHash)

## Ringkasan

Vector, string, dan hash map akan menyediakan banyak fungsionalitas yang dibutuhkan dalam program ketika kamu perlu menyimpan, mengakses, dan memodifikasi data. Berikut beberapa latihan yang seharusnya sudah bisa kamu selesaikan sekarang:

1. Diberikan sebuah daftar integer, gunakan vector dan kembalikan median (ketika diurutkan, nilai di posisi tengah) dan modus (nilai yang paling sering muncul; hash map akan sangat membantu di sini) dari daftar tersebut.
1. Ubah string menjadi Pig Latin. Konsonan pertama dari setiap kata dipindahkan ke akhir kata dan *ay* ditambahkan, sehingga *first* menjadi *irst-fay*. Kata yang diawali dengan vokal sebagai gantinya akan ditambahkan *hay* di akhir (*apple* menjadi *apple-hay*). Perhatikan detail tentang pengkodean UTF-8!
1. Dengan menggunakan hash map dan vector, buat antarmuka teks yang memungkinkan pengguna menambahkan nama karyawan ke sebuah departemen dalam perusahaan; misalnya, “Add Sally to Engineering” atau “Add Amir to Sales.” Kemudian, biarkan pengguna mengambil daftar semua orang dalam sebuah departemen atau semua orang di perusahaan berdasarkan departemen, diurutkan secara alfabetis.

Dokumentasi API pustaka standar menjelaskan method yang dimiliki vector, string, dan hash map yang akan membantu untuk latihan-latihan ini!

Kita sedang masuk ke program yang lebih kompleks di mana operasi bisa gagal, jadi ini adalah waktu yang tepat untuk membahas penanganan error. Kita akan membahasnya selanjutnya!

[validating-references-with-lifetimes]: ch10-03-lifetime-syntax.html#validating-references-with-lifetimes
[access]: #accessing-values-in-a-hash-map
[traits]: ch10-02-traits.html
