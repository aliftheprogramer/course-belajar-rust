<!-- Old headings. Do not remove or links may break. -->

<a id="digging-into-the-traits-for-async"></a>

## Melihat Lebih Dekat Trait untuk Async

Sepanjang bab ini, kita telah menggunakan *trait* `Future`, `Stream`, dan `StreamExt` dengan berbagai cara. Namun sejauh ini, kita menghindari terlalu jauh membahas detail tentang cara kerja mereka atau bagaimana mereka saling terkait, yang sebagian besar waktu sudah cukup untuk pekerjaan Rust sehari-harimu. Namun kadang-kadang, kamu akan menemui situasi di mana kamu perlu memahami beberapa detail lebih lanjut dari *trait-trait* ini, bersama dengan tipe `Pin` dan *trait* `Unpin`. Di bagian ini, kita akan menggali cukup dalam untuk membantu di skenario-skenario tersebut, dengan tetap menyisakan penjelasan yang _benar-benar_ mendalam untuk dokumentasi lain.

<!-- Old headings. Do not remove or links may break. -->

<a id="future"></a>

### *Trait* `Future`

Mari kita mulai dengan melihat lebih dekat cara kerja *trait* `Future`. Berikut cara Rust mendefinisikannya:

```rust
use std::pin::Pin;
use std::task::{Context, Poll};

pub trait Future {
    type Output;

    fn poll(self: Pin<&mut Self>, cx: &mut Context<'_>) -> Poll<Self::Output>;
}
```

Definisi *trait* tersebut mencakup banyak tipe baru dan juga beberapa sintaks yang belum pernah kita lihat sebelumnya, jadi mari kita telusuri definisinya bagian demi bagian.

Pertama, tipe terkait `Output` milik `Future` menyatakan apa yang dihasilkan future ketika selesai. Ini analog dengan tipe terkait `Item` untuk *trait* `Iterator`. Kedua, `Future` memiliki metode `poll`, yang menerima referensi `Pin` khusus untuk parameter `self`-nya dan referensi *mutable* ke tipe `Context`, dan mengembalikan `Poll<Self::Output>`. Kita akan membahas lebih lanjut tentang `Pin` dan `Context` sebentar lagi. Untuk saat ini, mari kita fokus pada apa yang dikembalikan oleh metode tersebut, yaitu tipe `Poll`:

```rust
pub enum Poll<T> {
    Ready(T),
    Pending,
}
```

Tipe `Poll` ini mirip dengan `Option`. Ia memiliki satu varian yang memiliki nilai, `Ready(T)`, dan satu varian yang tidak memilikinya, `Pending`. Namun, `Poll` memiliki arti yang cukup berbeda dari `Option`! Varian `Pending` menunjukkan bahwa future masih memiliki pekerjaan yang harus dilakukan, sehingga pemanggil perlu memeriksa lagi nanti. Varian `Ready` menunjukkan bahwa `Future` telah menyelesaikan pekerjaannya dan nilai `T` tersedia.

> Catatan: Jarang sekali kamu perlu memanggil `poll` secara langsung, tetapi jika memang perlu, ingatlah bahwa untuk sebagian besar future, pemanggil seharusnya tidak memanggil `poll` lagi setelah future mengembalikan `Ready`. Banyak future akan mengalami *panic* jika di-*poll* lagi setelah menjadi siap. Future yang aman untuk di-*poll* lagi akan menyatakannya secara eksplisit dalam dokumentasi mereka. Ini mirip dengan cara perilaku `Iterator::next`.

Ketika kamu melihat kode yang menggunakan `await`, Rust mengompilasinya di balik layar menjadi kode yang memanggil `poll`. Jika kamu melihat kembali Kode 17-4, di mana kita mencetak judul halaman untuk satu URL setelah hasilnya tersedia, Rust mengompilasinya menjadi sesuatu yang kurang lebih (meskipun tidak persis) seperti ini:

```rust,ignore
match page_title(url).poll() {
    Ready(page_title) => match page_title {
        Some(title) => println!("The title for {url} was {title}"),
        None => println!("{url} had no title"),
    }
    Pending => {
        // But what goes here?
    }
}
```

Apa yang seharusnya kita lakukan ketika future masih `Pending`? Kita membutuhkan cara untuk mencoba lagi, dan lagi, dan lagi, sampai future akhirnya siap. Dengan kata lain, kita membutuhkan sebuah perulangan:

```rust,ignore
let mut page_title_fut = page_title(url);
loop {
    match page_title_fut.poll() {
        Ready(value) => match page_title {
            Some(title) => println!("The title for {url} was {title}"),
            None => println!("{url} had no title"),
        }
        Pending => {
            // continue
        }
    }
}
```

Namun, jika Rust mengompilasinya persis seperti kode itu, setiap `await` akan memblokir—justru kebalikan dari yang kita inginkan! Sebagai gantinya, Rust memastikan bahwa perulangan tersebut dapat menyerahkan kendali kepada sesuatu yang dapat menjeda pekerjaan pada future ini untuk mengerjakan future lain, dan kemudian memeriksa future ini lagi nanti. Seperti yang sudah kita lihat, sesuatu itu adalah *runtime* async, dan pekerjaan penjadwalan serta koordinasi ini adalah salah satu tugas utamanya.

Di bagian [“Mengirim Data Antara Dua Task Menggunakan Pengiriman Pesan”][message-passing]<!-- ignore -->, kita menjelaskan tentang menunggu `rx.recv`. Pemanggilan `recv` mengembalikan sebuah future, dan menunggu future berarti me-*poll*-nya. Kita mencatat bahwa *runtime* akan menjeda future sampai siap dengan `Some(message)` atau `None` ketika channel ditutup. Dengan pemahaman yang lebih dalam tentang *trait* `Future`, dan khususnya `Future::poll`, kita dapat melihat bagaimana hal itu bekerja. *Runtime* mengetahui bahwa future belum siap ketika ia mengembalikan `Poll::Pending`. Sebaliknya, *runtime* mengetahui bahwa future _sudah_ siap dan memajukannya ketika `poll` mengembalikan `Poll::Ready(Some(message))` atau `Poll::Ready(None)`.

Detail persis tentang bagaimana *runtime* melakukan hal itu berada di luar cakupan buku ini, tetapi intinya adalah melihat mekanika dasar future: sebuah *runtime* _mem-poll_ setiap future yang menjadi tanggung jawabnya, dan menidurkan kembali future tersebut ketika belum siap.

<!-- Old headings. Do not remove or links may break. -->

<a id="pinning-and-the-pin-and-unpin-traits"></a>
<a id="the-pin-and-unpin-traits"></a>

### Tipe `Pin` dan *Trait* `Unpin`

Kembali di Kode 17-13, kita menggunakan makro `trpl::join!` untuk menunggu tiga future. Namun, umum untuk memiliki kumpulan seperti *vector* yang berisi sejumlah future yang tidak diketahui hingga *runtime*. Mari kita ubah Kode 17-13 menjadi kode di Kode 17-23 yang memasukkan ketiga future ke dalam sebuah *vector* dan memanggil fungsi `trpl::join_all` sebagai gantinya, yang belum dapat dikompilasi.

<figure class="listing" id="listing-17-23">
<span class="file-name">Nama file: src/main.rs</span>


```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch17-async-await/listing-17-23/src/main.rs:here}}
```


<figcaption>Kode 17-23: Menunggu future dalam sebuah koleksi</figcaption>
</figure>

Kita memasukkan setiap future ke dalam sebuah `Box` untuk menjadikannya *trait object*, sama seperti yang kita lakukan di bagian “Mengembalikan Error dari `run`” di Bab 12. (Kita akan membahas *trait object* secara mendetail di Bab 18.) Menggunakan *trait object* memungkinkan kita memperlakukan setiap future anonim yang dihasilkan oleh tipe-tipe ini sebagai tipe yang sama, karena semuanya mengimplementasikan *trait* `Future`.

Ini mungkin mengejutkan. Bagaimanapun, tidak ada blok async yang mengembalikan apa pun, sehingga masing-masing menghasilkan `Future<Output = ()>`. Namun ingat bahwa `Future` adalah sebuah *trait*, dan kompilator membuat sebuah enum unik untuk setiap blok async, bahkan ketika tipe keluarannya identik. Sama seperti kamu tidak bisa memasukkan dua struct buatan tangan yang berbeda ke dalam `Vec`, kamu tidak bisa mencampur enum yang dibuat kompilator.

Kemudian kita meneruskan kumpulan future ke fungsi `trpl::join_all` dan menunggu hasilnya. Namun, ini tidak dapat dikompilasi; berikut bagian yang relevan dari pesan error-nya.

<!-- manual-regeneration
cd listings/ch17-async-await/listing-17-23
cargo build
copy *only* the final `error` block from the errors
-->

```text
error[E0277]: `dyn Future<Output = ()>` cannot be unpinned
  --> src/main.rs:48:33
   |
48 |         trpl::join_all(futures).await;
   |                                 ^^^^^ the trait `Unpin` is not implemented for `dyn Future<Output = ()>`
   |
   = note: consider using the `pin!` macro
           consider using `Box::pin` if you need to access the pinned value outside of the current scope
   = note: required for `Box<dyn Future<Output = ()>>` to implement `Future`
note: required by a bound in `futures_util::future::join_all::JoinAll`
  --> file:///home/.cargo/registry/src/index.crates.io-1949cf8c6b5b557f/futures-util-0.3.30/src/future/join_all.rs:29:8
   |
27 | pub struct JoinAll<F>
   |            ------- required by a bound in this struct
28 | where
29 |     F: Future,
   |        ^^^^^^ required by this bound in `JoinAll`
```

Catatan dalam pesan error ini memberi tahu kita bahwa kita seharusnya menggunakan makro `pin!` untuk _mem-pin_ nilai-nilai tersebut, yang berarti menempatkannya di dalam tipe `Pin` yang menjamin nilai-nilai tersebut tidak akan dipindahkan dalam memori. Pesan error menyatakan bahwa pinning diperlukan karena `dyn Future<Output = ()>` perlu mengimplementasikan *trait* `Unpin` dan saat ini tidak mengimplementasikannya.

Fungsi `trpl::join_all` mengembalikan sebuah struct bernama `JoinAll`. Struct itu bersifat generik terhadap tipe `F`, yang dibatasi untuk mengimplementasikan *trait* `Future`. Menunggu future secara langsung dengan `await` akan mem-pin future tersebut secara implisit. Itulah mengapa kita tidak perlu menggunakan `pin!` di setiap tempat di mana kita ingin menunggu future.

Namun, di sini kita tidak secara langsung menunggu sebuah future. Sebaliknya, kita membuat future baru, `JoinAll`, dengan memberikan kumpulan future ke fungsi `join_all`. Signature dari `join_all` mensyaratkan bahwa tipe item dalam kumpulan tersebut semuanya mengimplementasikan *trait* `Future`, dan `Box<T>` hanya mengimplementasikan `Future` jika `T` yang dibungkusnya adalah future yang mengimplementasikan *trait* `Unpin`.

Itu banyak untuk dicerna! Untuk benar-benar memahaminya, mari kita menyelami sedikit lebih dalam cara kerja *trait* `Future` yang sebenarnya, khususnya terkait pinning. Lihat lagi definisi *trait* `Future`:

```rust
use std::pin::Pin;
use std::task::{Context, Poll};

pub trait Future {
    type Output;

    // Required method
    fn poll(self: Pin<&mut Self>, cx: &mut Context<'_>) -> Poll<Self::Output>;
}
```

Parameter `cx` dan tipe `Context`-nya adalah kunci bagaimana *runtime* sebenarnya tahu kapan harus memeriksa future tertentu sambil tetap bersifat *lazy*. Sekali lagi, detail tentang cara kerjanya berada di luar cakupan bab ini, dan kamu umumnya hanya perlu memikirkannya ketika menulis implementasi `Future` kustom. Kita akan fokus sebagai gantinya pada tipe untuk `self`, karena ini adalah pertama kalinya kita melihat metode di mana `self` memiliki anotasi tipe. Anotasi tipe untuk `self` bekerja seperti anotasi tipe untuk parameter fungsi lainnya tetapi dengan dua perbedaan kunci:

- Ia memberi tahu Rust tipe apa yang harus dimiliki `self` agar metode tersebut dapat dipanggil.
- Ia tidak bisa berupa sembarang tipe. Ia dibatasi pada tipe tempat metode diimplementasikan, referensi atau *smart pointer* ke tipe tersebut, atau `Pin` yang membungkus referensi ke tipe tersebut.

Kita akan melihat lebih banyak tentang sintaks ini di [Bab 18][ch-18]<!-- ignore -->. Untuk saat ini, cukup tahu bahwa jika kita ingin me-*poll* sebuah future untuk memeriksa apakah ia `Pending` atau `Ready(Output)`, kita memerlukan referensi *mutable* yang dibungkus `Pin` ke tipe tersebut.

`Pin` adalah pembungkus untuk tipe-tipe mirip pointer seperti `&`, `&mut`, `Box`, dan `Rc`. (Secara teknis, `Pin` bekerja dengan tipe yang mengimplementasikan *trait* `Deref` atau `DerefMut`, tetapi ini secara efektif setara dengan bekerja hanya dengan referensi dan *smart pointer*.) `Pin` bukan pointer itu sendiri dan tidak memiliki perilaku sendiri seperti `Rc` dan `Arc` yang melakukan penghitungan referensi; ia murni alat yang dapat digunakan kompilator untuk menegakkan batasan pada penggunaan pointer.

Mengingat bahwa `await` diimplementasikan dalam bentuk pemanggilan `poll` mulai menjelaskan error yang kita lihat sebelumnya, tetapi error itu berkaitan dengan `Unpin`, bukan `Pin`. Jadi bagaimana sebenarnya `Pin` berhubungan dengan `Unpin`, dan mengapa `Future` membutuhkan `self` berada dalam tipe `Pin` untuk memanggil `poll`?

Ingat dari awal bab ini bahwa serangkaian titik await dalam sebuah future dikompilasi menjadi sebuah *state machine*, dan kompilator memastikan *state machine* itu mengikuti semua aturan normal Rust seputar keamanan, termasuk peminjaman dan *ownership*. Agar itu dapat bekerja, Rust melihat data apa yang dibutuhkan di antara satu titik await dan titik await berikutnya atau akhir dari blok async. Kemudian ia membuat varian yang sesuai dalam *state machine* yang dikompilasi. Setiap varian mendapatkan akses yang dibutuhkannya ke data yang akan digunakan di bagian kode sumber tersebut, baik dengan mengambil *ownership* data itu maupun dengan mendapatkan referensi *mutable* atau *immutable* ke sana.

Sejauh ini, semuanya baik-baik saja: jika kita salah dalam hal *ownership* atau referensi dalam blok async tertentu, *borrow checker* akan memberi tahu kita. Ketika kita ingin memindahkan future yang sesuai dengan blok tersebut—seperti memindahkannya ke dalam `Vec` untuk diteruskan ke `join_all`—keadaannya menjadi lebih rumit.

Ketika kita memindahkan future—baik dengan memasukkannya ke dalam struktur data untuk digunakan sebagai iterator dengan `join_all` atau dengan mengembalikannya dari fungsi—itu sebenarnya berarti memindahkan *state machine* yang dibuat Rust untuk kita. Dan tidak seperti kebanyakan tipe lain di Rust, future yang dibuat Rust untuk blok async dapat berakhir dengan memiliki referensi ke dirinya sendiri di dalam field dari varian mana pun, seperti yang ditunjukkan dalam ilustrasi yang disederhanakan di Gambar 17-4.

<figure>

<img alt="Sebuah tabel satu kolom dan tiga baris yang merepresentasikan future, fut1, yang memiliki nilai data 0 dan 1 di dua baris pertama dan panah yang mengarah dari baris ketiga kembali ke baris kedua, merepresentasikan referensi internal di dalam future." src="img/trpl17-04.svg" class="center" />

<figcaption>Gambar 17-4: Tipe data yang mereferensikan dirinya sendiri</figcaption>

</figure>

Namun, secara default, objek apa pun yang memiliki referensi ke dirinya sendiri tidak aman untuk dipindahkan, karena referensi selalu menunjuk ke alamat memori sebenarnya dari apa pun yang mereka referensikan (lihat Gambar 17-5). Jika kamu memindahkan struktur data itu sendiri, referensi internal tersebut akan tetap menunjuk ke lokasi lama. Namun, lokasi memori itu sekarang tidak valid. Pertama, nilainya tidak akan diperbarui ketika kamu membuat perubahan pada struktur data. Kedua—dan ini lebih penting—komputer sekarang bebas menggunakan memori itu untuk keperluan lain! Kamu bisa berakhir dengan membaca data yang sama sekali tidak berhubungan di kemudian hari.

<figure>

<img alt="Dua tabel yang menggambarkan dua future, fut1 dan fut2, masing-masing memiliki satu kolom dan tiga baris, merepresentasikan hasil dari memindahkan future dari fut1 ke fut2. Yang pertama, fut1, berwarna abu-abu dengan tanda tanya di setiap indeks, merepresentasikan memori yang tidak diketahui. Yang kedua, fut2, memiliki 0 dan 1 di baris pertama dan kedua dan panah yang mengarah dari baris ketiganya kembali ke baris kedua fut1, merepresentasikan pointer yang mereferensikan lokasi lama future di memori sebelum dipindahkan." src="img/trpl17-05.svg" class="center" />

<figcaption>Gambar 17-5: Hasil yang tidak aman dari memindahkan tipe data yang mereferensikan dirinya sendiri</figcaption>

</figure>

Secara teori, kompilator Rust bisa mencoba memperbarui setiap referensi ke sebuah objek setiap kali objek itu dipindahkan, tetapi itu dapat menambah banyak *overhead* performa, terutama jika seluruh jaringan referensi perlu diperbarui. Jika sebagai gantinya kita dapat memastikan bahwa struktur data yang bersangkutan _tidak berpindah dalam memori_, kita tidak perlu memperbarui referensi apa pun. Inilah tepatnya tujuan *borrow checker* Rust: dalam kode yang aman, ia mencegahmu memindahkan item apa pun yang memiliki referensi aktif ke sana.

`Pin` dibangun di atas itu untuk memberi kita jaminan tepat yang kita butuhkan. Ketika kita _mem-pin_ sebuah nilai dengan membungkus pointer ke nilai itu dalam `Pin`, nilai itu tidak dapat lagi berpindah. Dengan demikian, jika kamu memiliki `Pin<Box<SomeType>>`, kamu sebenarnya mem-pin nilai `SomeType`, _bukan_ pointer `Box`. Gambar 17-6 mengilustrasikan proses ini.

<figure>

<img alt="Tiga kotak yang diletakkan berdampingan. Yang pertama berlabel “Pin”, yang kedua “b1”, dan yang ketiga “pinned”. Di dalam “pinned” terdapat tabel berlabel “fut”, dengan satu kolom; ia merepresentasikan future dengan sel untuk setiap bagian struktur data. Sel pertamanya memiliki nilai “0”, sel keduanya memiliki panah yang keluar darinya dan mengarah ke sel keempat dan terakhir, yang berisi nilai “1”, dan sel ketiga memiliki garis putus-putus dan elipsis untuk menunjukkan bahwa mungkin ada bagian lain dari struktur data. Secara keseluruhan, tabel “fut” merepresentasikan future yang bersifat self-referential. Sebuah panah keluar dari kotak berlabel “Pin”, melewati kotak berlabel “b1” dan berakhir di dalam kotak “pinned” pada tabel “fut”." src="img/trpl17-06.svg" class="center" />

<figcaption>Gambar 17-6: Mem-pin sebuah `Box` yang menunjuk ke tipe future yang self-referential</figcaption>

</figure>

Faktanya, pointer `Box` masih dapat berpindah dengan bebas. Ingat: yang kita pedulikan adalah memastikan data yang pada akhirnya direferensikan tetap di tempatnya. Jika sebuah pointer berpindah, _tetapi data yang ditunjuknya_ tetap berada di tempat yang sama, seperti pada Gambar 17-7, tidak ada potensi masalah. (Sebagai latihan mandiri, lihat dokumentasi untuk tipe-tipe tersebut serta modul `std::pin` dan coba cari tahu bagaimana kamu akan melakukan ini dengan `Pin` yang membungkus `Box`.) Kuncinya adalah bahwa tipe yang self-referential itu sendiri tidak dapat berpindah, karena ia masih di-*pin*.

<figure>

<img alt="Empat kotak yang diletakkan dalam tiga kolom kasar, identik dengan diagram sebelumnya dengan perubahan pada kolom kedua. Sekarang ada dua kotak di kolom kedua, berlabel “b1” dan “b2”. “b1” berwarna abu-abu, dan panah dari “Pin” melewati “b2” alih-alih “b1”, menunjukkan bahwa pointer telah berpindah dari “b1” ke “b2”, tetapi data di “pinned” tidak berpindah." src="img/trpl17-07.svg" class="center" />

<figcaption>Gambar 17-7: Memindahkan `Box` yang menunjuk ke tipe future yang self-referential</figcaption>

</figure>

Namun, sebagian besar tipe sangat aman untuk dipindahkan, bahkan jika kebetulan berada di balik pointer `Pin`. Kita hanya perlu memikirkan *pinning* ketika item memiliki referensi internal. Nilai primitif seperti angka dan Boolean aman karena jelas tidak memiliki referensi internal. Begitu pula sebagian besar tipe yang biasa kamu gunakan di Rust. Misalnya, kamu dapat memindahkan `Vec` tanpa khawatir. Berdasarkan yang sudah kita lihat sejauh ini, jika kamu memiliki `Pin<Vec<String>>`, kamu harus melakukan semuanya melalui API `Pin` yang aman tetapi restriktif, padahal `Vec<String>` selalu aman untuk dipindahkan jika tidak ada referensi lain ke sana. Kita membutuhkan cara untuk memberi tahu kompilator bahwa tidak apa-apa untuk memindahkan item dalam kasus seperti ini—dan di sinilah `Unpin` berperan.

`Unpin` adalah *marker trait*, mirip dengan *trait* `Send` dan `Sync` yang kita lihat di Bab 16, sehingga tidak memiliki fungsionalitas sendiri. *Marker trait* ada hanya untuk memberi tahu kompilator bahwa aman untuk menggunakan tipe yang mengimplementasikan *trait* tertentu dalam konteks tertentu. `Unpin` menginformasikan kepada kompilator bahwa tipe tertentu _tidak_ perlu menjaga jaminan apa pun tentang apakah nilai tersebut dapat dipindahkan dengan aman.

Sama seperti dengan `Send` dan `Sync`, kompilator mengimplementasikan `Unpin` secara otomatis untuk semua tipe yang dapat dibuktikan aman. Kasus khusus, sekali lagi mirip dengan `Send` dan `Sync`, adalah ketika `Unpin` _tidak_ diimplementasikan untuk suatu tipe. Notasinya adalah <code>impl !Unpin for <em>SomeType</em></code>, di mana <code><em>SomeType</em></code> adalah nama tipe yang _memang_ perlu menjaga jaminan tersebut agar aman setiap kali pointer ke tipe itu digunakan dalam `Pin`.

Dengan kata lain, ada dua hal yang perlu diingat tentang hubungan antara `Pin` dan `Unpin`. Pertama, `Unpin` adalah kasus “normal”, dan `!Unpin` adalah kasus khusus. Kedua, apakah sebuah tipe mengimplementasikan `Unpin` atau `!Unpin` _hanya_ berpengaruh ketika kamu menggunakan pointer yang di-*pin* ke tipe tersebut, seperti <code>Pin<&mut <em>SomeType</em>></code>.

Untuk membuatnya lebih konkret, pikirkan tentang `String`: ia memiliki panjang dan karakter Unicode yang membentuknya. Kita dapat membungkus `String` dalam `Pin`, seperti terlihat pada Gambar 17-8. Namun, `String` secara otomatis mengimplementasikan `Unpin`, seperti halnya sebagian besar tipe lain di Rust.

<figure>

<img alt="Sebuah kotak berlabel “Pin” di sebelah kiri dengan panah yang mengarah ke kotak berlabel “String” di sebelah kanan. Kotak “String” berisi data 5usize, yang merepresentasikan panjang string, dan huruf “h”, “e”, “l”, “l”, dan “o” yang merepresentasikan karakter dari string “hello” yang disimpan dalam instance String ini. Sebuah persegi panjang putus-putus mengelilingi kotak “String” dan labelnya, tetapi tidak mengelilingi kotak “Pin”." src="img/trpl17-08.svg" class="center" />

<figcaption>Gambar 17-8: Mem-pin sebuah `String`; garis putus-putus menunjukkan bahwa `String` mengimplementasikan *trait* `Unpin` dan dengan demikian tidak di-pin</figcaption>

</figure>

Akibatnya, kita dapat melakukan hal-hal yang akan ilegal jika `String` mengimplementasikan `!Unpin`, seperti mengganti satu string dengan string lain di lokasi memori yang persis sama seperti pada Gambar 17-9. Ini tidak melanggar kontrak `Pin`, karena `String` tidak memiliki referensi internal yang membuatnya tidak aman untuk dipindahkan. Itulah alasan tepat mengapa ia mengimplementasikan `Unpin` alih-alih `!Unpin`.

<figure>

<img alt="Data string “hello” yang sama dari contoh sebelumnya, sekarang berlabel “s1” dan berwarna abu-abu. Kotak “Pin” dari contoh sebelumnya sekarang menunjuk ke instance String yang berbeda, yang berlabel “s2”, valid, memiliki panjang 7usize, dan berisi karakter dari string “goodbye”. s2 dikelilingi oleh persegi panjang putus-putus karena ia juga mengimplementasikan *trait* Unpin." src="img/trpl17-09.svg" class="center" />

<figcaption>Gambar 17-9: Mengganti `String` dengan `String` lain yang sama sekali berbeda di dalam memori</figcaption>

</figure>

Sekarang kita sudah cukup memahami untuk mengerti error yang dilaporkan untuk pemanggilan `join_all` tadi di Kode 17-23. Awalnya kita mencoba memindahkan future yang dihasilkan oleh blok async ke dalam `Vec<Box<dyn Future<Output = ()>>>`, tetapi seperti yang telah kita lihat, future-future tersebut mungkin memiliki referensi internal, sehingga mereka tidak secara otomatis mengimplementasikan `Unpin`. Setelah kita mem-pin-nya, kita dapat meneruskan tipe `Pin` yang dihasilkan ke dalam `Vec`, dengan yakin bahwa data yang mendasari future tidak akan berpindah. Kode 17-24 menunjukkan cara memperbaiki kode dengan memanggil makro `pin!` di tempat di mana ketiga future didefinisikan dan menyesuaikan tipe *trait object*-nya.

<figure class="listing" id="listing-17-24">


```rust
{{#rustdoc_include ../listings/ch17-async-await/listing-17-24/src/main.rs:here}}
```


<figcaption>Kode 17-24: Mem-pin future agar dapat dipindahkan ke dalam vector</figcaption>
</figure>

Contoh ini sekarang dapat dikompilasi dan dijalankan, dan kita dapat menambah atau menghapus future dari *vector* saat *runtime* lalu menggabungkan semuanya.

`Pin` dan `Unpin` sebagian besar penting untuk membangun *library* tingkat rendah, atau ketika kamu sedang membangun *runtime* itu sendiri, alih-alih untuk kode Rust sehari-hari. Namun, ketika kamu melihat *trait* ini di pesan error, sekarang kamu akan memiliki gambaran yang lebih baik tentang cara memperbaiki kodemu!

> Catatan: Kombinasi `Pin` dan `Unpin` ini memungkinkan secara aman mengimplementasikan seluruh kelas tipe kompleks di Rust yang jika tidak akan menjadi sulit karena bersifat self-referential. Tipe yang memerlukan `Pin` paling sering muncul dalam Rust async saat ini, tetapi sesekali kamu mungkin melihatnya di konteks lain juga.
>
> Spesifik tentang cara kerja `Pin` dan `Unpin`, serta aturan yang harus mereka patuhi, dibahas secara ekstensif dalam dokumentasi API untuk `std::pin`, jadi jika kamu tertarik untuk mempelajari lebih lanjut, itu adalah tempat yang bagus untuk memulai.
>
> Jika kamu ingin memahami cara kerja hal-hal di balik layar dengan lebih detail lagi, lihat Bab [2][under-the-hood]<!-- ignore --> dan [4][pinning]<!-- ignore --> dari [_Asynchronous Programming in Rust_][async-book].

### *Trait* `Stream`

Sekarang setelah kamu memiliki pemahaman yang lebih dalam tentang *trait* `Future`, `Pin`, dan `Unpin`, kita dapat mengalihkan perhatian ke *trait* `Stream`. Seperti yang sudah kamu pelajari sebelumnya di bab ini, stream mirip dengan iterator async. Namun, tidak seperti `Iterator` dan `Future`, `Stream` tidak memiliki definisi di *standard library* pada saat penulisan ini, tetapi memang ada definisi yang sangat umum dari *crate* `futures` yang digunakan di seluruh ekosistem.

Mari kita tinjau definisi *trait* `Iterator` dan `Future` sebelum melihat bagaimana sebuah *trait* `Stream` dapat menggabungkan keduanya. Dari `Iterator`, kita memiliki gagasan tentang urutan: metode `next`-nya menyediakan `Option<Self::Item>`. Dari `Future`, kita memiliki gagasan tentang kesiapan dari waktu ke waktu: metode `poll`-nya menyediakan `Poll<Self::Output>`. Untuk merepresentasikan urutan item yang menjadi siap dari waktu ke waktu, kita mendefinisikan *trait* `Stream` yang menggabungkan fitur-fitur tersebut:

```rust
use std::pin::Pin;
use std::task::{Context, Poll};

trait Stream {
    type Item;

    fn poll_next(
        self: Pin<&mut Self>,
        cx: &mut Context<'_>
    ) -> Poll<Option<Self::Item>>;
}
```

*Trait* `Stream` mendefinisikan tipe terkait bernama `Item` untuk tipe item yang dihasilkan oleh stream. Ini mirip dengan `Iterator`, di mana mungkin ada nol hingga banyak item, dan tidak seperti `Future`, di mana selalu ada satu `Output` tunggal, bahkan jika itu adalah tipe unit `()`.

`Stream` juga mendefinisikan sebuah metode untuk mendapatkan item-item tersebut. Kita menamainya `poll_next`, untuk memperjelas bahwa ia melakukan *polling* dengan cara yang sama seperti `Future::poll` dan menghasilkan urutan item dengan cara yang sama seperti `Iterator::next`. Tipe kembaliannya menggabungkan `Poll` dengan `Option`. Tipe luarnya adalah `Poll`, karena harus diperiksa kesiapannya, seperti halnya future. Tipe dalamnya adalah `Option`, karena perlu menandakan apakah masih ada pesan, seperti halnya iterator.

Sesuatu yang sangat mirip dengan definisi ini kemungkinan besar akan menjadi bagian dari *standard library* Rust. Sementara itu, definisi ini sudah menjadi bagian dari perangkat sebagian besar *runtime*, sehingga kamu dapat mengandalkannya, dan semua yang akan kita bahas berikutnya seharusnya secara umum berlaku!

Namun, dalam contoh yang kita lihat di bagian [“Stream: Future dalam Urutan”][streams]<!-- ignore -->, kita tidak menggunakan `poll_next` _maupun_ `Stream`, melainkan menggunakan `next` dan `StreamExt`. Tentu saja kita _bisa_ bekerja langsung dengan API `poll_next` dengan menulis sendiri *state machine* `Stream` secara manual, sama seperti kita _bisa_ bekerja dengan future secara langsung melalui metode `poll`-nya. Namun, menggunakan `await` jauh lebih nyaman, dan *trait* `StreamExt` menyediakan metode `next` sehingga kita bisa melakukan hal tersebut:

```rust
{{#rustdoc_include ../listings/ch17-async-await/no-listing-stream-ext/src/lib.rs:here}}
```

<!--
TODO: update this if/when tokio/etc. update their MSRV and switch to using async functions
in traits, since the lack thereof is the reason they do not yet have this.
-->

> Catatan: Definisi aktual yang kita gunakan sebelumnya di bab ini sedikit berbeda dari ini, karena ia mendukung versi Rust yang belum mendukung penggunaan fungsi async dalam *trait*. Akibatnya, bentuknya seperti ini:
>
> ```rust,ignore
> fn next(&mut self) -> Next<'_, Self> where Self: Unpin;
> ```
>
> Tipe `Next` itu adalah `struct` yang mengimplementasikan `Future` dan memungkinkan kita memberi nama *lifetime* dari referensi ke `self` dengan `Next<'_, Self>`, sehingga `await` dapat bekerja dengan metode ini.

*Trait* `StreamExt` juga merupakan rumah bagi semua metode menarik yang tersedia untuk digunakan dengan stream. `StreamExt` secara otomatis diimplementasikan untuk setiap tipe yang mengimplementasikan `Stream`, tetapi kedua *trait* ini didefinisikan secara terpisah agar komunitas dapat terus mengembangkan API kenyamanan tanpa memengaruhi *trait* fondasinya.

Dalam versi `StreamExt` yang digunakan di *crate* `trpl`, *trait* ini tidak hanya mendefinisikan metode `next`, tetapi juga menyediakan implementasi *default* dari `next` yang menangani detail pemanggilan `Stream::poll_next` dengan benar. Ini berarti bahwa bahkan ketika kamu perlu menulis tipe data stream-mu sendiri, kamu _hanya_ perlu mengimplementasikan `Stream`, dan kemudian siapa pun yang menggunakan tipe datamu dapat menggunakan `StreamExt` dan metode-metodenya dengannya secara otomatis.

Itu saja yang akan kita bahas untuk detail tingkat rendah dari *trait-trait* ini. Sebagai penutup, mari kita pertimbangkan bagaimana future (termasuk stream), *task*, dan *thread* semuanya saling cocok!

[message-passing]: ch17-02-concurrency-with-async.md#sending-data-between-two-tasks-using-message-passing
[ch-18]: ch18-00-oop.html
[async-book]: https://rust-lang.github.io/async-book/
[under-the-hood]: https://rust-lang.github.io/async-book/02_execution/01_chapter.html
[pinning]: https://rust-lang.github.io/async-book/04_pinning/01_chapter.html
[first-async]: ch17-01-futures-and-syntax.html#our-first-async-program
[any-number-futures]: ch17-03-more-futures.html#working-with-any-number-of-futures
[streams]: ch17-04-streams.html
