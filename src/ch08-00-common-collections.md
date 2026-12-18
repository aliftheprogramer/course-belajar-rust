# Koleksi Umum

Pustaka standar Rust menyertakan sejumlah struktur data yang sangat berguna yang disebut _koleksi_ (*collections*). Sebagian besar tipe data lain merepresentasikan satu nilai spesifik, tetapi koleksi dapat berisi banyak nilai. Berbeda dengan tipe bawaan array dan tuple, data yang ditunjuk oleh koleksi ini disimpan di *heap*, yang berarti jumlah datanya tidak perlu diketahui saat kompilasi dan dapat bertambah atau berkurang saat program berjalan. Setiap jenis koleksi memiliki kemampuan dan biaya yang berbeda, dan memilih yang tepat untuk situasimu saat ini adalah keterampilan yang akan kamu kembangkan seiring waktu. Di bab ini, kita akan membahas tiga koleksi yang sangat sering digunakan dalam program Rust:

- *Vector* memungkinkanmu menyimpan sejumlah nilai yang bervariasi secara berdampingan.
- *String* adalah kumpulan karakter. Kita telah menyinggung tipe `String` sebelumnya, tetapi di bab ini kita akan membahasnya secara mendalam.
- *Hash map* memungkinkanmu mengaitkan sebuah nilai dengan kunci tertentu. Ini adalah implementasi khusus dari struktur data yang lebih umum yang disebut *map*.

Untuk mempelajari jenis koleksi lain yang disediakan pustaka standar, lihat [dokumentasinya][collections].

Kita akan membahas cara membuat dan memperbarui vector, string, dan hash map, serta apa yang membuat masing-masing istimewa.

[collections]: ../std/collections/index.html
