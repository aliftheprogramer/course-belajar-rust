## Error yang Tidak Dapat Dipulihkan dengan `panic!`

Kadang hal-hal buruk terjadi dalam kodemu, dan tidak ada yang bisa kamu lakukan untuk mengatasinya. Dalam kasus seperti ini, Rust memiliki makro `panic!`. Ada dua cara untuk menyebabkan panic dalam praktik: dengan melakukan tindakan yang menyebabkan kode kita panic (seperti mengakses array melewati akhirnya) atau dengan secara eksplisit memanggil makro `panic!`. Dalam kedua kasus tersebut, kita menyebabkan panic dalam program kita. Secara default, panic ini akan mencetak pesan kegagalan, melakukan *unwinding*, membersihkan stack, lalu keluar. Melalui environment variable, kamu juga dapat meminta Rust untuk menampilkan call stack ketika panic terjadi agar lebih mudah melacak sumber panic.

> ### Unwinding Stack atau Abort sebagai Respons terhadap Panic
>
> Secara default, ketika panic terjadi, program mulai melakukan *unwinding*, yang berarti Rust menelusuri kembali stack dan membersihkan data dari setiap fungsi yang ditemuinya. Namun, menelusuri kembali dan membersihkan membutuhkan banyak pekerjaan. Oleh karena itu, Rust memungkinkanmu memilih alternatifnya, yaitu langsung *abort*, yang mengakhiri program tanpa membersihkan apa pun.
>
> Memori yang digunakan program kemudian perlu dibersihkan oleh sistem operasi. Jika di proyekmu kamu perlu membuat binary hasilnya sekecil mungkin, kamu dapat beralih dari unwinding ke abort saat panic dengan menambahkan `panic = 'abort'` ke bagian `[profile]` yang sesuai di file _Cargo.toml_. Misalnya, jika kamu ingin abort saat panic dalam mode release, tambahkan ini:
>
> ```toml
> [profile.release]
> panic = 'abort'
> ```

Mari kita coba memanggil `panic!` dalam program sederhana:

<figure class="listing">
<span class="file-name">Nama file: src/main.rs</span>


```rust,should_panic,panics
{{#rustdoc_include ../listings/ch09-error-handling/no-listing-01-panic/src/main.rs}}
```


</figure>

Ketika kamu menjalankan program ini, kamu akan melihat sesuatu seperti ini:

```console
{{#include ../listings/ch09-error-handling/no-listing-01-panic/output.txt}}
```

Pemanggilan `panic!` menyebabkan pesan error yang terdapat di dua baris terakhir. Baris pertama menunjukkan pesan panic kita dan tempat di kode sumber kita di mana panic terjadi: _src/main.rs:2:5_ menunjukkan bahwa itu adalah baris kedua, karakter kelima dari file _src/main.rs_ kita.

Dalam kasus ini, baris yang ditunjukkan adalah bagian dari kode kita, dan jika kita membuka baris tersebut, kita akan melihat pemanggilan makro `panic!`. Dalam kasus lain, pemanggilan `panic!` mungkin berada di dalam kode yang dipanggil oleh kode kita, dan nama file serta nomor baris yang dilaporkan oleh pesan error akan menunjuk ke kode milik orang lain tempat makro `panic!` dipanggil, bukan ke baris kode kita yang pada akhirnya menyebabkan pemanggilan `panic!` tersebut.

<!-- Old headings. Do not remove or links may break. -->

<a id="using-a-panic-backtrace"></a>

Kita dapat menggunakan backtrace dari fungsi-fungsi tempat pemanggilan `panic!` berasal untuk mencari tahu bagian kode kita yang menyebabkan masalah. Untuk memahami cara menggunakan backtrace `panic!`, mari kita lihat contoh lain dan melihat seperti apa ketika pemanggilan `panic!` berasal dari library karena bug di kode kita, alih-alih dari kode kita yang memanggil makro tersebut secara langsung. Kode 9-1 berisi kode yang mencoba mengakses indeks dalam vector di luar rentang indeks yang valid.

<figure class="listing" id="listing-9-1">
<span class="file-name">Nama file: src/main.rs</span>


```rust,should_panic,panics
{{#rustdoc_include ../listings/ch09-error-handling/listing-09-01/src/main.rs}}
```


<figcaption>Kode 9-1: Mencoba mengakses elemen di luar akhir vector, yang akan memicu pemanggilan <code>panic!</code></figcaption>
</figure>

Di sini, kita mencoba mengakses elemen ke-100 dari vector kita (yang berada di indeks 99 karena indeks dimulai dari nol), tetapi vector tersebut hanya memiliki tiga elemen. Dalam situasi ini, Rust akan panic. Menggunakan `[]` seharusnya mengembalikan sebuah elemen, tetapi jika kamu memberikan indeks yang tidak valid, tidak ada elemen yang bisa dikembalikan Rust di sini yang akan benar.

Dalam C, mencoba membaca melewati akhir sebuah struktur data adalah *undefined behavior*. Kamu mungkin mendapatkan apa pun yang ada di lokasi memori yang sesuai dengan elemen tersebut dalam struktur data, meskipun memori tersebut bukan milik struktur data itu. Ini disebut *buffer overread* dan dapat menyebabkan kerentanan keamanan jika penyerang mampu memanipulasi indeks sedemikian rupa sehingga membaca data yang seharusnya tidak boleh mereka akses, yang tersimpan setelah struktur data tersebut.

Untuk melindungi programmu dari kerentanan semacam ini, jika kamu mencoba membaca elemen pada indeks yang tidak ada, Rust akan menghentikan eksekusi dan menolak untuk melanjutkan. Mari kita coba dan lihat:

```console
{{#include ../listings/ch09-error-handling/listing-09-01/output.txt}}
```

Error ini menunjuk ke baris 4 dari _main.rs_ kita, tempat kita mencoba mengakses indeks 99 dari vector di `v`.

Baris `note:` memberi tahu kita bahwa kita dapat mengatur environment variable `RUST_BACKTRACE` untuk mendapatkan backtrace tentang apa yang tepat menyebabkan error tersebut. *Backtrace* adalah daftar semua fungsi yang telah dipanggil untuk sampai ke titik ini. Backtrace di Rust bekerja seperti di bahasa lain: Kunci untuk membaca backtrace adalah dengan memulai dari atas dan membaca sampai kamu melihat file yang kamu tulis. Di situlah masalah berasal. Baris-baris di atas tempat itu adalah kode yang dipanggil oleh kodemu; baris-baris di bawahnya adalah kode yang memanggil kodemu. Baris-baris sebelum dan sesudah ini mungkin mencakup kode inti Rust, kode pustaka standar, atau crate yang kamu gunakan. Mari kita coba mendapatkan backtrace dengan mengatur environment variable `RUST_BACKTRACE` ke nilai apa pun selain `0`. Kode 9-2 menunjukkan keluaran yang mirip dengan yang akan kamu lihat.

<!-- manual-regeneration
cd listings/ch09-error-handling/listing-09-01
RUST_BACKTRACE=1 cargo run
copy the backtrace output below
check the backtrace number mentioned in the text below the listing
-->

<figure class="listing" id="listing-9-2">


```console
$ RUST_BACKTRACE=1 cargo run
thread 'main' panicked at src/main.rs:4:6:
index out of bounds: the len is 3 but the index is 99
stack backtrace:
   0: rust_begin_unwind
             at /rustc/4d91de4e48198da2e33413efdcd9cd2cc0c46688/library/std/src/panicking.rs:692:5
   1: core::panicking::panic_fmt
             at /rustc/4d91de4e48198da2e33413efdcd9cd2cc0c46688/library/core/src/panicking.rs:75:14
   2: core::panicking::panic_bounds_check
             at /rustc/4d91de4e48198da2e33413efdcd9cd2cc0c46688/library/core/src/panicking.rs:273:5
   3: <usize as core::slice::index::SliceIndex<[T]>>::index
             at file:///home/.rustup/toolchains/1.85/lib/rustlib/src/rust/library/core/src/slice/index.rs:274:10
   4: core::slice::index::<impl core::ops::index::Index<I> for [T]>::index
             at file:///home/.rustup/toolchains/1.85/lib/rustlib/src/rust/library/core/src/slice/index.rs:16:9
   5: <alloc::vec::Vec<T,A> as core::ops::index::Index<I>>::index
             at file:///home/.rustup/toolchains/1.85/lib/rustlib/src/rust/library/alloc/src/vec/mod.rs:3361:9
   6: panic::main
             at ./src/main.rs:4:6
   7: core::ops::function::FnOnce::call_once
             at file:///home/.rustup/toolchains/1.85/lib/rustlib/src/rust/library/core/src/ops/function.rs:250:5
note: Some details are omitted, run with `RUST_BACKTRACE=full` for a verbose backtrace.
```


<figcaption>Kode 9-2: Backtrace yang dihasilkan oleh pemanggilan <code>panic!</code> ditampilkan ketika environment variable <code>RUST_BACKTRACE</code> diatur</figcaption>
</figure>

Itu keluaran yang cukup banyak! Keluaran persis yang kamu lihat mungkin berbeda tergantung pada sistem operasi dan versi Rust kamu. Agar mendapatkan backtrace dengan informasi ini, *debug symbol* harus diaktifkan. Debug symbol diaktifkan secara default ketika menggunakan `cargo build` atau `cargo run` tanpa flag `--release`, seperti yang kita lakukan di sini.

Pada keluaran di Kode 9-2, baris 6 dari backtrace menunjuk ke baris di proyek kita yang menyebabkan masalah: baris 4 dari _src/main.rs_. Jika kita tidak ingin program kita panic, kita harus memulai investigasi kita dari lokasi yang ditunjuk oleh baris pertama yang menyebut file yang kita tulis. Di Kode 9-1, tempat kita dengan sengaja menulis kode yang akan panic, cara memperbaiki panic adalah dengan tidak meminta elemen di luar rentang indeks vector. Ketika kodemu panic di masa depan, kamu perlu mencari tahu tindakan apa yang dilakukan kode dengan nilai apa sehingga menyebabkan panic, dan apa yang seharusnya dilakukan kode sebagai gantinya.

Kita akan kembali ke `panic!` dan kapan kita harus atau tidak harus menggunakan `panic!` untuk menangani kondisi error di bagian [“Panic atau Tidak Panic”][to-panic-or-not-to-panic]<!-- ignore --> nanti di bab ini. Selanjutnya, kita akan melihat cara memulihkan diri dari error menggunakan `Result`.

[to-panic-or-not-to-panic]: ch09-03-to-panic-or-not-to-panic.html#to-panic-or-not-to-panic
