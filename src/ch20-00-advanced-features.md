# Fitur Lanjutan

Sejauh ini, kamu sudah mempelajari bagian-bagian yang paling sering dipakai dalam
bahasa pemrograman Rust. Sebelum kita masuk ke satu proyek lagi di Bab 21, kita
akan membahas beberapa aspek bahasa yang mungkin kamu temui sesekali tetapi
mungkin tidak kamu pakai setiap hari. Kamu bisa menjadikan bab ini sebagai
referensi ketika menemui hal yang belum kamu ketahui. Fitur-fitur yang dibahas
di sini berguna dalam situasi yang sangat spesifik. Meskipun kamu mungkin tidak
sering menggunakannya, kami ingin memastikan kamu memahami semua fitur yang
ditawarkan Rust.

Di bab ini, kita akan membahas:

- Unsafe Rust: Cara melepaskan sebagian jaminan Rust dan bertanggung jawab
  untuk menjaga jaminan tersebut secara manual
- Trait lanjutan: *associated types*, parameter tipe bawaan (*default type
  parameters*), sintaks lengkap (*fully qualified syntax*), *supertraits*, dan
  *newtype pattern* yang berkaitan dengan trait
- Tipe lanjutan: Lebih lanjut tentang *newtype pattern*, *type alias*, tipe
  *never*, dan *dynamically sized types*
- Fungsi dan *closure* lanjutan: *Function pointer* dan mengembalikan *closure*
- Makro: Cara mendefinisikan kode yang membuat kode lain saat kompilasi

Ini adalah kumpulan fitur Rust yang beragam, dan ada sesuatu untuk setiap orang!
Mari kita mulai!
