## Lampiran A: Kata Kunci

Daftar berikut berisi kata kunci yang dicadangkan untuk digunakan saat ini atau di masa depan oleh bahasa Rust. Karena itu, kata kunci tidak dapat digunakan sebagai identifier (kecuali sebagai raw identifier, seperti yang kita bahas di bagian [“Raw Identifiers”][raw-identifiers]<!-- ignore -->). _Identifier_ adalah nama dari fungsi, variabel, parameter, field struct, modul, crate, konstanta, makro, nilai static, atribut, tipe, trait, atau lifetime.

[raw-identifiers]: #raw-identifiers

### Kata Kunci yang Saat Ini Digunakan

Berikut adalah daftar kata kunci yang saat ini digunakan, beserta fungsinya.

- **`as`**: Melakukan casting primitif, membedakan trait tertentu yang memuat sebuah item, atau mengganti nama item dalam pernyataan `use`.
- **`async`**: Mengembalikan `Future` alih-alih memblokir thread saat ini.
- **`await`**: Menangguhkan eksekusi hingga hasil dari sebuah `Future` siap.
- **`break`**: Keluar dari loop seketika.
- **`const`**: Mendefinisikan item konstanta atau pointer mentah konstan.
- **`continue`**: Melanjutkan ke iterasi loop berikutnya.
- **`crate`**: Dalam path modul, merujuk ke akar crate.
- **`dyn`**: Dynamic dispatch ke sebuah trait object.
- **`else`**: Alternatif untuk konstruksi kontrol alur `if` dan `if let`.
- **`enum`**: Mendefinisikan sebuah enumerasi.
- **`extern`**: Menautkan fungsi atau variabel eksternal.
- **`false`**: Literal boolean false.
- **`fn`**: Mendefinisikan sebuah fungsi atau tipe pointer fungsi.
- **`for`**: Melakukan loop atas item dari sebuah iterator, mengimplementasikan trait, atau menentukan lifetime higher-ranked.
- **`if`**: Bercabang berdasarkan hasil sebuah ekspresi kondisional.
- **`impl`**: Mengimplementasikan fungsionalitas inheren atau trait.
- **`in`**: Bagian dari sintaks loop `for`.
- **`let`**: Mengikat sebuah variabel.
- **`loop`**: Melakukan loop tanpa kondisi.
- **`match`**: Mencocokkan sebuah nilai dengan pola.
- **`mod`**: Mendefinisikan sebuah modul.
- **`move`**: Membuat closure mengambil kepemilikan (*ownership*) atas semua capture-nya.
- **`mut`**: Menandai mutabilitas pada referensi, pointer mentah, atau binding pola.
- **`pub`**: Menandai visibilitas publik pada field struct, blok `impl`, atau modul.
- **`ref`**: Mengikat dengan referensi.
- **`return`**: Mengembalikan nilai dari fungsi.
- **`Self`**: Alias tipe untuk tipe yang sedang kita definisikan atau implementasikan.
- **`self`**: Subjek method atau modul saat ini.
- **`static`**: Variabel global atau lifetime yang berlangsung selama seluruh eksekusi program.
- **`struct`**: Mendefinisikan sebuah struktur.
- **`super`**: Modul induk dari modul saat ini.
- **`trait`**: Mendefinisikan sebuah trait.
- **`true`**: Literal boolean true.
- **`type`**: Mendefinisikan alias tipe atau tipe terkait (*associated type*).
- **`union`**: Mendefinisikan sebuah [union][union]<!-- ignore -->; ini hanya menjadi kata kunci ketika digunakan dalam deklarasi union.
- **`unsafe`**: Menandai kode, fungsi, trait, atau implementasi *unsafe*.
- **`use`**: Membawa simbol ke dalam scope.
- **`where`**: Menandai klausa yang membatasi sebuah tipe.
- **`while`**: Melakukan loop secara kondisional berdasarkan hasil sebuah ekspresi.

[union]: ../reference/items/unions.html

### Kata Kunci yang Dicadangkan untuk Penggunaan Mendatang

Kata kunci berikut belum memiliki fungsi apa pun, tetapi dicadangkan oleh Rust untuk kemungkinan penggunaan di masa depan:

- `abstract`
- `become`
- `box`
- `do`
- `final`
- `gen`
- `macro`
- `override`
- `priv`
- `try`
- `typeof`
- `unsized`
- `virtual`
- `yield`

### Raw Identifiers

_Raw identifiers_ adalah sintaks yang memungkinkanmu menggunakan kata kunci di tempat yang biasanya tidak diizinkan. Kamu menggunakan raw identifier dengan menambahkan awalan `r#` pada sebuah kata kunci.

Misalnya, `match` adalah kata kunci. Jika kamu mencoba mengompilasi fungsi berikut yang menggunakan `match` sebagai namanya:

<span class="filename">Filename: src/main.rs</span>

```rust,ignore,does_not_compile
fn match(needle: &str, haystack: &str) -> bool {
    haystack.contains(needle)
}
```

kamu akan mendapatkan error ini:

```text
error: expected identifier, found keyword `match`
 --> src/main.rs:4:4
  |
4 | fn match(needle: &str, haystack: &str) -> bool {
  |    ^^^^^ expected identifier, found keyword
```

Error tersebut menunjukkan bahwa kamu tidak dapat menggunakan kata kunci `match` sebagai identifier fungsi. Untuk menggunakan `match` sebagai nama fungsi, kamu perlu menggunakan sintaks raw identifier, seperti ini:

<span class="filename">Filename: src/main.rs</span>

```rust
fn r#match(needle: &str, haystack: &str) -> bool {
    haystack.contains(needle)
}

fn main() {
    assert!(r#match("foo", "foobar"));
}
```

Kode ini akan terkompilasi tanpa error apa pun. Perhatikan awalan `r#` pada nama fungsi di definisinya maupun di tempat fungsi tersebut dipanggil di `main`.

Raw identifier memungkinkanmu menggunakan kata apa pun yang kamu pilih sebagai identifier, bahkan jika kata itu kebetulan merupakan kata kunci yang dicadangkan. Ini memberi kita kebebasan lebih dalam memilih nama identifier, serta memungkinkan kita berintegrasi dengan program yang ditulis dalam bahasa lain yang kata-katanya bukan kata kunci. Selain itu, raw identifier memungkinkanmu menggunakan pustaka yang ditulis dengan edisi Rust yang berbeda dari edisi yang dipakai crate-mu. Misalnya, `try` bukan kata kunci di edisi 2015, tetapi merupakan kata kunci di edisi 2018, 2021, dan 2024. Jika kamu bergantung pada pustaka yang ditulis dengan edisi 2015 dan memiliki fungsi `try`, kamu perlu menggunakan sintaks raw identifier, dalam hal ini `r#try`, untuk memanggil fungsi tersebut dari kodemu di edisi yang lebih baru. Lihat [Lampiran E][appendix-e]<!-- ignore --> untuk informasi lebih lanjut tentang edisi.

[appendix-e]: appendix-05-editions.html
