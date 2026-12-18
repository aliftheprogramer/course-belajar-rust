# Panduan Terjemahan (Inggris → Indonesia)

Sumber: `src-en/` (jangan diubah). Hasil: `src/` (timpa file di sini dengan versi Indonesia).

## Aturan wajib
1. Terjemahkan SEMUA teks prosa ke bahasa Indonesia yang natural, jelas, ramah pemula (gaya "kita", "kamu" boleh; konsisten). Bukan terjemahan kata-per-kata.
2. JANGAN ubah / terjemahkan:
   - Isi blok kode (``` ... ```), kecuali komentar `//` di blok kode **inline** boleh diterjemahkan. Output program/kompilator (blok ```console```/```text``` berisi pesan error) biarkan apa adanya.
   - Direktif mdBook: `{{#rustdoc_include ...}}`, `{{#include ...}}`, `{{#playground ...}}`, path file, nama file listing.
   - Tag HTML/custom: `<Listing number="..." file-name="..." caption="...">`, `<Note>`, `</Listing>`, `<span class="filename">`, `<img>` dll. Struktur & atribut tetap; HANYA nilai `caption="..."` yang diterjemahkan. Isi `<Note>` diterjemahkan.
   - Tautan: URL dan target `(...)` / `[ref]: url` tetap. Teks tautan diterjemahkan. Tautan antar-bab `ch03-01-....md` tetap.
   - Nama identifier, istilah kode dalam `backtick`, nama crate, nama perintah (`cargo`, `rustc`), nama tipe.
   - Frontmatter / heading anchors seperti `{#id}`: pertahankan.
3. Nomor "Listing 4-1" → "Kode 4-1"; "Chapter 4" → "Bab 4"; "Section" → "Bagian"; "Figure" → "Gambar"; "Appendix" → "Lampiran".
4. Heading diterjemahkan, tetapi nama file tetap sama.
5. Pertahankan format Markdown persis (baris kosong, list, tabel, blockquote, `[Ferris]` dsb).
6. Jangan menambah, meringkas, atau membuang konten. Jumlah paragraf & blok kode harus sama dengan aslinya.
7. Jangan menambahkan komentar/penjelasan dari kamu. Output file hanya isi terjemahan.

## Glosarium (konsisten!)
| English | Indonesia |
|---|---|
| ownership | kepemilikan (ownership) — tulis "kepemilikan (*ownership*)" saat pertama kali muncul di tiap file, sesudahnya "kepemilikan" |
| borrowing / borrow | peminjaman / meminjam (*borrowing*) |
| reference | referensi |
| lifetime | *lifetime* (tidak diterjemahkan) |
| trait | *trait* (tidak diterjemahkan) |
| struct | *struct* |
| enum | *enum* |
| crate | *crate* |
| module | modul |
| package | *package* |
| closure | *closure* |
| iterator | *iterator* |
| pattern matching | pencocokan pola |
| pattern | pola |
| generic | *generic* |
| error handling | penanganan *error* |
| compiler | kompilator |
| variable | variabel |
| mutable / immutable | *mutable* / *immutable* (dapat/tidak dapat diubah) |
| function | fungsi |
| method | *method* |
| string / slice / vector / hash map | *string* / *slice* / *vector* / *hash map* |
| heap / stack | *heap* / *stack* |
| smart pointer | *smart pointer* |
| thread / concurrency | *thread* / konkurensi |
| macro | makro |
| unsafe | *unsafe* |
| borrow checker | *borrow checker* |
| panic | *panic* |
| Result / Option | tetap `Result` / `Option` |
| async / await | tetap |
| release / debug build | tetap |

Istilah teknis yang tidak ada padanan umum dibiarkan Inggris dengan huruf miring (*italic*) saat di prosa.
