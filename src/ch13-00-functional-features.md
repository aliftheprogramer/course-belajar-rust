# Fitur Bahasa Fungsional: Iterator dan Closure

Desain Rust terinspirasi dari banyak bahasa dan teknik yang ada, dan salah satu pengaruh yang signifikan adalah *functional programming* (pemrograman fungsional). Pemrograman dengan gaya fungsional sering kali mencakup penggunaan fungsi sebagai nilai, misalnya dengan meneruskannya sebagai argumen, mengembalikannya dari fungsi lain, menyimpannya ke dalam variabel untuk dijalankan nanti, dan sebagainya.

Dalam bab ini, kita tidak akan memperdebatkan apa itu pemrograman fungsional atau bukan. Sebagai gantinya, kita akan membahas beberapa fitur Rust yang mirip dengan fitur di banyak bahasa yang sering disebut sebagai fungsional.

Lebih spesifiknya, kita akan membahas:

- *Closure*, sebuah konstruksi mirip fungsi yang bisa kamu simpan di dalam variabel
- *Iterator*, sebuah cara untuk memproses serangkaian elemen
- Cara menggunakan closure dan iterator untuk meningkatkan proyek I/O di Bab 12
- Performa closure dan iterator (spoiler: keduanya lebih cepat dari yang mungkin kamu bayangkan!)

Kita sudah membahas beberapa fitur Rust lain, seperti pencocokan pola dan enum, yang juga dipengaruhi gaya fungsional. Karena menguasai closure dan iterator adalah bagian penting dari penulisan kode Rust yang cepat dan idiomatik, kita akan mencurahkan seluruh bab ini untuk keduanya.
