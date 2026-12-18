# Proyek I/O: Membangun Program Baris Perintah

Bab ini merangkum banyak keterampilan yang sudah kamu pelajari sejauh ini sekaligus menjelajahi beberapa fitur pustaka standar lainnya. Kita akan membangun alat baris perintah yang berinteraksi dengan input/output file dan baris perintah, sebagai latihan untuk beberapa konsep Rust yang sudah kamu kuasai.

Kecepatan, keamanan, output berupa satu binary, dan dukungan lintas platform membuat Rust menjadi bahasa yang ideal untuk membuat alat baris perintah. Jadi, untuk proyek ini, kita akan membuat versi kita sendiri dari alat pencarian baris perintah klasik `grep` (**g**lobally search a **r**egular **e**xpression and **p**rint). Dalam kasus penggunaan paling sederhana, `grep` mencari sebuah string tertentu di dalam file yang ditentukan. Untuk melakukannya, `grep` menerima dua argumen: path file dan sebuah string. Setelah itu, ia membaca file tersebut, mencari baris-baris yang mengandung string argumen, lalu mencetak baris-baris itu.

Sepanjang jalan, kita juga akan menunjukkan cara membuat alat baris perintah kita memakai fitur terminal yang juga dipakai banyak alat baris perintah lain. Kita akan membaca nilai dari sebuah *environment variable* agar pengguna bisa mengatur perilaku alat kita. Kita juga akan mencetak pesan error ke aliran *standard error* (`stderr`), bukan ke *standard output* (`stdout`). Dengan begitu, misalnya, pengguna tetap bisa mengarahkan output yang berhasil ke sebuah file sambil tetap melihat pesan error di layar.

Seorang anggota komunitas Rust, Andrew Gallant, sudah membuat versi `grep` yang lengkap dan sangat cepat bernama `ripgrep`. Dibandingkan dengan itu, versi kita akan cukup sederhana. Namun, bab ini akan memberimu pengetahuan dasar yang dibutuhkan untuk memahami proyek nyata seperti `ripgrep`.

Proyek `grep` kita akan menggabungkan beberapa konsep yang sudah kamu pelajari:

- Mengorganisasi kode ([Bab 7][ch7]<!-- ignore -->)
- Menggunakan vector dan string ([Bab 8][ch8]<!-- ignore -->)
- Menangani error ([Bab 9][ch9]<!-- ignore -->)
- Menggunakan trait dan lifetime jika sesuai ([Bab 10][ch10]<!-- ignore -->)
- Menulis tes ([Bab 11][ch11]<!-- ignore -->)

Kita juga akan memperkenalkan secara singkat *closure*, *iterator*, dan *trait object*, yang akan dibahas secara mendalam di [Bab 13][ch13]<!-- ignore --> dan [Bab 18][ch18]<!-- ignore -->.

[ch7]: ch07-00-managing-growing-projects-with-packages-crates-and-modules.html
[ch8]: ch08-00-common-collections.html
[ch9]: ch09-00-error-handling.html
[ch10]: ch10-00-generics.html
[ch11]: ch11-00-testing.html
[ch13]: ch13-00-functional-features.html
[ch18]: ch18-00-oop.html
