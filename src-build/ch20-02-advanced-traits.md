## Trait Lanjutan

Kita pertama kali membahas *trait* di bagian ["Defining Shared Behavior with
Traits"][traits]<!-- ignore --> di Bab 10, tetapi kita belum membahas detail
yang lebih lanjut. Sekarang setelah kamu mengetahui lebih banyak tentang Rust, kita
bisa masuk ke bagian yang lebih mendalam.

<!-- Old headings. Do not remove or links may break. -->

<a id="specifying-placeholder-types-in-trait-definitions-with-associated-types"></a>
<a id="associated-types"></a>

### Mendefinisikan Trait dengan *Associated Types*

*Associated types* menghubungkan sebuah *placeholder* tipe dengan sebuah trait
sehingga definisi *method* trait dapat menggunakan *placeholder* tipe tersebut
dalam tanda tangannya. Implementor sebuah trait akan menentukan tipe konkret yang
digunakan sebagai pengganti *placeholder* tipe untuk implementasi tertentu. Dengan
cara ini, kita bisa mendefinisikan trait yang menggunakan beberapa tipe tanpa perlu
mengetahui secara pasti tipe-tipe tersebut hingga trait itu diimplementasikan.

Kita sudah menjelaskan sebagian besar fitur lanjutan di bab ini sebagai fitur yang
jarang dibutuhkan. *Associated types* berada di tengah-tengah: Fitur ini lebih
jarang digunakan dibandingkan fitur yang dijelaskan di bagian lain buku ini, tetapi
lebih sering digunakan dibandingkan banyak fitur lain yang dibahas di bab ini.

Salah satu contoh trait dengan *associated type* adalah trait `Iterator` yang
disediakan oleh standar library. *Associated type*-nya bernama `Item` dan
menggantikan tipe dari nilai-nilai yang diiterasi oleh tipe yang mengimplementasikan
trait `Iterator`. Definisi trait `Iterator` ditunjukkan pada Kode 20-13.

<figure class="listing" id="listing-20-13">


```rust,noplayground
{{#rustdoc_include ../listings/ch20-advanced-features/listing-20-13/src/lib.rs}}
```


<figcaption>Kode 20-13: Definisi trait <code>Iterator</code> yang memiliki <em>associated type</em> <code>Item</code></figcaption>
</figure>

Tipe `Item` adalah *placeholder*, dan definisi *method* `next` menunjukkan bahwa ia
akan mengembalikan nilai bertipe `Option<Self::Item>`. Implementor trait `Iterator`
akan menentukan tipe konkret untuk `Item`, dan *method* `next` akan mengembalikan
sebuah `Option` yang berisi nilai dengan tipe konkret tersebut.

*Associated types* mungkin terlihat seperti konsep yang mirip dengan *generic*,
karena keduanya memungkinkan kita mendefinisikan fungsi tanpa menentukan tipe apa
yang bisa ditanganinya. Untuk melihat perbedaan kedua konsep ini, kita akan melihat
implementasi trait `Iterator` pada tipe bernama `Counter` yang menentukan tipe
`Item` sebagai `u32`:

<figure class="listing">
<span class="file-name">Nama file: src/lib.rs</span>


```rust,ignore
{{#rustdoc_include ../listings/ch20-advanced-features/no-listing-22-iterator-on-counter/src/lib.rs:ch19}}
```


</figure>

Sintaksnya ini tampak sebanding dengan sintaks *generic*. Lalu, mengapa tidak
langsung mendefinisikan trait `Iterator` dengan *generic*, seperti yang ditunjukkan
pada Kode 20-14?

<figure class="listing" id="listing-20-14">


```rust,noplayground
{{#rustdoc_include ../listings/ch20-advanced-features/listing-20-14/src/lib.rs}}
```


<figcaption>Kode 20-14: Definisi hipotetis trait <code>Iterator</code> menggunakan <em>generic</em></figcaption>
</figure>

Perbedaannya adalah ketika menggunakan *generic*, seperti pada Kode 20-14, kita
harus menuliskan tipe pada setiap implementasi; karena kita juga bisa
mengimplementasikan `Iterator<String> for Counter` atau tipe lainnya, kita bisa
memiliki banyak implementasi `Iterator` untuk `Counter`. Dengan kata lain, ketika
sebuah trait memiliki parameter *generic*, trait tersebut bisa diimplementasikan
untuk sebuah tipe berkali-kali, dengan mengubah tipe konkret dari parameter *generic*
setiap kali. Ketika kita menggunakan *method* `next` pada `Counter`, kita harus
memberikan anotasi tipe untuk menunjukkan implementasi `Iterator` mana yang ingin
kita gunakan.

Dengan *associated types*, kita tidak perlu menuliskan anotasi tipe, karena kita
tidak bisa mengimplementasikan sebuah trait pada sebuah tipe berkali-kali. Pada
Kode 20-13 dengan definisi yang menggunakan *associated types*, kita hanya bisa
memilih tipe `Item` sekali saja karena hanya boleh ada satu `impl Iterator for
Counter`. Kita tidak perlu menyatakan bahwa kita ingin iterator berisi nilai `u32`
setiap kali kita memanggil `next` pada `Counter`.

*Associated types* juga menjadi bagian dari kontrak trait: Implementor trait harus
menyediakan sebuah tipe sebagai pengganti *placeholder* *associated type*.
*Associated types* sering diberi nama yang menggambarkan bagaimana tipe tersebut
akan digunakan, dan mendokumentasikan *associated type* dalam dokumentasi API
adalah praktik yang baik.

<!-- Old headings. Do not remove or links may break. -->

<a id="default-generic-type-parameters-and-operator-overloading"></a>

### Menggunakan Parameter *Generic* Bawaan dan *Operator Overloading*

Ketika kita menggunakan parameter tipe *generic*, kita bisa menentukan tipe konkret
bawaan untuk tipe *generic* tersebut. Ini menghilangkan kebutuhan bagi implementor
trait untuk menentukan tipe konkret jika tipe bawaan tersebut sudah cocok. Kamu
menentukan tipe bawaan ketika mendeklarasikan tipe *generic* dengan sintaks
`<PlaceholderType=ConcreteType>`.

Contoh situasi yang sangat cocok untuk teknik ini adalah *operator overloading*,
yaitu ketika kamu mengubah perilaku sebuah operator (seperti `+`) dalam situasi
tertentu.

Rust tidak mengizinkanmu membuat operator sendiri atau melakukan *overload* pada
operator sembarang. Namun, kamu bisa melakukan *overload* pada operasi dan trait
yang sesuai yang tercantum di `std::ops` dengan mengimplementasikan trait yang
terkait dengan operator tersebut. Sebagai contoh, pada Kode 20-15, kita melakukan
*overload* pada operator `+` untuk menjumlahkan dua instans `Point`. Kita
melakukannya dengan mengimplementasikan trait `Add` pada *struct* `Point`.

<figure class="listing" id="listing-20-15">
<span class="file-name">Nama file: src/main.rs</span>


```rust
{{#rustdoc_include ../listings/ch20-advanced-features/listing-20-15/src/main.rs}}
```


<figcaption>Kode 20-15: Mengimplementasikan trait <code>Add</code> untuk melakukan <em>overload</em> pada operator <code>+</code> untuk instans <code>Point</code></figcaption>
</figure>

*Method* `add` menjumlahkan nilai `x` dari dua instans `Point` dan nilai `y` dari
dua instans `Point` untuk membuat `Point` baru. Trait `Add` memiliki *associated
type* bernama `Output` yang menentukan tipe yang dikembalikan dari *method* `add`.

Parameter *generic* bawaan dalam kode ini berada di dalam trait `Add`. Berikut
definisinya:

```rust
trait Add<Rhs=Self> {
    type Output;

    fn add(self, rhs: Rhs) -> Self::Output;
}
```

Kode ini seharusnya terlihat cukup familiar: sebuah trait dengan satu *method* dan
sebuah *associated type*. Bagian baru di sini adalah `Rhs=Self`: Sintaks ini
disebut _default type parameters_ (parameter tipe bawaan). Parameter tipe *generic*
`Rhs` (singkatan dari "right-hand side", atau sisi kanan) mendefinisikan tipe dari
parameter `rhs` pada *method* `add`. Jika kita tidak menentukan tipe konkret untuk
`Rhs` ketika mengimplementasikan trait `Add`, tipe `Rhs` akan secara bawaan menjadi
`Self`, yaitu tipe tempat kita mengimplementasikan `Add`.

Ketika kita mengimplementasikan `Add` untuk `Point`, kita menggunakan nilai bawaan
untuk `Rhs` karena kita ingin menjumlahkan dua instans `Point`. Mari kita lihat contoh
mengimplementasikan trait `Add` ketika kita ingin menyesuaikan tipe `Rhs` alih-alih
menggunakan nilai bawaan.

Kita memiliki dua *struct*, yaitu `Millimeters` dan `Meters`, yang menyimpan nilai
dalam satuan yang berbeda. Membungkus tipe yang sudah ada dengan cara tipis di dalam
*struct* lain ini dikenal sebagai _newtype pattern_, yang kita jelaskan lebih detail
di bagian ["Implementing External Traits with the Newtype Pattern"][newtype]<!-- ignore -->.
Kita ingin menjumlahkan nilai dalam milimeter dengan nilai dalam meter, dan
implementasi `Add` melakukan konversi dengan benar. Kita bisa mengimplementasikan
`Add` untuk `Millimeters` dengan `Meters` sebagai `Rhs`, seperti yang ditunjukkan
pada Kode 20-16.

<figure class="listing" id="listing-20-16">
<span class="file-name">Nama file: src/lib.rs</span>


```rust,noplayground
{{#rustdoc_include ../listings/ch20-advanced-features/listing-20-16/src/lib.rs}}
```


<figcaption>Kode 20-16: Mengimplementasikan trait <code>Add</code> pada <code>Millimeters</code> untuk menjumlahkan <code>Millimeters</code> dan <code>Meters</code></figcaption>
</figure>

Untuk menjumlahkan `Millimeters` dan `Meters`, kita menuliskan `impl Add<Meters>`
untuk mengatur nilai parameter tipe `Rhs` alih-alih menggunakan nilai bawaan yaitu
`Self`.

Kamu akan menggunakan parameter tipe bawaan dengan dua cara utama:

1. Untuk memperluas sebuah tipe tanpa merusak kode yang sudah ada
2. Untuk memungkinkan kustomisasi dalam kasus-kasus tertentu yang tidak dibutuhkan
   oleh sebagian besar pengguna

Trait `Add` dari standar library adalah contoh untuk tujuan kedua: Biasanya, kamu
akan menjumlahkan dua tipe yang sejenis, tetapi trait `Add` memberikan kemampuan
untuk melakukan kustomisasi lebih dari itu. Menggunakan parameter tipe bawaan dalam
definisi trait `Add` berarti kamu tidak perlu menentukan parameter tambahan tersebut
sebagian besar waktu. Dengan kata lain, sedikit kode *boilerplate* implementasi tidak
diperlukan, sehingga trait tersebut lebih mudah digunakan.

Tujuan pertama mirip dengan tujuan kedua tetapi dalam arah sebaliknya: Jika kamu
ingin menambahkan parameter tipe ke trait yang sudah ada, kamu bisa memberinya nilai
bawaan agar fungsionalitas trait dapat diperluas tanpa merusak kode implementasi
yang sudah ada.

<!-- Old headings. Do not remove or links may break. -->

<a id="fully-qualified-syntax-for-disambiguation-calling-methods-with-the-same-name"></a>
<a id="disambiguating-between-methods-with-the-same-name"></a>

### Membedakan Antara *Method* dengan Nama yang Sama

Tidak ada yang mencegah Rust membuat sebuah trait memiliki *method* dengan nama yang
sama dengan *method* milik trait lain, dan Rust juga tidak mencegahmu
mengimplementasikan kedua trait tersebut pada satu tipe. Juga memungkinkan untuk
mengimplementasikan *method* langsung pada tipe dengan nama yang sama dengan
*method* dari trait.

Ketika memanggil *method* dengan nama yang sama, kamu perlu memberi tahu Rust
*method* mana yang ingin kamu gunakan. Perhatikan kode pada Kode 20-17 di mana kita
mendefinisikan dua trait, `Pilot` dan `Wizard`, yang keduanya memiliki *method*
bernama `fly`. Lalu, kita mengimplementasikan kedua trait tersebut pada tipe `Human`
yang sudah memiliki *method* bernama `fly` yang diimplementasikan langsung padanya.
Setiap *method* `fly` melakukan hal yang berbeda.

<figure class="listing" id="listing-20-17">
<span class="file-name">Nama file: src/main.rs</span>


```rust
{{#rustdoc_include ../listings/ch20-advanced-features/listing-20-17/src/main.rs:here}}
```


<figcaption>Kode 20-17: Dua trait didefinisikan memiliki <em>method</em> <code>fly</code> dan diimplementasikan pada tipe <code>Human</code>, serta sebuah <em>method</em> <code>fly</code> diimplementasikan langsung pada <code>Human</code>.</figcaption>
</figure>

Ketika kita memanggil `fly` pada sebuah instans `Human`, kompilator secara bawaan
memanggil *method* yang diimplementasikan langsung pada tipe tersebut, seperti yang
ditunjukkan pada Kode 20-18.

<figure class="listing" id="listing-20-18">
<span class="file-name">Nama file: src/main.rs</span>


```rust
{{#rustdoc_include ../listings/ch20-advanced-features/listing-20-18/src/main.rs:here}}
```


<figcaption>Kode 20-18: Memanggil <code>fly</code> pada sebuah instans <code>Human</code></figcaption>
</figure>

Menjalankan kode ini akan mencetak `*waving arms furiously*`, yang menunjukkan bahwa
Rust memanggil *method* `fly` yang diimplementasikan langsung pada `Human`.

Untuk memanggil *method* `fly` dari trait `Pilot` atau trait `Wizard`, kita perlu
menggunakan sintaks yang lebih eksplisit untuk menentukan *method* `fly` mana yang
kita maksud. Kode 20-19 mendemonstrasikan sintaks tersebut.

<figure class="listing" id="listing-20-19">
<span class="file-name">Nama file: src/main.rs</span>


```rust
{{#rustdoc_include ../listings/ch20-advanced-features/listing-20-19/src/main.rs:here}}
```


<figcaption>Kode 20-19: Menentukan <em>method</em> <code>fly</code> dari trait mana yang ingin kita panggil</figcaption>
</figure>

Menyebutkan nama trait sebelum nama *method* memperjelas kepada Rust implementasi
`fly` mana yang ingin kita panggil. Kita juga bisa menulis `Human::fly(&person)`,
yang setara dengan `person.fly()` yang kita gunakan pada Kode 20-19, tetapi
penulisannya sedikit lebih panjang jika kita tidak perlu membedakan keduanya.

Menjalankan kode ini mencetak hasil berikut:

```console
{{#include ../listings/ch20-advanced-features/listing-20-19/output.txt}}
```

Karena *method* `fly` menerima parameter `self`, jika kita memiliki dua *tipe* yang
keduanya mengimplementasikan satu *trait*, Rust bisa menentukan implementasi trait
mana yang digunakan berdasarkan tipe dari `self`.

Namun, fungsi asosiasi yang bukan *method* tidak memiliki parameter `self`. Ketika ada
beberapa tipe atau trait yang mendefinisikan fungsi bukan-*method* dengan nama fungsi
yang sama, Rust tidak selalu tahu tipe mana yang kamu maksud kecuali kamu menggunakan
sintaks lengkap (*fully qualified syntax*). Sebagai contoh, pada Kode 20-20, kita
membuat trait untuk sebuah penampungan hewan yang ingin menamai semua anak anjing
dengan nama Spot. Kita membuat trait `Animal` dengan fungsi asosiasi bukan-*method*
bernama `baby_name`. Trait `Animal` diimplementasikan untuk *struct* `Dog`, dan pada
`Dog` kita juga menyediakan fungsi asosiasi bukan-*method* bernama `baby_name`
secara langsung.

<figure class="listing" id="listing-20-20">
<span class="file-name">Nama file: src/main.rs</span>


```rust
{{#rustdoc_include ../listings/ch20-advanced-features/listing-20-20/src/main.rs}}
```


<figcaption>Kode 20-20: Sebuah trait dengan fungsi asosiasi dan sebuah tipe dengan fungsi asosiasi yang bernama sama yang juga mengimplementasikan trait tersebut</figcaption>
</figure>

Kita mengimplementasikan kode untuk menamai semua anak anjing dengan Spot pada
fungsi asosiasi `baby_name` yang didefinisikan pada `Dog`. Tipe `Dog` juga
mengimplementasikan trait `Animal`, yang menjelaskan karakteristik yang dimiliki
semua hewan. Anak anjing disebut *puppy*, dan hal itu diekspresikan dalam
implementasi trait `Animal` pada `Dog` di dalam fungsi `baby_name` yang terkait
dengan trait `Animal`.

Di dalam `main`, kita memanggil fungsi `Dog::baby_name`, yang memanggil fungsi
asosiasi yang didefinisikan langsung pada `Dog`. Kode ini mencetak hasil berikut:

```console
{{#include ../listings/ch20-advanced-features/listing-20-20/output.txt}}
```

Keluaran ini bukan yang kita inginkan. Kita ingin memanggil fungsi `baby_name` yang
merupakan bagian dari trait `Animal` yang kita implementasikan pada `Dog` agar kode
mencetak `A baby dog is called a puppy`. Teknik menyebutkan nama trait yang kita
gunakan pada Kode 20-19 tidak membantu di sini; jika kita mengubah `main` menjadi
kode pada Kode 20-21, kita akan mendapat error kompilasi.

<figure class="listing" id="listing-20-21">
<span class="file-name">Nama file: src/main.rs</span>


```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch20-advanced-features/listing-20-21/src/main.rs:here}}
```


<figcaption>Kode 20-21: Mencoba memanggil fungsi <code>baby_name</code> dari trait <code>Animal</code>, tetapi Rust tidak tahu implementasi mana yang harus digunakan</figcaption>
</figure>

Karena `Animal::baby_name` tidak memiliki parameter `self`, dan ada kemungkinan tipe
lain yang juga mengimplementasikan trait `Animal`, Rust tidak bisa menentukan
implementasi `Animal::baby_name` mana yang kita inginkan. Kita akan mendapat error
kompilator berikut:

```console
{{#include ../listings/ch20-advanced-features/listing-20-21/output.txt}}
```

Untuk membedakan dan memberi tahu Rust bahwa kita ingin menggunakan implementasi
`Animal` untuk `Dog`, bukan implementasi `Animal` untuk tipe lain, kita perlu
menggunakan sintaks lengkap. Kode 20-22 menunjukkan cara menggunakan sintaks lengkap.

<figure class="listing" id="listing-20-22">
<span class="file-name">Nama file: src/main.rs</span>


```rust
{{#rustdoc_include ../listings/ch20-advanced-features/listing-20-22/src/main.rs:here}}
```


<figcaption>Kode 20-22: Menggunakan sintaks lengkap untuk menentukan bahwa kita ingin memanggil fungsi <code>baby_name</code> dari trait <code>Animal</code> sebagaimana diimplementasikan pada <code>Dog</code></figcaption>
</figure>

Kita memberikan anotasi tipe kepada Rust di dalam tanda kurung sudut, yang
menunjukkan bahwa kita ingin memanggil *method* `baby_name` dari trait `Animal`
sebagaimana diimplementasikan pada `Dog`, dengan menyatakan bahwa kita ingin
memperlakukan tipe `Dog` sebagai `Animal` untuk pemanggilan fungsi ini. Kode ini
sekarang akan mencetak apa yang kita inginkan:

```console
{{#include ../listings/ch20-advanced-features/listing-20-22/output.txt}}
```

Secara umum, sintaks lengkap didefinisikan sebagai berikut:

```rust,ignore
<Type as Trait>::function(receiver_if_method, next_arg, ...);
```

Untuk fungsi asosiasi yang bukan *method*, tidak akan ada `receiver`: Hanya ada daftar
argumen lainnya. Kamu bisa menggunakan sintaks lengkap di mana pun kamu memanggil
fungsi atau *method*. Namun, kamu diperbolehkan menghilangkan bagian mana pun dari
sintaks ini yang bisa dikenali Rust dari informasi lain dalam program. Sintaks yang
lebih panjang ini hanya perlu digunakan ketika ada beberapa implementasi dengan nama
yang sama dan Rust memerlukan bantuan untuk mengidentifikasi implementasi mana yang
ingin kamu panggil.

<!-- Old headings. Do not remove or links may break. -->

<a id="using-supertraits-to-require-one-traits-functionality-within-another-trait"></a>

### Menggunakan *Supertraits*

Terkadang kamu mungkin menulis definisi trait yang bergantung pada trait lain: Agar
sebuah tipe mengimplementasikan trait pertama, kamu ingin mewajibkan tipe tersebut
juga mengimplementasikan trait kedua. Kamu melakukan ini agar definisi trait kamu
dapat menggunakan item terkait dari trait kedua. Trait yang menjadi sandaran
definisi trait kamu disebut _supertrait_ dari trait kamu.

Sebagai contoh, misalkan kita ingin membuat trait `OutlinePrint` dengan *method*
`outline_print` yang akan mencetak sebuah nilai yang diformat sehingga dibingkai
dengan tanda bintang. Artinya, dengan sebuah *struct* `Point` yang mengimplementasikan
trait `Display` dari standar library sehingga menghasilkan `(x, y)`, ketika kita
memanggil `outline_print` pada instans `Point` yang memiliki `1` untuk `x` dan `3`
untuk `y`, ia seharusnya mencetak hasil berikut:

```text
**********
*        *
* (1, 3) *
*        *
**********
```

Dalam implementasi *method* `outline_print`, kita ingin menggunakan fungsionalitas
trait `Display`. Oleh karena itu, kita perlu menyatakan bahwa trait `OutlinePrint`
hanya akan bekerja untuk tipe yang juga mengimplementasikan `Display` dan menyediakan
fungsionalitas yang dibutuhkan `OutlinePrint`. Kita bisa melakukannya dalam definisi
trait dengan menuliskan `OutlinePrint: Display`. Teknik ini mirip dengan menambahkan
*trait bound* pada trait. Kode 20-23 menunjukkan implementasi trait `OutlinePrint`.

<figure class="listing" id="listing-20-23">
<span class="file-name">Nama file: src/main.rs</span>


```rust
{{#rustdoc_include ../listings/ch20-advanced-features/listing-20-23/src/main.rs:here}}
```


<figcaption>Kode 20-23: Mengimplementasikan trait <code>OutlinePrint</code> yang membutuhkan fungsionalitas dari <code>Display</code></figcaption>
</figure>

Karena kita sudah menyatakan bahwa `OutlinePrint` membutuhkan trait `Display`, kita
bisa menggunakan fungsi `to_string` yang secara otomatis diimplementasikan untuk
tipe apa pun yang mengimplementasikan `Display`. Jika kita mencoba menggunakan
`to_string` tanpa menambahkan titik dua dan menyebutkan trait `Display` setelah nama
trait, kita akan mendapat error yang menyatakan bahwa tidak ditemukan *method* bernama
`to_string` untuk tipe `&Self` dalam lingkup saat ini.

Mari kita lihat apa yang terjadi ketika kita mencoba mengimplementasikan `OutlinePrint`
pada tipe yang tidak mengimplementasikan `Display`, seperti *struct* `Point`:

<figure class="listing">
<span class="file-name">Nama file: src/main.rs</span>


```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch20-advanced-features/no-listing-02-impl-outlineprint-for-point/src/main.rs:here}}
```


</figure>

Kita mendapat error yang menyatakan bahwa `Display` diperlukan tetapi belum
diimplementasikan:

```console
{{#include ../listings/ch20-advanced-features/no-listing-02-impl-outlineprint-for-point/output.txt}}
```

Untuk memperbaikinya, kita mengimplementasikan `Display` pada `Point` dan memenuhi
batasan yang dibutuhkan oleh `OutlinePrint`, seperti berikut:

<figure class="listing">
<span class="file-name">Nama file: src/main.rs</span>


```rust
{{#rustdoc_include ../listings/ch20-advanced-features/no-listing-03-impl-display-for-point/src/main.rs:here}}
```


</figure>

Setelah itu, mengimplementasikan trait `OutlinePrint` pada `Point` akan berhasil
dikompilasi, dan kita bisa memanggil `outline_print` pada instans `Point` untuk
menampilkannya di dalam bingkai tanda bintang.

<!-- Old headings. Do not remove or links may break. -->

<a id="using-the-newtype-pattern-to-implement-external-traits-on-external-types"></a>
<a id="using-the-newtype-pattern-to-implement-external-traits"></a>

### Mengimplementasikan Trait Eksternal dengan *Newtype Pattern*

Di bagian ["Implementing a Trait on a Type"][implementing-a-trait-on-a-type]<!--
ignore --> di Bab 10, kita menyebutkan *orphan rule* yang menyatakan bahwa kita hanya
diizinkan mengimplementasikan sebuah trait pada sebuah tipe jika trait atau tipe
tersebut, atau keduanya, berada di dalam *crate* kita sendiri. Kita bisa menghindari
batasan ini dengan *newtype pattern*, yaitu dengan membuat tipe baru di dalam sebuah
*tuple struct*. (Kita sudah membahas *tuple struct* di bagian ["Creating Different
Types with Tuple Structs"][tuple-structs]<!-- ignore --> di Bab 5.) *Tuple struct*
tersebut akan memiliki satu field dan berfungsi sebagai pembungkus tipis di sekitar
tipe yang ingin kita implementasikan trait-nya. Dengan begitu, tipe pembungkus
berada di dalam *crate* kita, dan kita bisa mengimplementasikan trait pada tipe
pembungkus tersebut. _Newtype_ adalah istilah yang berasal dari bahasa pemrograman
Haskell. Tidak ada penalti performa saat runtime untuk menggunakan pola ini, dan tipe
pembungkus tersebut dihapus pada saat kompilasi.

Sebagai contoh, misalkan kita ingin mengimplementasikan `Display` pada `Vec<T>`, yang
tidak bisa kita lakukan secara langsung karena *orphan rule* melarangnya, sebab trait
`Display` dan tipe `Vec<T>` didefinisikan di luar *crate* kita. Kita bisa membuat
*struct* `Wrapper` yang menyimpan sebuah instans `Vec<T>`; lalu, kita bisa
mengimplementasikan `Display` pada `Wrapper` dan menggunakan nilai `Vec<T>` tersebut,
seperti yang ditunjukkan pada Kode 20-24.

<figure class="listing" id="listing-20-24">
<span class="file-name">Nama file: src/main.rs</span>


```rust
{{#rustdoc_include ../listings/ch20-advanced-features/listing-20-24/src/main.rs}}
```


<figcaption>Kode 20-24: Membuat tipe <code>Wrapper</code> di sekitar <code>Vec&lt;String&gt;</code> untuk mengimplementasikan <code>Display</code></figcaption>
</figure>

Implementasi `Display` menggunakan `self.0` untuk mengakses `Vec<T>` di dalamnya,
karena `Wrapper` adalah *tuple struct* dan `Vec<T>` adalah item pada indeks 0 dalam
*tuple* tersebut. Setelah itu, kita bisa menggunakan fungsionalitas trait `Display`
pada `Wrapper`.

Kekurangan dari teknik ini adalah `Wrapper` merupakan tipe baru, sehingga ia tidak
memiliki *method* dari nilai yang dibungkusnya. Kita harus mengimplementasikan semua
*method* `Vec<T>` secara langsung pada `Wrapper` sehingga *method* tersebut meneruskan
pemanggilan ke `self.0`, yang memungkinkan kita memperlakukan `Wrapper` persis seperti
`Vec<T>`. Jika kita ingin tipe baru tersebut memiliki semua *method* yang dimiliki
tipe di dalamnya, mengimplementasikan trait `Deref` pada `Wrapper` untuk
mengembalikan tipe di dalamnya bisa menjadi solusi (kita sudah membahas implementasi
trait `Deref` di bagian ["Treating Smart Pointers Like Regular References"][smart-pointer-deref]<!-- ignore -->
di Bab 15). Jika kita tidak ingin tipe `Wrapper` memiliki semua *method* dari tipe di
dalamnya—misalnya, untuk membatasi perilaku tipe `Wrapper`—kita harus
mengimplementasikan secara manual hanya *method* yang kita inginkan.

*Newtype pattern* ini juga berguna bahkan ketika tidak ada trait yang terlibat. Mari
kita beralih fokus dan melihat beberapa cara lanjutan untuk berinteraksi dengan sistem
tipe Rust.

[newtype]: ch20-02-advanced-traits.html#implementing-external-traits-with-the-newtype-pattern
[implementing-a-trait-on-a-type]: ch10-02-traits.html#implementing-a-trait-on-a-type
[traits]: ch10-02-traits.html
[smart-pointer-deref]: ch15-02-deref.html#treating-smart-pointers-like-regular-references
[tuple-structs]: ch05-01-defining-structs.html#creating-different-types-with-tuple-structs
