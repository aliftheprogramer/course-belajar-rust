## Lampiran C: Trait yang Dapat Diturunkan

Di berbagai bagian buku ini, kita sudah membahas atribut `derive`, yang dapat kamu terapkan pada definisi struct atau enum. Atribut `derive` menghasilkan kode yang mengimplementasikan sebuah trait dengan implementasi default-nya sendiri pada tipe yang kamu beri anotasi sintaks `derive`.

Di lampiran ini, kita menyediakan referensi dari semua trait di pustaka standar yang dapat kamu gunakan dengan `derive`. Setiap bagian membahas:

- Operator dan method apa saja yang akan diaktifkan dengan men-derive trait ini
- Apa yang dilakukan implementasi trait yang disediakan oleh `derive`
- Apa arti dari mengimplementasikan trait tersebut pada sebuah tipe
- Kondisi ketika kamu boleh atau tidak boleh mengimplementasikan trait tersebut
- Contoh operasi yang memerlukan trait tersebut

Jika kamu menginginkan perilaku yang berbeda dari yang disediakan oleh atribut `derive`, lihat [dokumentasi pustaka standar](../std/index.html)<!-- ignore --> untuk setiap trait guna mendapatkan rincian cara mengimplementasikannya secara manual.

Trait-trait yang tercantum di sini adalah satu-satunya trait dari pustaka standar yang dapat diimplementasikan pada tipemu menggunakan `derive`. Trait lain dalam pustaka standar tidak memiliki perilaku default yang masuk akal, jadi kamu sendiri yang perlu mengimplementasikannya dengan cara yang sesuai dengan tujuanmu.

Contoh trait yang tidak dapat di-derive adalah `Display`, yang menangani pemformatan untuk pengguna akhir. Kamu harus selalu mempertimbangkan cara yang tepat untuk menampilkan sebuah tipe kepada pengguna akhir. Bagian mana dari tipe tersebut yang boleh dilihat pengguna akhir? Bagian mana yang menurut mereka relevan? Format data seperti apa yang paling relevan bagi mereka? Kompilator Rust tidak memiliki wawasan ini, sehingga ia tidak dapat memberikan perilaku default yang tepat untukmu.

Daftar trait yang dapat di-derive dalam lampiran ini tidak lengkap. Pustaka dapat mengimplementasikan `derive` untuk trait mereka sendiri, sehingga daftar trait yang dapat kamu gunakan dengan `derive` benar-benar terbuka. Mengimplementasikan `derive` melibatkan penggunaan procedural macro, yang dibahas di bagian [“Custom `derive` Macros”][custom-derive-macros]<!-- ignore --> pada Bab 20.

### `Debug` untuk Keluaran bagi Programmer

Trait `Debug` memungkinkan pemformatan debug dalam string format, yang kamu tandai dengan menambahkan `:?` di dalam placeholder `{}`.

Trait `Debug` memungkinkanmu mencetak instance dari sebuah tipe untuk keperluan debugging, sehingga kamu dan programmer lain yang menggunakan tipemu dapat memeriksa sebuah instance pada titik tertentu selama eksekusi program.

Trait `Debug` diperlukan, misalnya, dalam penggunaan makro `assert_eq!`. Makro ini mencetak nilai instance yang diberikan sebagai argumen jika assertion kesetaraan gagal, sehingga programmer dapat melihat mengapa kedua instance tersebut tidak sama.

### `PartialEq` dan `Eq` untuk Perbandingan Kesetaraan

Trait `PartialEq` memungkinkanmu membandingkan instance dari sebuah tipe untuk memeriksa kesetaraan, dan memungkinkan penggunaan operator `==` dan `!=`.

Men-derive `PartialEq` mengimplementasikan method `eq`. Ketika `PartialEq` di-derive pada struct, dua instance dianggap sama hanya jika _semua_ field-nya sama, dan instance dianggap tidak sama jika _salah satu_ field-nya tidak sama. Ketika di-derive pada enum, setiap varian sama dengan dirinya sendiri dan tidak sama dengan varian lainnya.

Trait `PartialEq` diperlukan, misalnya, dengan penggunaan makro `assert_eq!`, yang perlu dapat membandingkan dua instance dari sebuah tipe untuk memeriksa kesetaraan.

Trait `Eq` tidak memiliki method. Tujuannya adalah untuk memberi sinyal bahwa untuk setiap nilai dari tipe yang diberi anotasi, nilai tersebut sama dengan dirinya sendiri. Trait `Eq` hanya dapat diterapkan pada tipe yang juga mengimplementasikan `PartialEq`, meskipun tidak semua tipe yang mengimplementasikan `PartialEq` dapat mengimplementasikan `Eq`. Salah satu contohnya adalah tipe bilangan floating-point: implementasi bilangan floating-point menyatakan bahwa dua instance dari nilai not-a-number (`NaN`) tidak sama satu sama lain.

Contoh kapan `Eq` diperlukan adalah untuk kunci dalam `HashMap<K, V>`, agar `HashMap<K, V>` dapat mengetahui apakah dua kunci itu sama.

### `PartialOrd` dan `Ord` untuk Perbandingan Urutan

Trait `PartialOrd` memungkinkanmu membandingkan instance dari sebuah tipe untuk keperluan pengurutan. Tipe yang mengimplementasikan `PartialOrd` dapat digunakan dengan operator `<`, `>`, `<=`, dan `>=`. Kamu hanya dapat menerapkan trait `PartialOrd` pada tipe yang juga mengimplementasikan `PartialEq`.

Men-derive `PartialOrd` mengimplementasikan method `partial_cmp`, yang mengembalikan `Option<Ordering>` yang akan bernilai `None` ketika nilai yang diberikan tidak menghasilkan urutan. Contoh nilai yang tidak menghasilkan urutan, meskipun sebagian besar nilai dari tipe tersebut dapat dibandingkan, adalah nilai floating point `NaN`. Memanggil `partial_cmp` dengan bilangan floating-point apa pun dan nilai floating-point `NaN` akan mengembalikan `None`.

Ketika di-derive pada struct, `PartialOrd` membandingkan dua instance dengan membandingkan nilai di setiap field, sesuai urutan kemunculan field dalam definisi struct. Ketika di-derive pada enum, varian enum yang dideklarasikan lebih awal dalam definisi enum dianggap lebih kecil daripada varian yang dicantumkan setelahnya.

Trait `PartialOrd` diperlukan, misalnya, untuk method `gen_range` dari crate `rand`, yang menghasilkan nilai acak dalam rentang yang ditentukan oleh sebuah ekspresi rentang.

Trait `Ord` memungkinkanmu mengetahui bahwa untuk dua nilai apa pun dari tipe yang diberi anotasi, akan selalu ada urutan yang valid. Trait `Ord` mengimplementasikan method `cmp`, yang mengembalikan `Ordering` alih-alih `Option<Ordering>` karena urutan yang valid selalu mungkin. Kamu hanya dapat menerapkan trait `Ord` pada tipe yang juga mengimplementasikan `PartialOrd` dan `Eq` (dan `Eq` memerlukan `PartialEq`). Ketika di-derive pada struct dan enum, `cmp` berperilaku sama seperti implementasi `partial_cmp` yang di-derive pada `PartialOrd`.

Contoh kapan `Ord` diperlukan adalah ketika menyimpan nilai dalam `BTreeSet<T>`, sebuah struktur data yang menyimpan data berdasarkan urutan pengurutan nilainya.

### `Clone` dan `Copy` untuk Menggandakan Nilai

Trait `Clone` memungkinkanmu membuat salinan dalam (*deep copy*) dari sebuah nilai secara eksplisit, dan proses penggandaan tersebut mungkin melibatkan eksekusi kode sembarang dan penyalinan data di *heap*. Lihat bagian [“Variables and Data Interacting with Clone”][variables-and-data-interacting-with-clone]<!-- ignore --> di Bab 4 untuk informasi lebih lanjut tentang `Clone`.

Men-derive `Clone` mengimplementasikan method `clone`, yang ketika diimplementasikan untuk seluruh tipe, memanggil `clone` pada setiap bagian dari tipe tersebut. Ini berarti semua field atau nilai dalam tipe tersebut juga harus mengimplementasikan `Clone` agar dapat men-derive `Clone`.

Contoh kapan `Clone` diperlukan adalah ketika memanggil method `to_vec` pada sebuah slice. Slice tidak memiliki instance tipe yang dikandungnya, tetapi vector yang dikembalikan oleh `to_vec` perlu memiliki instance-instance tersebut, jadi `to_vec` memanggil `clone` pada setiap item. Dengan demikian, tipe yang disimpan dalam slice harus mengimplementasikan `Clone`.

Trait `Copy` memungkinkanmu menggandakan sebuah nilai hanya dengan menyalin bit yang tersimpan di *stack*; tidak diperlukan eksekusi kode sembarang. Lihat bagian [“Stack-Only Data: Copy”][stack-only-data-copy]<!-- ignore --> di Bab 4 untuk informasi lebih lanjut tentang `Copy`.

Trait `Copy` tidak mendefinisikan method apa pun untuk mencegah programmer menimpa method tersebut dan melanggar asumsi bahwa tidak ada kode sembarang yang dijalankan. Dengan begitu, semua programmer dapat berasumsi bahwa menyalin sebuah nilai akan sangat cepat.

Kamu dapat men-derive `Copy` pada tipe apa pun yang seluruh bagiannya mengimplementasikan `Copy`. Tipe yang mengimplementasikan `Copy` juga harus mengimplementasikan `Clone`, karena tipe yang mengimplementasikan `Copy` memiliki implementasi `Clone` yang sepele, yang melakukan tugas yang sama dengan `Copy`.

Trait `Copy` jarang diperlukan; tipe yang mengimplementasikan `Copy` memiliki optimisasi yang tersedia, yang berarti kamu tidak perlu memanggil `clone`, sehingga kode menjadi lebih ringkas.

Semua hal yang dapat dilakukan dengan `Copy` juga dapat dicapai dengan `Clone`, tetapi kodenya mungkin lebih lambat atau harus menggunakan `clone` di beberapa tempat.

### `Hash` untuk Memetakan Sebuah Nilai ke Nilai dengan Ukuran Tetap

Trait `Hash` memungkinkanmu mengambil sebuah instance dari tipe dengan ukuran sembarang dan memetakan instance tersebut ke nilai dengan ukuran tetap menggunakan fungsi hash. Men-derive `Hash` mengimplementasikan method `hash`. Implementasi `hash` yang di-derive menggabungkan hasil pemanggilan `hash` pada setiap bagian dari tipe tersebut, yang berarti semua field atau nilai juga harus mengimplementasikan `Hash` agar dapat men-derive `Hash`.

Contoh kapan `Hash` diperlukan adalah dalam menyimpan kunci di `HashMap<K, V>` agar data dapat disimpan secara efisien.

### `Default` untuk Nilai Default

Trait `Default` memungkinkanmu membuat nilai default untuk sebuah tipe. Men-derive `Default` mengimplementasikan fungsi `default`. Implementasi fungsi `default` yang di-derive memanggil fungsi `default` pada setiap bagian dari tipe tersebut, yang berarti semua field atau nilai dalam tipe tersebut juga harus mengimplementasikan `Default` agar dapat men-derive `Default`.

Fungsi `Default::default` biasanya digunakan bersama sintaks pembaruan struct yang dibahas di bagian [“Creating Instances from Other Instances with Struct Update Syntax”][creating-instances-from-other-instances-with-struct-update-syntax]<!-- ignore --> di Bab 5. Kamu dapat menyesuaikan beberapa field dari sebuah struct, lalu mengatur dan menggunakan nilai default untuk sisa field-nya dengan menggunakan `..Default::default()`.

Trait `Default` diperlukan ketika kamu menggunakan method `unwrap_or_default` pada instance `Option<T>`, misalnya. Jika `Option<T>` bernilai `None`, method `unwrap_or_default` akan mengembalikan hasil dari `Default::default` untuk tipe `T` yang tersimpan dalam `Option<T>`.

[creating-instances-from-other-instances-with-struct-update-syntax]: ch05-01-defining-structs.html#creating-instances-from-other-instances-with-struct-update-syntax
[stack-only-data-copy]: ch04-01-what-is-ownership.html#stack-only-data-copy
[variables-and-data-interacting-with-clone]: ch04-01-what-is-ownership.html#variables-and-data-interacting-with-clone
[custom-derive-macros]: ch20-05-macros.html#custom-derive-macros
