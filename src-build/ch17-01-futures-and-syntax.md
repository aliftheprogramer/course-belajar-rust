## Future dan Sintaks Async

Elemen kunci pemrograman asinkron di Rust adalah _future_ dan kata kunci `async` serta `await` milik Rust.

_Future_ adalah nilai yang mungkin belum siap sekarang tetapi akan siap pada suatu titik di masa depan. (Konsep yang sama ini muncul di banyak bahasa, terkadang dengan nama lain seperti _task_ atau _promise_.) Rust menyediakan *trait* `Future` sebagai blok bangunan sehingga operasi async yang berbeda dapat diimplementasikan dengan struktur data yang berbeda tetapi dengan antarmuka yang sama. Di Rust, future adalah tipe yang mengimplementasikan *trait* `Future`. Setiap future menyimpan informasinya sendiri tentang kemajuan yang telah dibuat dan apa arti “siap”.

Kamu dapat menerapkan kata kunci `async` pada blok dan fungsi untuk menyatakan bahwa mereka dapat diinterupsi dan dilanjutkan kembali. Di dalam blok async atau fungsi async, kamu dapat menggunakan kata kunci `await` untuk _menunggu sebuah future_ (yaitu, menunggu sampai future itu siap). Setiap titik di mana kamu menunggu sebuah future di dalam blok atau fungsi async adalah lokasi potensial bagi blok atau fungsi tersebut untuk berhenti sejenak dan kemudian dilanjutkan kembali. Proses memeriksa future untuk melihat apakah nilainya sudah tersedia disebut _polling_.

Beberapa bahasa lain, seperti C# dan JavaScript, juga menggunakan kata kunci `async` dan `await` untuk pemrograman async. Jika kamu sudah familiar dengan bahasa-bahasa tersebut, kamu mungkin memperhatikan beberapa perbedaan signifikan dalam cara Rust menangani sintaksnya. Itu ada alasannya, seperti yang akan kita lihat!

Saat menulis Rust async, kita menggunakan kata kunci `async` dan `await` sebagian besar waktu. Rust mengompilasinya menjadi kode setara yang menggunakan *trait* `Future`, sama seperti ia mengompilasi perulangan `for` menjadi kode setara yang menggunakan *trait* `Iterator`. Namun, karena Rust menyediakan *trait* `Future`, kamu juga dapat mengimplementasikannya untuk tipe data kustommu sendiri saat diperlukan. Banyak fungsi yang akan kita lihat di sepanjang bab ini mengembalikan tipe dengan implementasi `Future` mereka sendiri. Kita akan kembali ke definisi *trait* ini di akhir bab dan menggali lebih dalam cara kerjanya, tetapi detail ini sudah cukup untuk membuat kita terus maju.

Semua ini mungkin terasa agak abstrak, jadi mari kita tulis program async pertama kita: sebuah *web scraper* kecil. Kita akan memasukkan dua URL dari *command line*, mengambil keduanya secara konkuren, dan mengembalikan hasil dari mana pun yang selesai lebih dulu. Contoh ini akan memiliki cukup banyak sintaks baru, tetapi jangan khawatir—kita akan menjelaskan semua yang perlu kamu ketahui sambil berjalan.

## Program Async Pertama Kita

Agar fokus bab ini tetap pada belajar async alih-alih mengurus bagian-bagian dari ekosistem, kami telah membuat *crate* `trpl` (`trpl` adalah singkatan dari “The Rust Programming Language”). *Crate* ini me-*re-export* semua tipe, *trait*, dan fungsi yang kamu butuhkan, terutama dari *crate* [`futures`][futures-crate]<!-- ignore --> dan [`tokio`][tokio]<!-- ignore -->. *Crate* `futures` adalah rumah resmi untuk eksperimen Rust pada kode async, dan di sanalah *trait* `Future` awalnya dirancang. Tokio adalah *runtime* async yang paling luas digunakan di Rust saat ini, terutama untuk aplikasi web. Ada *runtime* lain yang bagus di luar sana, dan mungkin lebih cocok untuk kebutuhanmu. Kami menggunakan *crate* `tokio` di balik layar untuk `trpl` karena sudah teruji dengan baik dan banyak digunakan.

Dalam beberapa kasus, `trpl` juga mengganti nama atau membungkus API asli untuk membuatmu tetap fokus pada detail yang relevan dengan bab ini. Jika kamu ingin memahami apa yang dilakukan *crate* ini, kami mendorongmu untuk melihat [kode sumbernya][crate-source]. Kamu akan dapat melihat *crate* mana yang menjadi asal setiap *re-export*, dan kami telah meninggalkan komentar yang ekstensif yang menjelaskan apa yang dilakukan *crate* tersebut.

Buat sebuah proyek *binary* baru bernama `hello-async` dan tambahkan *crate* `trpl` sebagai *dependency*:

```console
$ cargo new hello-async
$ cd hello-async
$ cargo add trpl
```

Sekarang kita bisa menggunakan berbagai komponen yang disediakan oleh `trpl` untuk menulis program async pertama kita. Kita akan membangun alat *command line* kecil yang mengambil dua halaman web, mengambil elemen `<title>` dari masing-masing, dan mencetak judul dari halaman mana pun yang menyelesaikan seluruh proses itu lebih dulu.

### Mendefinisikan Fungsi page_title

Mari kita mulai dengan menulis sebuah fungsi yang menerima satu URL halaman sebagai parameter, membuat permintaan ke URL tersebut, dan mengembalikan teks dari elemen `<title>` (lihat Kode 17-1).

<figure class="listing" id="listing-17-1">
<span class="file-name">Nama file: src/main.rs</span>


```rust
{{#rustdoc_include ../listings/ch17-async-await/listing-17-01/src/main.rs:all}}
```


<figcaption>Kode 17-1: Mendefinisikan fungsi async untuk mendapatkan elemen title dari sebuah halaman HTML</figcaption>
</figure>

Pertama, kita mendefinisikan fungsi bernama `page_title` dan menandainya dengan kata kunci `async`. Kemudian kita menggunakan fungsi `trpl::get` untuk mengambil URL apa pun yang diberikan dan menambahkan kata kunci `await` untuk menunggu respons. Untuk mendapatkan teks dari `response`, kita memanggil metode `text`-nya dan sekali lagi menunggunya dengan kata kunci `await`. Kedua langkah ini bersifat asinkron. Untuk fungsi `get`, kita harus menunggu server mengirimkan kembali bagian pertama dari responsnya, yang akan mencakup HTTP *header*, *cookie*, dan sebagainya, dan dapat dikirim secara terpisah dari *body* respons. Terutama jika *body*-nya sangat besar, bisa memakan waktu untuk semuanya tiba. Karena kita harus menunggu _seluruh_ respons tiba, metode `text` juga bersifat async.

Kita harus secara eksplisit menunggu kedua future ini, karena future di Rust bersifat _lazy_ (malas): mereka tidak melakukan apa pun sampai kamu memintanya dengan kata kunci `await`. (Bahkan, Rust akan menampilkan peringatan kompilator jika kamu tidak menggunakan sebuah future.) Ini mungkin mengingatkanmu pada pembahasan tentang *iterator* di bagian [“Memproses Serangkaian Item dengan Iterator”][iterators-lazy]<!-- ignore --> di Bab 13. Iterator tidak melakukan apa pun kecuali kamu memanggil metode `next`-nya—baik secara langsung maupun dengan menggunakan perulangan `for` atau metode seperti `map` yang menggunakan `next` di balik layar. Demikian pula, future tidak melakukan apa pun kecuali kamu memintanya secara eksplisit. Sifat *lazy* ini memungkinkan Rust menghindari menjalankan kode async sampai benar-benar dibutuhkan.

> Catatan: Ini berbeda dari perilaku yang kita lihat saat menggunakan `thread::spawn` di bagian [“Membuat Thread Baru dengan spawn”][thread-spawn]<!-- ignore --> di Bab 16, di mana *closure* yang kita berikan ke *thread* lain langsung mulai berjalan. Ini juga berbeda dari cara banyak bahasa lain menangani async. Namun, penting bagi Rust untuk dapat memberikan jaminan performanya, sama seperti pada *iterator*.

Setelah kita memiliki `response_text`, kita dapat mem-parsing-nya menjadi sebuah instance dari tipe `Html` menggunakan `Html::parse`. Alih-alih sebuah *string* mentah, sekarang kita memiliki tipe data yang bisa kita gunakan untuk bekerja dengan HTML sebagai struktur data yang lebih kaya. Secara khusus, kita dapat menggunakan metode `select_first` untuk menemukan kemunculan pertama dari suatu *selector* CSS tertentu. Dengan memberikan *string* `"title"`, kita akan mendapatkan elemen `<title>` pertama dalam dokumen, jika ada. Karena mungkin tidak ada elemen yang cocok, `select_first` mengembalikan `Option<ElementRef>`. Terakhir, kita menggunakan metode `Option::map`, yang memungkinkan kita bekerja dengan item di dalam `Option` jika ada, dan tidak melakukan apa pun jika tidak ada. (Kita juga bisa menggunakan ekspresi `match` di sini, tetapi `map` lebih idiomatik.) Di dalam badan fungsi yang kita berikan ke `map`, kita memanggil `inner_html` pada `title` untuk mendapatkan isinya, yang berupa `String`. Setelah semuanya selesai, kita memiliki `Option<String>`.

Perhatikan bahwa kata kunci `await` milik Rust ditulis _setelah_ ekspresi yang ditunggu, bukan sebelumnya. Artinya, ia adalah kata kunci _postfix_. Ini mungkin berbeda dari yang biasa kamu gunakan jika kamu pernah menggunakan `async` di bahasa lain, tetapi di Rust hal ini membuat rantai metode jauh lebih nyaman untuk digunakan. Akibatnya, kita dapat mengubah badan `page_title` untuk merangkai pemanggilan fungsi `trpl::get` dan `text` bersama-sama dengan `await` di antara keduanya, seperti yang ditunjukkan di Kode 17-2.

<figure class="listing" id="listing-17-2">
<span class="file-name">Nama file: src/main.rs</span>


```rust
{{#rustdoc_include ../listings/ch17-async-await/listing-17-02/src/main.rs:chaining}}
```


<figcaption>Kode 17-2: Merangkai dengan kata kunci await</figcaption>
</figure>

Dengan itu, kita telah berhasil menulis fungsi async pertama kita! Sebelum kita menambahkan beberapa kode di `main` untuk memanggilnya, mari kita bicarakan sedikit lebih banyak tentang apa yang telah kita tulis dan maknanya.

Ketika Rust melihat sebuah _blok_ yang ditandai dengan kata kunci `async`, ia mengompilasinya menjadi tipe data anonim yang unik yang mengimplementasikan *trait* `Future`. Ketika Rust melihat sebuah _fungsi_ yang ditandai dengan `async`, ia mengompilasinya menjadi fungsi non-async yang badannya adalah blok async. Tipe kembalian dari fungsi async adalah tipe dari data anonim yang dibuat kompilator untuk blok async tersebut.

Dengan demikian, menulis `async fn` setara dengan menulis fungsi yang mengembalikan sebuah _future_ dari tipe kembalian tersebut. Bagi kompilator, definisi fungsi seperti `async fn page_title` di Kode 17-1 kurang lebih setara dengan fungsi non-async yang didefinisikan seperti ini:

```rust
# extern crate trpl; // required for mdbook test
use std::future::Future;
use trpl::Html;

fn page_title(url: &str) -> impl Future<Output = Option<String>> {
    async move {
        let text = trpl::get(url).await.text().await;
        Html::parse(&text)
            .select_first("title")
            .map(|title| title.inner_html())
    }
}
```

Mari kita telusuri setiap bagian dari versi yang telah ditransformasi:

- Ia menggunakan sintaks `impl Trait` yang sudah kita bahas di Bab 10 pada bagian [“Trait sebagai Parameter”][impl-trait]<!-- ignore -->.
- Nilai yang dikembalikan mengimplementasikan *trait* `Future` dengan tipe terkait `Output`. Perhatikan bahwa tipe `Output` adalah `Option<String>`, yang sama dengan tipe kembalian asli dari versi `async fn` dari `page_title`.
- Semua kode yang dipanggil di badan fungsi asli dibungkus dalam blok `async move`. Ingat bahwa blok adalah ekspresi. Seluruh blok ini adalah ekspresi yang dikembalikan dari fungsi.
- Blok async ini menghasilkan nilai dengan tipe `Option<String>`, seperti yang telah dijelaskan. Nilai itu cocok dengan tipe `Output` di tipe kembalian. Ini sama seperti blok-blok lain yang sudah pernah kamu lihat.
- Badan fungsi yang baru adalah blok `async move` karena cara ia menggunakan parameter `url`. (Kita akan membahas jauh lebih banyak tentang `async` versus `async move` nanti di bab ini.)

Sekarang kita dapat memanggil `page_title` di `main`.

<!-- Old headings. Do not remove or links may break. -->

<a id ="determining-a-single-pages-title"></a>

### Menjalankan Fungsi Async dengan Runtime

Untuk memulai, kita akan mendapatkan judul dari satu halaman, seperti yang ditunjukkan di Kode 17-3. Sayangnya, kode ini belum dapat dikompilasi.

<figure class="listing" id="listing-17-3">
<span class="file-name">Nama file: src/main.rs</span>


```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch17-async-await/listing-17-03/src/main.rs:main}}
```


<figcaption>Kode 17-3: Memanggil fungsi page_title dari main dengan argumen yang diberikan pengguna</figcaption>
</figure>

Kita mengikuti pola yang sama dengan yang kita gunakan untuk mendapatkan argumen *command line* di bagian [“Menerima Argumen Command Line”][cli-args]<!-- ignore --> di Bab 12. Kemudian kita meneruskan argumen URL ke `page_title` dan menunggu hasilnya. Karena nilai yang dihasilkan future adalah `Option<String>`, kita menggunakan ekspresi `match` untuk mencetak pesan yang berbeda, tergantung pada apakah halaman tersebut memiliki `<title>`.

Satu-satunya tempat kita dapat menggunakan kata kunci `await` adalah di dalam fungsi atau blok async, dan Rust tidak akan membiarkan kita menandai fungsi `main` yang istimewa sebagai `async`.

<!-- manual-regeneration
cd listings/ch17-async-await/listing-17-03
cargo build
copy just the compiler error
-->

```text
error[E0752]: `main` function is not allowed to be `async`
 --> src/main.rs:6:1
  |
6 | async fn main() {
  | ^^^^^^^^^^^^^^^ `main` function is not allowed to be `async`
```

Alasan `main` tidak boleh ditandai `async` adalah karena kode async membutuhkan _runtime_: sebuah *crate* Rust yang mengelola detail eksekusi kode asinkron. Fungsi `main` sebuah program dapat _menginisialisasi_ sebuah runtime, tetapi ia bukan runtime _itu sendiri_. (Kita akan melihat lebih lanjut mengapa demikian sebentar lagi.) Setiap program Rust yang menjalankan kode async memiliki setidaknya satu tempat di mana ia menyiapkan sebuah runtime yang mengeksekusi future-future tersebut.

Sebagian besar bahasa yang mendukung async menyertakan runtime, tetapi Rust tidak. Sebaliknya, ada banyak *runtime* async berbeda yang tersedia, masing-masing membuat *trade-off* yang berbeda yang sesuai dengan kasus penggunaan yang ditargetkannya. Misalnya, *web server* dengan throughput tinggi, banyak inti CPU, dan RAM yang besar memiliki kebutuhan yang sangat berbeda dibandingkan *microcontroller* dengan satu inti, RAM yang kecil, dan tanpa kemampuan alokasi *heap*. *Crate* yang menyediakan *runtime* tersebut juga sering menyediakan versi async dari fungsionalitas umum seperti I/O file atau jaringan.

Di sini, dan di sepanjang sisa bab ini, kita akan menggunakan fungsi `block_on` dari *crate* `trpl`, yang menerima sebuah future sebagai argumen dan memblokir *thread* saat ini sampai future ini berjalan hingga selesai. Di balik layar, memanggil `block_on` menyiapkan sebuah runtime menggunakan *crate* `tokio` yang digunakan untuk menjalankan future yang diberikan (perilaku `block_on` pada *crate* `trpl` mirip dengan fungsi `block_on` pada *crate* runtime lainnya). Setelah future selesai, `block_on` mengembalikan nilai apa pun yang dihasilkan oleh future tersebut.

Kita bisa langsung memberikan future yang dikembalikan oleh `page_title` ke `block_on` dan, setelah selesai, kita bisa mencocokkan `Option<String>` yang dihasilkan seperti yang kita coba lakukan di Kode 17-3. Namun, untuk sebagian besar contoh di bab ini (dan sebagian besar kode async di dunia nyata), kita akan melakukan lebih dari sekadar satu pemanggilan fungsi async, jadi sebagai gantinya kita akan memberikan blok `async` dan secara eksplisit menunggu hasil pemanggilan `page_title`, seperti pada Kode 17-4.

<figure class="listing" id="listing-17-4">
<span class="file-name">Nama file: src/main.rs</span>


<!-- should_panic,noplayground because mdbook test does not pass args -->

```rust,should_panic,noplayground
{{#rustdoc_include ../listings/ch17-async-await/listing-17-04/src/main.rs:run}}
```


<figcaption>Kode 17-4: Menunggu blok async dengan trpl::block_on</figcaption>
</figure>

Ketika kita menjalankan kode ini, kita mendapatkan perilaku yang kita harapkan di awal:

<!-- manual-regeneration
cd listings/ch17-async-await/listing-17-04
cargo build # skip all the build noise
cargo run -- "https://www.rust-lang.org"
# copy the output here
-->

```console
$ cargo run -- "https://www.rust-lang.org"
    Finished `dev` profile [unoptimized + debuginfo] target(s) in 0.05s
     Running `target/debug/async_await 'https://www.rust-lang.org'`
The title for https://www.rust-lang.org was
            Rust Programming Language
```

Fiuh—akhirnya kita memiliki kode async yang berfungsi! Tetapi sebelum kita menambahkan kode untuk mengadu dua situs satu sama lain, mari kita sejenak mengalihkan perhatian kembali ke cara kerja future.

Setiap _titik await_—yaitu, setiap tempat di mana kode menggunakan kata kunci `await`—merepresentasikan tempat di mana kontrol dikembalikan ke *runtime*. Agar itu bisa bekerja, Rust perlu melacak *state* yang terlibat dalam blok async sehingga *runtime* bisa memulai pekerjaan lain dan kemudian kembali ketika siap untuk mencoba memajukan yang pertama lagi. Ini adalah *state machine* yang tak terlihat, seolah-olah kamu telah menulis sebuah enum seperti ini untuk menyimpan *state* saat ini di setiap titik await:

```rust
{{#rustdoc_include ../listings/ch17-async-await/no-listing-state-machine/src/lib.rs:enum}}
```

Namun, menulis kode untuk berpindah di antara setiap *state* secara manual akan membosankan dan rawan kesalahan, terutama ketika kamu perlu menambahkan lebih banyak fungsionalitas dan *state* ke kode di kemudian hari. Untungnya, kompilator Rust membuat dan mengelola struktur data *state machine* untuk kode async secara otomatis. Aturan *borrowing* dan *ownership* yang normal terkait struktur data tetap berlaku, dan untungnya, kompilator juga menangani pemeriksaan aturan-aturan tersebut dan memberikan pesan error yang berguna. Kita akan membahas beberapa di antaranya nanti di bab ini.

Pada akhirnya, sesuatu harus mengeksekusi *state machine* ini, dan sesuatu itu adalah *runtime*. (Inilah sebabnya kamu mungkin menemukan penyebutan _executor_ saat mempelajari *runtime*: *executor* adalah bagian dari *runtime* yang bertanggung jawab untuk mengeksekusi kode async.)

Sekarang kamu bisa melihat mengapa kompilator menghentikan kita dari menjadikan `main` itu sendiri sebagai fungsi async di Kode 17-3. Jika `main` adalah fungsi async, sesuatu yang lain perlu mengelola *state machine* untuk future apa pun yang dikembalikan `main`, tetapi `main` adalah titik awal program! Sebagai gantinya, kita memanggil fungsi `trpl::block_on` di `main` untuk menyiapkan sebuah runtime dan menjalankan future yang dikembalikan oleh blok `async` sampai selesai.

> Catatan: Beberapa *runtime* menyediakan *macro* sehingga kamu _bisa_ menulis fungsi `main` async. *Macro* tersebut menulis ulang `async fn main() { ... }` menjadi `fn main` biasa, yang melakukan hal yang sama seperti yang kita lakukan secara manual di Kode 17-4: memanggil fungsi yang menjalankan future sampai selesai seperti yang dilakukan `trpl::block_on`.

Sekarang mari kita satukan potongan-potongan ini dan lihat bagaimana kita dapat menulis kode konkuren.

<!-- Old headings. Do not remove or links may break. -->

<a id="racing-our-two-urls-against-each-other"></a>

### Mengadu Dua URL Secara Konkuren

Di Kode 17-5, kita memanggil `page_title` dengan dua URL berbeda yang diberikan dari *command line* dan mengadunya dengan memilih future mana pun yang selesai lebih dulu.

<figure class="listing" id="listing-17-5">
<span class="file-name">Nama file: src/main.rs</span>


<!-- should_panic,noplayground because mdbook does not pass args -->

```rust,should_panic,noplayground
{{#rustdoc_include ../listings/ch17-async-await/listing-17-05/src/main.rs:all}}
```


<figcaption>Kode 17-5: Memanggil page_title untuk dua URL guna melihat mana yang kembali lebih dulu</figcaption>
</figure>

Kita mulai dengan memanggil `page_title` untuk masing-masing URL yang dimasukkan pengguna. Kita menyimpan future yang dihasilkan sebagai `title_fut_1` dan `title_fut_2`. Ingat, future ini belum melakukan apa pun, karena future bersifat lazy dan kita belum menunggunya. Kemudian kita meneruskan future-future tersebut ke `trpl::select`, yang mengembalikan nilai untuk menunjukkan future mana dari yang diberikan kepadanya yang selesai lebih dulu.

> Catatan: Di balik layar, `trpl::select` dibangun di atas fungsi `select` yang lebih umum yang didefinisikan di *crate* `futures`. Fungsi `select` dari *crate* `futures` dapat melakukan banyak hal yang tidak bisa dilakukan oleh fungsi `trpl::select`, tetapi juga memiliki kompleksitas tambahan yang bisa kita lewati untuk saat ini.

Kedua future bisa saja secara sah “menang,” sehingga tidak masuk akal untuk mengembalikan `Result`. Sebagai gantinya, `trpl::select` mengembalikan tipe yang belum pernah kita lihat sebelumnya, `trpl::Either`. Tipe `Either` agak mirip dengan `Result` karena memiliki dua kasus. Namun, tidak seperti `Result`, di dalam `Either` tidak ada konsep keberhasilan atau kegagalan yang tertanam. Sebagai gantinya, ia menggunakan `Left` dan `Right` untuk menunjukkan “yang satu atau yang lain”:

```rust
enum Either<A, B> {
    Left(A),
    Right(B),
}
```

Fungsi `select` mengembalikan `Left` dengan keluaran future tersebut jika argumen pertama menang, dan `Right` dengan keluaran argumen future kedua jika _itu_ yang menang. Ini sesuai dengan urutan argumen yang muncul saat memanggil fungsi: argumen pertama berada di sebelah kiri argumen kedua.

Kita juga memperbarui `page_title` agar mengembalikan URL yang sama dengan yang dimasukkan. Dengan begitu, jika halaman yang kembali lebih dulu tidak memiliki `<title>` yang dapat kita tangani, kita tetap dapat mencetak pesan yang bermakna. Dengan informasi tersebut tersedia, kita menutup dengan memperbarui keluaran `println!` kita untuk menunjukkan URL mana yang selesai lebih dulu dan apa `<title>` untuk halaman web di URL tersebut, jika ada.

Kamu sekarang telah membangun *web scraper* kecil yang berfungsi! Pilih beberapa URL dan jalankan alat *command line*-nya. Kamu mungkin menemukan bahwa beberapa situs secara konsisten lebih cepat daripada yang lain, sementara di kasus lain situs yang lebih cepat berubah-ubah dari satu eksekusi ke eksekusi berikutnya. Yang lebih penting, kamu telah mempelajari dasar-dasar bekerja dengan future, sehingga sekarang kita dapat menggali lebih dalam tentang apa yang bisa kita lakukan dengan async.

[impl-trait]: ch10-02-traits.html#traits-as-parameters
[iterators-lazy]: ch13-02-iterators.html
[thread-spawn]: ch16-01-threads.html#creating-a-new-thread-with-spawn
[cli-args]: ch12-01-accepting-command-line-arguments.html

<!-- TODO: map source link version to version of Rust? -->

[crate-source]: https://github.com/rust-lang/book/tree/main/packages/trpl
[futures-crate]: https://crates.io/crates/futures
[tokio]: https://tokio.rs
