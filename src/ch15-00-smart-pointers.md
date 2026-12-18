# Smart Pointer

*Pointer* adalah konsep umum untuk variabel yang berisi alamat di memori. Alamat ini merujuk pada, atau "menunjuk ke", data lain. Jenis pointer yang paling umum di Rust adalah *reference*, yang sudah kamu pelajari di Bab 4. Reference ditandai dengan simbol `&` dan meminjam nilai yang ditunjuknya. Reference tidak memiliki kemampuan khusus selain merujuk pada data, dan tidak ada overhead-nya.

*Smart pointer*, di sisi lain, adalah struktur data yang berperilaku seperti pointer tetapi juga memiliki metadata dan kemampuan tambahan. Konsep smart pointer bukan hanya ada di Rust: smart pointer berasal dari C++ dan juga ada di bahasa lain. Rust memiliki berbagai smart pointer yang didefinisikan di library standar yang menyediakan fungsionalitas di luar yang disediakan oleh reference. Untuk memahami konsep umumnya, kita akan melihat beberapa contoh smart pointer, termasuk tipe smart pointer *reference counting*. Pointer ini memungkinkan data memiliki banyak pemilik dengan cara melacak jumlah pemiliknya dan, ketika tidak ada pemilik lagi, membersihkan data tersebut.

Di Rust, dengan konsep *ownership* dan *borrowing*-nya, ada perbedaan tambahan antara reference dan smart pointer: reference hanya meminjam data, sedangkan dalam banyak kasus smart pointer *memiliki* data yang ditunjuknya.

Smart pointer biasanya diimplementasikan menggunakan struct. Tidak seperti struct biasa, smart pointer mengimplementasikan *trait* `Deref` dan `Drop`. Trait `Deref` memungkinkan sebuah instance dari struct smart pointer berperilaku seperti reference sehingga kamu bisa menulis kode yang bekerja dengan reference maupun smart pointer. Trait `Drop` memungkinkan kamu menyesuaikan kode yang dijalankan ketika sebuah instance smart pointer keluar dari *scope*. Di bab ini, kita akan membahas kedua trait ini dan menunjukkan mengapa keduanya penting bagi smart pointer.

Mengingat pola smart pointer adalah pola desain umum yang sering dipakai di Rust, bab ini tidak akan membahas setiap smart pointer yang ada. Banyak library memiliki smart pointer sendiri, dan kamu bahkan bisa menulis smart pointer milikmu sendiri. Kita akan membahas smart pointer paling umum dari library standar:

- `Box<T>`, untuk mengalokasikan nilai di *heap*
- `Rc<T>`, tipe *reference counting* yang memungkinkan banyak pemilik
- `Ref<T>` dan `RefMut<T>`, diakses melalui `RefCell<T>`, sebuah tipe yang menegakkan aturan peminjaman saat *runtime*, bukan saat kompilasi

Selain itu, kita akan membahas pola *interior mutability*, di mana sebuah tipe yang *immutable* menyediakan API untuk memodifikasi nilai di dalamnya. Kita juga akan membahas *reference cycle*: bagaimana cycle tersebut dapat menyebabkan *memory leak* dan bagaimana cara mencegahnya.

Mari kita mulai!
