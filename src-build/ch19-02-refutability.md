## Refutability: Apakah Pola Mungkin Gagal Cocok

Pola hadir dalam dua bentuk: *refutable* dan *irrefutable*. Pola yang akan cocok
untuk nilai apa pun yang diberikan disebut _irrefutable_. Contohnya adalah `x`
dalam pernyataan `let x = 5;` karena `x` cocok dengan apa pun sehingga tidak
mungkin gagal dicocokkan. Pola yang bisa gagal dicocokkan untuk beberapa nilai
yang mungkin disebut _refutable_. Contohnya adalah `Some(x)` dalam ekspresi `if
let Some(x) = a_value` karena jika nilai dalam variabel `a_value` adalah `None`
alih-alih `Some`, pola `Some(x)` tidak akan cocok.

Parameter fungsi, pernyataan `let`, dan perulangan `for` hanya dapat menerima
pola *irrefutable* karena program tidak dapat melakukan sesuatu yang bermakna
ketika nilai tidak cocok. Ekspresi `if let` dan `while let` serta pernyataan
`let...else` menerima pola *refutable* maupun *irrefutable*, tetapi kompilator
memberi peringatan terhadap pola *irrefutable* karena, menurut definisinya, pola
tersebut dimaksudkan untuk menangani kemungkinan kegagalan: Fungsi dari sebuah
kondisi terletak pada kemampuannya untuk berperilaku berbeda tergantung pada
keberhasilan atau kegagalan.

Secara umum, kamu tidak perlu khawatir tentang perbedaan antara pola *refutable*
dan *irrefutable*; namun, kamu perlu terbiasa dengan konsep *refutability* agar
bisa merespons ketika melihatnya dalam pesan *error*. Dalam kasus tersebut, kamu
perlu mengubah pola atau konstruksi tempat pola itu digunakan, tergantung pada
perilaku yang dimaksudkan dari kode tersebut.

Mari kita lihat contoh apa yang terjadi ketika kita mencoba menggunakan pola
*refutable* di tempat Rust membutuhkan pola *irrefutable*, dan sebaliknya. Kode
19-8 menunjukkan pernyataan `let`, tetapi untuk polanya, kita menentukan
`Some(x)`, yaitu pola *refutable*. Seperti yang mungkin sudah kamu duga, kode ini
tidak akan dapat dikompilasi.

<figure class="listing" id="listing-19-8">


```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch19-patterns-and-matching/listing-19-08/src/main.rs:here}}
```


<figcaption>Kode 19-8: Mencoba menggunakan pola <em>refutable</em> dengan <code>let</code></figcaption>
</figure>

Jika `some_option_value` bernilai `None`, ia akan gagal cocok dengan pola
`Some(x)`, yang berarti polanya bersifat *refutable*. Namun, pernyataan `let`
hanya dapat menerima pola *irrefutable* karena tidak ada yang valid yang dapat
dilakukan kode dengan nilai `None`. Saat kompilasi, Rust akan mengeluh bahwa kita
mencoba menggunakan pola *refutable* di tempat yang membutuhkan pola
*irrefutable*:

```console
{{#include ../listings/ch19-patterns-and-matching/listing-19-08/output.txt}}
```

Karena kita tidak mencakup (dan memang tidak mungkin mencakup!) setiap nilai yang
valid dengan pola `Some(x)`, Rust dengan tepat menghasilkan *error* kompilator.

Jika kita memiliki pola *refutable* di tempat yang membutuhkan pola
*irrefutable*, kita dapat memperbaikinya dengan mengubah kode yang menggunakan
pola tersebut: Alih-alih menggunakan `let`, kita bisa menggunakan `let...else`.
Dengan begitu, jika pola tidak cocok, kode di dalam kurung kurawal akan menangani
nilai tersebut. Kode 19-9 menunjukkan cara memperbaiki kode di Kode 19-8.

<figure class="listing" id="listing-19-9">


```rust
{{#rustdoc_include ../listings/ch19-patterns-and-matching/listing-19-09/src/main.rs:here}}
```


<figcaption>Kode 19-9: Menggunakan <code>let...else</code> dan blok dengan pola <em>refutable</em> sebagai pengganti <code>let</code></figcaption>
</figure>

Kita sudah memberi kode ini jalan keluar! Kode ini sepenuhnya valid, meskipun
artinya kita tidak bisa menggunakan pola *irrefutable* tanpa menerima peringatan.
Jika kita memberikan pola yang selalu cocok, seperti `x`, ke `let...else`, seperti
yang ditunjukkan di Kode 19-10, kompilator akan memberikan peringatan.

<figure class="listing" id="listing-19-10">


```rust
{{#rustdoc_include ../listings/ch19-patterns-and-matching/listing-19-10/src/main.rs:here}}
```


<figcaption>Kode 19-10: Mencoba menggunakan pola <em>irrefutable</em> dengan <code>let...else</code></figcaption>
</figure>

Rust mengeluh bahwa tidak masuk akal menggunakan `let...else` dengan pola
*irrefutable* karena bagian `else` tidak akan pernah tercapai:

```console
{{#include ../listings/ch19-patterns-and-matching/listing-19-10/output.txt}}
```

Karena alasan ini, *match arm* harus menggunakan pola *refutable*, kecuali untuk
*arm* terakhir, yang sebaiknya mencocokkan nilai-nilai yang tersisa dengan pola
*irrefutable*. Rust memungkinkan kita menggunakan pola *irrefutable* dalam `match`
dengan hanya satu *arm*, tetapi sintaks ini tidak terlalu berguna dan bisa
digantikan dengan pernyataan `let` yang lebih sederhana.

Sekarang setelah kamu tahu di mana harus menggunakan pola dan perbedaan antara
pola *refutable* dan *irrefutable*, mari kita bahas semua sintaks yang bisa kita
gunakan untuk membuat pola.
