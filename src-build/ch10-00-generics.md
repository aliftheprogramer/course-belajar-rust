# Tipe Generik, Trait, dan Lifetime

Setiap bahasa pemrograman punya alat untuk menangani duplikasi konsep secara
efektif. Di Rust, salah satu alatnya adalah _generic_: pengganti abstrak untuk
tipe konkret atau properti lainnya. Kita bisa menyatakan perilaku generic, atau
bagaimana generic saling berhubungan, tanpa perlu tahu apa yang akan menempati
posisinya saat kode dikompilasi dan dijalankan.

Fungsi bisa menerima parameter dengan tipe generic, bukan tipe konkret seperti
`i32` atau `String`, dengan cara yang sama seperti fungsi menerima parameter
dengan nilai yang belum diketahui untuk menjalankan kode yang sama pada banyak
nilai konkret. Sebenarnya kita sudah pernah memakai generic di Bab 6 dengan
`Option<T>`, di Bab 8 dengan `Vec<T>` dan `HashMap<K, V>`, serta di Bab 9 dengan
`Result<T, E>`. Di bab ini, kamu akan mempelajari cara mendefinisikan tipe,
fungsi, dan method sendiri dengan generic!

Pertama, kita akan meninjau ulang cara mengekstrak fungsi untuk mengurangi
duplikasi kode. Setelah itu, kita memakai teknik yang sama untuk membuat fungsi
generic dari dua fungsi yang hanya berbeda pada tipe parameternya. Kita juga
akan menjelaskan cara memakai tipe generic dalam definisi struct dan enum.

Lalu, kamu akan belajar memakai trait untuk mendefinisikan perilaku secara
generic. Kamu bisa menggabungkan trait dengan tipe generic untuk membatasi tipe
generic agar hanya menerima tipe yang memiliki perilaku tertentu, bukan tipe
apa pun.

Terakhir, kita akan membahas _lifetime_: sejenis generic yang memberi tahu
kompilator bagaimana referensi saling berhubungan. Lifetime memungkinkan kita
memberi informasi yang cukup kepada kompilator tentang nilai hasil peminjaman,
sehingga kompilator bisa memastikan bahwa referensi tetap valid dalam lebih
banyak situasi dibanding tanpa bantuan kita.

## Menghilangkan Duplikasi dengan Mengekstrak Fungsi

Generic memungkinkan kita mengganti tipe spesifik dengan placeholder yang
mewakili banyak tipe untuk menghilangkan duplikasi kode. Sebelum masuk ke
sintaks generic, mari kita lihat dulu cara menghilangkan duplikasi tanpa tipe
generic, yaitu dengan mengekstrak fungsi yang mengganti nilai spesifik dengan
placeholder yang mewakili banyak nilai. Setelah itu, kita akan menerapkan teknik
yang sama untuk mengekstrak fungsi generic! Dengan memahami cara mengenali kode
duplikat yang bisa diekstrak menjadi fungsi, kamu akan mulai mengenali kode
duplikat yang bisa memakai generic.

Kita mulai dengan program singkat pada Kode 10-1 yang mencari angka terbesar
dalam sebuah daftar.

<figure class="listing" id="listing-10-1">
<span class="file-name">Nama file: src/main.rs</span>


```rust
{{#rustdoc_include ../listings/ch10-generic-types-traits-and-lifetimes/listing-10-01/src/main.rs:here}}
```


<figcaption>Kode 10-1: Mencari angka terbesar dalam daftar angka</figcaption>
</figure>

Kita menyimpan daftar bilangan bulat dalam variabel `number_list` dan menaruh
referensi ke angka pertama dalam daftar tersebut ke variabel bernama `largest`.
Kita lalu melakukan iterasi melalui semua angka dalam daftar. Jika angka saat ini
lebih besar dari angka yang tersimpan di `largest`, kita mengganti referensi pada
variabel itu. Namun, jika angka saat ini lebih kecil atau sama dengan angka
terbesar yang sudah dilihat sejauh ini, variabel tidak berubah, dan kode lanjut ke
angka berikutnya dalam daftar. Setelah memeriksa semua angka dalam daftar,
`largest` seharusnya mengacu ke angka terbesar, yang dalam kasus ini adalah 100.

Sekarang kita mendapat tugas untuk mencari angka terbesar pada dua daftar angka
yang berbeda. Untuk itu, kita bisa menduplikasi kode pada Kode 10-1 dan memakai
logika yang sama di dua tempat berbeda dalam program, seperti yang ditunjukkan
pada Kode 10-2.

<figure class="listing" id="listing-10-2">
<span class="file-name">Nama file: src/main.rs</span>


```rust
{{#rustdoc_include ../listings/ch10-generic-types-traits-and-lifetimes/listing-10-02/src/main.rs}}
```


<figcaption>Kode 10-2: Kode untuk mencari angka terbesar dalam <em>dua</em> daftar angka</figcaption>
</figure>

Meskipun kode ini berjalan, menduplikasi kode itu melelahkan dan rawan kesalahan.
Kita juga harus ingat untuk memperbarui kode di banyak tempat setiap kali ingin
mengubahnya.

Untuk menghilangkan duplikasi ini, kita akan membuat abstraksi dengan
mendefinisikan fungsi yang bekerja pada daftar bilangan bulat apa pun yang
diteruskan sebagai parameter. Solusi ini membuat kode kita lebih jelas dan
memungkinkan kita menyatakan konsep mencari angka terbesar dalam daftar secara
abstrak.

Pada Kode 10-3, kita mengekstrak kode yang mencari angka terbesar menjadi fungsi
bernama `largest`. Lalu, kita memanggil fungsi tersebut untuk mencari angka
terbesar pada dua daftar dari Kode 10-2. Fungsi ini juga bisa kita pakai pada
daftar nilai `i32` lain yang mungkin kita miliki di masa depan.

<figure class="listing" id="listing-10-3">
<span class="file-name">Nama file: src/main.rs</span>


```rust
{{#rustdoc_include ../listings/ch10-generic-types-traits-and-lifetimes/listing-10-03/src/main.rs:here}}
```


<figcaption>Kode 10-3: Kode abstrak untuk mencari angka terbesar pada dua daftar</figcaption>
</figure>

Fungsi `largest` memiliki parameter bernama `list`, yang mewakili slice konkret
apa pun berisi nilai `i32` yang mungkin kita berikan ke fungsi. Akibatnya, ketika
kita memanggil fungsi tersebut, kode berjalan pada nilai spesifik yang kita
berikan.

Ringkasnya, berikut langkah-langkah yang kita lakukan untuk mengubah kode dari
Kode 10-2 menjadi Kode 10-3:

1. Identifikasi kode duplikat.
1. Ekstrak kode duplikat ke dalam badan fungsi, dan tentukan input serta nilai
   kembalian dari kode tersebut dalam signature fungsi.
1. Ubah dua tempat yang berisi kode duplikat agar memanggil fungsi tersebut.

Selanjutnya, kita akan memakai langkah-langkah yang sama dengan generic untuk
mengurangi duplikasi kode. Sama seperti badan fungsi yang bisa bekerja pada
`list` abstrak alih-alih nilai spesifik, generic memungkinkan kode bekerja pada
tipe abstrak.

Misalnya, bayangkan kita punya dua fungsi: satu yang mencari item terbesar dalam
slice berisi nilai `i32`, dan satu lagi yang mencari item terbesar dalam slice
berisi nilai `char`. Bagaimana cara kita menghilangkan duplikasi itu? Mari kita
cari tahu!
