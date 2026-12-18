## Package dan Crate

Bagian pertama dari sistem modul yang akan kita bahas adalah package dan crate.

*Crate* adalah bagian kode terkecil yang dipertimbangkan oleh kompilator Rust dalam satu waktu. Bahkan jika kamu menjalankan `rustc` alih-alih `cargo` dan memberikan satu file kode sumber (seperti yang kita lakukan sejak Bab 1 di [“Dasar-Dasar Program Rust”][basics]<!-- ignore -->), kompilator menganggap file tersebut sebagai sebuah crate. Crate dapat berisi modul, dan modul tersebut dapat didefinisikan di file lain yang ikut dikompilasi bersama crate, seperti yang akan kita lihat di bagian-bagian berikutnya.

Sebuah crate dapat berbentuk salah satu dari dua jenis: binary crate atau library crate. *Binary crate* adalah program yang dapat dikompilasi menjadi executable yang bisa dijalankan, seperti program command line atau server. Setiap binary crate harus memiliki fungsi bernama `main` yang mendefinisikan apa yang terjadi ketika executable dijalankan. Semua crate yang sudah kita buat sejauh ini adalah binary crate.

*Library crate* tidak memiliki fungsi `main`, dan tidak dikompilasi menjadi executable. Sebaliknya, library crate mendefinisikan fungsionalitas yang dimaksudkan untuk dibagikan dengan banyak proyek. Misalnya, crate `rand` yang kita gunakan di [Bab 2][rand]<!-- ignore --> menyediakan fungsionalitas untuk menghasilkan angka acak. Sebagian besar waktu, ketika para Rustacean mengatakan “crate”, mereka maksudkan library crate, dan mereka menggunakan “crate” secara bergantian dengan konsep umum pemrograman “library”.

*Crate root* adalah file sumber tempat kompilator Rust mulai, dan file ini membentuk modul root dari crate kamu (kita akan menjelaskan modul secara mendalam di [“Mengontrol Scope dan Privasi dengan Modul”][modules]<!-- ignore -->).

Sebuah *package* adalah kumpulan dari satu atau lebih crate yang menyediakan sekumpulan fungsionalitas. Package berisi file _Cargo.toml_ yang mendeskripsikan cara membangun crate-crate tersebut. Cargo sebenarnya adalah sebuah package yang berisi binary crate untuk alat command line yang sudah kamu gunakan untuk membangun kode kamu. Package Cargo juga berisi library crate yang digunakan oleh binary crate tersebut. Proyek lain dapat bergantung pada library crate Cargo untuk menggunakan logika yang sama dengan yang digunakan alat command line Cargo.

Sebuah package dapat berisi sebanyak apa pun binary crate yang kamu inginkan, tetapi paling banyak hanya satu library crate. Sebuah package harus berisi setidaknya satu crate, baik itu library maupun binary crate.

Mari kita telusuri apa yang terjadi ketika kita membuat sebuah package. Pertama, kita masukkan perintah `cargo new my-project`:

```console
$ cargo new my-project
     Created binary (application) `my-project` package
$ ls my-project
Cargo.toml
src
$ ls my-project/src
main.rs
```

Setelah kita menjalankan `cargo new my-project`, kita menggunakan `ls` untuk melihat apa yang dibuat Cargo. Di dalam direktori _my-project_, ada file _Cargo.toml_, yang berarti kita mendapatkan sebuah package. Ada juga direktori _src_ yang berisi _main.rs_. Buka _Cargo.toml_ di editor teks kamu dan perhatikan bahwa tidak ada penyebutan _src/main.rs_. Cargo mengikuti konvensi bahwa _src/main.rs_ adalah crate root dari binary crate dengan nama yang sama dengan package. Demikian pula, Cargo tahu bahwa jika direktori package berisi _src/lib.rs_, maka package tersebut berisi library crate dengan nama yang sama dengan package, dan _src/lib.rs_ adalah crate root-nya. Cargo meneruskan file crate root ke `rustc` untuk membangun library atau binary tersebut.

Di sini, kita memiliki package yang hanya berisi _src/main.rs_, yang berarti hanya berisi binary crate bernama `my-project`. Jika sebuah package berisi _src/main.rs_ dan _src/lib.rs_, maka package tersebut memiliki dua crate: satu binary dan satu library, keduanya dengan nama yang sama dengan package. Sebuah package dapat memiliki beberapa binary crate dengan menempatkan file di direktori _src/bin_: Setiap file akan menjadi binary crate yang terpisah.

[basics]: ch01-02-hello-world.html#rust-program-basics
[modules]: ch07-02-defining-modules-to-control-scope-and-privacy.html
[rand]: ch02-00-guessing-game-tutorial.html#generating-a-random-number
