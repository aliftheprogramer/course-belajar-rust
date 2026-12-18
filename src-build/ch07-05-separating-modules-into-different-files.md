## Memisahkan Modul ke dalam File yang Berbeda

Sejauh ini, semua contoh di bab ini mendefinisikan beberapa modul dalam satu file. Ketika modul menjadi besar, kamu mungkin ingin memindahkan definisinya ke file terpisah agar kode lebih mudah dinavigasi.

Misalnya, mari kita mulai dari kode di Kode 7-17 yang memiliki beberapa modul restoran. Kita akan mengekstrak modul ke dalam file alih-alih semua modul didefinisikan di file crate root. Dalam kasus ini, file crate root adalah _src/lib.rs_, tetapi prosedur ini juga berfungsi untuk binary crate yang file crate root-nya adalah _src/main.rs_.

Pertama, kita akan mengekstrak modul `front_of_house` ke file sendiri. Hapus kode di dalam kurung kurawal untuk modul `front_of_house`, sehingga hanya tersisa deklarasi `mod front_of_house;`, sehingga _src/lib.rs_ berisi kode seperti ditunjukkan di Kode 7-21. Perhatikan bahwa ini tidak akan bisa dikompilasi sampai kita membuat file _src/front_of_house.rs_ di Kode 7-22.

<figure class="listing" id="listing-7-21">
<span class="file-name">Nama file: src/lib.rs</span>


```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch07-managing-growing-projects/listing-07-21-and-22/src/lib.rs}}
```


<figcaption>Kode 7-21: Mendeklarasikan modul <code>front_of_house</code> yang isinya akan berada di <em>src/front_of_house.rs</em></figcaption>
</figure>

Selanjutnya, letakkan kode yang tadinya berada di dalam kurung kurawal ke file baru bernama _src/front_of_house.rs_, seperti ditunjukkan di Kode 7-22. Kompilator tahu untuk mencari di file ini karena ia menemukan deklarasi modul di crate root dengan nama `front_of_house`.

<figure class="listing" id="listing-7-22">
<span class="file-name">Nama file: src/front_of_house.rs</span>


```rust,ignore
{{#rustdoc_include ../listings/ch07-managing-growing-projects/listing-07-21-and-22/src/front_of_house.rs}}
```


<figcaption>Kode 7-22: Definisi di dalam modul <code>front_of_house</code> pada <em>src/front_of_house.rs</em></figcaption>
</figure>

Perhatikan bahwa kamu hanya perlu memuat file menggunakan deklarasi `mod` *sekali* di module tree kamu. Setelah kompilator tahu bahwa file tersebut adalah bagian dari proyek (dan tahu di mana kode berada di module tree karena di mana kamu menempatkan pernyataan `mod`), file-file lain di proyekmu seharusnya merujuk kode dari file yang dimuat tersebut menggunakan path ke tempat ia dideklarasikan, seperti yang dibahas di bagian [“Path untuk Merujuk ke Item di dalam Module Tree”][paths]<!-- ignore -->. Dengan kata lain, `mod` *bukan* operasi “include” seperti yang mungkin pernah kamu lihat di bahasa pemrograman lain.

Selanjutnya, kita akan mengekstrak modul `hosting` ke file sendiri. Prosesnya sedikit berbeda karena `hosting` adalah modul anak dari `front_of_house`, bukan dari modul root. Kita akan menempatkan file untuk `hosting` di direktori baru yang dinamai sesuai leluhurnya di module tree, dalam kasus ini _src/front_of_house_.

Untuk mulai memindahkan `hosting`, kita ubah _src/front_of_house.rs_ agar hanya berisi deklarasi modul `hosting`:

<figure class="listing">
<span class="file-name">Nama file: src/front_of_house.rs</span>


```rust,ignore
{{#rustdoc_include ../listings/ch07-managing-growing-projects/no-listing-02-extracting-hosting/src/front_of_house.rs}}
```


</figure>

Kemudian, kita buat direktori _src/front_of_house_ dan file _hosting.rs_ untuk berisi definisi yang ada di modul `hosting`:

<figure class="listing">
<span class="file-name">Nama file: src/front_of_house/hosting.rs</span>


```rust,ignore
{{#rustdoc_include ../listings/ch07-managing-growing-projects/no-listing-02-extracting-hosting/src/front_of_house/hosting.rs}}
```


</figure>

Jika sebagai gantinya kita menempatkan _hosting.rs_ di direktori _src_, kompilator akan mengharapkan kode _hosting.rs_ berada di modul `hosting` yang dideklarasikan di crate root dan tidak dideklarasikan sebagai anak dari modul `front_of_house`. Aturan kompilator tentang file mana yang diperiksa untuk kode modul mana berarti direktori dan file lebih sesuai dengan module tree.

> ### Path File Alternatif
>
> Sejauh ini kita telah membahas path file yang paling idiomatik yang digunakan kompilator Rust, tetapi Rust juga mendukung gaya path file yang lebih lama. Untuk modul bernama `front_of_house` yang dideklarasikan di crate root, kompilator akan mencari kode modul di:
>
> - _src/front_of_house.rs_ (yang sudah kita bahas)
> - _src/front_of_house/mod.rs_ (gaya lama, path yang masih didukung)
>
> Untuk modul bernama `hosting` yang merupakan submodul dari `front_of_house`, kompilator akan mencari kode modul di:
>
> - _src/front_of_house/hosting.rs_ (yang sudah kita bahas)
> - _src/front_of_house/hosting/mod.rs_ (gaya lama, path yang masih didukung)
>
> Jika kamu menggunakan kedua gaya untuk modul yang sama, kamu akan mendapat error kompilator. Menggunakan campuran kedua gaya untuk modul yang berbeda dalam proyek yang sama diperbolehkan tetapi bisa membingungkan orang yang menavigasi proyekmu.
>
> Kelemahan utama dari gaya yang menggunakan file bernama _mod.rs_ adalah proyekmu bisa berakhir dengan banyak file bernama _mod.rs_, yang bisa membingungkan ketika kamu membukanya bersamaan di editormu.

Kita telah memindahkan kode setiap modul ke file terpisah, dan module tree tetap sama. Pemanggilan fungsi di `eat_at_restaurant` akan tetap berfungsi tanpa perubahan apa pun, meskipun definisinya berada di file yang berbeda. Teknik ini memungkinkanmu memindahkan modul ke file baru seiring ukurannya bertambah.

Perhatikan bahwa pernyataan `pub use crate::front_of_house::hosting` di _src/lib.rs_ juga tidak berubah, dan `use` juga tidak berpengaruh pada file mana yang dikompilasi sebagai bagian dari crate. Kata kunci `mod` mendeklarasikan modul, dan Rust mencari file dengan nama yang sama dengan modul tersebut untuk kode yang akan dimasukkan ke dalam modul itu.

## Ringkasan

Rust memungkinkanmu memecah sebuah package menjadi beberapa crate dan sebuah crate menjadi modul-modul sehingga kamu dapat merujuk item yang didefinisikan di satu modul dari modul lain. Kamu dapat melakukan ini dengan menentukan absolute atau relative path. Path-path ini dapat dibawa ke dalam scope dengan pernyataan `use` sehingga kamu dapat menggunakan path yang lebih pendek untuk pemakaian berulang item tersebut di scope itu. Kode modul bersifat privat secara default, tetapi kamu dapat membuat definisi menjadi publik dengan menambahkan kata kunci `pub`.

Di bab berikutnya, kita akan melihat beberapa struktur data koleksi di pustaka standar yang dapat kamu gunakan dalam kode yang tertata rapi.

[paths]: ch07-03-paths-for-referring-to-an-item-in-the-module-tree.html
