## Mendefinisikan *Enum*

Jika *struct* memberimu cara untuk mengelompokkan field dan data yang terkait, seperti `Rectangle` dengan `width` dan `height`-nya, *enum* memberimu cara untuk menyatakan bahwa sebuah nilai adalah salah satu dari sekumpulan nilai yang mungkin. Sebagai contoh, kita mungkin ingin menyatakan bahwa `Rectangle` adalah salah satu dari sekumpulan bentuk yang mungkin, yang juga mencakup `Circle` dan `Triangle`. Untuk melakukan ini, Rust memungkinkan kita menyandikan kemungkinan-kemungkinan tersebut sebagai sebuah *enum*.

Mari kita lihat sebuah situasi yang mungkin ingin kita nyatakan dalam kode dan melihat mengapa *enum* berguna dan lebih tepat daripada *struct* dalam kasus ini. Misalkan kita perlu bekerja dengan alamat IP. Saat ini, ada dua standar utama yang digunakan untuk alamat IP: versi empat dan versi enam. Karena ini adalah satu-satunya kemungkinan alamat IP yang akan ditemui program kita, kita dapat _meng-enumerasi_ semua varian yang mungkin, dan dari sanalah enumerasi mendapatkan namanya.

Setiap alamat IP bisa berupa alamat versi empat atau versi enam, tetapi tidak keduanya pada saat yang bersamaan. Sifat alamat IP ini membuat struktur data *enum* sesuai, karena sebuah nilai *enum* hanya bisa menjadi salah satu dari variannya. Alamat versi empat maupun versi enam pada dasarnya tetaplah alamat IP, sehingga keduanya seharusnya diperlakukan sebagai tipe yang sama ketika kode menangani situasi yang berlaku untuk jenis alamat IP apa pun.

Kita bisa menyatakan konsep ini dalam kode dengan mendefinisikan sebuah enumerasi `IpAddrKind` dan mencantumkan jenis-jenis yang mungkin dari alamat IP, yaitu `V4` dan `V6`. Ini adalah varian dari *enum* tersebut:

```rust
{{#rustdoc_include ../listings/ch06-enums-and-pattern-matching/no-listing-01-defining-enums/src/main.rs:def}}
```

`IpAddrKind` sekarang menjadi tipe data kustom yang dapat kita gunakan di bagian lain dari kode kita.

### Nilai *Enum*

Kita dapat membuat *instance* dari masing-masing dari dua varian `IpAddrKind` seperti ini:

```rust
{{#rustdoc_include ../listings/ch06-enums-and-pattern-matching/no-listing-01-defining-enums/src/main.rs:instance}}
```

Perhatikan bahwa varian dari *enum* berada dalam *namespace* di bawah identifiernya, dan kita menggunakan tanda titik dua ganda untuk memisahkan keduanya. Ini berguna karena sekarang kedua nilai `IpAddrKind::V4` dan `IpAddrKind::V6` memiliki tipe yang sama: `IpAddrKind`. Dengan begitu, kita dapat, misalnya, mendefinisikan sebuah fungsi yang menerima `IpAddrKind` apa pun:

```rust
{{#rustdoc_include ../listings/ch06-enums-and-pattern-matching/no-listing-01-defining-enums/src/main.rs:fn}}
```

Dan kita dapat memanggil fungsi ini dengan salah satu dari varian tersebut:

```rust
{{#rustdoc_include ../listings/ch06-enums-and-pattern-matching/no-listing-01-defining-enums/src/main.rs:fn_call}}
```

Menggunakan *enum* memiliki keuntungan yang lebih banyak lagi. Jika kita memikirkan lebih lanjut tentang tipe alamat IP kita, saat ini kita belum memiliki cara untuk menyimpan *data* alamat IP yang sebenarnya; kita hanya tahu *jenis*-nya. Mengingat kamu baru saja mempelajari *struct* di Bab 5, kamu mungkin tergoda untuk mengatasi masalah ini dengan *struct* seperti ditunjukkan pada Kode 6-1.

<figure class="listing" id="listing-6-1">


```rust
{{#rustdoc_include ../listings/ch06-enums-and-pattern-matching/listing-06-01/src/main.rs:here}}
```


<figcaption>Kode 6-1: Menyimpan data dan varian <code>IpAddrKind</code> dari sebuah alamat IP menggunakan <code>struct</code></figcaption>
</figure>

Di sini, kita telah mendefinisikan sebuah *struct* `IpAddr` yang memiliki dua field: field `kind` yang bertipe `IpAddrKind` (*enum* yang sudah kita definisikan sebelumnya) dan field `address` yang bertipe `String`. Kita memiliki dua *instance* dari *struct* ini. Yang pertama adalah `home`, dan ia memiliki nilai `IpAddrKind::V4` sebagai `kind`-nya dengan data alamat `127.0.0.1`. *Instance* kedua adalah `loopback`. Ia memiliki varian lain dari `IpAddrKind` sebagai nilai `kind`, yaitu `V6`, dan memiliki alamat `::1` yang terkait dengannya. Kita telah menggunakan *struct* untuk mengemas nilai `kind` dan `address` menjadi satu, sehingga sekarang varian tersebut terkait dengan nilainya.

Namun, merepresentasikan konsep yang sama hanya dengan *enum* jauh lebih ringkas: alih-alih *enum* di dalam *struct*, kita dapat meletakkan data langsung di dalam setiap varian *enum*. Definisi baru dari *enum* `IpAddr` ini menyatakan bahwa baik varian `V4` maupun `V6` akan memiliki nilai `String` yang terkait:

```rust
{{#rustdoc_include ../listings/ch06-enums-and-pattern-matching/no-listing-02-enum-with-data/src/main.rs:here}}
```

Kita langsung melampirkan data ke setiap varian *enum*, sehingga tidak perlu *struct* tambahan. Di sini, juga lebih mudah untuk melihat detail lain tentang cara kerja *enum*: nama dari setiap varian *enum* yang kita definisikan juga menjadi fungsi yang membuat sebuah *instance* dari *enum* tersebut. Artinya, `IpAddr::V4()` adalah pemanggilan fungsi yang menerima argumen `String` dan mengembalikan sebuah *instance* dari tipe `IpAddr`. Kita secara otomatis mendapatkan fungsi konstruktor ini sebagai hasil dari mendefinisikan *enum*.

Ada keuntungan lain dalam menggunakan *enum* dibandingkan *struct*: setiap varian dapat memiliki tipe dan jumlah data terkait yang berbeda. Alamat IP versi empat akan selalu memiliki empat komponen numerik dengan nilai antara 0 dan 255. Jika kita ingin menyimpan alamat `V4` sebagai empat nilai `u8` tetapi tetap merepresentasikan alamat `V6` sebagai satu nilai `String`, kita tidak akan bisa melakukannya dengan *struct*. *Enum* menangani kasus ini dengan mudah:

```rust
{{#rustdoc_include ../listings/ch06-enums-and-pattern-matching/no-listing-03-variants-with-different-data/src/main.rs:here}}
```

Kita sudah menunjukkan beberapa cara berbeda untuk mendefinisikan struktur data untuk menyimpan alamat IP versi empat dan versi enam. Namun, ternyata keinginan untuk menyimpan alamat IP dan menyandikan jenisnya adalah hal yang sangat umum, sehingga [pustaka standar sudah memiliki definisi yang bisa kita gunakan!][IpAddr]<!-- ignore --> Mari kita lihat bagaimana pustaka standar mendefinisikan `IpAddr`. Pustaka standar memiliki *enum* dan varian yang persis sama seperti yang sudah kita definisikan dan gunakan, tetapi ia menyematkan data alamat di dalam varian dalam bentuk dua *struct* berbeda, yang didefinisikan secara berbeda untuk setiap varian:

```rust
struct Ipv4Addr {
    // --snip--
}

struct Ipv6Addr {
    // --snip--
}

enum IpAddr {
    V4(Ipv4Addr),
    V6(Ipv6Addr),
}
```

Kode ini memperlihatkan bahwa kamu dapat menempatkan jenis data apa pun di dalam varian *enum*: misalnya string, tipe numerik, atau *struct*. Kamu bahkan bisa menyertakan *enum* lain! Selain itu, tipe-tipe di pustaka standar sering kali tidak jauh lebih rumit daripada yang mungkin kamu buat sendiri.

Perhatikan bahwa meskipun pustaka standar berisi definisi untuk `IpAddr`, kita tetap bisa membuat dan menggunakan definisi kita sendiri tanpa konflik, karena kita belum memasukkan definisi dari pustaka standar ke dalam *scope* kita. Kita akan membahas lebih lanjut tentang memasukkan tipe ke dalam *scope* di Bab 7.

Mari kita lihat contoh *enum* lain di Kode 6-2: yang ini memiliki berbagai macam tipe yang tertanam dalam variannya.

<figure class="listing" id="listing-6-2">


```rust
{{#rustdoc_include ../listings/ch06-enums-and-pattern-matching/listing-06-02/src/main.rs:here}}
```


<figcaption>Kode 6-2: Sebuah <em>enum</em> <code>Message</code> yang setiap variannya menyimpan jumlah dan tipe nilai yang berbeda-beda</figcaption>
</figure>

*Enum* ini memiliki empat varian dengan tipe yang berbeda:

- `Quit`: Tidak memiliki data sama sekali
- `Move`: Memiliki field yang bernama, seperti *struct*
- `Write`: Menyertakan sebuah `String` tunggal
- `ChangeColor`: Menyertakan tiga nilai `i32`

Mendefinisikan *enum* dengan varian seperti yang ada di Kode 6-2 mirip dengan mendefinisikan berbagai jenis definisi *struct*, hanya saja *enum* tidak menggunakan kata kunci `struct` dan semua varian dikelompokkan di bawah tipe `Message`. *Struct* berikut dapat menyimpan data yang sama dengan varian *enum* sebelumnya:

```rust
{{#rustdoc_include ../listings/ch06-enums-and-pattern-matching/no-listing-04-structs-similar-to-message-enum/src/main.rs:here}}
```

Tetapi jika kita menggunakan *struct* yang berbeda-beda, yang masing-masing memiliki tipenya sendiri, kita tidak akan semudah itu mendefinisikan sebuah fungsi yang menerima salah satu jenis pesan ini seperti yang bisa kita lakukan dengan *enum* `Message` yang didefinisikan di Kode 6-2, yang merupakan satu tipe tunggal.

Ada satu kesamaan lagi antara *enum* dan *struct*: sama seperti kita dapat mendefinisikan *method* pada *struct* menggunakan `impl`, kita juga dapat mendefinisikan *method* pada *enum*. Berikut adalah sebuah *method* bernama `call` yang dapat kita definisikan pada *enum* `Message` kita:

```rust
{{#rustdoc_include ../listings/ch06-enums-and-pattern-matching/no-listing-05-methods-on-enums/src/main.rs:here}}
```

Badan *method* akan menggunakan `self` untuk mendapatkan nilai tempat kita memanggil *method* tersebut. Dalam contoh ini, kita telah membuat sebuah variabel `m` yang bernilai `Message::Write(String::from("hello"))`, dan itulah yang akan menjadi `self` di dalam badan *method* `call` ketika `m.call()` dijalankan.

Mari kita lihat *enum* lain di pustaka standar yang sangat umum dan berguna: `Option`.

<!-- Old headings. Do not remove or links may break. -->

<a id="the-option-enum-and-its-advantages-over-null-values"></a>

### *Enum* `Option`

Bagian ini membahas studi kasus tentang `Option`, yaitu *enum* lain yang didefinisikan oleh pustaka standar. Tipe `Option` merepresentasikan skenario yang sangat umum, yaitu ketika sebuah nilai bisa berupa sesuatu, atau bisa juga tidak ada apa-apa.

Misalnya, jika kamu meminta item pertama dari sebuah *list* yang tidak kosong, kamu akan mendapatkan sebuah nilai. Jika kamu meminta item pertama dari *list* yang kosong, kamu tidak akan mendapatkan apa-apa. Mengungkapkan konsep ini dalam istilah sistem tipe berarti kompilator dapat memeriksa apakah kamu sudah menangani semua kasus yang seharusnya kamu tangani; fungsi ini dapat mencegah bug yang sangat umum terjadi di bahasa pemrograman lain.

Desain bahasa pemrograman sering kali dipikirkan dalam hal fitur apa saja yang disertakan, tetapi fitur yang dikecualikan juga penting. Rust tidak memiliki fitur *null* seperti yang dimiliki banyak bahasa lain. *Null* adalah sebuah nilai yang berarti tidak ada nilai di sana. Di bahasa yang memiliki *null*, variabel selalu bisa berada dalam salah satu dari dua keadaan: *null* atau *not-null*.

Dalam presentasinya pada tahun 2009 yang berjudul “Null References: The Billion Dollar Mistake,” Tony Hoare, penemu *null*, pernah mengatakan:

> Saya menyebutnya kesalahan senilai satu miliar dolar. Pada saat itu, saya sedang merancang sistem tipe komprehensif pertama untuk referensi dalam sebuah bahasa berorientasi objek. Tujuan saya adalah memastikan bahwa semua penggunaan referensi harus benar-benar aman, dengan pemeriksaan yang dilakukan secara otomatis oleh kompilator. Tetapi saya tidak bisa menahan godaan untuk memasukkan referensi *null*, semata-mata karena itu sangat mudah diimplementasikan. Hal ini telah menyebabkan tak terhitung banyaknya error, celah keamanan, dan crash sistem, yang mungkin telah menyebabkan kerugian dan kerusakan senilai satu miliar dolar selama empat puluh tahun terakhir.

Masalah dengan nilai *null* adalah jika kamu mencoba menggunakan nilai *null* sebagai nilai *not-null*, kamu akan mendapatkan error dalam bentuk tertentu. Karena sifat *null* atau *not-null* ini tersebar di mana-mana, sangat mudah untuk membuat kesalahan semacam ini.

Namun, konsep yang coba diungkapkan oleh *null* tetap merupakan konsep yang berguna: *null* adalah sebuah nilai yang saat ini tidak valid atau tidak ada karena suatu alasan.

Masalahnya sebenarnya bukan pada konsepnya, melainkan pada implementasi tertentu. Oleh karena itu, Rust tidak memiliki *null*, tetapi memiliki sebuah *enum* yang dapat menyandikan konsep bahwa suatu nilai ada atau tidak ada. *Enum* ini adalah `Option<T>`, dan [didefinisikan oleh pustaka standar][option]<!-- ignore --> sebagai berikut:

```rust
enum Option<T> {
    None,
    Some(T),
}
```

*Enum* `Option<T>` sangat berguna sehingga ia bahkan disertakan dalam *prelude*; kamu tidak perlu memasukkannya ke dalam *scope* secara eksplisit. Varian-variannya juga disertakan dalam *prelude*: kamu dapat menggunakan `Some` dan `None` secara langsung tanpa awalan `Option::`. *Enum* `Option<T>` tetaplah sebuah *enum* biasa, dan `Some(T)` serta `None` tetap merupakan varian dari tipe `Option<T>`.

Sintaks `<T>` adalah fitur Rust yang belum pernah kita bahas. Ini adalah parameter tipe generik, dan kita akan membahas *generic* lebih detail di Bab 10. Untuk saat ini, yang perlu kamu ketahui adalah bahwa `<T>` berarti varian `Some` dari *enum* `Option` dapat menyimpan satu bagian data dengan tipe apa pun, dan setiap tipe konkret yang digunakan sebagai pengganti `T` membuat keseluruhan tipe `Option<T>` menjadi tipe yang berbeda. Berikut beberapa contoh penggunaan nilai `Option` untuk menyimpan tipe angka dan tipe karakter:

```rust
{{#rustdoc_include ../listings/ch06-enums-and-pattern-matching/no-listing-06-option-examples/src/main.rs:here}}
```

Tipe dari `some_number` adalah `Option<i32>`. Tipe dari `some_char` adalah `Option<char>`, yang merupakan tipe yang berbeda. Rust dapat menyimpulkan tipe-tipe ini karena kita telah menentukan nilai di dalam varian `Some`. Untuk `absent_number`, Rust mengharuskan kita untuk menuliskan anotasi tipe keseluruhan `Option`: kompilator tidak dapat menyimpulkan tipe yang akan disimpan oleh varian `Some` yang bersangkutan hanya dengan melihat nilai `None`. Di sini, kita memberi tahu Rust bahwa kita ingin `absent_number` bertipe `Option<i32>`.

Ketika kita memiliki nilai `Some`, kita tahu bahwa ada sebuah nilai, dan nilai tersebut tersimpan di dalam `Some`. Ketika kita memiliki nilai `None`, dalam arti tertentu itu berarti hal yang sama dengan *null*: kita tidak memiliki nilai yang valid. Lalu, mengapa memiliki `Option<T>` lebih baik daripada memiliki *null*?

Singkatnya, karena `Option<T>` dan `T` (di mana `T` bisa berupa tipe apa pun) adalah tipe yang berbeda, kompilator tidak akan membiarkan kita menggunakan nilai `Option<T>` seolah-olah itu pasti merupakan nilai yang valid. Misalnya, kode ini tidak akan terkompilasi, karena mencoba menjumlahkan `i8` dengan `Option<i8>`:

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch06-enums-and-pattern-matching/no-listing-07-cant-use-option-directly/src/main.rs:here}}
```

Jika kita menjalankan kode ini, kita akan mendapatkan pesan error seperti ini:

```console
{{#include ../listings/ch06-enums-and-pattern-matching/no-listing-07-cant-use-option-directly/output.txt}}
```

Mengagumkan, ya? Pada intinya, pesan error ini berarti bahwa Rust tidak mengerti cara menjumlahkan `i8` dan `Option<i8>`, karena keduanya adalah tipe yang berbeda. Ketika kita memiliki nilai bertipe seperti `i8` di Rust, kompilator akan memastikan bahwa kita selalu memiliki nilai yang valid. Kita bisa melanjutkan dengan yakin tanpa harus memeriksa *null* sebelum menggunakan nilai tersebut. Hanya ketika kita memiliki `Option<i8>` (atau tipe nilai apa pun yang sedang kita kerjakan) barulah kita perlu khawatir kemungkinan tidak memiliki nilai, dan kompilator akan memastikan kita menangani kasus tersebut sebelum menggunakan nilainya.

Dengan kata lain, kamu harus mengubah `Option<T>` menjadi `T` sebelum kamu dapat melakukan operasi `T` dengannya. Secara umum, ini membantu menangkap salah satu masalah paling umum dengan *null*: menganggap bahwa sesuatu bukan *null* padahal sebenarnya *null*.

Menghilangkan risiko salah menganggap nilai sebagai *not-null* membantu kamu lebih percaya diri dengan kodemu. Agar memiliki nilai yang mungkin bersifat *null*, kamu harus secara eksplisit memilih dengan membuat tipe nilai tersebut menjadi `Option<T>`. Kemudian, ketika kamu menggunakan nilai itu, kamu diwajibkan untuk secara eksplisit menangani kasus ketika nilainya *null*. Di mana pun sebuah nilai memiliki tipe yang bukan `Option<T>`, kamu *bisa* dengan aman menganggap bahwa nilai tersebut bukan *null*. Ini adalah keputusan desain yang disengaja di Rust untuk membatasi penyebaran *null* dan meningkatkan keamanan kode Rust.

Jadi, bagaimana cara mendapatkan nilai `T` dari varian `Some` ketika kamu memiliki nilai bertipe `Option<T>` agar kamu dapat menggunakan nilai tersebut? *Enum* `Option<T>` memiliki banyak *method* yang berguna untuk berbagai situasi; kamu bisa melihatnya di [dokumentasinya][docs]<!-- ignore -->. Membiasakan diri dengan *method* pada `Option<T>` akan sangat berguna dalam perjalananmu belajar Rust.

Secara umum, untuk menggunakan nilai `Option<T>`, kamu ingin memiliki kode yang menangani setiap varian. Kamu ingin beberapa kode yang hanya berjalan ketika kamu memiliki nilai `Some(T)`, dan kode ini diperbolehkan menggunakan `T` di dalamnya. Kamu juga ingin kode lain yang hanya berjalan jika kamu memiliki nilai `None`, dan kode tersebut tidak memiliki nilai `T` yang tersedia. Ekspresi `match` adalah konstruksi alur kontrol yang melakukan hal ini ketika digunakan dengan *enum*: ia akan menjalankan kode yang berbeda tergantung varian *enum* yang dimilikinya, dan kode tersebut dapat menggunakan data di dalam nilai yang cocok.

[IpAddr]: ../std/net/enum.IpAddr.html
[option]: ../std/option/enum.Option.html
[docs]: ../std/option/enum.Option.html
