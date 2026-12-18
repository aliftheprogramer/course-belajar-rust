## Mengimplementasikan Pola Desain Berorientasi Objek

_State pattern_ adalah pola desain berorientasi objek. Inti dari pola ini adalah
kita mendefinisikan sekumpulan *state* yang dapat dimiliki sebuah nilai secara
internal. *State* direpresentasikan oleh sekumpulan _state object_, dan perilaku
nilai tersebut berubah berdasarkan *state*-nya. Kita akan membahas contoh sebuah
*struct* postingan blog yang memiliki *field* untuk menyimpan *state*-nya, yang
merupakan *state object* dari himpunan "draft", "review", atau "published".

*State object* berbagi fungsionalitas: Di Rust, tentu saja kita menggunakan
*struct* dan *trait* alih-alih objek dan *inheritance*. Setiap *state object*
bertanggung jawab atas perilakunya sendiri dan atas kapan ia harus berubah
menjadi *state* lain. Nilai yang menyimpan *state object* tidak tahu apa-apa
tentang perbedaan perilaku dari *state* tersebut atau kapan harus berpindah
antar-*state*.

Keuntungan menggunakan *state pattern* adalah ketika kebutuhan bisnis program
berubah, kita tidak perlu mengubah kode dari nilai yang menyimpan *state* atau
kode yang menggunakan nilai tersebut. Kita hanya perlu memperbarui kode di dalam
salah satu *state object* untuk mengubah aturannya, atau mungkin menambahkan
lebih banyak *state object*.

Pertama, kita akan mengimplementasikan *state pattern* dengan cara berorientasi
objek yang lebih tradisional. Setelah itu, kita akan menggunakan pendekatan yang
sedikit lebih alami di Rust. Mari kita mulai menerapkan alur kerja postingan blog
secara bertahap menggunakan *state pattern*.

Fungsionalitas akhirnya akan terlihat seperti ini:

1. Sebuah postingan blog dimulai sebagai draf kosong.
1. Ketika draf selesai, sebuah tinjauan (*review*) atas postingan diminta.
1. Ketika postingan disetujui, postingan tersebut diterbitkan.
1. Hanya postingan blog yang sudah diterbitkan yang mengembalikan konten untuk
   dicetak, sehingga postingan yang belum disetujui tidak bisa diterbitkan secara
   tidak sengaja.

Perubahan lain yang dicoba pada sebuah postingan tidak boleh memberi efek apa
pun. Misalnya, jika kita mencoba menyetujui postingan blog berstatus draf sebelum
kita meminta *review*, postingan tersebut harus tetap berupa draf yang belum
diterbitkan.

<!-- Old headings. Do not remove or links may break. -->

<a id="a-traditional-object-oriented-attempt"></a>

### Mencoba Gaya Berorientasi Objek Tradisional

Ada tak terhingga cara untuk menyusun kode guna menyelesaikan masalah yang sama,
masing-masing dengan *trade-off* yang berbeda. Implementasi di bagian ini lebih
condong ke gaya berorientasi objek tradisional, yang memang mungkin ditulis di
Rust, tetapi tidak memanfaatkan beberapa kekuatan Rust. Nanti, kita akan
mendemonstrasikan solusi lain yang tetap menggunakan pola desain berorientasi
objek, tetapi disusun dengan cara yang mungkin terlihat kurang familiar bagi
programmer yang berpengalaman dengan OOP. Kita akan membandingkan kedua solusi
tersebut untuk merasakan *trade-off* dari merancang kode Rust secara berbeda dari
kode di bahasa lain.

Kode 18-11 menunjukkan alur kerja ini dalam bentuk kode: Ini adalah contoh
penggunaan API yang akan kita implementasikan dalam *library crate* bernama
`blog`. Kode ini belum bisa dikompilasi karena kita belum mengimplementasikan
*crate* `blog`.

<figure class="listing" id="listing-18-11">
<span class="file-name">Nama file: src/main.rs</span>


```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch18-oop/listing-18-11/src/main.rs:all}}
```


<figcaption>Kode 18-11: Kode yang mendemonstrasikan perilaku yang kita inginkan dari <em>crate</em> <code>blog</code></figcaption>
</figure>

Kita ingin memungkinkan pengguna membuat postingan blog draf baru dengan
`Post::new`. Kita ingin memungkinkan teks ditambahkan ke postingan blog. Jika kita
langsung mencoba mendapatkan konten postingan sebelum disetujui, kita seharusnya
tidak mendapatkan teks apa pun karena postingan masih berupa draf. Kita telah
menambahkan `assert_eq!` dalam kode untuk tujuan demonstrasi. Sebuah *unit test*
yang baik untuk ini adalah memastikan bahwa postingan blog draf mengembalikan
string kosong dari *method* `content`, tetapi kita tidak akan menulis *test*
untuk contoh ini.

Berikutnya, kita ingin memungkinkan permintaan tinjauan atas postingan, dan kita
ingin `content` mengembalikan string kosong selama menunggu tinjauan. Ketika
postingan menerima persetujuan, postingan tersebut seharusnya diterbitkan, artinya
teks postingan akan dikembalikan ketika `content` dipanggil.

Perhatikan bahwa satu-satunya tipe yang kita gunakan berinteraksi dari *crate*
adalah tipe `Post`. Tipe ini akan menggunakan *state pattern* dan akan menyimpan
nilai yang akan menjadi salah satu dari tiga *state object* yang merepresentasikan
berbagai *state* yang mungkin dimiliki postingan—draf, review, atau diterbitkan.
Perpindahan dari satu *state* ke *state* lain akan dikelola secara internal di
dalam tipe `Post`. *State* berubah sebagai respons terhadap *method* yang
dipanggil oleh pengguna *library* kita pada instance `Post`, tetapi mereka tidak
perlu mengelola perubahan *state* tersebut secara langsung. Selain itu, pengguna
tidak bisa membuat kesalahan terkait *state*, seperti menerbitkan postingan
sebelum ditinjau.

<!-- Old headings. Do not remove or links may break. -->

<a id="defining-post-and-creating-a-new-instance-in-the-draft-state"></a>

#### Mendefinisikan `Post` dan Membuat Instance Baru

Mari kita mulai implementasi *library*-nya! Kita tahu kita membutuhkan *struct*
publik `Post` yang menyimpan konten, jadi kita akan mulai dengan definisi *struct*
dan fungsi publik `new` yang terkait untuk membuat instance `Post`, seperti yang
ditunjukkan di Kode 18-12. Kita juga akan membuat *trait* privat `State` yang
mendefinisikan perilaku yang harus dimiliki oleh semua *state object* untuk
`Post`.

Kemudian, `Post` akan menyimpan sebuah *trait object* `Box<dyn State>` di dalam
`Option<T>` pada sebuah *field* privat bernama `state` untuk menampung *state
object*. Kamu akan segera melihat mengapa `Option<T>` diperlukan.

<figure class="listing" id="listing-18-12">
<span class="file-name">Nama file: src/lib.rs</span>


```rust,noplayground
{{#rustdoc_include ../listings/ch18-oop/listing-18-12/src/lib.rs}}
```


<figcaption>Kode 18-12: Definisi <em>struct</em> <code>Post</code> dan fungsi <code>new</code> yang membuat instance <code>Post</code> baru, <em>trait</em> <code>State</code>, dan <em>struct</em> <code>Draft</code></figcaption>
</figure>

*Trait* `State` mendefinisikan perilaku yang dimiliki bersama oleh berbagai
*state* postingan. *State object*-nya adalah `Draft`, `PendingReview`, dan
`Published`, dan semuanya akan mengimplementasikan *trait* `State`. Untuk saat ini,
*trait* tersebut belum memiliki *method* apa pun, dan kita akan mulai dengan
mendefinisikan *state* `Draft` saja karena itulah *state* tempat postingan
seharusnya dimulai.

Ketika kita membuat `Post` baru, kita mengatur *field* `state`-nya ke nilai `Some`
yang berisi sebuah `Box`. `Box` ini menunjuk ke instance baru dari *struct* `Draft`.
Ini memastikan bahwa setiap kali kita membuat instance `Post` baru, ia akan mulai
sebagai draf. Karena *field* `state` pada `Post` bersifat privat, tidak ada cara
untuk membuat `Post` dalam *state* lain! Dalam fungsi `Post::new`, kita mengatur
*field* `content` ke `String` baru yang kosong.

#### Menyimpan Teks Konten Postingan

Kita telah melihat di Kode 18-11 bahwa kita ingin dapat memanggil *method* bernama
`add_text` dan memberinya `&str` yang kemudian ditambahkan sebagai isi teks dari
postingan blog. Kita mengimplementasikannya sebagai *method*, alih-alih
memperlihatkan *field* `content` sebagai `pub`, agar nanti kita bisa
mengimplementasikan *method* yang mengontrol cara membaca data pada *field*
`content`. *Method* `add_text` cukup sederhana, jadi mari kita tambahkan
implementasinya di Kode 18-13 ke dalam blok `impl Post`.

<figure class="listing" id="listing-18-13">
<span class="file-name">Nama file: src/lib.rs</span>


```rust,noplayground
{{#rustdoc_include ../listings/ch18-oop/listing-18-13/src/lib.rs:here}}
```


<figcaption>Kode 18-13: Mengimplementasikan <em>method</em> <code>add_text</code> untuk menambahkan teks ke <code>content</code> sebuah postingan</figcaption>
</figure>

*Method* `add_text` mengambil *mutable reference* ke `self` karena kita sedang
mengubah instance `Post` tempat kita memanggil `add_text`. Kemudian kita memanggil
`push_str` pada `String` di `content` dan memberikan argumen `text` untuk
ditambahkan ke `content` yang tersimpan. Perilaku ini tidak bergantung pada *state*
tempat postingan berada, sehingga ia bukan bagian dari *state pattern*. *Method*
`add_text` sama sekali tidak berinteraksi dengan *field* `state`, tetapi ia
merupakan bagian dari perilaku yang ingin kita dukung.

<!-- Old headings. Do not remove or links may break. -->

<a id="ensuring-the-content-of-a-draft-post-is-empty"></a>

#### Memastikan Konten Postingan Draf Kosong

Bahkan setelah kita memanggil `add_text` dan menambahkan beberapa konten ke
postingan kita, kita tetap ingin *method* `content` mengembalikan *string slice*
yang kosong karena postingan masih berada dalam *state* draf, seperti yang
ditunjukkan oleh `assert_eq!` pertama di Kode 18-11. Untuk saat ini, mari kita
implementasikan *method* `content` dengan cara paling sederhana yang memenuhi
persyaratan ini: selalu mengembalikan *string slice* kosong. Kita akan mengubahnya
nanti setelah kita mengimplementasikan kemampuan untuk mengubah *state* postingan
agar bisa diterbitkan. Sejauh ini, postingan hanya bisa berada dalam *state* draf,
jadi konten postingan seharusnya selalu kosong. Kode 18-14 menunjukkan
implementasi *placeholder* ini.

<figure class="listing" id="listing-18-14">
<span class="file-name">Nama file: src/lib.rs</span>


```rust,noplayground
{{#rustdoc_include ../listings/ch18-oop/listing-18-14/src/lib.rs:here}}
```


<figcaption>Kode 18-14: Menambahkan implementasi <em>placeholder</em> untuk <em>method</em> <code>content</code> pada <code>Post</code> yang selalu mengembalikan <em>string slice</em> kosong</figcaption>
</figure>

Dengan penambahan *method* `content` ini, semua yang ada di Kode 18-11 sampai
`assert_eq!` pertama berjalan sebagaimana mestinya.

<!-- Old headings. Do not remove or links may break. -->

<a id="requesting-a-review-of-the-post-changes-its-state"></a>
<a id="requesting-a-review-changes-the-posts-state"></a>

#### Meminta Tinjauan, yang Mengubah State Postingan

Berikutnya, kita perlu menambahkan fungsionalitas untuk meminta tinjauan atas
postingan, yang seharusnya mengubah *state*-nya dari `Draft` menjadi
`PendingReview`. Kode 18-15 menunjukkan kode ini.

<figure class="listing" id="listing-18-15">
<span class="file-name">Nama file: src/lib.rs</span>


```rust,noplayground
{{#rustdoc_include ../listings/ch18-oop/listing-18-15/src/lib.rs:here}}
```


<figcaption>Kode 18-15: Mengimplementasikan <em>method</em> <code>request_review</code> pada <code>Post</code> dan <em>trait</em> <code>State</code></figcaption>
</figure>

Kita memberi `Post` sebuah *method* publik bernama `request_review` yang mengambil
*mutable reference* ke `self`. Kemudian, kita memanggil *method* internal
`request_review` pada *state* saat ini dari `Post`, dan *method* `request_review`
kedua ini mengonsumsi *state* saat ini dan mengembalikan *state* baru.

Kita menambahkan *method* `request_review` ke *trait* `State`; semua tipe yang
mengimplementasikan *trait* tersebut sekarang harus mengimplementasikan *method*
`request_review`. Perhatikan bahwa alih-alih memiliki `self`, `&self`, atau
`&mut self` sebagai parameter pertama *method*, kita memiliki `self: Box<Self>`.
Sintaks ini berarti *method* hanya valid ketika dipanggil pada `Box` yang berisi
tipe tersebut. Sintaks ini mengambil alih kepemilikan (*ownership*) dari
`Box<Self>`, sehingga membuat *state* lama tidak valid lagi agar nilai *state* dari
`Post` dapat berubah menjadi *state* baru.

Untuk mengonsumsi *state* lama, *method* `request_review` perlu mengambil
kepemilikan dari nilai *state*. Di sinilah `Option` pada *field* `state` dari
`Post` berperan: Kita memanggil *method* `take` untuk mengambil nilai `Some` dari
*field* `state` dan meninggalkan `None` di tempatnya, karena Rust tidak
mengizinkan *field* dalam *struct* yang kosong. Ini memungkinkan kita
memindahkan nilai `state` keluar dari `Post` alih-alih meminjamnya. Kemudian, kita
akan mengatur nilai `state` postingan ke hasil dari operasi ini.

Kita perlu mengatur `state` menjadi `None` sementara, alih-alih langsung
mengaturnya dengan kode seperti `self.state = self.state.request_review();`, untuk
mendapatkan kepemilikan atas nilai `state`. Ini memastikan bahwa `Post` tidak
dapat menggunakan nilai `state` lama setelah kita mengubahnya menjadi *state*
baru.

*Method* `request_review` pada `Draft` mengembalikan instance baru yang dibungkus
`Box` dari *struct* `PendingReview` baru, yang merepresentasikan *state* ketika
sebuah postingan menunggu tinjauan. *Struct* `PendingReview` juga mengimplementasikan
*method* `request_review`, tetapi tidak melakukan transformasi apa pun. Sebaliknya,
ia mengembalikan dirinya sendiri, karena ketika kita meminta tinjauan pada postingan
yang sudah berada dalam *state* `PendingReview`, postingan tersebut harus tetap
berada dalam *state* `PendingReview`.

Sekarang kita mulai melihat keuntungan dari *state pattern*: *method*
`request_review` pada `Post` sama saja tidak peduli apa nilai `state`-nya. Setiap
*state* bertanggung jawab atas aturannya sendiri.

Kita akan membiarkan *method* `content` pada `Post` apa adanya, yaitu mengembalikan
*string slice* kosong. Sekarang kita bisa memiliki `Post` dalam *state*
`PendingReview` maupun `Draft`, tetapi kita menginginkan perilaku yang sama pada
*state* `PendingReview`. Kode 18-11 sekarang sudah berjalan sampai pemanggilan
`assert_eq!` kedua!

<!-- Old headings. Do not remove or links may break. -->

<a id="adding-the-approve-method-that-changes-the-behavior-of-content"></a>
<a id="adding-approve-to-change-the-behavior-of-content"></a>

#### Menambahkan `approve` untuk Mengubah Perilaku `content`

*Method* `approve` akan mirip dengan *method* `request_review`: Ia akan mengatur
`state` ke nilai yang seharusnya dimiliki oleh *state* saat ini ketika *state* itu
disetujui, seperti yang ditunjukkan di Kode 18-16.

<figure class="listing" id="listing-18-16">
<span class="file-name">Nama file: src/lib.rs</span>


```rust,noplayground
{{#rustdoc_include ../listings/ch18-oop/listing-18-16/src/lib.rs:here}}
```


<figcaption>Kode 18-16: Mengimplementasikan <em>method</em> <code>approve</code> pada <code>Post</code> dan <em>trait</em> <code>State</code></figcaption>
</figure>

Kita menambahkan *method* `approve` ke *trait* `State` dan menambahkan *struct*
baru yang mengimplementasikan `State`, yaitu *state* `Published`.

Mirip dengan cara `request_review` pada `PendingReview` bekerja, jika kita
memanggil *method* `approve` pada `Draft`, tidak akan ada efeknya karena `approve`
akan mengembalikan `self`. Ketika kita memanggil `approve` pada `PendingReview`, ia
mengembalikan instance baru yang dibungkus `Box` dari *struct* `Published`. *Struct*
`Published` mengimplementasikan *trait* `State`, dan untuk *method* `request_review`
maupun *method* `approve`, ia mengembalikan dirinya sendiri karena postingan
seharusnya tetap berada dalam *state* `Published` dalam kasus tersebut.

Sekarang kita perlu memperbarui *method* `content` pada `Post`. Kita ingin nilai
yang dikembalikan dari `content` bergantung pada *state* saat ini dari `Post`, jadi
kita akan membuat `Post` mendelegasikan ke *method* `content` yang didefinisikan
pada `state`-nya, seperti yang ditunjukkan di Kode 18-17.

<figure class="listing" id="listing-18-17">
<span class="file-name">Nama file: src/lib.rs</span>


```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch18-oop/listing-18-17/src/lib.rs:here}}
```


<figcaption>Kode 18-17: Memperbarui <em>method</em> <code>content</code> pada <code>Post</code> untuk mendelegasikan ke <em>method</em> <code>content</code> pada <code>State</code></figcaption>
</figure>

Karena tujuannya adalah menyimpan semua aturan ini di dalam *struct* yang
mengimplementasikan `State`, kita memanggil *method* `content` pada nilai di
`state` dan memberikan instance postingan (yaitu `self`) sebagai argumen. Kemudian,
kita mengembalikan nilai yang dikembalikan dari penggunaan *method* `content` pada
nilai `state`.

Kita memanggil *method* `as_ref` pada `Option` karena kita menginginkan *reference*
ke nilai di dalam `Option`, bukan kepemilikan atas nilainya. Karena `state` adalah
`Option<Box<dyn State>>`, ketika kita memanggil `as_ref`, yang dikembalikan adalah
`Option<&Box<dyn State>>`. Jika kita tidak memanggil `as_ref`, kita akan mendapat
*error* karena kita tidak dapat memindahkan `state` keluar dari `&self` yang
dipinjam pada parameter fungsi.

Kemudian kita memanggil *method* `unwrap`, yang kita tahu tidak akan pernah
mengakibatkan *panic* karena kita tahu bahwa *method* pada `Post` memastikan
`state` selalu berisi nilai `Some` ketika *method* tersebut selesai. Ini adalah
salah satu kasus yang kita bahas di bagian [“Ketika Kamu Memiliki Informasi Lebih
Banyak daripada Kompilator”][more-info-than-rustc]<!-- ignore --> di Bab 9, ketika
kita tahu bahwa nilai `None` tidak mungkin terjadi, meskipun kompilator tidak bisa
memahami hal itu.

Pada titik ini, ketika kita memanggil `content` pada `&Box<dyn State>`, *deref
coercion* akan berlaku pada `&` dan `Box` sehingga pemanggilan *method* `content`
pada akhirnya akan dilakukan pada tipe yang mengimplementasikan *trait* `State`.
Itu berarti kita perlu menambahkan `content` ke definisi *trait* `State`, dan di
situlah kita akan menempatkan logika untuk menentukan konten apa yang dikembalikan
berdasarkan *state* yang sedang aktif, seperti yang ditunjukkan di Kode 18-18.

<figure class="listing" id="listing-18-18">
<span class="file-name">Nama file: src/lib.rs</span>


```rust,noplayground
{{#rustdoc_include ../listings/ch18-oop/listing-18-18/src/lib.rs:here}}
```


<figcaption>Kode 18-18: Menambahkan <em>method</em> <code>content</code> ke definisi <em>trait</em> <code>State</code></figcaption>
</figure>

Kita menambahkan implementasi *default* untuk *method* `content` yang
mengembalikan *string slice* kosong. Artinya kita tidak perlu mengimplementasikan
`content` pada *struct* `Draft` dan `PendingReview`. *Struct* `Published` akan
menimpa *method* `content` dan mengembalikan nilai dari `post.content`. Meskipun
praktis, memiliki *method* `content` pada `State` yang menentukan konten dari
`Post` mengaburkan batas antara tanggung jawab `State` dan tanggung jawab `Post`.

Perhatikan bahwa kita membutuhkan *lifetime annotation* pada *method* ini, seperti
yang sudah kita bahas di Bab 10. Kita mengambil *reference* ke `post` sebagai
argumen dan mengembalikan *reference* ke bagian dari `post` tersebut, sehingga
*lifetime* dari *reference* yang dikembalikan berkaitan dengan *lifetime* dari
argumen `post`.

Dan kita sudah selesai—seluruh Kode 18-11 sekarang berjalan! Kita telah
mengimplementasikan *state pattern* dengan aturan dari alur kerja postingan blog.
Logika yang berkaitan dengan aturan tersebut berada di dalam *state object*, alih-
alih tersebar di seluruh `Post`.

> ### Mengapa Tidak Menggunakan Enum?
>
> Mungkin kamu bertanya-tanya mengapa kita tidak menggunakan *enum* dengan berbagai
> *state* postingan yang mungkin sebagai variannya. Itu tentu saja solusi yang
> mungkin; cobalah dan bandingkan hasil akhirnya untuk melihat mana yang kamu
> sukai! Salah satu kelemahan menggunakan *enum* adalah setiap tempat yang
> memeriksa nilai *enum* akan membutuhkan ekspresi `match` atau yang serupa untuk
> menangani setiap varian yang mungkin. Ini bisa menjadi lebih repetitif
> dibandingkan solusi *trait object* ini.

<!-- Old headings. Do not remove or links may break. -->

<a id="trade-offs-of-the-state-pattern"></a>

#### Mengevaluasi State Pattern

Kita telah menunjukkan bahwa Rust mampu mengimplementasikan *state pattern*
berorientasi objek untuk meng-*encapsulate* berbagai jenis perilaku yang seharusnya
dimiliki postingan di setiap *state*. *Method* pada `Post` tidak mengetahui
berbagai perilaku tersebut. Karena cara kita mengatur kode, kita hanya perlu
melihat di satu tempat untuk mengetahui berbagai cara postingan yang sudah
diterbitkan dapat berperilaku: implementasi *trait* `State` pada *struct*
`Published`.

Jika kita membuat implementasi alternatif yang tidak menggunakan *state pattern*,
kita mungkin akan menggunakan ekspresi `match` di dalam *method* pada `Post` atau
bahkan di kode `main` yang memeriksa *state* postingan dan mengubah perilaku di
tempat-tempat tersebut. Itu berarti kita harus melihat di beberapa tempat untuk
memahami semua implikasi dari postingan yang berada dalam *state* diterbitkan.

Dengan *state pattern*, *method* `Post` dan tempat-tempat yang menggunakan `Post`
tidak memerlukan ekspresi `match`, dan untuk menambahkan *state* baru, kita hanya
perlu menambahkan *struct* baru dan mengimplementasikan *method* *trait* pada
*struct* tunggal tersebut di satu lokasi.

Implementasi yang menggunakan *state pattern* mudah diperluas untuk menambahkan
fungsionalitas lain. Untuk melihat kesederhanaan dalam memelihara kode yang
menggunakan *state pattern*, cobalah beberapa saran berikut:

- Tambahkan *method* `reject` yang mengubah *state* postingan dari `PendingReview`
  kembali menjadi `Draft`.
- Memerlukan dua kali pemanggilan `approve` sebelum *state* dapat diubah menjadi
  `Published`.
- Izinkan pengguna menambahkan konten teks hanya ketika postingan berada dalam
  *state* `Draft`. Petunjuk: buat *state object* bertanggung jawab atas apa yang
  mungkin berubah pada konten, tetapi tidak bertanggung jawab untuk memodifikasi
  `Post`.

Salah satu kekurangan dari *state pattern* adalah, karena *state* mengimplementasikan
transisi antar-*state*, beberapa *state* menjadi saling terikat satu sama lain. Jika
kita menambahkan *state* lain di antara `PendingReview` dan `Published`, seperti
`Scheduled`, kita harus mengubah kode di `PendingReview` agar berpindah ke
`Scheduled` sebagai gantinya. Akan lebih sedikit pekerjaan jika `PendingReview`
tidak perlu berubah dengan penambahan *state* baru, tetapi itu berarti harus beralih
ke pola desain lain.

Kekurangan lainnya adalah kita telah menduplikasi sebagian logika. Untuk
menghilangkan sebagian duplikasi, kita mungkin mencoba membuat implementasi
*default* untuk *method* `request_review` dan `approve` pada *trait* `State` yang
mengembalikan `self`. Namun, ini tidak akan berhasil: Ketika menggunakan `State`
sebagai *trait object*, *trait* tidak mengetahui persis apa `self` yang konkret,
sehingga tipe kembalian tidak diketahui saat kompilasi. (Ini adalah salah satu
aturan *dyn compatibility* yang disebutkan sebelumnya.)

Duplikasi lainnya mencakup implementasi serupa dari *method* `request_review` dan
`approve` pada `Post`. Kedua *method* tersebut menggunakan `Option::take` dengan
*field* `state` dari `Post`, dan jika `state` berisi `Some`, mereka mendelegasikan ke
implementasi *method* yang sama pada nilai yang dibungkus, lalu mengatur nilai baru
dari *field* `state` dengan hasilnya. Jika kita memiliki banyak *method* pada `Post`
yang mengikuti pola ini, kita mungkin mempertimbangkan untuk mendefinisikan makro
untuk menghilangkan pengulangan (lihat bagian [“Makro”][macros]<!-- ignore --> di
Bab 20).

Dengan mengimplementasikan *state pattern* persis seperti yang didefinisikan untuk
bahasa berorientasi objek, kita belum memanfaatkan kekuatan Rust sepenuhnya. Mari
kita lihat beberapa perubahan yang bisa kita lakukan pada *crate* `blog` yang dapat
membuat *state* dan transisi yang tidak valid menjadi *error* saat kompilasi.

### Mengodekan State dan Perilaku sebagai Tipe

Kita akan menunjukkan cara memikirkan ulang *state pattern* untuk mendapatkan
serangkaian *trade-off* yang berbeda. Alih-alih meng-*encapsulate* *state* dan
transisi sepenuhnya sehingga kode luar tidak mengetahui keberadaannya, kita akan
mengodekan *state* ke dalam tipe yang berbeda. Akibatnya, sistem pengecekan tipe
Rust akan mencegah upaya menggunakan postingan draf di tempat yang hanya menerima
postingan yang sudah diterbitkan, dengan menghasilkan *error* kompilator.

Mari kita perhatikan bagian pertama dari `main` di Kode 18-11:

<figure class="listing">
<span class="file-name">Nama file: src/main.rs</span>


```rust,ignore
{{#rustdoc_include ../listings/ch18-oop/listing-18-11/src/main.rs:here}}
```


</figure>

Kita tetap memungkinkan pembuatan postingan baru dalam *state* draf menggunakan
`Post::new` dan kemampuan untuk menambahkan teks ke konten postingan. Namun,
alih-alih memiliki *method* `content` pada postingan draf yang mengembalikan
string kosong, kita akan membuat postingan draf sama sekali tidak memiliki
*method* `content`. Dengan begitu, jika kita mencoba mendapatkan konten postingan
draf, kita akan mendapat *error* kompilator yang memberi tahu bahwa *method* tersebut
tidak ada. Akibatnya, tidak mungkin kita secara tidak sengaja menampilkan konten
postingan draf di produksi karena kode tersebut bahkan tidak akan dapat
dikompilasi. Kode 18-19 menunjukkan definisi *struct* `Post` dan *struct*
`DraftPost`, serta *method* pada masing-masingnya.

<figure class="listing" id="listing-18-19">
<span class="file-name">Nama file: src/lib.rs</span>


```rust,noplayground
{{#rustdoc_include ../listings/ch18-oop/listing-18-19/src/lib.rs}}
```


<figcaption>Kode 18-19: Sebuah <code>Post</code> dengan <em>method</em> <code>content</code> dan <code>DraftPost</code> tanpa <em>method</em> <code>content</code></figcaption>
</figure>

Baik *struct* `Post` maupun `DraftPost` memiliki *field* privat `content` yang
menyimpan teks postingan blog. *Struct* tersebut tidak lagi memiliki *field* `state`
karena kita memindahkan pengodean *state* ke tipe-tipe *struct*. *Struct* `Post` akan
merepresentasikan postingan yang sudah diterbitkan, dan memiliki *method* `content`
yang mengembalikan `content`.

Kita masih memiliki fungsi `Post::new`, tetapi alih-alih mengembalikan instance
`Post`, ia mengembalikan instance `DraftPost`. Karena `content` bersifat privat dan
tidak ada fungsi yang mengembalikan `Post`, saat ini tidak mungkin membuat instance
`Post`.

*Struct* `DraftPost` memiliki *method* `add_text`, sehingga kita tetap dapat
menambahkan teks ke `content` seperti sebelumnya, tetapi perhatikan bahwa
`DraftPost` tidak memiliki *method* `content` yang didefinisikan! Jadi sekarang
program memastikan bahwa semua postingan dimulai sebagai postingan draf, dan
postingan draf tidak memiliki konten yang tersedia untuk ditampilkan. Setiap upaya
untuk melewati batasan ini akan menghasilkan *error* kompilator.

<!-- Old headings. Do not remove or links may break. -->

<a id="implementing-transitions-as-transformations-into-different-types"></a>

Jadi, bagaimana cara kita mendapatkan postingan yang sudah diterbitkan? Kita ingin
menegakkan aturan bahwa postingan draf harus ditinjau dan disetujui sebelum dapat
diterbitkan. Postingan dalam *state* menunggu tinjauan seharusnya juga tetap tidak
menampilkan konten apa pun. Mari kita implementasikan batasan-batasan ini dengan
menambahkan *struct* lain, `PendingReviewPost`, mendefinisikan *method*
`request_review` pada `DraftPost` untuk mengembalikan `PendingReviewPost`, dan
mendefinisikan *method* `approve` pada `PendingReviewPost` untuk mengembalikan
`Post`, seperti yang ditunjukkan di Kode 18-20.

<figure class="listing" id="listing-18-20">
<span class="file-name">Nama file: src/lib.rs</span>


```rust,noplayground
{{#rustdoc_include ../listings/ch18-oop/listing-18-20/src/lib.rs:here}}
```


<figcaption>Kode 18-20: Sebuah <code>PendingReviewPost</code> yang dibuat dengan memanggil <code>request_review</code> pada <code>DraftPost</code> dan sebuah <em>method</em> <code>approve</code> yang mengubah <code>PendingReviewPost</code> menjadi <code>Post</code> yang sudah diterbitkan</figcaption>
</figure>

*Method* `request_review` dan `approve` mengambil kepemilikan dari `self`, sehingga
mengonsumsi instance `DraftPost` dan `PendingReviewPost` dan mengubahnya masing-
masing menjadi `PendingReviewPost` dan `Post` yang sudah diterbitkan. Dengan cara
ini, kita tidak akan memiliki instance `DraftPost` yang tertinggal setelah kita
memanggil `request_review` padanya, dan seterusnya. *Struct* `PendingReviewPost`
tidak memiliki *method* `content` yang didefinisikan padanya, sehingga mencoba
membaca kontennya akan menghasilkan *error* kompilator, sama seperti pada
`DraftPost`. Karena satu-satunya cara untuk mendapatkan instance `Post` yang sudah
diterbitkan dan memiliki *method* `content` adalah dengan memanggil *method*
`approve` pada `PendingReviewPost`, dan satu-satunya cara untuk mendapatkan
`PendingReviewPost` adalah dengan memanggil *method* `request_review` pada
`DraftPost`, kita sekarang telah mengodekan alur kerja postingan blog ke dalam
sistem tipe.

Tetapi kita juga harus membuat beberapa perubahan kecil pada `main`. *Method*
`request_review` dan `approve` mengembalikan instance baru alih-alih mengubah
*struct* tempat mereka dipanggil, jadi kita perlu menambahkan lebih banyak
penugasan *shadowing* `let post =` untuk menyimpan instance yang dikembalikan. Kita
juga tidak bisa lagi memiliki asersi bahwa konten postingan draf dan postingan
menunggu tinjauan adalah string kosong, dan kita juga tidak memerlukannya: Kita
tidak dapat lagi mengompilasi kode yang mencoba menggunakan konten postingan dalam
*state* tersebut. Kode `main` yang diperbarui ditunjukkan di Kode 18-21.

<figure class="listing" id="listing-18-21">
<span class="file-name">Nama file: src/main.rs</span>


```rust,ignore
{{#rustdoc_include ../listings/ch18-oop/listing-18-21/src/main.rs}}
```


<figcaption>Kode 18-21: Modifikasi pada <code>main</code> untuk menggunakan implementasi baru dari alur kerja postingan blog</figcaption>
</figure>

Perubahan yang perlu kita lakukan pada `main` untuk menugaskan ulang `post` berarti
implementasi ini tidak lagi sepenuhnya mengikuti *state pattern* berorientasi objek:
Transformasi antar-*state* tidak lagi sepenuhnya di-*encapsulate* di dalam
implementasi `Post`. Namun, keuntungannya adalah *state* yang tidak valid kini
menjadi tidak mungkin karena sistem tipe dan pengecekan tipe yang terjadi saat
kompilasi! Ini memastikan bahwa bug tertentu, seperti menampilkan konten dari
postingan yang belum diterbitkan, akan ditemukan sebelum sampai ke produksi.

Cobalah tugas-tugas yang disarankan di awal bagian ini pada *crate* `blog` seperti
keadaannya setelah Kode 18-21 untuk melihat pendapatmu tentang desain versi kode
ini. Perhatikan bahwa beberapa tugas mungkin sudah selesai dalam desain ini.

Kita telah melihat bahwa meskipun Rust mampu mengimplementasikan pola desain
berorientasi objek, pola lain, seperti mengodekan *state* ke dalam sistem tipe, juga
tersedia di Rust. Pola-pola ini memiliki *trade-off* yang berbeda. Meskipun kamu
mungkin sangat familiar dengan pola berorientasi objek, memikirkan ulang masalah
untuk memanfaatkan fitur-fitur Rust dapat memberikan manfaat, seperti mencegah
beberapa bug pada saat kompilasi. Pola berorientasi objek tidak selalu menjadi
solusi terbaik di Rust karena fitur-fitur tertentu, seperti *ownership*, yang tidak
dimiliki oleh bahasa berorientasi objek.

## Ringkasan

Terlepas dari apakah kamu menganggap Rust sebagai bahasa berorientasi objek setelah
membaca bab ini, sekarang kamu tahu bahwa kamu dapat menggunakan *trait object*
untuk mendapatkan beberapa fitur berorientasi objek di Rust. *Dynamic dispatch* dapat
memberikan fleksibilitas pada kodemu dengan imbalan sedikit performa saat *runtime*.
Kamu dapat menggunakan fleksibilitas ini untuk mengimplementasikan pola berorientasi
objek yang dapat membantu kemudahan pemeliharaan kodemu. Rust juga memiliki fitur
lain, seperti *ownership*, yang tidak dimiliki oleh bahasa berorientasi objek.
Pola berorientasi objek tidak selalu menjadi cara terbaik untuk memanfaatkan kekuatan
Rust, tetapi ia adalah salah satu pilihan yang tersedia.

Berikutnya, kita akan melihat *pattern*, yang merupakan fitur Rust lain yang
memungkinkan banyak fleksibilitas. Kita sudah sekilas melihatnya di seluruh buku ini
tetapi belum melihat kemampuan penuhnya. Ayo!

[more-info-than-rustc]: ch09-03-to-panic-or-not-to-panic.html#cases-in-which-you-have-more-information-than-the-compiler
[macros]: ch20-05-macros.html#macros
