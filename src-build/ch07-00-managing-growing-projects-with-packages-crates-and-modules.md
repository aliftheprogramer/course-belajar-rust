<!-- Old headings. Do not remove or links may break. -->

<a id="managing-growing-projects-with-packages-crates-and-modules"></a>

# Package, Crate, dan Modul

Saat kamu menulis program yang besar, mengatur kode kamu akan menjadi semakin penting. Dengan mengelompokkan fungsionalitas yang berkaitan dan memisahkan kode dengan fitur yang berbeda, kamu akan lebih jelas tentang di mana menemukan kode yang mengimplementasikan suatu fitur dan di mana harus mengubah cara kerja suatu fitur.

Program yang sudah kita tulis sejauh ini berada dalam satu modul di satu file. Seiring proyek bertambah besar, kamu sebaiknya mengatur kode dengan membaginya menjadi beberapa modul dan kemudian beberapa file. Sebuah package dapat berisi beberapa binary crate dan opsional satu library crate. Seiring package bertambah besar, kamu dapat memisahkan bagian-bagiannya menjadi crate terpisah yang menjadi dependensi eksternal. Bab ini membahas semua teknik tersebut. Untuk proyek yang sangat besar yang terdiri dari sekumpulan package yang saling berkaitan dan berkembang bersama, Cargo menyediakan workspace, yang akan kita bahas di [“Cargo Workspaces”][workspaces]<!-- ignore --> pada Bab 14.

Kita juga akan membahas enkapsulasi detail implementasi, yang memungkinkan kamu menggunakan kembali kode di level yang lebih tinggi: Setelah kamu mengimplementasikan suatu operasi, kode lain dapat memanggil kode kamu melalui antarmuka publiknya tanpa harus tahu bagaimana implementasinya bekerja. Cara kamu menulis kode menentukan bagian mana yang bersifat publik untuk digunakan kode lain dan bagian mana yang merupakan detail implementasi privat yang kamu simpan hak untuk mengubahnya. Ini adalah cara lain untuk membatasi jumlah detail yang harus kamu ingat.

Konsep yang terkait adalah *scope*: Konteks bersarang tempat kode ditulis memiliki sekumpulan nama yang didefinisikan sebagai “berada dalam scope”. Saat membaca, menulis, dan mengompilasi kode, programmer dan kompilator perlu tahu apakah suatu nama pada posisi tertentu merujuk ke variabel, fungsi, struct, enum, modul, konstanta, atau item lainnya dan apa arti item tersebut. Kamu dapat membuat scope dan mengubah nama mana yang berada di dalam atau di luar scope. Kamu tidak bisa memiliki dua item dengan nama yang sama dalam scope yang sama; ada alat yang tersedia untuk menyelesaikan konflik nama.

Rust memiliki sejumlah fitur yang memungkinkan kamu mengelola organisasi kode, termasuk detail mana yang terekspos, detail mana yang privat, dan nama apa yang berada di setiap scope dalam program kamu. Fitur-fitur ini, yang kadang secara kolektif disebut sebagai *sistem modul*, meliputi:

* **Package**: Fitur Cargo yang memungkinkan kamu membangun, menguji, dan membagikan crate
* **Crate**: Pohon modul yang menghasilkan library atau executable
* **Modul dan use**: Memungkinkan kamu mengontrol organisasi, scope, dan privasi dari *path*
* **Path**: Cara untuk memberi nama pada sebuah item, seperti struct, fungsi, atau modul

Di bab ini, kita akan membahas semua fitur ini, mendiskusikan bagaimana keduanya saling berinteraksi, dan menjelaskan cara menggunakannya untuk mengelola scope. Setelah selesai, kamu seharusnya memiliki pemahaman yang kuat tentang sistem modul dan bisa bekerja dengan scope seperti seorang profesional!

[workspaces]: ch14-03-cargo-workspaces.html
