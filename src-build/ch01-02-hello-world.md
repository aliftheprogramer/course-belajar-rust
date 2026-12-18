## Halo, Dunia!

Sekarang setelah kamu memasang Rust, saatnya menulis program Rust pertamamu.
Sudah menjadi tradisi saat mempelajari bahasa baru untuk menulis program kecil
yang mencetak teks `Hello, world!` ke layar, jadi kita akan melakukan hal yang
sama di sini!

> Catatan: Buku ini mengasumsikan kamu sudah memiliki pemahaman dasar tentang
> baris perintah. Rust tidak memiliki tuntutan khusus terhadap editor atau alat
> yang kamu gunakan, maupun lokasi kodemu disimpan, jadi jika kamu lebih suka
> menggunakan IDE alih-alih baris perintah, silakan gunakan IDE favoritmu. Saat
> ini banyak IDE sudah memiliki dukungan Rust pada tingkat tertentu; periksa
> dokumentasi IDE tersebut untuk detailnya. Tim Rust telah berfokus untuk
> menghadirkan dukungan IDE yang baik melalui `rust-analyzer`. Lihat
> [Lampiran D][devtools]<!-- ignore --> untuk detail selengkapnya.

<!-- Old headings. Do not remove or links may break. -->
<a id="creating-a-project-directory"></a>

### Menyiapkan Direktori Proyek

Kamu akan mulai dengan membuat direktori untuk menyimpan kode Rust-mu. Bagi Rust,
tidak masalah di mana kodemu berada, tetapi untuk latihan dan proyek di buku ini,
kami menyarankan untuk membuat direktori *projects* di dalam direktori home-mu dan
menyimpan semua proyekmu di sana.

Buka terminal dan masukkan perintah-perintah berikut untuk membuat direktori
*projects* dan direktori untuk proyek “Hello, world!” di dalam direktori
*projects*.

Untuk Linux, macOS, dan PowerShell di Windows, masukkan ini:

```console
$ mkdir ~/projects
$ cd ~/projects
$ mkdir hello_world
$ cd hello_world
```

Untuk Windows CMD, masukkan ini:

```cmd
> mkdir "%USERPROFILE%\projects"
> cd /d "%USERPROFILE%\projects"
> mkdir hello_world
> cd hello_world
```

<!-- Old headings. Do not remove or links may break. -->
<a id="writing-and-running-a-rust-program"></a>

<a id="rust-program-basics"></a>

### Dasar-Dasar Program Rust

Selanjutnya, buat berkas sumber baru dan beri nama *main.rs*. Berkas Rust selalu
berakhiran ekstensi *.rs*. Jika nama berkasmu terdiri dari lebih dari satu kata,
konvensinya adalah menggunakan garis bawah untuk memisahkannya. Misalnya, gunakan
*hello_world.rs* alih-alih *helloworld.rs*.

Sekarang buka berkas *main.rs* yang baru saja kamu buat dan masukkan kode pada
Kode 1-1.

<figure class="listing" id="listing-1-1">
<span class="file-name">Nama file: main.rs</span>


```rust
fn main() {
    println!("Hello, world!");
}
```


<figcaption>Kode 1-1: Program yang mencetak <code>Hello, world!</code></figcaption>
</figure>

Simpan berkas tersebut dan kembali ke jendela terminal-mu di direktori
*~/projects/hello_world*. Di Linux atau macOS, masukkan perintah berikut untuk
mengompilasi dan menjalankan berkas tersebut:

```console
$ rustc main.rs
$ ./main
Hello, world!
```

Di Windows, masukkan perintah `.\main` alih-alih `./main`:

```powershell
> rustc main.rs
> .\main
Hello, world!
```

Apa pun sistem operasimu, string `Hello, world!` seharusnya tercetak di terminal.
Jika kamu tidak melihat keluaran ini, kembali ke bagian
[“Pemecahan Masalah”][troubleshooting]<!-- ignore --> pada bagian Instalasi untuk
mencari cara mendapatkan bantuan.

Jika `Hello, world!` tercetak, selamat! Kamu secara resmi telah menulis program
Rust. Itu menjadikanmu seorang programmer Rust—selamat datang!

<!-- Old headings. Do not remove or links may break. -->

<a id="anatomy-of-a-rust-program"></a>

### Anatomi Program Rust

Mari kita tinjau program “Hello, world!” ini secara rinci. Berikut adalah bagian
pertama dari teka-teki ini:

```rust
fn main() {

}
```

Baris-baris ini mendefinisikan sebuah fungsi bernama `main`. Fungsi `main` itu
istimewa: fungsi ini selalu menjadi kode pertama yang dijalankan di setiap program
Rust yang dapat dieksekusi. Di sini, baris pertama mendeklarasikan fungsi bernama
`main` yang tidak memiliki parameter dan tidak mengembalikan apa pun. Jika ada
parameter, parameter tersebut akan ditempatkan di dalam tanda kurung (`()`).

Badan fungsi dibungkus dengan `{}`. Rust mewajibkan kurung kurawal di sekitar
semua badan fungsi. Adalah gaya penulisan yang baik untuk menempatkan kurung
kurawal pembuka pada baris yang sama dengan deklarasi fungsi, dengan menambahkan
satu spasi di antaranya.

> Catatan: Jika kamu ingin mengikuti gaya standar di seluruh proyek Rust, kamu
> dapat menggunakan alat pemformat otomatis bernama `rustfmt` untuk memformat
> kodemu dengan gaya tertentu (lebih lanjut tentang `rustfmt` ada di
> [Lampiran D][devtools]<!-- ignore -->). Tim Rust telah menyertakan alat ini
> dalam distribusi Rust standar, sebagaimana `rustc`, jadi seharusnya alat ini
> sudah terpasang di komputermu!

Badan fungsi `main` berisi kode berikut:

```rust
println!("Hello, world!");
```

Baris ini melakukan semua pekerjaan dalam program kecil ini: mencetak teks ke
layar. Ada tiga detail penting yang perlu diperhatikan di sini.

Pertama, `println!` memanggil makro Rust. Jika yang dipanggil adalah fungsi, maka
penulisannya akan menjadi `println` (tanpa `!`). Makro Rust adalah cara untuk
menulis kode yang menghasilkan kode lain untuk memperluas sintaks Rust, dan kita
akan membahasnya lebih detail di [Bab 20][ch20-macros]<!-- ignore -->. Untuk
saat ini, kamu hanya perlu tahu bahwa penggunaan `!` berarti kamu sedang
memanggil makro, bukan fungsi biasa, dan makro tidak selalu mengikuti aturan
yang sama dengan fungsi.

Kedua, kamu melihat string `"Hello, world!"`. Kita memberikan string ini sebagai
argumen ke `println!`, dan string tersebut dicetak ke layar.

Ketiga, kita mengakhiri baris dengan titik koma (`;`), yang menandakan bahwa
ekspresi ini sudah selesai dan ekspresi berikutnya siap dimulai. Sebagian besar
baris kode Rust diakhiri dengan titik koma.

<!-- Old headings. Do not remove or links may break. -->
<a id="compiling-and-running-are-separate-steps"></a>

### Kompilasi dan Eksekusi

Kamu baru saja menjalankan program yang baru dibuat, jadi mari kita periksa setiap
langkah dalam prosesnya.

Sebelum menjalankan program Rust, kamu harus mengompilasinya menggunakan
kompilator Rust dengan memasukkan perintah `rustc` dan memberikannya nama berkas
sumbermu, seperti ini:

```console
$ rustc main.rs
```

Jika kamu memiliki latar belakang C atau C++, kamu akan menyadari bahwa ini mirip
dengan `gcc` atau `clang`. Setelah berhasil dikompilasi, Rust menghasilkan
sebuah executable biner.

Di Linux, macOS, dan PowerShell di Windows, kamu dapat melihat executable tersebut
dengan memasukkan perintah `ls` di shell-mu:

```console
$ ls
main  main.rs
```

Di Linux dan macOS, kamu akan melihat dua berkas. Dengan PowerShell di Windows,
kamu akan melihat tiga berkas yang sama seperti jika menggunakan CMD. Dengan CMD
di Windows, kamu akan memasukkan perintah berikut:

```cmd
> dir /B %= the /B option says to only show the file names =%
main.exe
main.pdb
main.rs
```

Ini menampilkan berkas kode sumber dengan ekstensi *.rs*, berkas executable
(*main.exe* di Windows, tetapi *main* di semua platform lain), dan, saat
menggunakan Windows, berkas yang berisi informasi debugging dengan ekstensi
*.pdb*. Dari sini, kamu menjalankan berkas *main* atau *main.exe*, seperti ini:

```console
$ ./main # atau .\main di Windows
```

Jika *main.rs* adalah program “Hello, world!” milikmu, baris ini akan mencetak
`Hello, world!` ke terminal-mu.

Jika kamu lebih familiar dengan bahasa dinamis, seperti Ruby, Python, atau
JavaScript, kamu mungkin belum terbiasa mengompilasi dan menjalankan program
sebagai dua langkah yang terpisah. Rust adalah bahasa *ahead-of-time compiled*,
yang berarti kamu dapat mengompilasi program dan memberikan executable-nya kepada
orang lain, dan mereka dapat menjalankannya bahkan tanpa memasang Rust. Jika kamu
memberikan berkas *.rb*, *.py*, atau *.js* kepada seseorang, mereka perlu memasang
implementasi Ruby, Python, atau JavaScript (masing-masing) terlebih dahulu. Tetapi
di bahasa-bahasa tersebut, kamu hanya memerlukan satu perintah untuk mengompilasi
dan menjalankan programmu. Setiap hal dalam desain bahasa adalah pertukaran
(*trade-off*).

Mengompilasi dengan `rustc` saja sudah cukup untuk program sederhana, tetapi
seiring proyekmu berkembang, kamu akan ingin mengelola semua opsi dan membuat
kodemu mudah dibagikan. Selanjutnya, kita akan memperkenalkanmu pada alat Cargo,
yang akan membantumu menulis program Rust untuk dunia nyata.

[troubleshooting]: ch01-01-installation.html#troubleshooting
[devtools]: appendix-04-useful-development-tools.html
[ch20-macros]: ch20-05-macros.html
