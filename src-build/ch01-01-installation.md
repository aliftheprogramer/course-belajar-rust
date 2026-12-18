<a id="installation"></a>

## Instalasi

Langkah pertama adalah memasang Rust. Kita akan mengunduh Rust melalui `rustup`,
sebuah alat baris perintah untuk mengelola versi Rust beserta alat-alat
pendukungnya. Kamu memerlukan koneksi internet untuk pengunduhan ini.

> Catatan: Jika karena suatu alasan kamu lebih memilih untuk tidak menggunakan
> `rustup`, silakan lihat [halaman Metode Instalasi Rust Lainnya][otherinstall]
> untuk opsi lainnya.

Langkah-langkah berikut memasang versi stabil terbaru dari kompilator Rust.
Jaminan stabilitas Rust memastikan bahwa semua contoh di buku ini yang dapat
dikompilasi akan terus dapat dikompilasi dengan versi Rust yang lebih baru.
Keluaran mungkin sedikit berbeda antar-versi karena Rust sering memperbaiki
pesan error dan peringatan. Dengan kata lain, versi Rust stabil yang lebih baru
yang kamu pasang menggunakan langkah-langkah ini seharusnya berfungsi sesuai
harapan dengan isi buku ini.

> ### Notasi Baris Perintah
>
> Di bab ini dan di seluruh buku, kita akan menampilkan beberapa perintah yang
> digunakan di terminal. Baris yang harus kamu masukkan di terminal semuanya
> diawali dengan `$`. Kamu tidak perlu mengetik karakter `$`; itu adalah prompt
> baris perintah yang menandai awal setiap perintah. Baris yang tidak diawali
> dengan `$` biasanya menampilkan keluaran dari perintah sebelumnya. Selain itu,
> contoh khusus PowerShell akan menggunakan `>` alih-alih `$`.

### Memasang `rustup` di Linux atau macOS

Jika kamu menggunakan Linux atau macOS, buka terminal dan masukkan perintah
berikut:

```console
$ curl --proto '=https' --tlsv1.2 https://sh.rustup.rs -sSf | sh
```

Perintah ini mengunduh sebuah skrip dan memulai instalasi alat `rustup`, yang
kemudian memasang versi stabil terbaru dari Rust. Kamu mungkin diminta memasukkan
kata sandimu. Jika instalasi berhasil, baris berikut akan muncul:

```text
Rust is installed now. Great!
```

Kamu juga memerlukan sebuah *linker*, yaitu program yang digunakan Rust untuk
menggabungkan keluaran hasil kompilasinya menjadi satu berkas. Kemungkinan besar
kamu sudah memilikinya. Jika kamu mendapatkan error linker, kamu sebaiknya
memasang kompilator C, yang biasanya sudah menyertakan linker. Kompilator C juga
berguna karena beberapa package Rust yang umum bergantung pada kode C dan
memerlukan kompilator C.

Di macOS, kamu bisa mendapatkan kompilator C dengan menjalankan:

```console
$ xcode-select --install
```

Pengguna Linux umumnya sebaiknya memasang GCC atau Clang, sesuai dengan dokumentasi
distribusi mereka. Misalnya, jika kamu menggunakan Ubuntu, kamu dapat memasang
paket `build-essential`.

### Memasang `rustup` di Windows

Di Windows, buka [https://www.rust-lang.org/tools/install][install]<!-- ignore
--> dan ikuti instruksi untuk memasang Rust. Pada suatu tahap instalasi, kamu
akan diminta untuk memasang Visual Studio. Ini menyediakan linker dan pustaka
native yang diperlukan untuk mengompilasi program. Jika kamu memerlukan bantuan
lebih lanjut pada langkah ini, lihat
[https://rust-lang.github.io/rustup/installation/windows-msvc.html][msvc]<!--
ignore -->.

Sisa buku ini menggunakan perintah yang berfungsi di *cmd.exe* maupun PowerShell.
Jika ada perbedaan spesifik, kami akan menjelaskan mana yang harus digunakan.

<a id="troubleshooting"></a>

### Pemecahan Masalah

Untuk memeriksa apakah Rust sudah terpasang dengan benar, buka shell dan masukkan
baris ini:

```console
$ rustc --version
```

Kamu seharusnya melihat nomor versi, commit hash, dan tanggal commit untuk versi
stabil terbaru yang telah dirilis, dengan format berikut:

```text
rustc x.y.z (abcabcabc yyyy-mm-dd)
```

Jika kamu melihat informasi ini, berarti kamu telah berhasil memasang Rust! Jika
kamu tidak melihat informasi ini, periksa apakah Rust ada di variabel sistem
`%PATH%` seperti berikut.

Di Windows CMD, gunakan:

```console
> echo %PATH%
```

Di PowerShell, gunakan:

```powershell
> echo $env:Path
```

Di Linux dan macOS, gunakan:

```console
$ echo $PATH
```

Jika semuanya sudah benar dan Rust tetap tidak berfungsi, ada beberapa tempat
yang dapat kamu kunjungi untuk mendapatkan bantuan. Cari tahu cara menghubungi
sesama Rustacean (sebutan lucu yang kami gunakan untuk diri kami sendiri) di
[halaman komunitas][community].

### Memperbarui dan Menghapus Instalasi

Setelah Rust dipasang melalui `rustup`, memperbarui ke versi yang baru dirilis
itu mudah. Dari shell-mu, jalankan skrip pembaruan berikut:

```console
$ rustup update
```

Untuk menghapus Rust dan `rustup`, jalankan skrip penghapusan berikut dari
shell-mu:

```console
$ rustup self uninstall
```

<!-- Old headings. Do not remove or links may break. -->
<a id="local-documentation"></a>

### Membaca Dokumentasi Lokal

Instalasi Rust juga menyertakan salinan lokal dari dokumentasi sehingga kamu
dapat membacanya secara luring. Jalankan `rustup doc` untuk membuka dokumentasi
lokal di peramban-mu.

Kapan pun sebuah tipe atau fungsi disediakan oleh standard library dan kamu tidak
yakin apa fungsinya atau bagaimana cara menggunakannya, gunakan dokumentasi
application programming interface (API) untuk mencari tahu!

<!-- Old headings. Do not remove or links may break. -->
<a id="text-editors-and-integrated-development-environments"></a>

### Menggunakan Text Editor dan IDE

Buku ini tidak berasumsi tentang alat apa yang kamu gunakan untuk menulis kode
Rust. Hampir semua text editor akan dapat menyelesaikan pekerjaan! Namun, banyak
text editor dan *integrated development environment* (IDE) memiliki dukungan
bawaan untuk Rust. Kamu selalu dapat menemukan daftar yang cukup mutakhir dari
banyak editor dan IDE di [halaman alat][tools] di situs web Rust.

### Bekerja Secara Luring dengan Buku Ini

Dalam beberapa contoh, kita akan menggunakan package Rust di luar standard
library. Untuk mengikuti contoh-contoh tersebut, kamu perlu memiliki koneksi
internet atau sudah mengunduh dependensi tersebut sebelumnya. Untuk mengunduh
dependensi lebih awal, kamu dapat menjalankan perintah berikut. (Kita akan
menjelaskan apa itu `cargo` dan apa fungsi setiap perintah ini secara rinci nanti.)

<!-- When updating the version of `rand` used, also update the version of
`rand` used in these files so they all match:

* ch02-00-guessing-game-tutorial.md
* ch07-04-bringing-paths-into-scope-with-the-use-keyword.md
* ch14-03-cargo-workspaces.md
-->

```console
$ cargo new get-dependencies
$ cd get-dependencies
$ cargo add rand@0.10.1 trpl@0.2.0
```

Ini akan menyimpan unduhan package-package tersebut ke dalam cache sehingga kamu
tidak perlu mengunduhnya lagi nanti. Setelah menjalankan perintah ini, kamu tidak
perlu lagi menyimpan folder `get-dependencies`. Jika kamu sudah menjalankan
perintah ini, kamu dapat menggunakan flag `--offline` pada semua perintah `cargo`
di sisa buku ini agar menggunakan versi yang tersimpan di cache tersebut, alih-alih
mencoba menggunakan jaringan.

[otherinstall]: https://forge.rust-lang.org/infra/other-installation-methods.html
[install]: https://www.rust-lang.org/tools/install
[msvc]: https://rust-lang.github.io/rustup/installation/windows-msvc.html
[community]: https://www.rust-lang.org/community
[tools]: https://www.rust-lang.org/tools
