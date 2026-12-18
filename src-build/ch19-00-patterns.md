# Pola dan Pencocokan

Pola (*pattern*) adalah sintaks khusus di Rust untuk mencocokkan struktur dari
tipe-tipe, baik yang kompleks maupun sederhana. Menggunakan pola bersama dengan
ekspresi `match` dan konstruksi lainnya memberi kamu kontrol yang lebih besar
atas alur kontrol program. Sebuah pola terdiri dari kombinasi dari komponen
berikut:

- Literal
- Array, enum, struct, atau tuple yang di-*destructure*
- Variabel
- Wildcard
- Placeholder

Beberapa contoh pola adalah `x`, `(a, 3)`, dan `Some(Color::Red)`. Dalam
konteks di mana pola valid, komponen-komponen ini menggambarkan bentuk data.
Program kemudian mencocokkan nilai dengan pola untuk menentukan apakah data
memiliki bentuk yang benar untuk melanjutkan menjalankan bagian kode tertentu.

Untuk menggunakan pola, kita membandingkannya dengan sebuah nilai. Jika pola
cocok dengan nilai tersebut, kita menggunakan bagian-bagian dari nilai itu di
kode kita. Ingat kembali ekspresi `match` di Bab 6 yang menggunakan pola, seperti
contoh mesin pemilah koin. Jika nilai sesuai dengan bentuk pola, kita bisa
menggunakan bagian-bagian yang sudah diberi nama. Jika tidak sesuai, kode yang
terkait dengan pola tersebut tidak akan dijalankan.

Bab ini adalah referensi tentang segala hal yang berkaitan dengan pola. Kita
akan membahas tempat-tempat yang valid untuk menggunakan pola, perbedaan antara
pola yang *refutable* dan *irrefutable*, serta berbagai jenis sintaks pola yang
mungkin kamu temui. Di akhir bab, kamu akan tahu cara menggunakan pola untuk
mengekspresikan banyak konsep dengan jelas.
