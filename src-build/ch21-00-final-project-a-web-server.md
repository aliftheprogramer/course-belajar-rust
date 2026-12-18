# Proyek Akhir: Membangun Web Server Multithread

Perjalanan kita sudah cukup panjang, dan kita akhirnya sampai di penghujung buku ini. Di bab ini, kita akan membangun satu proyek lagi bersama-sama untuk memperagakan beberapa konsep yang kita bahas di bab-bab terakhir, sekaligus mengulang pelajaran dari bab-bab sebelumnya.

Untuk proyek akhir kita, kita akan membuat web server yang menampilkan teks “Hello!” dan tampilannya seperti Gambar 21-1 di browser web.

Berikut rencana kita untuk membangun web server tersebut:

1. Mempelajari sedikit tentang TCP dan HTTP.
2. Mendengarkan koneksi TCP pada sebuah socket.
3. Mem-parsing sejumlah kecil permintaan HTTP.
4. Membuat respons HTTP yang tepat.
5. Meningkatkan throughput server kita dengan thread pool.

<img alt="Tangkapan layar browser web yang membuka alamat 127.0.0.1:8080 dan menampilkan halaman dengan teks “Hello! Hi from Rust”" src="img/trpl21-01.png" class="center" style="width: 50%;" />

<span class="caption">Gambar 21-1: Proyek bersama akhir kita</span>

Sebelum kita mulai, ada dua hal yang perlu disebutkan. Pertama, metode yang akan kita gunakan bukanlah cara terbaik untuk membangun web server dengan Rust. Anggota komunitas telah menerbitkan banyak crate siap produksi di [crates.io](https://crates.io/) yang menyediakan implementasi web server dan thread pool yang lebih lengkap daripada yang akan kita bangun. Namun, tujuan kita di bab ini adalah membantumu belajar, bukan mengambil jalan pintas. Karena Rust adalah bahasa pemrograman sistem, kita bisa memilih tingkat abstraksi yang ingin kita gunakan dan bisa turun ke tingkat yang lebih rendah daripada yang mungkin atau praktis di bahasa lain.

Kedua, kita tidak akan menggunakan async dan await di sini. Membangun thread pool sudah merupakan tantangan yang cukup besar tanpa harus sekaligus membangun runtime async! Namun, kita akan mencatat bagaimana async dan await mungkin berguna untuk beberapa masalah yang sama dengan yang akan kita temui di bab ini. Pada akhirnya, seperti yang kita catat di Bab 17, banyak runtime async menggunakan thread pool untuk mengelola pekerjaannya.

Jadi, kita akan menulis server HTTP dasar dan thread pool secara manual agar kamu bisa mempelajari gagasan dan teknik umum di balik crate yang mungkin akan kamu gunakan di masa depan.
