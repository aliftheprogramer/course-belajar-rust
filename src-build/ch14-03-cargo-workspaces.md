## Workspace Cargo

Di Bab 12, kita membangun sebuah package yang berisi crate binary dan crate library. Seiring berkembangnya proyek, kamu mungkin mendapati bahwa crate library terus membesar dan kamu ingin memecah package tersebut lebih jauh menjadi beberapa crate library. Cargo menawarkan fitur bernama *workspace* yang dapat membantu mengelola beberapa package terkait yang dikembangkan secara bersamaan.

### Membuat Workspace

*Workspace* adalah sekumpulan package yang berbagi *Cargo.lock* dan direktori output yang sama. Mari kita buat proyek menggunakan workspace. Kita akan menggunakan kode yang sederhana agar bisa berfokus pada struktur workspace. Ada beberapa cara untuk menyusun workspace, jadi kita hanya akan menunjukkan salah satu cara yang umum. Kita akan membuat workspace yang berisi satu binary dan dua library. Binary, yang menyediakan fungsionalitas utama, akan bergantung pada kedua library tersebut. Satu library akan menyediakan fungsi `add_one` dan library lainnya menyediakan fungsi `add_two`. Ketiga crate ini akan menjadi bagian dari workspace yang sama. Kita mulai dengan membuat direktori baru untuk workspace:

```console
$ mkdir add
$ cd add
```

Selanjutnya, di dalam direktori _add_, kita membuat file _Cargo.toml_ yang akan mengonfigurasi seluruh workspace. File ini tidak akan memiliki bagian `[package]`. Sebagai gantinya, file ini akan dimulai dengan bagian `[workspace]` yang memungkinkan kita menambahkan anggota ke workspace. Kita juga memastikan menggunakan versi terbaru dan terbaik dari algoritma resolver Cargo di workspace kita dengan mengatur nilai `resolver` menjadi `"3"`:

<span class="filename">Nama file: Cargo.toml</span>

```toml
{{#include ../listings/ch14-more-about-cargo/no-listing-01-workspace/add/Cargo.toml}}
```

Selanjutnya, kita akan membuat crate binary `adder` dengan menjalankan `cargo new` di dalam direktori _add_:

<!-- manual-regeneration
cd listings/ch14-more-about-cargo/output-only-01-adder-crate/add
remove `members = ["adder"]` from Cargo.toml
rm -rf adder
cargo new adder
copy output below
-->

```console
$ cargo new adder
     Created binary (application) `adder` package
      Adding `adder` as member of workspace at `file:///projects/add`
```

Menjalankan `cargo new` di dalam workspace juga secara otomatis menambahkan package yang baru dibuat ke kunci `members` dalam definisi `[workspace]` di _Cargo.toml_ workspace, seperti ini:

```toml
{{#include ../listings/ch14-more-about-cargo/output-only-01-adder-crate/add/Cargo.toml}}
```

Sampai di sini, kita bisa membangun workspace dengan menjalankan `cargo build`. File-file di direktori _add_ kamu seharusnya terlihat seperti ini:

```text
├── Cargo.lock
├── Cargo.toml
├── adder
│   ├── Cargo.toml
│   └── src
│       └── main.rs
└── target
```

Workspace memiliki satu direktori _target_ di level paling atas tempat artefak hasil kompilasi akan ditempatkan; package `adder` tidak memiliki direktori _target_ sendiri. Bahkan jika kita menjalankan `cargo build` dari dalam direktori _adder_, artefak hasil kompilasi tetap akan berakhir di _add/target_, bukan di _add/adder/target_. Cargo menyusun direktori _target_ di workspace seperti ini karena crate-crate di dalam workspace memang dimaksudkan untuk saling bergantung. Jika setiap crate memiliki direktori _target_ sendiri, setiap crate harus mengompilasi ulang semua crate lain di workspace agar artefaknya dapat ditempatkan di direktori _target_ miliknya. Dengan berbagi satu direktori _target_, crate-crate tersebut dapat menghindari pembangunan ulang yang tidak perlu.

### Membuat Package Kedua dalam Workspace

Selanjutnya, mari kita buat package anggota lain di dalam workspace dan beri nama `add_one`. Buat crate library baru bernama `add_one`:

<!-- manual-regeneration
cd listings/ch14-more-about-cargo/output-only-02-add-one/add
remove `"add_one"` from `members` list in Cargo.toml
rm -rf add_one
cargo new add_one --lib
copy output below
-->

```console
$ cargo new add_one --lib
     Created library `add_one` package
      Adding `add_one` as member of workspace at `file:///projects/add`
```

*Cargo.toml* di level paling atas sekarang akan menyertakan path *add_one* dalam daftar `members`:

<span class="filename">Nama file: Cargo.toml</span>

```toml
{{#include ../listings/ch14-more-about-cargo/no-listing-02-workspace-with-two-crates/add/Cargo.toml}}
```

Direktori _add_ kamu sekarang seharusnya memiliki direktori dan file berikut:

```text
├── Cargo.lock
├── Cargo.toml
├── add_one
│   ├── Cargo.toml
│   └── src
│       └── lib.rs
├── adder
│   ├── Cargo.toml
│   └── src
│       └── main.rs
└── target
```

Di file _add_one/src/lib.rs_, mari kita tambahkan fungsi `add_one`:

<span class="filename">Nama file: add_one/src/lib.rs</span>

```rust,noplayground
{{#rustdoc_include ../listings/ch14-more-about-cargo/no-listing-02-workspace-with-two-crates/add/add_one/src/lib.rs}}
```

Sekarang kita bisa membuat package `adder` dengan binary-nya bergantung pada package `add_one` yang berisi library kita. Pertama, kita perlu menambahkan dependency path pada `add_one` ke _adder/Cargo.toml_.

<span class="filename">Nama file: adder/Cargo.toml</span>

```toml
{{#include ../listings/ch14-more-about-cargo/no-listing-02-workspace-with-two-crates/add/adder/Cargo.toml:6:7}}
```

Cargo tidak berasumsi bahwa crate di dalam workspace akan saling bergantung, jadi kita perlu eksplisit tentang hubungan dependency-nya.

Selanjutnya, mari gunakan fungsi `add_one` (dari crate `add_one`) di dalam crate `adder`. Buka file _adder/src/main.rs_ dan ubah fungsi `main` agar memanggil fungsi `add_one`, seperti pada Kode 14-7.

<figure class="listing" id="listing-14-7">
<span class="file-name">Nama file: adder/src/main.rs</span>


```rust,ignore
{{#rustdoc_include ../listings/ch14-more-about-cargo/listing-14-07/add/adder/src/main.rs}}
```


<figcaption>Kode 14-7: Menggunakan crate library <code>add_one</code> dari crate <code>adder</code></figcaption>
</figure>

Mari bangun workspace dengan menjalankan `cargo build` di direktori _add_ level paling atas!

<!-- manual-regeneration
cd listings/ch14-more-about-cargo/listing-14-07/add
cargo build
copy output below; the output updating script doesn't handle subdirectories in paths properly
-->

```console
$ cargo build
   Compiling add_one v0.1.0 (file:///projects/add/add_one)
   Compiling adder v0.1.0 (file:///projects/add/adder)
    Finished `dev` profile [unoptimized + debuginfo] target(s) in 0.22s
```

Untuk menjalankan crate binary dari direktori _add_, kita bisa menentukan package mana di dalam workspace yang ingin dijalankan dengan menggunakan argumen `-p` dan nama package bersama `cargo run`:

<!-- manual-regeneration
cd listings/ch14-more-about-cargo/listing-14-07/add
cargo run -p adder
copy output below; the output updating script doesn't handle subdirectories in paths properly
-->

```console
$ cargo run -p adder
    Finished `dev` profile [unoptimized + debuginfo] target(s) in 0.00s
     Running `target/debug/adder`
Hello, world! 10 plus one is 11!
```

Perintah ini menjalankan kode di _adder/src/main.rs_, yang bergantung pada crate `add_one`.

<!-- Old headings. Do not remove or links may break. -->

<a id="depending-on-an-external-package-in-a-workspace"></a>

### Bergantung pada Package Eksternal

Perhatikan bahwa workspace hanya memiliki satu file *Cargo.lock* di level paling atas, alih-alih memiliki *Cargo.lock* di direktori setiap crate. Ini memastikan bahwa semua crate menggunakan versi yang sama untuk semua dependency. Jika kita menambahkan package `rand` ke file _adder/Cargo.toml_ dan _add_one/Cargo.toml_, Cargo akan menyelesaikan keduanya menjadi satu versi `rand` dan mencatatnya di satu *Cargo.lock*. Membuat semua crate di workspace menggunakan dependency yang sama berarti crate-crate tersebut akan selalu kompatibel satu sama lain. Mari tambahkan crate `rand` ke bagian `[dependencies]` di file _add_one/Cargo.toml_ agar kita dapat menggunakan crate `rand` di dalam crate `add_one`:

<!-- When updating the version of `rand` used, also update the version of
`rand` used in these files so they all match:

* ch01-01-installation.md
* ch02-00-guessing-game-tutorial.md
* ch07-04-bringing-paths-into-scope-with-the-use-keyword.md
-->

<span class="filename">Nama file: add_one/Cargo.toml</span>

```toml
{{#include ../listings/ch14-more-about-cargo/no-listing-03-workspace-with-external-dependency/add/add_one/Cargo.toml:6:7}}
```

Sekarang kita bisa menambahkan `use rand;` ke file _add_one/src/lib.rs_, dan membangun seluruh workspace dengan menjalankan `cargo build` di direktori _add_ akan membawa serta mengompilasi crate `rand`. Kita akan mendapatkan satu peringatan karena kita tidak merujuk ke `rand` yang sudah kita bawa ke dalam scope:

<!-- manual-regeneration
cd listings/ch14-more-about-cargo/no-listing-03-workspace-with-external-dependency/add
cargo build
copy output below; the output updating script doesn't handle subdirectories in paths properly
-->

```console
$ cargo build
    Updating crates.io index
  Downloaded rand v0.10.1
   --snip--
   Compiling rand v0.10.1
   Compiling add_one v0.1.0 (file:///projects/add/add_one)
warning: unused import: `rand`
 --> add_one/src/lib.rs:1:5
  |
1 | use rand;
  |     ^^^^
  |
  = note: `#[warn(unused_imports)]` (part of `#[warn(unused)]`) on by default

warning: `add_one` (lib) generated 1 warning (run `cargo fix --lib -p add_one` to apply 1 suggestion)
   Compiling adder v0.1.0 (file:///projects/add/adder)
    Finished `dev` profile [unoptimized + debuginfo] target(s) in 0.95s
```

*Cargo.lock* di level paling atas sekarang berisi informasi tentang dependency `add_one` terhadap `rand`. Namun, meskipun `rand` digunakan di suatu tempat di dalam workspace, kita tidak bisa menggunakannya di crate lain di dalam workspace kecuali kita juga menambahkan `rand` ke file _Cargo.toml_ mereka. Misalnya, jika kita menambahkan `use rand;` ke file _adder/src/main.rs_ untuk package `adder`, kita akan mendapatkan error:

<!-- manual-regeneration
cd listings/ch14-more-about-cargo/output-only-03-use-rand/add
cargo build
copy output below; the output updating script doesn't handle subdirectories in paths properly
-->

```console
$ cargo build
  --snip--
   Compiling adder v0.1.0 (file:///projects/add/adder)
error[E0432]: unresolved import `rand`
 --> adder/src/main.rs:2:5
  |
2 | use rand;
  |     ^^^^ no external crate `rand`
```

Untuk memperbaikinya, sunting file _Cargo.toml_ milik package `adder` dan nyatakan bahwa `rand` juga merupakan dependency untuknya. Membangun package `adder` akan menambahkan `rand` ke daftar dependency untuk `adder` di *Cargo.lock*, tetapi tidak ada salinan tambahan dari `rand` yang akan diunduh. Cargo akan memastikan bahwa setiap crate di setiap package dalam workspace yang menggunakan package `rand` akan memakai versi yang sama selama mereka menentukan versi `rand` yang kompatibel, sehingga menghemat ruang dan memastikan crate-crate di dalam workspace tetap kompatibel satu sama lain.

Jika crate di dalam workspace menentukan versi yang tidak kompatibel dari dependency yang sama, Cargo akan menyelesaikan masing-masing versi tersebut, tetapi tetap akan berusaha menyelesaikan sesedikit mungkin versi.

### Menambahkan Tes ke Workspace

Sebagai peningkatan berikutnya, mari tambahkan tes untuk fungsi `add_one::add_one` di dalam crate `add_one`:

<span class="filename">Nama file: add_one/src/lib.rs</span>

```rust,noplayground
{{#rustdoc_include ../listings/ch14-more-about-cargo/no-listing-04-workspace-with-tests/add/add_one/src/lib.rs}}
```

Sekarang jalankan `cargo test` di direktori _add_ level paling atas. Menjalankan `cargo test` di workspace yang disusun seperti ini akan menjalankan tes untuk semua crate di dalam workspace:

<!-- manual-regeneration
cd listings/ch14-more-about-cargo/no-listing-04-workspace-with-tests/add
cargo test
copy output below; the output updating script doesn't handle subdirectories in
paths properly
-->

```console
$ cargo test
   Compiling add_one v0.1.0 (file:///projects/add/add_one)
   Compiling adder v0.1.0 (file:///projects/add/adder)
    Finished `test` profile [unoptimized + debuginfo] target(s) in 0.20s
     Running unittests src/lib.rs (target/debug/deps/add_one-93c49ee75dc46543)

running 1 test
test tests::it_works ... ok

test result: ok. 1 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s

     Running unittests src/main.rs (target/debug/deps/adder-3a47283c568d2b6a)

running 0 tests

test result: ok. 0 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s

   Doc-tests add_one

running 0 tests

test result: ok. 0 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s
```

Bagian pertama dari output menunjukkan bahwa tes `it_works` di crate `add_one` berhasil. Bagian berikutnya menunjukkan bahwa tidak ditemukan tes sama sekali di crate `adder`, dan bagian terakhir menunjukkan bahwa tidak ditemukan doc test di crate `add_one`.

Kita juga bisa menjalankan tes untuk satu crate tertentu di dalam workspace dari direktori level paling atas dengan menggunakan flag `-p` dan menyebutkan nama crate yang ingin diuji:

<!-- manual-regeneration
cd listings/ch14-more-about-cargo/no-listing-04-workspace-with-tests/add
cargo test -p add_one
copy output below; the output updating script doesn't handle subdirectories in paths properly
-->

```console
$ cargo test -p add_one
    Finished `test` profile [unoptimized + debuginfo] target(s) in 0.00s
     Running unittests src/lib.rs (target/debug/deps/add_one-93c49ee75dc46543)

running 1 test
test tests::it_works ... ok

test result: ok. 1 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s

   Doc-tests add_one

running 0 tests

test result: ok. 0 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s
```

Output ini menunjukkan bahwa `cargo test` hanya menjalankan tes untuk crate `add_one` dan tidak menjalankan tes crate `adder`.

Jika kamu mempublikasikan crate di dalam workspace ke [crates.io](https://crates.io/)<!-- ignore -->, setiap crate di dalam workspace perlu dipublikasikan secara terpisah. Seperti `cargo test`, kita bisa mempublikasikan crate tertentu di dalam workspace dengan menggunakan flag `-p` dan menyebutkan nama crate yang ingin dipublikasikan.

Sebagai latihan tambahan, tambahkan crate `add_two` ke workspace ini dengan cara yang mirip seperti crate `add_one`!

Ketika proyekmu berkembang, pertimbangkan untuk menggunakan workspace: workspace memungkinkanmu bekerja dengan komponen yang lebih kecil dan lebih mudah dipahami dibanding satu tumpukan kode yang besar. Selain itu, menyimpan crate-crate dalam satu workspace dapat mempermudah koordinasi antarcrate jika crate tersebut sering diubah pada waktu yang bersamaan.
