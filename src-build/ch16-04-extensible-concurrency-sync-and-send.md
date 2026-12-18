<!-- Old headings. Do not remove or links may break. -->

<a id="extensible-concurrency-with-the-sync-and-send-traits"></a>
<a id="extensible-concurrency-with-the-send-and-sync-traits"></a>

## Konkurensi yang Dapat Diperluas dengan `Send` dan `Sync`

Menariknya, hampir setiap fitur konkurensi yang sudah kita bahas sejauh ini di bab ini adalah bagian dari *standard library*, bukan dari bahasanya. Pilihanmu untuk menangani konkurensi tidak terbatas pada bahasa atau *standard library*; kamu dapat menulis fitur konkurensi sendiri atau menggunakan fitur yang ditulis oleh orang lain.

Namun, di antara konsep konkurensi utama yang tertanam dalam bahasa dan bukan dalam *standard library* adalah *trait* `Send` dan `Sync` dari `std::marker`.

<!-- Old headings. Do not remove or links may break. -->

<a id="allowing-transference-of-ownership-between-threads-with-send"></a>

### Mentransfer Ownership Antar-Thread

*Trait* penanda (*marker trait*) `Send` menunjukkan bahwa _ownership_ dari nilai-nilai tipe yang mengimplementasikan `Send` dapat ditransfer antar-*thread*. Hampir setiap tipe Rust mengimplementasikan `Send`, tetapi ada beberapa pengecualian, termasuk `Rc<T>`: tipe ini tidak dapat mengimplementasikan `Send` karena jika kamu men-*clone* nilai `Rc<T>` dan mencoba mentransfer _ownership_ *clone*-nya ke *thread* lain, kedua *thread* mungkin memperbarui jumlah referensi pada waktu yang sama. Untuk alasan ini, `Rc<T>` diimplementasikan untuk digunakan dalam situasi satu *thread* di mana kamu tidak ingin membayar biaya performa keamanan *thread*.

Oleh karena itu, sistem tipe dan *trait bound* Rust memastikan bahwa kamu tidak akan pernah secara tidak sengaja mengirim nilai `Rc<T>` lintas *thread* secara tidak aman. Ketika kita mencoba melakukan ini di Kode 16-14, kita mendapatkan error `` the trait `Send` is not implemented for `Rc<Mutex<i32>>` ``. Ketika kita beralih ke `Arc<T>`, yang mengimplementasikan `Send`, kodenya berhasil dikompilasi.

Setiap tipe yang seluruhnya tersusun dari tipe-tipe `Send` secara otomatis juga ditandai sebagai `Send`. Hampir semua tipe primitif bersifat `Send`, kecuali *raw pointer*, yang akan kita bahas di Bab 20.

<!-- Old headings. Do not remove or links may break. -->

<a id="allowing-access-from-multiple-threads-with-sync"></a>

### Mengakses dari Banyak Thread

*Trait* penanda `Sync` menunjukkan bahwa aman bagi tipe yang mengimplementasikan `Sync` untuk diacu dari banyak *thread*. Dengan kata lain, tipe `T` apa pun mengimplementasikan `Sync` jika `&T` (referensi *immutable* ke `T`) mengimplementasikan `Send`, yang berarti referensi tersebut dapat dikirim dengan aman ke *thread* lain. Mirip dengan `Send`, tipe primitif semuanya mengimplementasikan `Sync`, dan tipe yang seluruhnya tersusun dari tipe-tipe yang mengimplementasikan `Sync` juga mengimplementasikan `Sync`.

*Smart pointer* `Rc<T>` juga tidak mengimplementasikan `Sync` karena alasan yang sama dengan mengapa ia tidak mengimplementasikan `Send`. Tipe `RefCell<T>` (yang sudah kita bahas di Bab 15) dan keluarga tipe `Cell<T>` yang terkait juga tidak mengimplementasikan `Sync`. Implementasi pengecekan *borrow* yang dilakukan `RefCell<T>` saat *runtime* tidak aman untuk *thread*. *Smart pointer* `Mutex<T>` mengimplementasikan `Sync` dan dapat digunakan untuk berbagi akses dengan banyak *thread*, seperti yang kamu lihat di [“Akses Bersama ke `Mutex<T>`”][shared-access]<!-- ignore -->.

### Mengimplementasikan `Send` dan `Sync` Secara Manual Itu Tidak Aman

Karena tipe-tipe yang seluruhnya tersusun dari tipe lain yang mengimplementasikan *trait* `Send` dan `Sync` juga secara otomatis mengimplementasikan `Send` dan `Sync`, kita tidak perlu mengimplementasikan *trait* tersebut secara manual. Sebagai *marker trait*, mereka bahkan tidak memiliki metode untuk diimplementasikan. Mereka hanya berguna untuk menegakkan invarian yang terkait dengan konkurensi.

Mengimplementasikan *trait* ini secara manual melibatkan penulisan kode Rust *unsafe*. Kita akan membahas penggunaan kode Rust *unsafe* di Bab 20; untuk saat ini, informasi yang penting adalah bahwa membangun tipe konkuren baru yang tidak tersusun dari bagian-bagian `Send` dan `Sync` memerlukan pemikiran yang cermat untuk menjaga jaminan keamanan. [“The Rustonomicon”][nomicon] memiliki informasi lebih lanjut tentang jaminan-jaminan ini dan cara menjaganya.

## Ringkasan

Ini bukan terakhir kalinya kamu akan melihat konkurensi di buku ini: bab berikutnya berfokus pada pemrograman async, dan proyek di Bab 21 akan menggunakan konsep-konsep di bab ini dalam situasi yang lebih realistis dibanding contoh-contoh kecil yang dibahas di sini.

Seperti yang disebutkan sebelumnya, karena sangat sedikit dari cara Rust menangani konkurensi yang merupakan bagian dari bahasa, banyak solusi konkurensi diimplementasikan sebagai *crate*. *Crate* ini berkembang lebih cepat daripada *standard library*, jadi pastikan untuk mencari secara daring *crate* terkini yang paling mutakhir untuk digunakan dalam situasi *multithreaded*.

*Standard library* Rust menyediakan *channel* untuk pengiriman pesan dan tipe *smart pointer*, seperti `Mutex<T>` dan `Arc<T>`, yang aman digunakan dalam konteks konkuren. Sistem tipe dan *borrow checker* memastikan bahwa kode yang menggunakan solusi-solusi ini tidak akan mengalami *data race* atau referensi yang tidak valid. Setelah kamu membuat kodemu dapat dikompilasi, kamu dapat tenang bahwa ia akan berjalan dengan baik di banyak *thread* tanpa jenis bug yang sulit dilacak yang umum terjadi di bahasa lain. Pemrograman konkuren bukan lagi konsep yang perlu ditakuti: majulah dan buat programmu konkuren, tanpa rasa takut!

[shared-access]: ch16-03-shared-state.html#shared-access-to-mutext
[nomicon]: ../nomicon/index.html
