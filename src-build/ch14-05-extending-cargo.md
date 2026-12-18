## Memperluas Cargo dengan Perintah Kustom

Cargo dirancang agar kamu bisa memperluasnya dengan subperintah baru tanpa harus memodifikasi Cargo itu sendiri. Jika sebuah binary di `$PATH` kamu bernama `cargo-sesuatu`, kamu bisa menjalankannya seolah-olah itu adalah subperintah Cargo dengan menjalankan `cargo sesuatu`. Perintah kustom seperti ini juga ditampilkan saat kamu menjalankan `cargo --list`. Kemampuan untuk menggunakan `cargo install` guna menginstal ekstensi lalu menjalankannya sama seperti alat bawaan Cargo adalah manfaat yang sangat praktis dari desain Cargo!

## Ringkasan

Berbagi kode dengan Cargo dan [crates.io](https://crates.io/)<!-- ignore --> adalah bagian dari yang membuat ekosistem Rust berguna untuk berbagai tugas. Library standar Rust itu kecil dan stabil, tetapi crate mudah dibagikan, digunakan, dan diperbaiki dengan lini waktu yang berbeda dari bahasanya sendiri. Jangan ragu untuk membagikan kode yang berguna bagimu di [crates.io](https://crates.io/)<!-- ignore -->; besar kemungkinan kode itu juga berguna bagi orang lain!
