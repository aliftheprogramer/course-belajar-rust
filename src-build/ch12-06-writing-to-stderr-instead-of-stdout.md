<!-- Old headings. Do not remove or links may break. -->

<a id="writing-error-messages-to-standard-error-instead-of-standard-output"></a>

## Mengalihkan Error ke Standard Error

Sejauh ini, kita menulis semua output ke terminal menggunakan makro `println!`. Di sebagian besar terminal, ada dua jenis output: *standard output* (`stdout`) untuk informasi umum dan *standard error* (`stderr`) untuk pesan error. Pembedaan ini memungkinkan pengguna memilih untuk mengarahkan output sukses program ke sebuah file, tetapi tetap menampilkan pesan error di layar.

Makro `println!` hanya bisa mencetak ke standard output, jadi kita harus menggunakan cara lain untuk mencetak ke standard error.

### Memeriksa Di Mana Error Ditulis

Pertama, mari kita amati bagaimana konten yang dicetak `minigrep` saat ini ditulis ke standard output, termasuk pesan error yang seharusnya ditulis ke standard error. Kita akan melakukannya dengan mengalihkan aliran standard output ke sebuah file sambil dengan sengaja memicu error. Kita tidak akan mengalihkan aliran standard error, sehingga konten yang dikirim ke standard error tetap tampil di layar.

Program baris perintah diharapkan mengirim pesan error ke aliran standard error, sehingga kita tetap bisa melihat pesan error di layar meskipun standard output dialihkan ke sebuah file. Program kita saat ini belum berperilaku dengan baik: sebentar lagi kita akan melihat bahwa ia justru menyimpan pesan error ke dalam file!

Untuk mendemonstrasikan perilaku ini, kita akan menjalankan program dengan `>` dan path file _output.txt_ yang menjadi tujuan pengalihan standard output. Kita tidak akan memberikan argumen apa pun, yang seharusnya memicu error:

```console
$ cargo run > output.txt
```

Sintaks `>` memberi tahu shell untuk menulis isi standard output ke _output.txt_, alih-alih ke layar. Kita tidak melihat pesan error yang kita harapkan tercetak di layar, yang berarti pesan itu pasti berakhir di dalam file. Inilah isi _output.txt_:

```text
Problem parsing arguments: not enough arguments
```

Benar, pesan error kita dicetak ke standard output. Untuk pesan error seperti ini, akan jauh lebih berguna jika dicetak ke standard error, sehingga hanya data dari eksekusi yang berhasil yang masuk ke dalam file. Kita akan mengubahnya.

### Mencetak Error ke Standard Error

Kita akan menggunakan kode di Kode 12-24 untuk mengubah cara pesan error dicetak. Karena refactoring yang kita lakukan sebelumnya dalam bab ini, semua kode yang mencetak pesan error berada dalam satu fungsi, yaitu `main`. Pustaka standar menyediakan makro `eprintln!` yang mencetak ke aliran standard error, jadi mari kita ganti dua tempat yang sebelumnya memanggil `println!` untuk mencetak error agar menggunakan `eprintln!` sebagai gantinya.

<figure class="listing" id="listing-12-24">
<span class="file-name">Nama file: src/main.rs</span>


```rust,ignore
{{#rustdoc_include ../listings/ch12-an-io-project/listing-12-24/src/main.rs:here}}
```


<figcaption>Kode 12-24: Menulis pesan error ke standard error alih-alih standard output menggunakan <code>eprintln!</code></figcaption>
</figure>

Sekarang mari kita jalankan lagi program dengan cara yang sama, tanpa argumen apa pun dan dengan mengalihkan standard output menggunakan `>`:

```console
$ cargo run > output.txt
Problem parsing arguments: not enough arguments
```

Sekarang error tampil di layar dan _output.txt_ tidak berisi apa-apa, yang merupakan perilaku yang kita harapkan dari program baris perintah.

Mari kita jalankan lagi program dengan argumen yang tidak menyebabkan error, tetapi tetap mengalihkan standard output ke sebuah file, seperti ini:

```console
$ cargo run -- to poem.txt > output.txt
```

Kita tidak akan melihat output apa pun di terminal, dan _output.txt_ akan berisi hasil pencarian kita:

<span class="filename">Nama file: output.txt</span>

```text
Are you nobody, too?
How dreary to be somebody!
```

Ini menunjukkan bahwa sekarang kita menggunakan standard output untuk output sukses dan standard error untuk output error sesuai kebutuhan.

## Ringkasan

Bab ini merangkum beberapa konsep utama yang sudah kamu pelajari sejauh ini dan membahas cara melakukan operasi I/O yang umum di Rust. Dengan menggunakan argumen baris perintah, file, environment variable, dan makro `eprintln!` untuk mencetak error, kamu sekarang siap menulis aplikasi baris perintah. Dikombinasikan dengan konsep-konsep dari bab-bab sebelumnya, kodemu akan terorganisasi dengan baik, menyimpan data dalam struktur data yang tepat, menangani error dengan rapi, dan teruji dengan baik.

Selanjutnya, kita akan mengeksplorasi beberapa fitur Rust yang dipengaruhi oleh bahasa fungsional: closure dan iterator.
