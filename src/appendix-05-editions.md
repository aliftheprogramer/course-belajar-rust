## Lampiran E: Edisi

Di Bab 1, kamu sudah melihat bahwa `cargo new` menambahkan sedikit metadata ke file _Cargo.toml_ tentang sebuah edisi. Lampiran ini membahas apa artinya itu!

Bahasa dan kompilator Rust memiliki siklus rilis enam minggu, sehingga pengguna terus mendapatkan fitur-fitur baru. Bahasa pemrograman lain merilis perubahan yang lebih besar dengan lebih jarang; Rust merilis pembaruan kecil dengan lebih sering. Setelah beberapa waktu, semua perubahan kecil ini menumpuk. Namun, dari rilis ke rilis, sulit untuk menoleh ke belakang dan berkata, “Wah, antara Rust 1.10 dan Rust 1.31, Rust sudah banyak berubah!”

Kira-kira setiap tiga tahun, tim Rust menghasilkan sebuah _edisi_ Rust baru. Setiap edisi menghimpun fitur-fitur yang sudah masuk menjadi satu paket yang jelas, dengan dokumentasi dan perkakas yang sepenuhnya diperbarui. Edisi baru dirilis sebagai bagian dari proses rilis enam minggu yang biasa.

Edisi melayani tujuan yang berbeda bagi orang yang berbeda:

- Bagi pengguna Rust yang aktif, edisi baru menghimpun perubahan-perubahan bertahap menjadi satu paket yang mudah dipahami.
- Bagi yang belum menggunakan Rust, edisi baru menandakan bahwa ada kemajuan besar yang sudah masuk, yang mungkin membuat Rust layak dilirik lagi.
- Bagi para pengembang Rust, edisi baru menjadi titik kumpul bagi proyek secara keseluruhan.

Saat tulisan ini dibuat, ada empat edisi Rust yang tersedia: Rust 2015, Rust 2018, Rust 2021, dan Rust 2024. Buku ini ditulis menggunakan idiom edisi Rust 2024.

Kunci `edition` di _Cargo.toml_ menunjukkan edisi mana yang harus digunakan kompilator untuk kode kamu. Jika kunci tersebut tidak ada, Rust menggunakan `2015` sebagai nilai edisi demi alasan kompatibilitas mundur.

Setiap proyek dapat memilih edisi selain edisi default 2015. Edisi dapat berisi perubahan yang tidak kompatibel, misalnya menambahkan kata kunci baru yang bertabrakan dengan identifier dalam kode. Namun, selama kamu tidak memilih perubahan tersebut, kodemu akan tetap dapat dikompilasi meskipun kamu meningkatkan versi kompilator Rust yang kamu gunakan.

Semua versi kompilator Rust mendukung edisi apa pun yang sudah ada sebelum kompilator tersebut dirilis, dan mereka dapat menautkan crate dari edisi yang didukung mana pun secara bersama-sama. Perubahan edisi hanya memengaruhi cara kompilator mem-parsing kode di awal. Oleh karena itu, jika kamu menggunakan Rust 2015 dan salah satu dependensimu menggunakan Rust 2018, proyekmu akan tetap dapat dikompilasi dan menggunakan dependensi tersebut. Situasi sebaliknya, ketika proyekmu menggunakan Rust 2018 dan dependensi menggunakan Rust 2015, juga berfungsi.

Agar jelas: sebagian besar fitur akan tersedia di semua edisi. Pengembang yang menggunakan edisi Rust apa pun akan terus melihat peningkatan setiap kali rilis stabil baru dibuat. Namun, dalam beberapa kasus, terutama ketika kata kunci baru ditambahkan, beberapa fitur baru mungkin hanya tersedia di edisi yang lebih baru. Kamu harus berpindah edisi jika ingin memanfaatkan fitur-fitur seperti itu.

Untuk detail lebih lanjut, lihat [_The Rust Edition Guide_][edition-guide]. Ini adalah buku lengkap yang merinci perbedaan antar-edisi dan menjelaskan cara meningkatkan kodemu secara otomatis ke edisi baru melalui `cargo fix`.

[edition-guide]: https://doc.rust-lang.org/stable/edition-guide
