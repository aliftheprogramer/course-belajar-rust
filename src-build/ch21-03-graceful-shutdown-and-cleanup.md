## Shutdown yang Anggun dan Pembersihan

Kode di Daftar Kode 21-20 sudah merespons permintaan secara asinkron melalui penggunaan thread pool, sesuai dengan yang kita rencanakan. Kita mendapatkan beberapa peringatan tentang field `workers`, `id`, dan `thread` yang tidak kita gunakan secara langsung, yang mengingatkan kita bahwa kita belum membersihkan apa pun. Ketika kita menghentikan thread utama dengan cara <kbd>ctrl</kbd>-<kbd>C</kbd> yang kurang elegan, semua thread lain juga langsung berhenti, bahkan jika mereka sedang melayani sebuah permintaan.

Selanjutnya, kita akan mengimplementasikan trait `Drop` untuk memanggil `join` pada setiap thread di pool agar mereka dapat menyelesaikan permintaan yang sedang mereka kerjakan sebelum ditutup. Kemudian, kita akan mengimplementasikan cara untuk memberi tahu thread bahwa mereka harus berhenti menerima permintaan baru dan mematikan diri. Untuk melihat kode ini bekerja, kita akan memodifikasi server kita agar hanya menerima dua permintaan sebelum mematikan thread pool-nya secara anggun.

Satu hal yang perlu diperhatikan selama kita melangkah: tidak ada satu pun dari ini yang memengaruhi bagian kode yang menangani eksekusi closure, sehingga semua yang dibahas di sini akan sama saja jika kita menggunakan thread pool untuk runtime async.

### Mengimplementasikan Trait `Drop` pada `ThreadPool`

Mari kita mulai dengan mengimplementasikan `Drop` pada thread pool kita. Ketika pool di-drop, semua thread kita seharusnya melakukan `join` untuk memastikan mereka menyelesaikan pekerjaannya. Daftar Kode 21-22 menunjukkan percobaan pertama dari implementasi `Drop`; kode ini belum benar-benar akan berfungsi.

<figure class="listing" id="listing-21-22">
<span class="file-name">Nama file: src/lib.rs</span>


```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch21-web-server/listing-21-22/src/lib.rs:here}}
```


<figcaption>Kode 21-22: Melakukan join pada setiap thread ketika thread pool keluar dari scope</figcaption>
</figure>

Pertama, kita melakukan loop melalui setiap `workers` di thread pool. Kita menggunakan `&mut` untuk ini karena `self` adalah referensi yang dapat diubah, dan kita juga perlu dapat memutasi `worker`. Untuk setiap `worker`, kita mencetak pesan yang menyatakan bahwa instance `Worker` tertentu sedang dimatikan, lalu kita memanggil `join` pada thread milik instance `Worker` tersebut. Jika pemanggilan `join` gagal, kita menggunakan `unwrap` agar Rust melakukan panic dan masuk ke shutdown yang tidak anggun.

Berikut error yang kita dapatkan ketika mengompilasi kode ini:

```console
{{#include ../listings/ch21-web-server/listing-21-22/output.txt}}
```

Error tersebut memberi tahu kita bahwa kita tidak dapat memanggil `join` karena kita hanya memiliki peminjaman yang dapat diubah (*mutable borrow*) atas setiap `worker`, dan `join` mengambil kepemilikan atas argumennya. Untuk mengatasi masalah ini, kita perlu memindahkan thread keluar dari instance `Worker` yang memiliki `thread` agar `join` dapat mengonsumsi thread tersebut. Salah satu caranya adalah dengan mengambil pendekatan yang sama seperti yang kita gunakan di Daftar Kode 18-15. Jika `Worker` menyimpan `Option<thread::JoinHandle<()>>`, kita bisa memanggil method `take` pada `Option` untuk memindahkan nilai dari varian `Some` dan meninggalkan varian `None` di tempatnya. Dengan kata lain, `Worker` yang sedang berjalan akan memiliki varian `Some` di `thread`, dan ketika kita ingin membersihkan sebuah `Worker`, kita akan mengganti `Some` dengan `None` agar `Worker` tersebut tidak memiliki thread untuk dijalankan.

Namun, satu-satunya saat hal ini akan muncul adalah ketika men-drop `Worker`. Sebagai gantinya, kita harus berurusan dengan `Option<thread::JoinHandle<()>>` di setiap tempat kita mengakses `worker.thread`. Rust yang idiomatis cukup sering menggunakan `Option`, tetapi ketika kamu mendapati dirimu membungkus sesuatu yang kamu tahu pasti selalu ada dalam `Option` sebagai jalan pintas seperti ini, sebaiknya cari pendekatan alternatif agar kodemu lebih bersih dan lebih sedikit rawan kesalahan.

Dalam kasus ini, ada alternatif yang lebih baik: method `Vec::drain`. Method ini menerima parameter rentang untuk menentukan item mana yang akan dihapus dari vector dan mengembalikan iterator dari item-item tersebut. Dengan memberikan sintaks rentang `..`, *setiap* nilai dari vector akan dihapus.

Jadi, kita perlu memperbarui implementasi `drop` pada `ThreadPool` seperti ini:

<figure class="listing">
<span class="file-name">Nama file: src/lib.rs</span>


```rust
{{#rustdoc_include ../listings/ch21-web-server/no-listing-04-update-drop-definition/src/lib.rs:here}}
```


</figure>

Ini menyelesaikan error kompilator dan tidak memerlukan perubahan lain pada kode kita. Perlu dicatat bahwa, karena `drop` dapat dipanggil saat terjadi panic, `unwrap` juga bisa menyebabkan panic dan memicu double panic, yang langsung membuat program crash dan menghentikan proses pembersihan yang sedang berjalan. Ini tidak masalah untuk program contoh, tetapi tidak direkomendasikan untuk kode produksi.

### Memberi Sinyal kepada Thread untuk Berhenti Mendengarkan Job

Dengan semua perubahan yang sudah kita buat, kode kita sekarang terkompilasi tanpa peringatan apa pun. Namun, kabar buruknya adalah kode ini belum berfungsi seperti yang kita inginkan. Kuncinya ada pada logika di closure yang dijalankan oleh thread-thread dari instance `Worker`: saat ini, kita memanggil `join`, tetapi itu tidak akan menghentikan thread, karena mereka melakukan `loop` selamanya mencari job. Jika kita mencoba men-drop `ThreadPool` kita dengan implementasi `drop` yang sekarang, thread utama akan terblokir selamanya, menunggu thread pertama selesai.

Untuk memperbaiki masalah ini, kita perlu mengubah implementasi `drop` pada `ThreadPool` dan kemudian mengubah loop pada `Worker`.

Pertama, kita akan mengubah implementasi `drop` pada `ThreadPool` agar secara eksplisit men-drop `sender` sebelum menunggu thread selesai. Daftar Kode 21-23 menunjukkan perubahan pada `ThreadPool` untuk secara eksplisit men-drop `sender`. Berbeda dengan thread, di sini kita _memang_ perlu menggunakan `Option` agar bisa memindahkan `sender` keluar dari `ThreadPool` dengan `Option::take`.

<figure class="listing" id="listing-21-23">
<span class="file-name">Nama file: src/lib.rs</span>


```rust,noplayground,not_desired_behavior
{{#rustdoc_include ../listings/ch21-web-server/listing-21-23/src/lib.rs:here}}
```


<figcaption>Kode 21-23: Secara eksplisit men-drop <code>sender</code> sebelum melakukan join pada thread <code>Worker</code></figcaption>
</figure>

Men-drop `sender` menutup channel, yang menandakan bahwa tidak ada lagi pesan yang akan dikirim. Ketika hal itu terjadi, semua pemanggilan `recv` yang dilakukan instance `Worker` dalam loop tak terhingga akan mengembalikan error. Pada Daftar Kode 21-24, kita mengubah loop `Worker` agar keluar dari loop dengan anggun dalam kasus itu, yang berarti thread-thread akan selesai ketika implementasi `drop` pada `ThreadPool` memanggil `join` pada mereka.

<figure class="listing" id="listing-21-24">
<span class="file-name">Nama file: src/lib.rs</span>


```rust,noplayground
{{#rustdoc_include ../listings/ch21-web-server/listing-21-24/src/lib.rs:here}}
```


<figcaption>Kode 21-24: Secara eksplisit keluar dari loop ketika <code>recv</code> mengembalikan error</figcaption>
</figure>

Untuk melihat kode ini bekerja, mari kita ubah `main` agar hanya menerima dua permintaan sebelum mematikan server secara anggun, seperti yang ditunjukkan pada Daftar Kode 21-25.

<figure class="listing" id="listing-21-25">
<span class="file-name">Nama file: src/main.rs</span>


```rust,ignore
{{#rustdoc_include ../listings/ch21-web-server/listing-21-25/src/main.rs:here}}
```


<figcaption>Kode 21-25: Mematikan server setelah melayani dua permintaan dengan keluar dari loop</figcaption>
</figure>

Kamu tidak ingin web server di dunia nyata berhenti setelah hanya melayani dua permintaan. Kode ini hanya mendemonstrasikan bahwa shutdown dan pembersihan yang anggun berfungsi dengan baik.

Method `take` didefinisikan dalam trait `Iterator` dan membatasi iterasi hingga paling banyak dua item pertama. `ThreadPool` akan keluar dari scope di akhir `main`, dan implementasi `drop` akan dijalankan.

Jalankan server dengan `cargo run` dan buat tiga permintaan. Permintaan ketiga seharusnya menghasilkan error, dan di terminalmu, kamu seharusnya melihat keluaran yang mirip dengan ini:

<!-- manual-regeneration
cd listings/ch21-web-server/listing-21-25
cargo run
curl http://127.0.0.1:7878
curl http://127.0.0.1:7878
curl http://127.0.0.1:7878
third request will error because server will have shut down
copy output below
Can't automate because the output depends on making requests
-->

```console
$ cargo run
   Compiling hello v0.1.0 (file:///projects/hello)
    Finished `dev` profile [unoptimized + debuginfo] target(s) in 0.41s
     Running `target/debug/hello`
Worker 0 got a job; executing.
Shutting down.
Shutting down worker 0
Worker 3 got a job; executing.
Worker 1 disconnected; shutting down.
Worker 2 disconnected; shutting down.
Worker 3 disconnected; shutting down.
Worker 0 disconnected; shutting down.
Shutting down worker 1
Shutting down worker 2
Shutting down worker 3
```

Urutan ID `Worker` dan pesan yang dicetak mungkin berbeda. Dari pesan-pesan ini kita bisa melihat cara kerja kode ini: instance `Worker` 0 dan 3 menerima dua permintaan pertama. Server berhenti menerima koneksi setelah koneksi kedua, dan implementasi `Drop` pada `ThreadPool` mulai dijalankan sebelum `Worker 3` bahkan mulai mengerjakan job-nya. Men-drop `sender` memutus koneksi semua instance `Worker` dan memberi tahu mereka untuk mematikan diri. Setiap instance `Worker` mencetak pesan ketika terputus, lalu thread pool memanggil `join` untuk menunggu setiap thread `Worker` selesai.

Perhatikan satu aspek menarik dari eksekusi khusus ini: `ThreadPool` men-drop `sender`, dan sebelum ada `Worker` yang menerima error, kita sudah mencoba melakukan join pada `Worker 0`. `Worker 0` belum mendapatkan error dari `recv`, jadi thread utama terblokir, menunggu `Worker 0` selesai. Sementara itu, `Worker 3` menerima sebuah job dan kemudian semua thread menerima error. Ketika `Worker 0` selesai, thread utama menunggu sisa instance `Worker` untuk selesai. Pada titik itu, mereka semua sudah keluar dari loop mereka dan berhenti.

Selamat! Kita sudah menyelesaikan proyek kita; kita memiliki web server dasar yang menggunakan thread pool untuk merespons secara asinkron. Kita juga dapat melakukan shutdown server secara anggun, yang membersihkan semua thread di dalam pool.

Berikut kode lengkapnya sebagai referensi:

<figure class="listing">
<span class="file-name">Nama file: src/main.rs</span>


```rust,ignore
{{#rustdoc_include ../listings/ch21-web-server/no-listing-07-final-code/src/main.rs}}
```


</figure>

<figure class="listing">
<span class="file-name">Nama file: src/lib.rs</span>


```rust,noplayground
{{#rustdoc_include ../listings/ch21-web-server/no-listing-07-final-code/src/lib.rs}}
```


</figure>

Kita masih bisa melakukan lebih banyak hal di sini! Jika kamu ingin terus meningkatkan proyek ini, berikut beberapa ide:

- Tambahkan lebih banyak dokumentasi pada `ThreadPool` dan method publiknya.
- Tambahkan tes untuk fungsionalitas pustaka.
- Ubah pemanggilan `unwrap` menjadi penanganan error yang lebih kokoh.
- Gunakan `ThreadPool` untuk melakukan tugas lain selain melayani permintaan web.
- Temukan crate thread pool di [crates.io](https://crates.io/) dan implementasikan web server serupa menggunakan crate tersebut. Lalu, bandingkan API dan ketangguhannya dengan thread pool yang sudah kita implementasikan.

## Ringkasan

Kerja bagus! Kamu sudah sampai di akhir buku ini! Kami ingin berterima kasih karena telah bergabung dalam perjalanan kita mengenal Rust. Kamu sekarang siap untuk mengimplementasikan proyek Rust-mu sendiri dan membantu proyek orang lain. Ingatlah bahwa ada komunitas Rustacean yang ramah dan siap membantumu menghadapi tantangan apa pun yang kamu temui dalam perjalanan belajar Rust.
