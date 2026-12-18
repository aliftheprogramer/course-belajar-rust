<!-- Old headings. Do not remove or links may break. -->

<a id="the-match-control-flow-operator"></a>

## Konstruksi Alur Kontrol `match`

Rust memiliki konstruksi alur kontrol yang sangat kuat bernama `match`, yang memungkinkanmu membandingkan sebuah nilai dengan serangkaian pola lalu menjalankan kode berdasarkan pola mana yang cocok. Pola dapat terdiri dari nilai literal, nama variabel, *wildcard*, dan banyak hal lainnya; [Bab 19][ch19-00-patterns]<!-- ignore --> membahas semua jenis pola yang berbeda dan apa fungsinya. Kekuatan `match` berasal dari keekspresifan pola-polanya dan fakta bahwa kompilator memastikan semua kemungkinan kasus ditangani.

Bayangkan sebuah ekspresi `match` seperti mesin pemilah koin: koin meluncur di sepanjang jalur dengan lubang-lubang berukuran berbeda di sepanjangnya, dan setiap koin jatuh melalui lubang pertama yang sesuai dengannya. Dengan cara yang sama, nilai melewati setiap pola dalam sebuah `match`, dan pada pola pertama yang “cocok” dengan nilai tersebut, nilai itu jatuh ke blok kode yang terkait untuk digunakan selama eksekusi.

Berbicara tentang koin, mari kita gunakan koin sebagai contoh menggunakan `match`! Kita dapat menulis sebuah fungsi yang menerima sebuah koin Amerika yang tidak diketahui jenisnya dan, dengan cara yang mirip seperti mesin penghitung tadi, menentukan koin apa itu dan mengembalikan nilainya dalam sen, seperti ditunjukkan pada Kode 6-3.

<figure class="listing" id="listing-6-3">


```rust
{{#rustdoc_include ../listings/ch06-enums-and-pattern-matching/listing-06-03/src/main.rs:here}}
```


<figcaption>Kode 6-3: Sebuah <em>enum</em> dan ekspresi <code>match</code> yang memiliki varian dari <em>enum</em> tersebut sebagai polanya</figcaption>
</figure>

Mari kita uraikan `match` dalam fungsi `value_in_cents`. Pertama, kita menulis kata kunci `match` diikuti dengan sebuah ekspresi, yang dalam kasus ini adalah nilai `coin`. Ini tampak sangat mirip dengan ekspresi kondisional yang digunakan dengan `if`, tetapi ada perbedaan besar: dengan `if`, kondisinya harus menghasilkan nilai Boolean, tetapi di sini, ia bisa bertipe apa pun. Tipe dari `coin` dalam contoh ini adalah *enum* `Coin` yang kita definisikan di baris pertama.

Selanjutnya adalah *match arm*. Sebuah *arm* memiliki dua bagian: sebuah pola dan beberapa kode. *Arm* pertama di sini memiliki pola berupa nilai `Coin::Penny`, lalu operator `=>` yang memisahkan pola dengan kode yang akan dijalankan. Kode dalam kasus ini hanyalah nilai `1`. Setiap *arm* dipisahkan dari *arm* berikutnya dengan koma.

Ketika ekspresi `match` dijalankan, ia membandingkan nilai hasilnya dengan pola dari setiap *arm*, secara berurutan. Jika sebuah pola cocok dengan nilai tersebut, kode yang terkait dengan pola itu akan dieksekusi. Jika pola tersebut tidak cocok dengan nilai, eksekusi berlanjut ke *arm* berikutnya, seperti halnya pada mesin pemilah koin. Kita dapat memiliki sebanyak *arm* yang kita butuhkan: pada Kode 6-3, `match` kita memiliki empat *arm*.

Kode yang terkait dengan setiap *arm* adalah sebuah ekspresi, dan nilai hasil dari ekspresi pada *arm* yang cocok adalah nilai yang dikembalikan untuk keseluruhan ekspresi `match`.

Kita biasanya tidak menggunakan kurung kurawal jika kode pada *match arm* pendek, seperti pada Kode 6-3 di mana setiap *arm* hanya mengembalikan sebuah nilai. Jika kamu ingin menjalankan beberapa baris kode dalam sebuah *match arm*, kamu harus menggunakan kurung kurawal, dan koma setelah *arm* menjadi opsional. Sebagai contoh, kode berikut mencetak “Lucky penny!” setiap kali *method* dipanggil dengan `Coin::Penny`, tetapi tetap mengembalikan nilai terakhir dari blok, yaitu `1`:

```rust
{{#rustdoc_include ../listings/ch06-enums-and-pattern-matching/no-listing-08-match-arm-multiple-lines/src/main.rs:here}}
```

### Pola yang Mengikat ke Nilai

Fitur lain yang berguna dari *match arm* adalah bahwa mereka dapat mengikat (*bind*) ke bagian-bagian dari nilai yang cocok dengan pola. Inilah cara kita dapat mengekstrak nilai dari varian *enum*.

Sebagai contoh, mari kita ubah salah satu varian *enum* kita agar menyimpan data di dalamnya. Dari tahun 1999 hingga 2008, Amerika Serikat mencetak koin seperempat dolar (*quarter*) dengan desain yang berbeda untuk setiap dari 50 negara bagian di salah satu sisinya. Tidak ada koin lain yang memiliki desain negara bagian, sehingga hanya *quarter* yang memiliki nilai tambahan ini. Kita dapat menambahkan informasi ini ke `enum` kita dengan mengubah varian `Quarter` agar menyertakan nilai `UsState` yang tersimpan di dalamnya, dan kita telah melakukannya di Kode 6-4.

<figure class="listing" id="listing-6-4">


```rust
{{#rustdoc_include ../listings/ch06-enums-and-pattern-matching/listing-06-04/src/main.rs:here}}
```


<figcaption>Kode 6-4: Sebuah <em>enum</em> <code>Coin</code> di mana varian <code>Quarter</code> juga menyimpan sebuah nilai <code>UsState</code></figcaption>
</figure>

Bayangkan seorang teman sedang mencoba mengumpulkan semua 50 *quarter* negara bagian. Sambil kita memilah uang receh kita berdasarkan jenis koin, kita juga akan menyebutkan nama negara bagian yang terkait dengan setiap *quarter* sehingga jika itu adalah salah satu yang tidak dimiliki teman kita, mereka bisa menambahkannya ke koleksi mereka.

Dalam ekspresi `match` untuk kode ini, kita menambahkan sebuah variabel bernama `state` ke dalam pola yang cocok dengan nilai varian `Coin::Quarter`. Ketika sebuah `Coin::Quarter` cocok, variabel `state` akan terikat ke nilai negara bagian dari *quarter* tersebut. Kemudian, kita dapat menggunakan `state` dalam kode untuk *arm* tersebut, seperti berikut:

```rust
{{#rustdoc_include ../listings/ch06-enums-and-pattern-matching/no-listing-09-variable-in-pattern/src/main.rs:here}}
```

Jika kita memanggil `value_in_cents(Coin::Quarter(UsState::Alaska))`, `coin` akan bernilai `Coin::Quarter(UsState::Alaska)`. Ketika kita membandingkan nilai itu dengan setiap *match arm*, tidak ada yang cocok sampai kita mencapai `Coin::Quarter(state)`. Pada titik itu, pengikatan untuk `state` akan bernilai `UsState::Alaska`. Kita kemudian dapat menggunakan pengikatan itu dalam ekspresi `println!`, sehingga kita mendapatkan nilai negara bagian di dalam varian `Quarter` dari *enum* `Coin`.

<!-- Old headings. Do not remove or links may break. -->

<a id="matching-with-optiont"></a>

### Pola `match` untuk `Option<T>`

Pada bagian sebelumnya, kita ingin mendapatkan nilai `T` di dalam kasus `Some` ketika menggunakan `Option<T>`; kita juga bisa menangani `Option<T>` menggunakan `match`, seperti yang kita lakukan dengan *enum* `Coin`! Alih-alih membandingkan koin, kita akan membandingkan varian dari `Option<T>`, tetapi cara kerja ekspresi `match` tetap sama.

Misalkan kita ingin menulis sebuah fungsi yang menerima `Option<i32>` dan, jika ada nilai di dalamnya, menambahkan 1 ke nilai tersebut. Jika tidak ada nilai di dalamnya, fungsi harus mengembalikan nilai `None` dan tidak mencoba melakukan operasi apa pun.

Fungsi ini sangat mudah ditulis berkat `match`, dan akan terlihat seperti Kode 6-5.

<figure class="listing" id="listing-6-5">


```rust
{{#rustdoc_include ../listings/ch06-enums-and-pattern-matching/listing-06-05/src/main.rs:here}}
```


<figcaption>Kode 6-5: Sebuah fungsi yang menggunakan ekspresi <code>match</code> pada <code>Option&lt;i32&gt;</code></figcaption>
</figure>

Mari kita periksa lebih detail eksekusi pertama dari `plus_one`. Ketika kita memanggil `plus_one(five)`, variabel `x` di dalam badan `plus_one` akan bernilai `Some(5)`. Kemudian kita membandingkannya dengan setiap *match arm*:

```rust,ignore
{{#rustdoc_include ../listings/ch06-enums-and-pattern-matching/listing-06-05/src/main.rs:first_arm}}
```

Nilai `Some(5)` tidak cocok dengan pola `None`, sehingga kita lanjut ke *arm* berikutnya:

```rust,ignore
{{#rustdoc_include ../listings/ch06-enums-and-pattern-matching/listing-06-05/src/main.rs:second_arm}}
```

Apakah `Some(5)` cocok dengan `Some(i)`? Ya! Kita memiliki varian yang sama. `i` terikat ke nilai yang terkandung dalam `Some`, sehingga `i` bernilai `5`. Kode dalam *match arm* tersebut kemudian dieksekusi, jadi kita menambahkan 1 ke nilai `i` dan membuat nilai `Some` baru dengan total `6` di dalamnya.

Sekarang mari kita pertimbangkan pemanggilan kedua dari `plus_one` di Kode 6-5, di mana `x` bernilai `None`. Kita masuk ke `match` dan membandingkannya dengan *arm* pertama:

```rust,ignore
{{#rustdoc_include ../listings/ch06-enums-and-pattern-matching/listing-06-05/src/main.rs:first_arm}}
```

Ini cocok! Tidak ada nilai untuk ditambahkan, sehingga program berhenti dan mengembalikan nilai `None` di sisi kanan `=>`. Karena *arm* pertama cocok, tidak ada *arm* lain yang dibandingkan.

Menggabungkan `match` dan *enum* sangat berguna dalam banyak situasi. Kamu akan sering melihat pola ini dalam kode Rust: `match` terhadap sebuah *enum*, mengikat sebuah variabel ke data di dalamnya, lalu menjalankan kode berdasarkan itu. Pada awalnya memang agak rumit, tetapi setelah kamu terbiasa, kamu akan berharap memiliki fitur ini di semua bahasa. Pola ini selalu menjadi favorit para pengguna.

### Pencocokan Harus Lengkap (*Exhaustive*)

Ada satu aspek lain dari `match` yang perlu kita bahas: pola-pola di setiap *arm* harus mencakup semua kemungkinan. Perhatikan versi fungsi `plus_one` kita ini, yang memiliki bug dan tidak akan terkompilasi:

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch06-enums-and-pattern-matching/no-listing-10-non-exhaustive-match/src/main.rs:here}}
```

Kita tidak menangani kasus `None`, sehingga kode ini akan menyebabkan bug. Untungnya, ini adalah bug yang Rust tahu cara menangkapnya. Jika kita mencoba mengompilasi kode ini, kita akan mendapatkan error ini:

```console
{{#include ../listings/ch06-enums-and-pattern-matching/no-listing-10-non-exhaustive-match/output.txt}}
```

Rust tahu bahwa kita belum mencakup setiap kemungkinan kasus dan bahkan tahu pola mana yang kita lupakan! *Match* di Rust bersifat _exhaustive_: kita harus mencakup setiap kemungkinan agar kode tersebut valid. Terutama dalam kasus `Option<T>`, ketika Rust mencegah kita lupa menangani kasus `None` secara eksplisit, ia melindungi kita dari menganggap bahwa kita memiliki sebuah nilai padahal mungkin nilainya *null*, sehingga membuat kesalahan satu miliar dolar yang dibahas sebelumnya menjadi tidak mungkin terjadi.

### Pola Catch-All dan Placeholder `_`

Dengan menggunakan *enum*, kita juga bisa mengambil tindakan khusus untuk beberapa nilai tertentu, tetapi untuk semua nilai lainnya mengambil satu tindakan default. Bayangkan kita sedang mengimplementasikan sebuah permainan di mana, jika kamu mendapatkan angka 3 saat melempar dadu, pemainmu tidak bergerak melainkan mendapatkan topi baru yang keren. Jika kamu mendapatkan angka 7, pemainmu kehilangan topi kerennya. Untuk semua nilai lainnya, pemainmu bergerak sejumlah petak itu di papan permainan. Berikut adalah `match` yang mengimplementasikan logika tersebut, dengan hasil lemparan dadu ditulis langsung (*hardcoded*) alih-alih nilai acak, dan semua logika lainnya diwakili oleh fungsi tanpa badan karena mengimplementasikannya secara nyata berada di luar cakupan contoh ini:

```rust
{{#rustdoc_include ../listings/ch06-enums-and-pattern-matching/no-listing-15-binding-catchall/src/main.rs:here}}
```

Untuk dua *arm* pertama, polanya adalah nilai literal `3` dan `7`. Untuk *arm* terakhir yang mencakup setiap kemungkinan nilai lainnya, polanya adalah variabel yang kita beri nama `other`. Kode yang dijalankan untuk *arm* `other` menggunakan variabel tersebut dengan meneruskannya ke fungsi `move_player`.

Kode ini terkompilasi, meskipun kita belum mencantumkan semua kemungkinan nilai yang bisa dimiliki oleh `u8`, karena pola terakhir akan mencocokkan semua nilai yang tidak secara spesifik tercantum. Pola *catch-all* ini memenuhi persyaratan bahwa `match` harus lengkap. Perhatikan bahwa kita harus menempatkan *arm catch-all* di bagian akhir karena pola dievaluasi secara berurutan. Jika kita menaruh *arm catch-all* lebih awal, *arm-arm* lainnya tidak akan pernah dijalankan, sehingga Rust akan memberi peringatan kepada kita jika kita menambahkan *arm* setelah sebuah *catch-all*!

Rust juga memiliki pola yang dapat kita gunakan ketika kita menginginkan *catch-all* tetapi tidak ingin *menggunakan* nilai dalam pola *catch-all* tersebut: `_` adalah pola khusus yang cocok dengan nilai apa pun dan tidak mengikat ke nilai tersebut. Ini memberi tahu Rust bahwa kita tidak akan menggunakan nilai tersebut, sehingga Rust tidak akan memberi peringatan tentang variabel yang tidak digunakan.

Mari kita ubah aturan permainannya: sekarang, jika kamu mendapatkan sesuatu selain 3 atau 7, kamu harus melempar lagi. Kita tidak lagi perlu menggunakan nilai *catch-all*, jadi kita dapat mengubah kode kita untuk menggunakan `_` alih-alih variabel bernama `other`:

```rust
{{#rustdoc_include ../listings/ch06-enums-and-pattern-matching/no-listing-16-underscore-catchall/src/main.rs:here}}
```

Contoh ini juga memenuhi persyaratan kelengkapan, karena kita secara eksplisit mengabaikan semua nilai lainnya di *arm* terakhir; kita tidak melewatkan apa pun.

Terakhir, kita akan mengubah aturan permainan sekali lagi sehingga tidak ada yang terjadi pada giliranmu jika kamu mendapatkan sesuatu selain 3 atau 7. Kita dapat mengekspresikannya dengan menggunakan nilai *unit* (tipe *tuple* kosong yang kita sebutkan di bagian [“Tipe Tuple”][tuples]<!-- ignore -->) sebagai kode yang menyertai *arm* `_`:

```rust
{{#rustdoc_include ../listings/ch06-enums-and-pattern-matching/no-listing-17-underscore-unit/src/main.rs:here}}
```

Di sini, kita memberi tahu Rust secara eksplisit bahwa kita tidak akan menggunakan nilai lain apa pun yang tidak cocok dengan pola di *arm* sebelumnya, dan kita tidak ingin menjalankan kode apa pun dalam kasus ini.

Ada lebih banyak hal tentang pola dan pencocokan yang akan kita bahas di [Bab 19][ch19-00-patterns]<!-- ignore -->. Untuk saat ini, kita akan melanjutkan ke sintaks `if let`, yang dapat berguna dalam situasi di mana ekspresi `match` terasa agak bertele-tele.

[tuples]: ch03-02-data-types.html#the-tuple-type
[ch19-00-patterns]: ch19-00-patterns.html
