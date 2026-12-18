## Lampiran B: Operator dan Simbol

Lampiran ini berisi glosarium sintaks Rust, termasuk operator dan simbol lain yang muncul sendiri atau dalam konteks path, generic, batasan trait (*trait bound*), makro, atribut, komentar, tuple, dan tanda kurung.

### Operator

Tabel B-1 berisi operator-operator dalam Rust, contoh bagaimana operator tersebut muncul dalam konteks, penjelasan singkat, dan apakah operator tersebut dapat di-*overload*. Jika sebuah operator dapat di-*overload*, trait yang relevan untuk meng-*overload* operator tersebut dicantumkan.

<span class="caption">Tabel B-1: Operator</span>

| Operator                  | Contoh                                                  | Penjelasan                                                            | Dapat di-*overload*?  |
| ------------------------- | ------------------------------------------------------- | --------------------------------------------------------------------- | -------------- |
| `!`                       | `ident!(...)`, `ident!{...}`, `ident![...]`             | Ekspansi makro                                                        |                |
| `!`                       | `!expr`                                                 | Komplemen bitwise atau logika                                         | `Not`          |
| `!=`                      | `expr != expr`                                          | Perbandingan tidak sama dengan                                        | `PartialEq`    |
| `%`                       | `expr % expr`                                           | Sisa pembagian aritmetika                                             | `Rem`          |
| `%=`                      | `var %= expr`                                           | Sisa pembagian aritmetika dan penugasan                               | `RemAssign`    |
| `&`                       | `&expr`, `&mut expr`                                    | Peminjaman (*borrow*)                                                 |                |
| `&`                       | `&type`, `&mut type`, `&'a type`, `&'a mut type`        | Tipe pointer yang dipinjam                                            |                |
| `&`                       | `expr & expr`                                           | AND bitwise                                                           | `BitAnd`       |
| `&=`                      | `var &= expr`                                           | AND bitwise dan penugasan                                             | `BitAndAssign` |
| `&&`                      | `expr && expr`                                          | AND logika dengan short-circuit                                       |                |
| `*`                       | `expr * expr`                                           | Perkalian aritmetika                                                  | `Mul`          |
| `*=`                      | `var *= expr`                                           | Perkalian aritmetika dan penugasan                                    | `MulAssign`    |
| `*`                       | `*expr`                                                 | Dereferensi                                                           | `Deref`        |
| `*`                       | `*const type`, `*mut type`                              | Pointer mentah                                                        |                |
| `+`                       | `trait + trait`, `'a + trait`                           | Batasan tipe majemuk                                                  |                |
| `+`                       | `expr + expr`                                           | Penjumlahan aritmetika                                                | `Add`          |
| `+=`                      | `var += expr`                                           | Penjumlahan aritmetika dan penugasan                                  | `AddAssign`    |
| `,`                       | `expr, expr`                                            | Pemisah argumen dan elemen                                            |                |
| `-`                       | `- expr`                                                | Negasi aritmetika                                                     | `Neg`          |
| `-`                       | `expr - expr`                                           | Pengurangan aritmetika                                                | `Sub`          |
| `-=`                      | `var -= expr`                                           | Pengurangan aritmetika dan penugasan                                  | `SubAssign`    |
| `->`                      | `fn(...) -> type`, <code>&vert;...&vert; -> type</code> | Tipe kembalian fungsi dan closure                                     |                |
| `.`                       | `expr.ident`                                            | Akses field                                                           |                |
| `.`                       | `expr.ident(expr, ...)`                                 | Pemanggilan method                                                    |                |
| `.`                       | `expr.0`, `expr.1`, dan seterusnya                      | Pengindeksan tuple                                                    |                |
| `..`                      | `..`, `expr..`, `..expr`, `expr..expr`                  | Literal rentang yang eksklusif di sisi kanan                          | `PartialOrd`   |
| `..=`                     | `..=expr`, `expr..=expr`                                | Literal rentang yang inklusif di sisi kanan                           | `PartialOrd`   |
| `..`                      | `..expr`                                                | Sintaks pembaruan literal struct                                      |                |
| `..`                      | `variant(x, ..)`, `struct_type { x, .. }`               | Pengikatan pola “dan sisanya”                                         |                |
| `...`                     | `expr...expr`                                           | (Sudah usang, gunakan `..=` sebagai gantinya) Dalam pola: pola rentang inklusif |                |
| `/`                       | `expr / expr`                                           | Pembagian aritmetika                                                  | `Div`          |
| `/=`                      | `var /= expr`                                           | Pembagian aritmetika dan penugasan                                    | `DivAssign`    |
| `:`                       | `pat: type`, `ident: type`                              | Batasan                                                               |                |
| `:`                       | `ident: expr`                                           | Inisialisasi field struct                                             |                |
| `:`                       | `'a: loop {...}`                                        | Label loop                                                            |                |
| `;`                       | `expr;`                                                 | Pengakhir pernyataan dan item                                         |                |
| `;`                       | `[...; len]`                                            | Bagian dari sintaks array berukuran tetap                             |                |
| `<<`                      | `expr << expr`                                          | Geser kiri                                                            | `Shl`          |
| `<<=`                     | `var <<= expr`                                          | Geser kiri dan penugasan                                              | `ShlAssign`    |
| `<`                       | `expr < expr`                                           | Perbandingan kurang dari                                              | `PartialOrd`   |
| `<=`                      | `expr <= expr`                                          | Perbandingan kurang dari atau sama dengan                             | `PartialOrd`   |
| `=`                       | `var = expr`, `ident = type`                            | Penugasan/kesetaraan                                                  |                |
| `==`                      | `expr == expr`                                          | Perbandingan kesetaraan                                               | `PartialEq`    |
| `=>`                      | `pat => expr`                                           | Bagian dari sintaks cabang match                                      |                |
| `>`                       | `expr > expr`                                           | Perbandingan lebih dari                                               | `PartialOrd`   |
| `>=`                      | `expr >= expr`                                          | Perbandingan lebih dari atau sama dengan                              | `PartialOrd`   |
| `>>`                      | `expr >> expr`                                          | Geser kanan                                                           | `Shr`          |
| `>>=`                     | `var >>= expr`                                          | Geser kanan dan penugasan                                             | `ShrAssign`    |
| `@`                       | `ident @ pat`                                           | Pengikatan pola                                                       |                |
| `^`                       | `expr ^ expr`                                           | XOR bitwise (OR eksklusif)                                            | `BitXor`       |
| `^=`                      | `var ^= expr`                                           | XOR bitwise dan penugasan                                             | `BitXorAssign` |
| <code>&vert;</code>       | <code>pat &vert; pat</code>                             | Alternatif pola                                                       |                |
| <code>&vert;</code>       | <code>expr &vert; expr</code>                           | OR bitwise                                                            | `BitOr`        |
| <code>&vert;=</code>      | <code>var &vert;= expr</code>                           | OR bitwise dan penugasan                                              | `BitOrAssign`  |
| <code>&vert;&vert;</code> | <code>expr &vert;&vert; expr</code>                     | OR logika dengan short-circuit                                        |                |
| `?`                       | `expr?`                                                 | Propagasi error                                                       |                |

### Simbol Selain Operator

Tabel-tabel berikut berisi semua simbol yang tidak berfungsi sebagai operator; yaitu, simbol-simbol tersebut tidak berperilaku seperti pemanggilan fungsi atau method.

Tabel B-2 menunjukkan simbol-simbol yang muncul sendiri dan valid di berbagai lokasi.

<span class="caption">Tabel B-2: Sintaks Mandiri</span>

| Simbol                                                                 | Penjelasan                                                             |
| ---------------------------------------------------------------------- | ---------------------------------------------------------------------- |
| `'ident`                                                               | Lifetime yang diberi nama atau label loop                              |
| Digit yang langsung diikuti `u8`, `i32`, `f64`, `usize`, dan seterusnya | Literal numerik dengan tipe tertentu                                   |
| `"..."`                                                                | Literal string                                                         |
| `r"..."`, `r#"..."#`, `r##"..."##`, dan seterusnya                     | Literal string mentah; karakter escape tidak diproses                  |
| `b"..."`                                                               | Literal string byte; membentuk array byte alih-alih string              |
| `br"..."`, `br#"..."#`, `br##"..."##`, dan seterusnya                  | Literal string byte mentah; kombinasi literal string mentah dan byte   |
| `'...'`                                                                | Literal karakter                                                       |
| `b'...'`                                                               | Literal byte ASCII                                                     |
| <code>&vert;...&vert; expr</code>                                      | Closure                                                                |
| `!`                                                                    | Tipe bawah yang selalu kosong untuk fungsi yang tidak pernah kembali   |
| `_`                                                                    | Pengikatan pola “diabaikan”; juga digunakan untuk membuat literal integer mudah dibaca |

Tabel B-3 menunjukkan simbol-simbol yang muncul dalam konteks path melalui hierarki modul menuju sebuah item.

<span class="caption">Tabel B-3: Sintaks Terkait Path</span>

| Simbol                                  | Penjelasan                                                                                                   |
| --------------------------------------- | -------------------------------------------------------------------------------------------------------------|
| `ident::ident`                          | Path namespace                                                                                               |
| `::path`                                | Path relatif terhadap akar crate (yaitu, path absolut yang dinyatakan secara eksplisit)                      |
| `self::path`                            | Path relatif terhadap modul saat ini (yaitu, path relatif yang dinyatakan secara eksplisit)                  |
| `super::path`                           | Path relatif terhadap induk dari modul saat ini                                                              |
| `type::ident`, `<type as trait>::ident` | Konstanta, fungsi, dan tipe terkait (*associated*)                                                           |
| `<type>::...`                           | Item terkait untuk sebuah tipe yang tidak dapat langsung disebutkan namanya (misalnya, `<&T>::...`, `<[T]>::...`, dan seterusnya) |
| `trait::method(...)`                    | Menghilangkan ambiguitas pemanggilan method dengan menyebut trait yang mendefinisikannya                     |
| `type::method(...)`                     | Menghilangkan ambiguitas pemanggilan method dengan menyebut tipe tempat method itu didefinisikan             |
| `<type as trait>::method(...)`          | Menghilangkan ambiguitas pemanggilan method dengan menyebut trait dan tipe                                   |

Tabel B-4 menunjukkan simbol-simbol yang muncul dalam konteks penggunaan parameter tipe generic.

<span class="caption">Tabel B-4: Generic</span>

| Simbol                         | Penjelasan                                                                                                                                          |
| ------------------------------ | --------------------------------------------------------------------------------------------------------------------------------------------------- |
| `path<...>`                    | Menentukan parameter untuk tipe generic dalam sebuah tipe (misalnya, `Vec<u8>`)                                                                     |
| `path::<...>`, `method::<...>` | Menentukan parameter untuk tipe generic, fungsi, atau method dalam sebuah ekspresi; sering disebut _turbofish_ (misalnya, `"42".parse::<i32>()`)     |
| `fn ident<...> ...`            | Mendefinisikan fungsi generic                                                                                                                       |
| `struct ident<...> ...`        | Mendefinisikan struktur generic                                                                                                                     |
| `enum ident<...> ...`          | Mendefinisikan enumerasi generic                                                                                                                    |
| `impl<...> ...`                | Mendefinisikan implementasi generic                                                                                                                 |
| `for<...> type`                | Batasan lifetime higher-ranked                                                                                                                      |
| `type<ident=type>`             | Tipe generic di mana satu atau lebih tipe terkait memiliki penugasan tertentu (misalnya, `Iterator<Item=T>`)                                       |

Tabel B-5 menunjukkan simbol-simbol yang muncul dalam konteks membatasi parameter tipe generic dengan batasan trait.

<span class="caption">Tabel B-5: Batasan Trait</span>

| Simbol                        | Penjelasan                                                                                                                                 |
| ----------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------ |
| `T: U`                        | Parameter generic `T` dibatasi pada tipe yang mengimplementasikan `U`                                                                      |
| `T: 'a`                       | Tipe generic `T` harus hidup lebih lama daripada lifetime `'a` (artinya tipe tersebut tidak boleh secara transitif memuat referensi apa pun dengan lifetime yang lebih pendek dari `'a`) |
| `T: 'static`                  | Tipe generic `T` tidak memuat referensi pinjaman apa pun selain yang bersifat `'static`                                                    |
| `'b: 'a`                      | Lifetime generic `'b` harus hidup lebih lama daripada lifetime `'a`                                                                        |
| `T: ?Sized`                   | Mengizinkan parameter tipe generic menjadi tipe berukuran dinamis                                                                          |
| `'a + trait`, `trait + trait` | Batasan tipe majemuk                                                                                                                       |

Tabel B-6 menunjukkan simbol-simbol yang muncul dalam konteks memanggil atau mendefinisikan makro serta menentukan atribut pada sebuah item.

<span class="caption">Tabel B-6: Makro dan Atribut</span>

| Simbol                                      | Penjelasan         |
| ------------------------------------------- | ------------------ |
| `#[meta]`                                   | Atribut luar       |
| `#![meta]`                                  | Atribut dalam      |
| `$ident`                                    | Substitusi makro   |
| `$ident:kind`                               | Metavariabel makro |
| `$(...)...`                                 | Pengulangan makro  |
| `ident!(...)`, `ident!{...}`, `ident![...]` | Pemanggilan makro  |

Tabel B-7 menunjukkan simbol-simbol yang membuat komentar.

<span class="caption">Tabel B-7: Komentar</span>

| Simbol     | Penjelasan                   |
| ---------- | ---------------------------- |
| `//`       | Komentar baris               |
| `//!`      | Komentar dokumentasi baris dalam |
| `///`      | Komentar dokumentasi baris luar  |
| `/*...*/`  | Komentar blok                |
| `/*!...*/` | Komentar dokumentasi blok dalam |
| `/**...*/` | Komentar dokumentasi blok luar  |

Tabel B-8 menunjukkan konteks di mana tanda kurung digunakan.

<span class="caption">Tabel B-8: Tanda Kurung</span>

| Simbol                   | Penjelasan                                                                                  |
| ------------------------ | ------------------------------------------------------------------------------------------- |
| `()`                     | Tuple kosong (disebut juga unit), baik sebagai literal maupun tipe                          |
| `(expr)`                 | Ekspresi dalam tanda kurung                                                                 |
| `(expr,)`                | Ekspresi tuple dengan satu elemen                                                           |
| `(type,)`                | Tipe tuple dengan satu elemen                                                               |
| `(expr, ...)`            | Ekspresi tuple                                                                              |
| `(type, ...)`            | Tipe tuple                                                                                  |
| `expr(expr, ...)`        | Ekspresi pemanggilan fungsi; juga digunakan untuk menginisialisasi `struct` tuple dan varian `enum` tuple |

Tabel B-9 menunjukkan konteks di mana kurung kurawal digunakan.

<span class="caption">Tabel B-9: Kurung Kurawal</span>

| Konteks      | Penjelasan       |
| ------------ | ---------------- |
| `{...}`      | Ekspresi blok    |
| `Type {...}` | Literal struct   |

Tabel B-10 menunjukkan konteks di mana kurung siku digunakan.

<span class="caption">Tabel B-10: Kurung Siku</span>

| Konteks                                            | Penjelasan                                                                                                                    |
| -------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------- |
| `[...]`                                            | Literal array                                                                                                                 |
| `[expr; len]`                                      | Literal array yang berisi `len` salinan dari `expr`                                                                           |
| `[type; len]`                                      | Tipe array yang berisi `len` instance dari `type`                                                                             |
| `expr[expr]`                                       | Pengindeksan koleksi; dapat di-*overload* (`Index`, `IndexMut`)                                                               |
| `expr[..]`, `expr[a..]`, `expr[..b]`, `expr[a..b]` | Pengindeksan koleksi yang berpura-pura sebagai pemotongan koleksi (slicing), menggunakan `Range`, `RangeFrom`, `RangeTo`, atau `RangeFull` sebagai “indeks” |
