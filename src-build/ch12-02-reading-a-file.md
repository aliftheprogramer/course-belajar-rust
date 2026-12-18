## Membaca File

Sekarang kita akan menambahkan fungsionalitas untuk membaca file yang ditentukan pada argumen `file_path`. Pertama, kita memerlukan file contoh untuk mengujinya. Kita akan memakai file berisi sedikit teks yang terdiri dari beberapa baris dengan beberapa kata yang berulang. Kode 12-3 berisi puisi karya Emily Dickinson yang cocok untuk keperluan ini! Buat file bernama _poem.txt_ di level root proyekmu, lalu isi dengan puisi "I'm Nobody! Who are you?".

<figure class="listing" id="listing-12-3">
<span class="file-name">Nama file: poem.txt</span>


```text
{{#include ../listings/ch12-an-io-project/listing-12-03/poem.txt}}
```


<figcaption>Kode 12-3: Sebuah puisi karya Emily Dickinson adalah kasus uji yang bagus</figcaption>
</figure>

Setelah teksnya siap, sunting _src/main.rs_ dan tambahkan kode untuk membaca file, seperti yang ditunjukkan di Kode 12-4.

<figure class="listing" id="listing-12-4">
<span class="file-name">Nama file: src/main.rs</span>


```rust,should_panic,noplayground
{{#rustdoc_include ../listings/ch12-an-io-project/listing-12-04/src/main.rs:here}}
```


<figcaption>Kode 12-4: Membaca isi file yang ditentukan oleh argumen kedua</figcaption>
</figure>

Pertama, kita membawa bagian yang relevan dari pustaka standar ke dalam scope dengan statement `use`: kita memerlukan `std::fs` untuk menangani file.

Di dalam `main`, statement baru `fs::read_to_string` menerima `file_path`, membuka file tersebut, lalu mengembalikan nilai bertipe `std::io::Result<String>` yang berisi isi file.

Setelah itu, kita kembali menambahkan statement `println!` sementara yang mencetak nilai `contents` setelah file dibaca, supaya kita bisa memastikan bahwa program sudah berjalan sejauh ini.

Mari kita jalankan kode ini dengan string apa pun sebagai argumen baris perintah pertama (karena kita belum mengimplementasikan bagian pencarian) dan file _poem.txt_ sebagai argumen kedua:

```console
{{#rustdoc_include ../listings/ch12-an-io-project/listing-12-04/output.txt}}
```

Bagus! Kode berhasil membaca lalu mencetak isi file. Namun, kode ini masih punya beberapa kelemahan. Saat ini, fungsi `main` memiliki banyak tanggung jawab: secara umum, fungsi lebih jelas dan lebih mudah dipelihara jika setiap fungsi hanya bertanggung jawab atas satu gagasan. Masalah lainnya adalah kita belum menangani error sebaik yang seharusnya. Program ini masih kecil sehingga kelemahan ini belum menjadi masalah besar, tetapi seiring bertambah besarnya program, memperbaikinya akan semakin sulit. Adalah praktik yang baik untuk mulai melakukan refactoring sejak dini saat mengembangkan program, karena jauh lebih mudah me-refactor kode dalam jumlah kecil. Itulah yang akan kita lakukan selanjutnya.
