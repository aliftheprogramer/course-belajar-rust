<a id="variables-and-mutability"></a>

## Variabel dan Mutabilitas

Seperti yang telah disebutkan di bagian [“Menyimpan Nilai dengan
Variabel”][storing-values-with-variables]<!-- ignore -->, secara default, variabel
bersifat *immutable*. Ini adalah salah satu dari banyak dorongan yang Rust berikan
agar kamu menulis kode dengan cara yang memanfaatkan keamanan dan kemudahan
konkurensi yang ditawarkan Rust. Namun, kamu tetap memiliki pilihan untuk membuat
variabelmu *mutable*. Mari kita jelajahi bagaimana dan mengapa Rust mendorongmu
untuk lebih memilih immutability, serta mengapa terkadang kamu mungkin ingin
memilih untuk tidak menggunakannya.

Ketika sebuah variabel bersifat immutable, setelah sebuah nilai terikat ke sebuah
nama, kamu tidak dapat mengubah nilai tersebut. Untuk mengilustrasikan hal ini,
buat proyek baru bernama *variables* di direktori *projects*-mu dengan menggunakan
`cargo new variables`.

Kemudian, di direktori *variables* yang baru, buka *src/main.rs* dan ganti isinya
dengan kode berikut, yang belum dapat dikompilasi:

<span class="filename">Nama berkas: src/main.rs</span>

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch03-common-programming-concepts/no-listing-01-variables-are-immutable/src/main.rs}}
```

Simpan dan jalankan programnya menggunakan `cargo run`. Kamu seharusnya menerima
pesan error terkait error immutability, seperti yang ditunjukkan pada keluaran ini:

```console
{{#include ../listings/ch03-common-programming-concepts/no-listing-01-variables-are-immutable/output.txt}}
```

Contoh ini menunjukkan bagaimana kompilator membantumu menemukan error dalam
programmu. Error kompilator bisa membuat frustrasi, tetapi sebenarnya error tersebut
hanya berarti bahwa programmu belum dengan aman melakukan apa yang ingin kamu
lakukan; error tersebut *tidak* berarti bahwa kamu bukan programmer yang baik!
Rustacean berpengalaman pun masih mendapatkan error kompilator.

Kamu menerima pesan error `` cannot assign twice to immutable variable `x` ``
karena kamu mencoba memberikan nilai kedua ke variabel `x` yang bersifat immutable.

Penting bagi kita untuk mendapatkan error saat kompilasi ketika kita mencoba
mengubah nilai yang ditetapkan sebagai immutable, karena situasi seperti ini dapat
menyebabkan bug. Jika satu bagian kode kita beroperasi dengan asumsi bahwa sebuah
nilai tidak akan pernah berubah dan bagian kode lain mengubah nilai tersebut, bisa
jadi bagian kode pertama tidak melakukan apa yang seharusnya dirancang untuknya.
Penyebab bug semacam ini bisa sulit dilacak setelah kejadian, terutama ketika
potongan kode kedua hanya *kadang-kadang* mengubah nilainya. Kompilator Rust
menjamin bahwa ketika kamu menyatakan sebuah nilai tidak akan berubah, nilai itu
memang tidak akan berubah, sehingga kamu tidak perlu melacaknya sendiri. Dengan
demikian, kodemu lebih mudah untuk dipahami alurnya.

Namun, mutabilitas bisa sangat berguna dan dapat membuat kode lebih nyaman untuk
ditulis. Meskipun variabel bersifat immutable secara default, kamu dapat membuatnya
*mutable* dengan menambahkan `mut` di depan nama variabel, seperti yang kamu lakukan
di [Bab 2][storing-values-with-variables]<!-- ignore -->. Menambahkan `mut` juga
menyampaikan maksud kepada pembaca kode di masa depan dengan menunjukkan bahwa bagian
kode lain akan mengubah nilai variabel ini.

Sebagai contoh, mari ubah *src/main.rs* menjadi seperti berikut:

<span class="filename">Nama berkas: src/main.rs</span>

```rust
{{#rustdoc_include ../listings/ch03-common-programming-concepts/no-listing-02-adding-mut/src/main.rs}}
```

Ketika kita menjalankan program sekarang, hasilnya adalah:

```console
{{#include ../listings/ch03-common-programming-concepts/no-listing-02-adding-mut/output.txt}}
```

Kita diizinkan untuk mengubah nilai yang terikat ke `x` dari `5` menjadi `6` ketika
`mut` digunakan. Pada akhirnya, memutuskan apakah akan menggunakan mutabilitas atau
tidak tergantung padamu dan bergantung pada apa yang menurutmu paling jelas dalam
situasi tertentu.

<!-- Old headings. Do not remove or links may break. -->
<a id="constants"></a>

### Mendeklarasikan Konstanta

Seperti variabel immutable, *konstanta* adalah nilai yang terikat ke sebuah nama dan
tidak diizinkan untuk berubah, tetapi ada beberapa perbedaan antara konstanta dan
variabel.

Pertama, kamu tidak diizinkan menggunakan `mut` dengan konstanta. Konstanta tidak
hanya bersifat immutable secara default—mereka selalu bersifat immutable. Kamu
mendeklarasikan konstanta menggunakan kata kunci `const` alih-alih kata kunci `let`,
dan tipe dari nilainya *harus* dianotasi. Kita akan membahas tipe dan anotasi tipe di
bagian berikutnya, [“Tipe Data”][data-types]<!-- ignore -->, jadi jangan khawatir
tentang detailnya sekarang. Cukup ketahui bahwa kamu harus selalu menganotasi tipenya.

Konstanta dapat dideklarasikan di scope mana pun, termasuk scope global, sehingga
berguna untuk nilai-nilai yang perlu diketahui oleh banyak bagian kode.

Perbedaan terakhir adalah bahwa konstanta hanya boleh diatur ke ekspresi konstan,
bukan hasil dari nilai yang hanya dapat dihitung saat runtime.

Berikut adalah contoh deklarasi konstanta:

```rust
const THREE_HOURS_IN_SECONDS: u32 = 60 * 60 * 3;
```

Nama konstanta adalah `THREE_HOURS_IN_SECONDS`, dan nilainya diatur menjadi hasil
perkalian 60 (jumlah detik dalam satu menit) dengan 60 (jumlah menit dalam satu jam)
dengan 3 (jumlah jam yang ingin kita hitung dalam program ini). Konvensi penamaan
Rust untuk konstanta adalah menggunakan huruf kapital semua dengan garis bawah di
antara kata-kata. Kompilator mampu mengevaluasi serangkaian operasi terbatas pada
waktu kompilasi, yang memungkinkan kita memilih untuk menuliskan nilai ini dengan cara
yang lebih mudah dipahami dan diverifikasi, daripada langsung mengatur konstanta ini
ke nilai 10.800. Lihat [bagian Rust Reference tentang constant
evaluation][const-eval] untuk informasi lebih lanjut tentang operasi apa saja yang
dapat digunakan saat mendeklarasikan konstanta.

Konstanta valid selama program berjalan, dalam scope tempat mereka dideklarasikan.
Sifat ini membuat konstanta berguna untuk nilai-nilai dalam domain aplikasimu yang
mungkin perlu diketahui oleh beberapa bagian program, seperti jumlah poin maksimum
yang boleh diperoleh pemain dalam sebuah permainan, atau kecepatan cahaya.

Memberi nama pada nilai-nilai hardcoded yang digunakan di seluruh program sebagai
konstanta bermanfaat untuk menyampaikan makna nilai tersebut kepada pemelihara kode di
masa depan. Hal ini juga membantu agar hanya ada satu tempat di kodemu yang perlu
diubah jika nilai hardcoded tersebut suatu saat perlu diperbarui.

### Shadowing

Seperti yang kamu lihat dalam tutorial permainan tebak angka di [Bab
2][comparing-the-guess-to-the-secret-number]<!-- ignore -->, kamu dapat
mendeklarasikan variabel baru dengan nama yang sama seperti variabel sebelumnya.
Para Rustacean mengatakan bahwa variabel pertama di-*shadow* oleh variabel kedua,
yang berarti bahwa variabel kedua adalah yang akan dilihat kompilator ketika kamu
menggunakan nama variabel tersebut. Pada praktiknya, variabel kedua menutupi variabel
pertama, mengambil alih semua penggunaan nama variabel itu untuk dirinya sendiri
sampai variabel tersebut sendiri di-shadow atau scope-nya berakhir. Kita dapat
men-shadow sebuah variabel dengan menggunakan nama variabel yang sama dan mengulang
penggunaan kata kunci `let` sebagai berikut:

<span class="filename">Nama berkas: src/main.rs</span>

```rust
{{#rustdoc_include ../listings/ch03-common-programming-concepts/no-listing-03-shadowing/src/main.rs}}
```

Program ini pertama-tama mengikat `x` ke nilai `5`. Kemudian, program membuat
variabel baru `x` dengan mengulang `let x =`, mengambil nilai asli dan menambahkan
`1` sehingga nilai `x` menjadi `6`. Lalu, di dalam scope bagian dalam yang dibuat
dengan kurung kurawal, pernyataan `let` ketiga juga men-shadow `x` dan membuat
variabel baru, mengalikan nilai sebelumnya dengan `2` sehingga `x` memiliki nilai
`12`. Ketika scope tersebut berakhir, shadowing bagian dalam berakhir dan `x` kembali
menjadi `6`. Ketika kita menjalankan program ini, keluarannya adalah sebagai berikut:

```console
{{#include ../listings/ch03-common-programming-concepts/no-listing-03-shadowing/output.txt}}
```

Shadowing berbeda dengan menandai sebuah variabel sebagai `mut` karena kita akan
mendapatkan error saat kompilasi jika secara tidak sengaja kita mencoba menugaskan
ulang variabel ini tanpa menggunakan kata kunci `let`. Dengan menggunakan `let`, kita
dapat melakukan beberapa transformasi pada sebuah nilai tetapi membuat variabel
tersebut tetap immutable setelah transformasi selesai.

Perbedaan lain antara `mut` dan shadowing adalah karena kita secara efektif membuat
variabel baru saat menggunakan kata kunci `let` lagi, kita dapat mengubah tipe nilai
tetapi tetap menggunakan nama yang sama. Misalnya, katakanlah program kita meminta
pengguna untuk menunjukkan berapa banyak spasi yang mereka inginkan di antara
beberapa teks dengan memasukkan karakter spasi, lalu kita ingin menyimpan input
tersebut sebagai angka:

```rust
{{#rustdoc_include ../listings/ch03-common-programming-concepts/no-listing-04-shadowing-can-change-types/src/main.rs:here}}
```

Variabel `spaces` pertama bertipe string, dan variabel `spaces` kedua bertipe angka.
Dengan demikian, shadowing membebaskan kita dari keharusan membuat nama yang berbeda,
seperti `spaces_str` dan `spaces_num`; sebagai gantinya, kita dapat menggunakan kembali
nama `spaces` yang lebih sederhana. Namun, jika kita mencoba menggunakan `mut` untuk
hal ini, seperti yang ditunjukkan di sini, kita akan mendapatkan error saat kompilasi:

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch03-common-programming-concepts/no-listing-05-mut-cant-change-types/src/main.rs:here}}
```

Error tersebut menyatakan bahwa kita tidak diizinkan untuk mengubah tipe sebuah
variabel:

```console
{{#include ../listings/ch03-common-programming-concepts/no-listing-05-mut-cant-change-types/output.txt}}
```

Sekarang kita sudah menjelajahi cara kerja variabel, mari kita lihat tipe-tipe data
lain yang dapat dimilikinya.

[comparing-the-guess-to-the-secret-number]: ch02-00-guessing-game-tutorial.html#comparing-the-guess-to-the-secret-number
[data-types]: ch03-02-data-types.html#data-types
[storing-values-with-variables]: ch02-00-guessing-game-tutorial.html#storing-values-with-variables
[const-eval]: ../reference/const_eval.html
