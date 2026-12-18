## Memvalidasi Referensi dengan Lifetime

_Lifetime_ adalah jenis generic lain yang sudah kita pakai sebelumnya. Alih-alih
memastikan bahwa sebuah tipe memiliki perilaku yang kita inginkan, lifetime
memastikan bahwa referensi tetap valid selama kita membutuhkannya.

Satu detail yang belum kita bahas di bagian [“Referensi dan
Peminjaman”][references-and-borrowing]<!-- ignore --> pada Bab 4 adalah bahwa setiap
referensi di Rust memiliki lifetime, yaitu cakupan (scope) tempat referensi tersebut
valid. Sebagian besar waktu, lifetime bersifat implisit dan disimpulkan secara
otomatis, sama seperti sebagian besar waktu tipe juga disimpulkan secara otomatis.
Kita hanya diwajibkan menuliskan anotasi tipe ketika ada beberapa kemungkinan tipe.
Dengan cara yang mirip, kita harus menuliskan anotasi lifetime ketika lifetime dari
beberapa referensi bisa berhubungan dengan beberapa cara berbeda. Rust mengharuskan
kita menuliskan anotasi hubungan tersebut menggunakan parameter lifetime generic agar
memastikan bahwa referensi sebenarnya yang dipakai saat runtime pasti valid.

Menuliskan anotasi lifetime bahkan bukan konsep yang dimiliki sebagian besar bahasa
pemrograman lain, jadi ini mungkin terasa asing. Meskipun kita tidak akan membahas
lifetime secara menyeluruh di bab ini, kita akan membahas cara-cara umum kamu mungkin
menemui sintaks lifetime agar kamu bisa terbiasa dengan konsepnya.

<!-- Judul lama. Jangan dihapus atau tautan bisa rusak. -->

<a id="preventing-dangling-references-with-lifetimes"></a>

### Referensi Menggantung (Dangling References)

Tujuan utama lifetime adalah mencegah referensi menggantung (_dangling reference_),
yang jika diizinkan ada, akan membuat program mengacu pada data lain selain data yang
seharusnya dituju. Perhatikan program pada Kode 10-16, yang memiliki cakupan luar dan
cakupan dalam.

<figure class="listing" id="listing-10-16">


```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch10-generic-types-traits-and-lifetimes/listing-10-16/src/main.rs}}
```


<figcaption>Kode 10-16: Percobaan memakai referensi yang nilainya sudah keluar dari cakupan</figcaption>
</figure>

> Catatan: Contoh pada Kode 10-16, 10-17, dan 10-23 mendeklarasikan variabel tanpa
> memberinya nilai awal, sehingga nama variabel tersebut ada di cakupan luar. Sekilas,
> hal ini mungkin terlihat bertentangan dengan fakta bahwa Rust tidak memiliki nilai
> null. Namun, jika kita mencoba memakai variabel sebelum memberinya nilai, kita akan
> mendapat error saat kompilasi, yang menunjukkan bahwa Rust memang tidak mengizinkan
> nilai null.

Cakupan luar mendeklarasikan variabel bernama `r` tanpa nilai awal, dan cakupan dalam
mendeklarasikan variabel bernama `x` dengan nilai awal `5`. Di dalam cakupan dalam,
kita mencoba mengatur nilai `r` sebagai referensi ke `x`. Kemudian, cakupan dalam
berakhir, dan kita mencoba mencetak nilai dalam `r`. Kode ini tidak akan bisa
dikompilasi, karena nilai yang dituju `r` sudah keluar dari cakupan sebelum kita
mencoba memakainya. Berikut pesan errornya:

```console
{{#include ../listings/ch10-generic-types-traits-and-lifetimes/listing-10-16/output.txt}}
```

Pesan error tersebut mengatakan bahwa variabel `x` “tidak hidup cukup lama.” Alasannya
adalah `x` akan keluar dari cakupan ketika cakupan dalam berakhir pada baris 7. Tetapi
`r` masih valid untuk cakupan luar; karena cakupannya lebih besar, kita mengatakan
bahwa ia “hidup lebih lama.” Jika Rust mengizinkan kode ini berjalan, `r` akan
mengacu ke memori yang sudah dibebaskan ketika `x` keluar dari cakupan, dan apa pun
yang kita coba lakukan dengan `r` tidak akan berfungsi dengan benar. Jadi, bagaimana
Rust menentukan bahwa kode ini tidak valid? Caranya dengan memakai _borrow checker_.

### Borrow Checker

Kompilator Rust memiliki _borrow checker_ yang membandingkan cakupan untuk menentukan
apakah semua peminjaman valid. Kode 10-17 menunjukkan kode yang sama dengan Kode 10-16
tetapi dengan anotasi yang menunjukkan lifetime dari variabel-variabelnya.

<figure class="listing" id="listing-10-17">


```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch10-generic-types-traits-and-lifetimes/listing-10-17/src/main.rs}}
```


<figcaption>Kode 10-17: Anotasi lifetime dari <code>r</code> dan <code>x</code>, masing-masing bernama <code>'a</code> dan <code>'b</code></figcaption>
</figure>

Di sini, kita memberi anotasi lifetime `r` dengan `'a` dan lifetime `x` dengan `'b`.
Seperti yang kamu lihat, blok `'b` bagian dalam jauh lebih kecil dibanding blok
lifetime `'a` bagian luar. Pada waktu kompilasi, Rust membandingkan ukuran kedua
lifetime tersebut dan melihat bahwa `r` memiliki lifetime `'a`, tetapi ia mengacu ke
memori dengan lifetime `'b`. Program ditolak karena `'b` lebih pendek daripada `'a`:
objek yang dituju referensi tidak hidup selama referensi itu sendiri.

Kode 10-18 memperbaiki kode tersebut sehingga tidak ada referensi menggantung dan kode
bisa dikompilasi tanpa error.

<figure class="listing" id="listing-10-18">


```rust
{{#rustdoc_include ../listings/ch10-generic-types-traits-and-lifetimes/listing-10-18/src/main.rs}}
```


<figcaption>Kode 10-18: Referensi yang valid karena data memiliki lifetime yang lebih panjang daripada referensi</figcaption>
</figure>

Di sini, `x` memiliki lifetime `'b`, yang dalam kasus ini lebih besar daripada `'a`.
Artinya `r` bisa mengacu ke `x` karena Rust tahu bahwa referensi dalam `r` akan selalu
valid selama `x` valid.

Sekarang setelah kamu tahu di mana lifetime referensi berada dan bagaimana Rust
menganalisis lifetime untuk memastikan referensi akan selalu valid, mari kita jelajahi
lifetime generic pada parameter dan nilai kembalian fungsi.

### Lifetime Generic pada Fungsi

Kita akan menulis fungsi yang mengembalikan string slice yang lebih panjang dari dua
string slice. Fungsi ini akan menerima dua string slice dan mengembalikan satu string
slice. Setelah kita mengimplementasikan fungsi `longest`, kode pada Kode 10-19 seharusnya
mencetak `The longest string is abcd`.

<figure class="listing" id="listing-10-19">
<span class="file-name">Nama file: src/main.rs</span>


```rust,ignore
{{#rustdoc_include ../listings/ch10-generic-types-traits-and-lifetimes/listing-10-19/src/main.rs}}
```


<figcaption>Kode 10-19: Fungsi <code>main</code> yang memanggil fungsi <code>longest</code> untuk mencari yang lebih panjang dari dua string slice</figcaption>
</figure>

Perhatikan bahwa kita ingin fungsi menerima string slice, yang merupakan referensi,
bukan string, karena kita tidak ingin fungsi `longest` mengambil _ownership_ dari
parameternya. Lihat [“String Slice sebagai
Parameter”][string-slices-as-parameters]<!-- ignore --> di Bab 4 untuk pembahasan lebih
lanjut tentang mengapa parameter yang kita pakai pada Kode 10-19 adalah yang kita
inginkan.

Jika kita mencoba mengimplementasikan fungsi `longest` seperti pada Kode 10-20, kode
tersebut tidak akan bisa dikompilasi.

<figure class="listing" id="listing-10-20">
<span class="file-name">Nama file: src/main.rs</span>


```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch10-generic-types-traits-and-lifetimes/listing-10-20/src/main.rs:here}}
```


<figcaption>Kode 10-20: Implementasi fungsi <code>longest</code> yang mengembalikan yang lebih panjang dari dua string slice tetapi belum bisa dikompilasi</figcaption>
</figure>

Sebagai gantinya, kita mendapat error berikut yang membahas lifetime:

```console
{{#include ../listings/ch10-generic-types-traits-and-lifetimes/listing-10-20/output.txt}}
```

Teks bantuan mengungkap bahwa tipe kembalian membutuhkan parameter lifetime generic
karena Rust tidak bisa mengetahui apakah referensi yang dikembalikan mengacu ke `x`
atau `y`. Sebenarnya, kita juga tidak tahu, karena blok `if` di badan fungsi ini
mengembalikan referensi ke `x` dan blok `else` mengembalikan referensi ke `y`!

Ketika kita mendefinisikan fungsi ini, kita tidak tahu nilai konkret apa yang akan
diteruskan ke fungsi ini, jadi kita tidak tahu apakah kasus `if` atau kasus `else` yang
akan dijalankan. Kita juga tidak tahu lifetime konkret dari referensi yang akan
diteruskan, sehingga kita tidak bisa melihat cakupannya seperti yang kita lakukan pada
Kode 10-17 dan 10-18 untuk menentukan apakah referensi yang kita kembalikan akan selalu
valid. Borrow checker juga tidak bisa menentukan hal ini, karena ia tidak tahu
bagaimana lifetime `x` dan `y` berhubungan dengan lifetime nilai kembalian. Untuk
memperbaiki error ini, kita akan menambahkan parameter lifetime generic yang
mendefinisikan hubungan antar referensi agar borrow checker bisa melakukan analisisnya.

### Sintaks Anotasi Lifetime

Anotasi lifetime tidak mengubah berapa lama referensi mana pun hidup. Sebaliknya,
anotasi tersebut mendeskripsikan hubungan lifetime dari beberapa referensi satu sama
lain tanpa memengaruhi lifetime itu sendiri. Sama seperti fungsi dapat menerima tipe
apa pun ketika signature-nya menentukan parameter tipe generic, fungsi juga dapat
menerima referensi dengan lifetime apa pun dengan menentukan parameter lifetime generic.

Sintaks anotasi lifetime sedikit tidak biasa: nama parameter lifetime harus diawali
dengan tanda kutip tunggal (`'`) dan biasanya seluruhnya huruf kecil serta sangat
pendek, seperti tipe generic. Kebanyakan orang memakai nama `'a` untuk anotasi lifetime
pertama. Kita menaruh anotasi parameter lifetime setelah `&` dari sebuah referensi,
dengan memakai spasi untuk memisahkan anotasi dari tipe referensi.

Berikut beberapa contoh: referensi ke `i32` tanpa parameter lifetime, referensi ke
`i32` yang memiliki parameter lifetime bernama `'a`, dan referensi mutable ke `i32` yang
juga memiliki lifetime `'a`:

```rust,ignore
&i32        // sebuah referensi
&'a i32     // sebuah referensi dengan lifetime eksplisit
&'a mut i32 // sebuah referensi mutable dengan lifetime eksplisit
```

Satu anotasi lifetime saja tidak memiliki banyak arti, karena anotasi dimaksudkan untuk
memberi tahu Rust bagaimana parameter lifetime generic dari beberapa referensi saling
berhubungan. Mari kita periksa bagaimana anotasi lifetime berhubungan satu sama lain
dalam konteks fungsi `longest`.

<!-- Judul lama. Jangan dihapus atau tautan bisa rusak. -->

<a id="lifetime-annotations-in-function-signatures"></a>

### Dalam Signature Fungsi

Untuk memakai anotasi lifetime dalam signature fungsi, kita perlu mendeklarasikan
parameter lifetime generic di dalam tanda kurung sudut, di antara nama fungsi dan daftar
parameter, sama seperti yang kita lakukan dengan parameter tipe generic.

Kita ingin signature tersebut menyatakan batasan berikut: referensi yang dikembalikan
akan valid selama kedua parameter valid. Inilah hubungan antara lifetime parameter dan
nilai kembalian. Kita akan memberi nama lifetime itu `'a` lalu menambahkannya ke setiap
referensi, seperti yang ditunjukkan pada Kode 10-21.

<figure class="listing" id="listing-10-21">
<span class="file-name">Nama file: src/main.rs</span>


```rust
{{#rustdoc_include ../listings/ch10-generic-types-traits-and-lifetimes/listing-10-21/src/main.rs:here}}
```


<figcaption>Kode 10-21: Definisi fungsi <code>longest</code> yang menyatakan bahwa semua referensi dalam signature harus memiliki lifetime yang sama, yaitu <code>'a</code></figcaption>
</figure>

Kode ini seharusnya bisa dikompilasi dan menghasilkan hasil yang kita inginkan ketika
dipakai dengan fungsi `main` pada Kode 10-19.

Signature fungsi sekarang memberi tahu Rust bahwa untuk suatu lifetime `'a`, fungsi
menerima dua parameter, keduanya adalah string slice yang hidup setidaknya selama
lifetime `'a`. Signature fungsi juga memberi tahu Rust bahwa string slice yang
dikembalikan dari fungsi akan hidup setidaknya selama lifetime `'a`. Dalam praktiknya,
ini berarti lifetime dari referensi yang dikembalikan oleh fungsi `longest` sama dengan
lifetime terkecil dari nilai-nilai yang dituju oleh argumen fungsi. Hubungan inilah yang
kita inginkan agar Rust gunakan ketika menganalisis kode ini.

Ingat, ketika kita menentukan parameter lifetime dalam signature fungsi ini, kita tidak
mengubah lifetime nilai apa pun yang diteruskan atau dikembalikan. Sebaliknya, kita
menentukan bahwa borrow checker harus menolak nilai apa pun yang tidak mematuhi batasan
ini. Perhatikan bahwa fungsi `longest` tidak perlu tahu persis berapa lama `x` dan `y`
akan hidup, cukup tahu bahwa ada suatu cakupan yang bisa menggantikan `'a` dan memenuhi
signature ini.

Ketika memberi anotasi lifetime pada fungsi, anotasi tersebut ditaruh di signature
fungsi, bukan di badan fungsi. Anotasi lifetime menjadi bagian dari kontrak fungsi,
mirip dengan tipe-tipe dalam signature. Dengan membuat signature fungsi berisi kontrak
lifetime, analisis yang dilakukan kompilator Rust bisa lebih sederhana. Jika ada masalah
dengan cara fungsi dianotasi atau cara fungsi itu dipanggil, pesan error kompilator bisa
menunjuk ke bagian kode dan batasannya dengan lebih tepat. Jika sebaliknya kompilator
Rust membuat banyak inferensi tentang apa yang kita maksud sebagai hubungan lifetime,
kompilator mungkin hanya bisa menunjuk ke penggunaan kode kita yang berjarak banyak
langkah dari penyebab masalah.

Ketika kita memberikan referensi konkret ke `longest`, lifetime konkret yang menggantikan
`'a` adalah bagian dari cakupan `x` yang tumpang tindih dengan cakupan `y`. Dengan kata
lain, lifetime generic `'a` akan mendapat lifetime konkret yang sama dengan lifetime
terkecil antara `x` dan `y`. Karena kita sudah memberi anotasi referensi yang
dikembalikan dengan parameter lifetime yang sama, `'a`, referensi yang dikembalikan juga
akan valid selama lifetime terkecil antara `x` dan `y`.

Mari kita lihat bagaimana anotasi lifetime membatasi fungsi `longest` dengan memberikan
referensi yang memiliki lifetime konkret berbeda. Kode 10-22 adalah contoh yang
sederhana.

<figure class="listing" id="listing-10-22">
<span class="file-name">Nama file: src/main.rs</span>


```rust
{{#rustdoc_include ../listings/ch10-generic-types-traits-and-lifetimes/listing-10-22/src/main.rs:here}}
```


<figcaption>Kode 10-22: Memakai fungsi <code>longest</code> dengan referensi ke nilai <code>String</code> yang memiliki lifetime konkret berbeda</figcaption>
</figure>

Pada contoh ini, `string1` valid sampai akhir cakupan luar, `string2` valid sampai akhir
cakupan dalam, dan `result` mengacu ke sesuatu yang valid sampai akhir cakupan dalam.
Jalankan kode ini dan kamu akan melihat bahwa borrow checker menyetujuinya; kode akan
dikompilasi dan mencetak `The longest string is long string is long`.

Selanjutnya, mari kita coba contoh yang menunjukkan bahwa lifetime referensi di `result`
harus merupakan lifetime terkecil dari kedua argumen. Kita akan memindahkan deklarasi
variabel `result` ke luar cakupan dalam, tetapi tetap membiarkan penetapan nilai ke
variabel `result` berada di dalam cakupan dengan `string2`. Lalu, kita akan memindahkan
`println!` yang memakai `result` ke luar cakupan dalam, setelah cakupan dalam berakhir.
Kode pada Kode 10-23 tidak akan bisa dikompilasi.

<figure class="listing" id="listing-10-23">
<span class="file-name">Nama file: src/main.rs</span>


```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch10-generic-types-traits-and-lifetimes/listing-10-23/src/main.rs:here}}
```


<figcaption>Kode 10-23: Percobaan memakai <code>result</code> setelah <code>string2</code> keluar dari cakupan</figcaption>
</figure>

Ketika kita mencoba mengompilasi kode ini, kita mendapat error berikut:

```console
{{#include ../listings/ch10-generic-types-traits-and-lifetimes/listing-10-23/output.txt}}
```

Error tersebut menunjukkan bahwa agar `result` valid untuk pernyataan `println!`,
`string2` harus valid sampai akhir cakupan luar. Rust mengetahui hal ini karena kita
sudah memberi anotasi lifetime pada parameter dan nilai kembalian fungsi dengan
parameter lifetime yang sama, `'a`.

Sebagai manusia, kita bisa melihat kode ini dan menyadari bahwa `string1` lebih panjang
dari `string2`, dan karena itu, `result` akan berisi referensi ke `string1`. Karena
`string1` belum keluar dari cakupan, referensi ke `string1` masih akan valid untuk
pernyataan `println!`. Namun, kompilator tidak bisa melihat bahwa referensi tersebut
valid dalam kasus ini. Kita sudah memberi tahu Rust bahwa lifetime referensi yang
dikembalikan oleh fungsi `longest` sama dengan lifetime terkecil dari referensi yang
diteruskan. Oleh karena itu, borrow checker melarang kode pada Kode 10-23 karena
kemungkinan mengandung referensi yang tidak valid.

Cobalah merancang lebih banyak eksperimen yang memvariasikan nilai dan lifetime referensi
yang diteruskan ke fungsi `longest` serta cara referensi yang dikembalikan digunakan.
Buatlah hipotesis apakah eksperimenmu akan lolos dari borrow checker sebelum kamu
mengompilasi; lalu, periksa apakah tebakanmu benar!

<!-- Judul lama. Jangan dihapus atau tautan bisa rusak. -->

<a id="thinking-in-terms-of-lifetimes"></a>

### Hubungan Antar Lifetime

Cara kamu perlu menentukan parameter lifetime bergantung pada apa yang dilakukan
fungsimu. Misalnya, jika kita mengubah implementasi fungsi `longest` agar selalu
mengembalikan parameter pertama alih-alih string slice terpanjang, kita tidak perlu
menentukan lifetime pada parameter `y`. Kode berikut akan bisa dikompilasi:

<figure class="listing">
<span class="file-name">Nama file: src/main.rs</span>


```rust
{{#rustdoc_include ../listings/ch10-generic-types-traits-and-lifetimes/no-listing-08-only-one-reference-with-lifetime/src/main.rs:here}}
```


</figure>

Kita menentukan parameter lifetime `'a` untuk parameter `x` dan tipe kembalian, tetapi
tidak untuk parameter `y`, karena lifetime `y` tidak memiliki hubungan apa pun dengan
lifetime `x` atau nilai kembalian.

Ketika mengembalikan referensi dari sebuah fungsi, parameter lifetime untuk tipe
kembalian harus cocok dengan parameter lifetime salah satu parameter. Jika referensi yang
dikembalikan _tidak_ mengacu ke salah satu parameter, ia pasti mengacu ke nilai yang dibuat
di dalam fungsi ini. Namun, itu akan menjadi referensi menggantung karena nilainya akan
keluar dari cakupan di akhir fungsi. Pertimbangkan implementasi fungsi `longest` berikut
yang mencoba, tetapi tidak akan bisa dikompilasi:

<figure class="listing">
<span class="file-name">Nama file: src/main.rs</span>


```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch10-generic-types-traits-and-lifetimes/no-listing-09-unrelated-lifetime/src/main.rs:here}}
```


</figure>

Di sini, meskipun kita sudah menentukan parameter lifetime `'a` untuk tipe kembalian,
implementasi ini akan gagal dikompilasi karena lifetime nilai kembalian sama sekali tidak
berhubungan dengan lifetime parameter. Berikut pesan error yang kita dapat:

```console
{{#include ../listings/ch10-generic-types-traits-and-lifetimes/no-listing-09-unrelated-lifetime/output.txt}}
```

Masalahnya adalah `result` keluar dari cakupan dan dibersihkan di akhir fungsi
`longest`. Kita juga mencoba mengembalikan referensi ke `result` dari fungsi. Tidak ada
cara untuk menentukan parameter lifetime yang bisa mengubah referensi menggantung ini,
dan Rust tidak akan membiarkan kita membuat referensi menggantung. Dalam kasus ini,
perbaikan terbaik adalah mengembalikan tipe data yang dimiliki (owned) alih-alih
referensi, sehingga fungsi pemanggil bertanggung jawab untuk membersihkan nilai tersebut.

Pada akhirnya, sintaks lifetime adalah tentang menghubungkan lifetime dari berbagai
parameter dan nilai kembalian fungsi. Setelah terhubung, Rust memiliki cukup informasi
untuk mengizinkan operasi yang aman terhadap memori dan melarang operasi yang akan
membuat pointer menggantung atau melanggar keamanan memori.

<!-- Judul lama. Jangan dihapus atau tautan bisa rusak. -->

<a id="lifetime-annotations-in-struct-definitions"></a>

### Dalam Definisi Struct

Sejauh ini, struct yang kita definisikan semuanya menyimpan tipe yang dimiliki (owned).
Kita bisa mendefinisikan struct yang menyimpan referensi, tetapi dalam kasus itu, kita
perlu menambahkan anotasi lifetime pada setiap referensi dalam definisi struct. Kode
10-24 memiliki struct bernama `ImportantExcerpt` yang menyimpan string slice.

<figure class="listing" id="listing-10-24">
<span class="file-name">Nama file: src/main.rs</span>


```rust
{{#rustdoc_include ../listings/ch10-generic-types-traits-and-lifetimes/listing-10-24/src/main.rs}}
```


<figcaption>Kode 10-24: Struct yang menyimpan referensi sehingga membutuhkan anotasi lifetime</figcaption>
</figure>

Struct ini memiliki satu field `part` yang menyimpan string slice, yaitu sebuah referensi.
Sama seperti tipe data generic, kita mendeklarasikan nama parameter lifetime generic di
dalam tanda kurung sudut setelah nama struct agar kita bisa memakai parameter lifetime itu
di dalam definisi struct. Anotasi ini berarti sebuah instans `ImportantExcerpt` tidak boleh
hidup lebih lama daripada referensi yang ia simpan di field `part`-nya.

Fungsi `main` di sini membuat instans struct `ImportantExcerpt` yang menyimpan referensi
ke kalimat pertama dari `String` yang dimiliki oleh variabel `novel`. Data di `novel` sudah
ada sebelum instans `ImportantExcerpt` dibuat. Selain itu, `novel` tidak keluar dari
cakupan sampai setelah `ImportantExcerpt` keluar dari cakupan, sehingga referensi di dalam
instans `ImportantExcerpt` tetap valid.

### Elision Lifetime

Kamu sudah belajar bahwa setiap referensi memiliki lifetime dan kamu perlu menentukan
parameter lifetime untuk fungsi atau struct yang memakai referensi. Namun, kita punya
sebuah fungsi di Kode 4-9, yang ditampilkan lagi pada Kode 10-25, yang bisa dikompilasi
tanpa anotasi lifetime.

<figure class="listing" id="listing-10-25">
<span class="file-name">Nama file: src/lib.rs</span>


```rust
{{#rustdoc_include ../listings/ch10-generic-types-traits-and-lifetimes/listing-10-25/src/main.rs:here}}
```


<figcaption>Kode 10-25: Fungsi yang kita definisikan pada Kode 4-9 yang bisa dikompilasi tanpa anotasi lifetime, padahal parameter dan tipe kembaliannya adalah referensi</figcaption>
</figure>

Alasan fungsi ini bisa dikompilasi tanpa anotasi lifetime bersifat historis: pada versi
awal Rust (sebelum 1.0), kode ini tidak akan bisa dikompilasi, karena setiap referensi
membutuhkan lifetime yang eksplisit. Pada saat itu, signature fungsi akan ditulis seperti
ini:

```rust,ignore
fn first_word<'a>(s: &'a str) -> &'a str {
```

Setelah menulis banyak kode Rust, tim Rust menemukan bahwa programmer Rust terus-menerus
menuliskan anotasi lifetime yang sama dalam situasi tertentu. Situasi-situasi ini dapat
diprediksi dan mengikuti beberapa pola deterministik. Para pengembang memprogram pola-pola
ini ke dalam kode kompilator agar borrow checker bisa menyimpulkan lifetime dalam situasi
tersebut dan tidak memerlukan anotasi eksplisit.

Bagian sejarah Rust ini relevan karena mungkin saja pola deterministik yang lebih banyak
akan muncul dan ditambahkan ke kompilator. Di masa depan, bahkan lebih sedikit anotasi
lifetime yang mungkin dibutuhkan.

Pola-pola yang diprogram ke dalam analisis referensi Rust disebut _aturan elision
lifetime_ (_lifetime elision rules_). Ini bukan aturan yang harus diikuti programmer;
melainkan sekumpulan kasus khusus yang akan dipertimbangkan kompilator, dan jika kode
kamu cocok dengan kasus-kasus ini, kamu tidak perlu menuliskan lifetime secara eksplisit.

Aturan elision tidak menyediakan inferensi penuh. Jika masih ada ambiguitas tentang
lifetime apa yang dimiliki referensi setelah Rust menerapkan aturan, kompilator tidak akan
menebak lifetime untuk sisa referensi tersebut. Alih-alih menebak, kompilator akan
memberimu error yang bisa diselesaikan dengan menambahkan anotasi lifetime.

Lifetime pada parameter fungsi atau method disebut _lifetime input_, dan lifetime pada nilai
kembalian disebut _lifetime output_.

Kompilator menggunakan tiga aturan untuk mencari tahu lifetime referensi ketika tidak ada
anotasi eksplisit. Aturan pertama berlaku untuk lifetime input, dan aturan kedua serta
ketiga berlaku untuk lifetime output. Jika kompilator sudah sampai di akhir tiga aturan
dan masih ada referensi yang tidak bisa ditentukan lifetime-nya, kompilator akan berhenti
dengan error. Aturan-aturan ini berlaku untuk definisi `fn` maupun blok `impl`.

Aturan pertama adalah kompilator memberikan parameter lifetime pada setiap parameter yang
merupakan referensi. Dengan kata lain, fungsi dengan satu parameter mendapat satu parameter
lifetime: `fn foo<'a>(x: &'a i32)`; fungsi dengan dua parameter mendapat dua parameter
lifetime yang terpisah: `fn foo<'a, 'b>(x: &'a i32, y: &'b i32)`; dan seterusnya.

Aturan kedua adalah jika tepat ada satu parameter lifetime input, lifetime tersebut diberikan
ke semua parameter lifetime output: `fn foo<'a>(x: &'a i32) -> &'a i32`.

Aturan ketiga adalah jika ada beberapa parameter lifetime input, tetapi salah satunya adalah
`&self` atau `&mut self` karena ini adalah method, lifetime dari `self` diberikan ke semua
parameter lifetime output. Aturan ketiga ini membuat method jauh lebih enak dibaca dan
ditulis karena simbol yang dibutuhkan lebih sedikit.

Mari kita berpura-pura menjadi kompilator. Kita akan menerapkan aturan-aturan ini untuk
mencari tahu lifetime referensi dalam signature fungsi `first_word` pada Kode 10-25.
Signature dimulai tanpa lifetime yang terkait dengan referensinya:

```rust,ignore
fn first_word(s: &str) -> &str {
```

Lalu, kompilator menerapkan aturan pertama, yang menyatakan bahwa setiap parameter
mendapat lifetime-nya sendiri. Kita akan menamainya `'a` seperti biasa, sehingga sekarang
signature-nya menjadi seperti ini:

```rust,ignore
fn first_word<'a>(s: &'a str) -> &str {
```

Aturan kedua berlaku karena tepat ada satu lifetime input. Aturan kedua menyatakan bahwa
lifetime dari satu parameter input diberikan ke lifetime output, sehingga signature sekarang
menjadi seperti ini:

```rust,ignore
fn first_word<'a>(s: &'a str) -> &'a str {
```

Sekarang semua referensi dalam signature fungsi ini memiliki lifetime, dan kompilator bisa
melanjutkan analisisnya tanpa perlu programmer menganotasi lifetime dalam signature fungsi
ini.

Mari kita lihat contoh lain, kali ini memakai fungsi `longest` yang belum memiliki parameter
lifetime ketika kita mulai mengerjakannya pada Kode 10-20:

```rust,ignore
fn longest(x: &str, y: &str) -> &str {
```

Mari kita terapkan aturan pertama: setiap parameter mendapat lifetime-nya sendiri. Kali ini
kita punya dua parameter, bukan satu, sehingga kita punya dua lifetime:

```rust,ignore
fn longest<'a, 'b>(x: &'a str, y: &'b str) -> &str {
```

Kamu bisa melihat bahwa aturan kedua tidak berlaku, karena ada lebih dari satu lifetime
input. Aturan ketiga juga tidak berlaku, karena `longest` adalah fungsi, bukan method, sehingga
tidak ada parameter yang berupa `self`. Setelah menjalankan ketiga aturan, kita masih belum
mengetahui lifetime dari tipe kembalian. Inilah sebabnya kita mendapat error ketika mencoba
mengompilasi kode pada Kode 10-20: kompilator sudah menjalankan aturan elision lifetime tetapi
tetap tidak bisa menentukan semua lifetime referensi dalam signature.

Karena aturan ketiga sebenarnya hanya berlaku dalam signature method, kita akan melihat
lifetime dalam konteks tersebut selanjutnya untuk melihat mengapa aturan ketiga berarti kita
jarang perlu menganotasi lifetime dalam signature method.

<!-- Judul lama. Jangan dihapus atau tautan bisa rusak. -->

<a id="lifetime-annotations-in-method-definitions"></a>

### Dalam Definisi Method

Ketika kita mengimplementasikan method pada struct yang memiliki lifetime, kita memakai
sintaks yang sama dengan parameter tipe generic, seperti yang ditunjukkan pada Kode 10-11.
Di mana kita mendeklarasikan dan memakai parameter lifetime bergantung pada apakah parameter
tersebut berhubungan dengan field struct atau dengan parameter dan nilai kembalian method.

Nama lifetime untuk field struct selalu perlu dideklarasikan setelah kata kunci `impl` dan
kemudian dipakai setelah nama struct, karena lifetime tersebut merupakan bagian dari tipe
struct.

Dalam signature method di dalam blok `impl`, referensi mungkin terikat pada lifetime referensi
di field struct, atau mungkin independen. Selain itu, aturan elision lifetime sering membuat
anotasi lifetime tidak diperlukan dalam signature method. Mari kita lihat beberapa contoh
menggunakan struct bernama `ImportantExcerpt` yang kita definisikan pada Kode 10-24.

Pertama, kita akan memakai method bernama `level` yang satu-satunya parameternya adalah
referensi ke `self` dan nilai kembaliannya adalah `i32`, yang bukan referensi ke apa pun:

```rust
{{#rustdoc_include ../listings/ch10-generic-types-traits-and-lifetimes/no-listing-10-lifetimes-on-methods/src/main.rs:1st}}
```

Deklarasi parameter lifetime setelah `impl` dan pemakaiannya setelah nama tipe memang
diwajibkan, tetapi karena aturan elision pertama, kita tidak diwajibkan menganotasi lifetime
dari referensi ke `self`.

Berikut contoh ketika aturan elision lifetime ketiga berlaku:

```rust
{{#rustdoc_include ../listings/ch10-generic-types-traits-and-lifetimes/no-listing-10-lifetimes-on-methods/src/main.rs:3rd}}
```

Ada dua lifetime input, sehingga Rust menerapkan aturan elision lifetime pertama dan memberikan
`&self` dan `announcement` masing-masing lifetime-nya sendiri. Kemudian, karena salah satu
parameternya adalah `&self`, tipe kembalian mendapat lifetime dari `&self`, dan semua lifetime
sudah diperhitungkan.

### Lifetime Statis (`'static`)

Satu lifetime khusus yang perlu kita bahas adalah `'static`, yang menunjukkan bahwa referensi
yang terkait _bisa_ hidup selama seluruh durasi program. Semua literal string memiliki lifetime
`'static`, yang bisa kita anotasi sebagai berikut:

```rust
let s: &'static str = "I have a static lifetime.";
```

Teks string ini disimpan langsung di dalam binary program, yang selalu tersedia. Oleh karena
itu, lifetime dari semua literal string adalah `'static`.

Kamu mungkin melihat saran di pesan error untuk menggunakan lifetime `'static`. Namun, sebelum
menentukan `'static` sebagai lifetime sebuah referensi, pikirkan apakah referensi yang kamu
miliki benar-benar hidup selama seluruh program, dan apakah kamu memang menginginkannya. Sebagian
besar waktu, pesan error yang menyarankan lifetime `'static` terjadi karena mencoba membuat
referensi menggantung atau ketidakcocokan lifetime yang tersedia. Dalam kasus seperti itu,
solusinya adalah memperbaiki masalah tersebut, bukan menentukan lifetime `'static`.

<!-- Judul lama. Jangan dihapus atau tautan bisa rusak. -->

<a id="generic-type-parameters-trait-bounds-and-lifetimes-together"></a>

## Parameter Tipe Generic, Trait Bound, dan Lifetime Bersama

Mari kita lihat sekilas sintaks untuk menentukan parameter tipe generic, trait bound, dan
lifetime sekaligus dalam satu fungsi!

```rust
{{#rustdoc_include ../listings/ch10-generic-types-traits-and-lifetimes/no-listing-11-generics-traits-and-lifetimes/src/main.rs:here}}
```

Ini adalah fungsi `longest` dari Kode 10-21 yang mengembalikan yang lebih panjang dari dua
string slice. Tetapi sekarang fungsi ini memiliki parameter tambahan bernama `ann` dengan tipe
generic `T`, yang bisa diisi oleh tipe apa pun yang mengimplementasikan trait `Display` seperti
yang ditentukan oleh klausa `where`. Parameter tambahan ini akan dicetak memakai `{}`, itulah
sebabnya trait bound `Display` diperlukan. Karena lifetime adalah salah satu jenis generic,
deklarasi parameter lifetime `'a` dan parameter tipe generic `T` ditaruh dalam daftar yang sama di
dalam tanda kurung sudut setelah nama fungsi.

## Ringkasan

Kita sudah membahas banyak hal di bab ini! Sekarang setelah kamu mengenal parameter tipe generic,
trait dan trait bound, serta parameter lifetime generic, kamu siap menulis kode tanpa pengulangan
yang bekerja di banyak situasi berbeda. Parameter tipe generic memungkinkanmu menerapkan kode pada
tipe yang berbeda. Trait dan trait bound memastikan bahwa meskipun tipenya generic, tipe tersebut
akan memiliki perilaku yang dibutuhkan kode. Kamu sudah belajar memakai anotasi lifetime untuk
memastikan kode fleksibel ini tidak memiliki referensi menggantung. Dan semua analisis ini terjadi
pada waktu kompilasi, yang tidak memengaruhi performa runtime!

Percaya atau tidak, masih banyak yang bisa dipelajari tentang topik-topik yang kita bahas di bab
ini: Bab 18 membahas trait object, yang merupakan cara lain untuk memakai trait. Ada juga skenario
yang lebih kompleks yang melibatkan anotasi lifetime, yang hanya akan kamu butuhkan dalam skenario
yang sangat lanjut; untuk itu, kamu sebaiknya membaca [Rust Reference][reference]. Tetapi
selanjutnya, kamu akan belajar cara menulis tes di Rust agar kamu bisa memastikan kode kamu
berjalan sebagaimana mestinya.

[references-and-borrowing]: ch04-02-references-and-borrowing.html#references-and-borrowing
[string-slices-as-parameters]: ch04-03-slices.html#string-slices-as-parameters
[reference]: ../reference/trait-bounds.html
