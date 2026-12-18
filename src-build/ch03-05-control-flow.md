<a id="control-flow"></a>

## Alur Kontrol

Kemampuan untuk menjalankan kode tertentu bergantung pada apakah suatu kondisi
bernilai `true`, dan kemampuan untuk menjalankan kode secara berulang selama suatu
kondisi bernilai `true`, adalah blok bangunan dasar di sebagian besar bahasa
pemrograman. Konstruksi paling umum yang memungkinkanmu mengontrol alur eksekusi kode
Rust adalah ekspresi `if` dan perulangan (*loop*).

### Ekspresi `if`

Ekspresi `if` memungkinkanmu mencabangkan kode berdasarkan kondisi. Kamu memberikan
sebuah kondisi lalu menyatakan, “Jika kondisi ini terpenuhi, jalankan blok kode ini.
Jika kondisi tidak terpenuhi, jangan jalankan blok kode ini.”

Buat proyek baru bernama *branches* di direktori *projects*-mu untuk mengeksplorasi
ekspresi `if`. Di dalam berkas *src/main.rs*, masukkan kode berikut:

<span class="filename">Nama berkas: src/main.rs</span>

```rust
{{#rustdoc_include ../listings/ch03-common-programming-concepts/no-listing-26-if-true/src/main.rs}}
```

Semua ekspresi `if` dimulai dengan kata kunci `if`, diikuti oleh sebuah kondisi. Dalam
kasus ini, kondisinya memeriksa apakah variabel `number` memiliki nilai yang kurang dari
5. Kita menempatkan blok kode yang akan dijalankan jika kondisi bernilai `true` tepat
setelah kondisi, di dalam kurung kurawal. Blok kode yang terkait dengan kondisi dalam
ekspresi `if` kadang disebut *arm*, sama seperti arm dalam ekspresi `match` yang telah
kita bahas di bagian [“Membandingkan Tebakan dengan Angka Rahasia”][comparing-the-guess-to-the-secret-number]<!--
ignore --> pada Bab 2.

Secara opsional, kita juga dapat menyertakan ekspresi `else`, yang kita pilih untuk
dilakukan di sini, untuk memberi program blok kode alternatif yang dijalankan jika
kondisi dievaluasi menjadi `false`. Jika kamu tidak menyediakan ekspresi `else` dan
kondisinya `false`, program hanya akan melewati blok `if` dan berpindah ke bagian kode
berikutnya.

Cobalah jalankan kode ini; kamu seharusnya melihat keluaran berikut:

```console
{{#include ../listings/ch03-common-programming-concepts/no-listing-26-if-true/output.txt}}
```

Mari coba mengubah nilai `number` menjadi nilai yang membuat kondisinya `false` untuk
melihat apa yang terjadi:

```rust,ignore
{{#rustdoc_include ../listings/ch03-common-programming-concepts/no-listing-27-if-false/src/main.rs:here}}
```

Jalankan program lagi, dan perhatikan keluarannya:

```console
{{#include ../listings/ch03-common-programming-concepts/no-listing-27-if-false/output.txt}}
```

Perlu juga dicatat bahwa kondisi dalam kode ini *harus* berupa `bool`. Jika kondisinya
bukan `bool`, kita akan mendapatkan error. Misalnya, cobalah jalankan kode berikut:

<span class="filename">Nama berkas: src/main.rs</span>

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch03-common-programming-concepts/no-listing-28-if-condition-must-be-bool/src/main.rs}}
```

Kali ini, kondisi `if` dievaluasi menjadi nilai `3`, dan Rust menampilkan error:

```console
{{#include ../listings/ch03-common-programming-concepts/no-listing-28-if-condition-must-be-bool/output.txt}}
```

Error tersebut menunjukkan bahwa Rust mengharapkan `bool` tetapi mendapatkan integer.
Berbeda dengan bahasa seperti Ruby dan JavaScript, Rust tidak akan secara otomatis
mencoba mengonversi tipe non-Boolean menjadi Boolean. Kamu harus eksplisit dan selalu
memberikan `if` sebuah Boolean sebagai kondisinya. Jika kita ingin blok kode `if` hanya
dijalankan ketika sebuah angka tidak sama dengan `0`, misalnya, kita dapat mengubah
ekspresi `if` menjadi seperti berikut:

<span class="filename">Nama berkas: src/main.rs</span>

```rust
{{#rustdoc_include ../listings/ch03-common-programming-concepts/no-listing-29-if-not-equal-0/src/main.rs}}
```

Menjalankan kode ini akan mencetak `number was something other than zero`.

#### Menangani Beberapa Kondisi dengan `else if`

Kamu dapat menggunakan beberapa kondisi dengan menggabungkan `if` dan `else` dalam
ekspresi `else if`. Misalnya:

<span class="filename">Nama berkas: src/main.rs</span>

```rust
{{#rustdoc_include ../listings/ch03-common-programming-concepts/no-listing-30-else-if/src/main.rs}}
```

Program ini memiliki empat kemungkinan jalur yang dapat diambil. Setelah menjalankannya,
kamu seharusnya melihat keluaran berikut:

```console
{{#include ../listings/ch03-common-programming-concepts/no-listing-30-else-if/output.txt}}
```

Ketika program ini dieksekusi, ia memeriksa setiap ekspresi `if` secara berurutan dan
menjalankan badan pertama yang kondisinya dievaluasi menjadi `true`. Perhatikan bahwa
meskipun 6 habis dibagi 2, kita tidak melihat keluaran `number is divisible by 2`, dan
kita juga tidak melihat teks `number is not divisible by 4, 3, or 2` dari blok `else`.
Itu karena Rust hanya menjalankan blok untuk kondisi `true` pertama, dan setelah
menemukannya, Rust bahkan tidak memeriksa sisanya.

Menggunakan terlalu banyak ekspresi `else if` dapat membuat kodemu berantakan, jadi jika
kamu memiliki lebih dari satu, kamu mungkin ingin merefaktor kodemu. Bab 6 menjelaskan
konstruksi percabangan Rust yang ampuh bernama `match` untuk kasus-kasus seperti ini.

#### Menggunakan `if` dalam Pernyataan `let`

Karena `if` adalah sebuah ekspresi, kita dapat menggunakannya di sisi kanan pernyataan
`let` untuk menugaskan hasilnya ke sebuah variabel, seperti pada Kode 3-2.

<figure class="listing" id="listing-3-2">
<span class="file-name">Nama file: src/main.rs</span>


```rust
{{#rustdoc_include ../listings/ch03-common-programming-concepts/listing-03-02/src/main.rs}}
```


<figcaption>Kode 3-2: Menugaskan hasil dari ekspresi <code>if</code> ke sebuah variabel</figcaption>
</figure>

Variabel `number` akan diikat ke sebuah nilai berdasarkan hasil dari ekspresi `if`.
Jalankan kode ini untuk melihat apa yang terjadi:

```console
{{#include ../listings/ch03-common-programming-concepts/listing-03-02/output.txt}}
```

Ingatlah bahwa blok kode dievaluasi menjadi ekspresi terakhir di dalamnya, dan angka
sendiri juga merupakan ekspresi. Dalam kasus ini, nilai dari seluruh ekspresi `if`
bergantung pada blok kode mana yang dijalankan. Ini berarti nilai-nilai yang berpotensi
menjadi hasil dari setiap arm `if` harus memiliki tipe yang sama; dalam Kode 3-2, hasil
dari arm `if` maupun arm `else` keduanya berupa integer `i32`. Jika tipenya tidak cocok,
seperti pada contoh berikut, kita akan mendapatkan error:

<span class="filename">Nama berkas: src/main.rs</span>

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch03-common-programming-concepts/no-listing-31-arms-must-return-same-type/src/main.rs}}
```

Ketika kita mencoba mengompilasi kode ini, kita akan mendapatkan error. Arm `if` dan
`else` memiliki tipe nilai yang tidak kompatibel, dan Rust menunjukkan dengan tepat di
mana letak masalahnya dalam program:

```console
{{#include ../listings/ch03-common-programming-concepts/no-listing-31-arms-must-return-same-type/output.txt}}
```

Ekspresi dalam blok `if` dievaluasi menjadi sebuah integer, dan ekspresi dalam blok `else`
dievaluasi menjadi sebuah string. Ini tidak akan berfungsi, karena variabel harus memiliki
satu tipe tunggal, dan Rust perlu mengetahui dengan pasti pada waktu kompilasi tipe
variabel `number`. Mengetahui tipe `number` memungkinkan kompilator memverifikasi bahwa
tipe tersebut valid di setiap tempat kita menggunakan `number`. Rust tidak akan dapat
melakukan itu jika tipe `number` hanya ditentukan saat runtime; kompilator akan menjadi
lebih kompleks dan akan memberikan jaminan yang lebih sedikit tentang kode jika harus
melacak beberapa tipe hipotetis untuk variabel mana pun.

### Pengulangan dengan Loop

Sering kali berguna untuk menjalankan blok kode lebih dari sekali. Untuk tugas ini, Rust
menyediakan beberapa *loop*, yang akan menjalankan kode di dalam badan loop sampai akhir
lalu langsung kembali ke awal. Untuk bereksperimen dengan loop, mari buat proyek baru
bernama *loops*.

Rust memiliki tiga jenis loop: `loop`, `while`, dan `for`. Mari coba masing-masing.

#### Mengulang Kode dengan `loop`

Kata kunci `loop` memberi tahu Rust untuk menjalankan blok kode berulang kali, baik
selamanya atau sampai kamu secara eksplisit memberi tahu untuk berhenti.

Sebagai contoh, ubah berkas *src/main.rs* di direktori *loops*-mu agar terlihat seperti
ini:

<span class="filename">Nama berkas: src/main.rs</span>

```rust,ignore
{{#rustdoc_include ../listings/ch03-common-programming-concepts/no-listing-32-loop/src/main.rs}}
```

Ketika kita menjalankan program ini, kita akan melihat `again!` dicetak berulang kali
secara terus-menerus sampai kita menghentikan program secara manual. Sebagian besar
terminal mendukung pintasan keyboard <kbd>ctrl</kbd>-<kbd>C</kbd> untuk menghentikan
program yang terjebak dalam loop yang terus-menerus. Cobalah:

<!-- manual-regeneration
cd listings/ch03-common-programming-concepts/no-listing-32-loop
cargo run
CTRL-C
-->

```console
$ cargo run
   Compiling loops v0.1.0 (file:///projects/loops)
    Finished `dev` profile [unoptimized + debuginfo] target(s) in 0.08s
     Running `target/debug/loops`
again!
again!
again!
again!
^Cagain!
```

Simbol `^C` merepresentasikan tempat kamu menekan <kbd>ctrl</kbd>-<kbd>C</kbd>.

Kamu mungkin melihat atau tidak melihat kata `again!` dicetak setelah `^C`, tergantung
pada posisi kode dalam loop saat menerima sinyal interupsi.

Untungnya, Rust juga menyediakan cara untuk keluar dari loop menggunakan kode. Kamu dapat
menempatkan kata kunci `break` di dalam loop untuk memberi tahu program kapan harus
berhenti mengeksekusi loop. Ingat bahwa kita melakukan ini dalam permainan tebak angka di
bagian [“Keluar Setelah Tebakan Benar”][quitting-after-a-correct-guess]<!-- ignore
--> pada Bab 2 untuk keluar dari program ketika pengguna memenangkan permainan dengan
menebak angka yang benar.

Kita juga menggunakan `continue` dalam permainan tebak angka, yang dalam sebuah loop
memberi tahu program untuk melewati kode yang tersisa dalam iterasi loop ini dan
berpindah ke iterasi berikutnya.

#### Mengembalikan Nilai dari Loop

Salah satu kegunaan `loop` adalah untuk mencoba ulang suatu operasi yang kamu tahu mungkin
gagal, seperti memeriksa apakah sebuah thread telah menyelesaikan pekerjaannya. Kamu
mungkin juga perlu meneruskan hasil dari operasi tersebut keluar dari loop ke bagian kode
lainnya. Untuk melakukan ini, kamu dapat menambahkan nilai yang ingin dikembalikan setelah
ekspresi `break` yang kamu gunakan untuk menghentikan loop; nilai itu akan dikembalikan
dari loop sehingga kamu dapat menggunakannya, seperti yang ditunjukkan di sini:

```rust
{{#rustdoc_include ../listings/ch03-common-programming-concepts/no-listing-33-return-value-from-loop/src/main.rs}}
```

Sebelum loop, kita mendeklarasikan variabel bernama `counter` dan menginisialisasinya
dengan `0`. Lalu, kita mendeklarasikan variabel bernama `result` untuk menampung nilai yang
dikembalikan dari loop. Pada setiap iterasi loop, kita menambahkan `1` ke variabel
`counter`, lalu memeriksa apakah `counter` sama dengan `10`. Ketika sudah sama, kita
menggunakan kata kunci `break` dengan nilai `counter * 2`. Setelah loop, kita menggunakan
titik koma untuk mengakhiri pernyataan yang menugaskan nilai ke `result`. Terakhir, kita
mencetak nilai di `result`, yang dalam kasus ini adalah `20`.

Kamu juga dapat melakukan `return` dari dalam loop. Sementara `break` hanya keluar dari
loop saat ini, `return` selalu keluar dari fungsi saat ini.

<!-- Old headings. Do not remove or links may break. -->
<a id="loop-labels-to-disambiguate-between-multiple-loops"></a>

#### Membedakan dengan Label Loop

Jika kamu memiliki loop di dalam loop, `break` dan `continue` berlaku untuk loop terdalam
pada titik tersebut. Kamu dapat memberikan sebuah *label loop* secara opsional pada sebuah
loop, yang kemudian dapat digunakan dengan `break` atau `continue` untuk menentukan bahwa
kata kunci tersebut berlaku untuk loop yang diberi label, alih-alih loop terdalam. Label
loop harus diawali dengan satu tanda kutip tunggal. Berikut contoh dengan dua loop
bersarang:

```rust
{{#rustdoc_include ../listings/ch03-common-programming-concepts/no-listing-32-5-loop-labels/src/main.rs}}
```

Loop luar memiliki label `'counting_up`, dan akan menghitung naik dari 0 hingga 2. Loop
dalam tanpa label menghitung turun dari 10 hingga 9. `break` pertama yang tidak menentukan
label hanya akan keluar dari loop dalam. Pernyataan `break
'counting_up;` akan keluar dari loop luar. Kode ini mencetak:

```console
{{#rustdoc_include ../listings/ch03-common-programming-concepts/no-listing-32-5-loop-labels/output.txt}}
```

<!-- Old headings. Do not remove or links may break. -->
<a id="conditional-loops-with-while"></a>

#### Menyederhanakan Loop Kondisional dengan `while`

Sebuah program sering kali perlu mengevaluasi suatu kondisi di dalam loop. Selama kondisi
bernilai `true`, loop berjalan. Ketika kondisi tidak lagi `true`, program memanggil
`break`, menghentikan loop. Dimungkinkan untuk mengimplementasikan perilaku seperti ini
dengan kombinasi `loop`, `if`, `else`, dan `break`; kamu bisa mencobanya sekarang dalam
sebuah program jika kamu mau. Namun, pola ini sangat umum sehingga Rust memiliki konstruksi
bahasa bawaan untuknya, yang disebut loop `while`. Pada Kode 3-3, kita menggunakan
`while` untuk mengulang program tiga kali, menghitung mundur setiap kali, dan setelah
loop, mencetak pesan dan keluar.

<figure class="listing" id="listing-3-3">
<span class="file-name">Nama file: src/main.rs</span>


```rust
{{#rustdoc_include ../listings/ch03-common-programming-concepts/listing-03-03/src/main.rs}}
```


<figcaption>Kode 3-3: Menggunakan loop <code>while</code> untuk menjalankan kode selama suatu kondisi bernilai <code>true</code></figcaption>
</figure>

Konstruksi ini menghilangkan banyak penumpukan (*nesting*) yang akan diperlukan jika kamu
menggunakan `loop`, `if`, `else`, dan `break`, dan konstruksi ini lebih jelas. Selama
kondisi bernilai `true`, kode dijalankan; jika tidak, loop akan keluar.

#### Melakukan Iterasi pada Koleksi dengan `for`

Kamu dapat memilih untuk menggunakan konstruksi `while` untuk melakukan iterasi pada elemen
sebuah koleksi, seperti array. Misalnya, loop pada Kode 3-4 mencetak setiap elemen dalam
array `a`.

<figure class="listing" id="listing-3-4">
<span class="file-name">Nama file: src/main.rs</span>


```rust
{{#rustdoc_include ../listings/ch03-common-programming-concepts/listing-03-04/src/main.rs}}
```


<figcaption>Kode 3-4: Melakukan iterasi pada setiap elemen koleksi menggunakan loop <code>while</code></figcaption>
</figure>

Di sini, kode menghitung naik melalui elemen-elemen dalam array. Kode dimulai dari indeks
`0` lalu berulang sampai mencapai indeks terakhir dalam array (yaitu, ketika `index < 5`
tidak lagi `true`). Menjalankan kode ini akan mencetak setiap elemen dalam array:

```console
{{#include ../listings/ch03-common-programming-concepts/listing-03-04/output.txt}}
```

Kelima nilai array muncul di terminal, seperti yang diharapkan. Meskipun `index` pada
suatu titik akan mencapai nilai `5`, loop berhenti dieksekusi sebelum mencoba mengambil
nilai keenam dari array.

Namun, pendekatan ini rawan kesalahan; kita bisa membuat program panic jika nilai indeks
atau kondisi pengujian salah. Misalnya, jika kamu mengubah definisi array `a` menjadi
empat elemen tetapi lupa memperbarui kondisi menjadi `while index < 4`, kode akan panic.
Pendekatan ini juga lambat, karena kompilator menambahkan kode runtime untuk melakukan
pemeriksaan kondisional apakah indeks berada dalam batas array pada setiap iterasi loop.

Sebagai alternatif yang lebih ringkas, kamu dapat menggunakan loop `for` dan menjalankan
kode untuk setiap item dalam sebuah koleksi. Loop `for` terlihat seperti kode pada Listing
3-5.

<figure class="listing" id="listing-3-5">
<span class="file-name">Nama file: src/main.rs</span>


```rust
{{#rustdoc_include ../listings/ch03-common-programming-concepts/listing-03-05/src/main.rs}}
```


<figcaption>Kode 3-5: Melakukan iterasi pada setiap elemen koleksi menggunakan loop <code>for</code></figcaption>
</figure>

Ketika kita menjalankan kode ini, kita akan melihat keluaran yang sama seperti pada Listing
3-4. Yang lebih penting, kita sekarang telah meningkatkan keamanan kode dan menghilangkan
kemungkinan bug yang timbul dari melewati akhir array atau tidak melangkah cukup jauh
sehingga melewatkan beberapa item. Kode mesin yang dihasilkan dari loop `for` juga bisa
lebih efisien karena indeks tidak perlu dibandingkan dengan panjang array pada setiap
iterasi.

Dengan menggunakan loop `for`, kamu tidak perlu mengingat untuk mengubah kode lain jika
kamu mengubah jumlah nilai dalam array, seperti yang harus kamu lakukan dengan metode yang
digunakan pada Kode 3-4.

Keamanan dan keringkasan loop `for` menjadikannya konstruksi loop yang paling sering
digunakan di Rust. Bahkan dalam situasi ketika kamu ingin menjalankan suatu kode sejumlah
kali tertentu, seperti dalam contoh hitung mundur yang menggunakan loop `while` pada
Kode 3-3, sebagian besar Rustacean akan menggunakan loop `for`. Caranya adalah dengan
menggunakan `Range`, yang disediakan oleh standard library, yang menghasilkan semua angka
secara berurutan mulai dari satu angka dan berakhir sebelum angka lain.

Berikut adalah bagaimana hitung mundur akan terlihat menggunakan loop `for` dan metode
lain yang belum kita bahas, yaitu `rev`, untuk membalik rentang:

<span class="filename">Nama berkas: src/main.rs</span>

```rust
{{#rustdoc_include ../listings/ch03-common-programming-concepts/no-listing-34-for-range/src/main.rs}}
```

Kode ini sedikit lebih rapi, bukan?

## Ringkasan

Kamu sudah sampai di sini! Ini adalah bab yang cukup panjang: Kamu telah mempelajari
tentang variabel, tipe data skalar dan majemuk, fungsi, komentar, ekspresi `if`, dan
loop! Untuk berlatih dengan konsep-konsep yang dibahas dalam bab ini, cobalah membangun
program untuk melakukan hal berikut:

- Mengonversi suhu antara Fahrenheit dan Celsius.
- Menghasilkan bilangan Fibonacci ke-*n*.
- Mencetak lirik lagu Natal “The Twelve Days of Christmas,” dengan memanfaatkan
  pengulangan dalam lagu tersebut.

Ketika kamu siap untuk melanjutkan, kita akan membahas sebuah konsep di Rust yang *tidak*
umum ada di bahasa pemrograman lain: *ownership*.

[comparing-the-guess-to-the-secret-number]: ch02-00-guessing-game-tutorial.html#comparing-the-guess-to-the-secret-number
[quitting-after-a-correct-guess]: ch02-00-guessing-game-tutorial.html#quitting-after-a-correct-guess
