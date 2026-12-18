# Menulis Tes Otomatis

Dalam esainya tahun 1972 berjudul “The Humble Programmer,” Edsger W. Dijkstra
mengatakan bahwa “pengujian program bisa menjadi cara yang sangat efektif untuk
menunjukkan keberadaan bug, tetapi sama sekali tidak memadai untuk menunjukkan
ketiadaannya.” Itu tidak berarti kita tidak boleh menguji sebanyak mungkin!

_Correctness_ (kebenaran) dalam program kita adalah sejauh mana kode kita melakukan
apa yang kita maksudkan. Rust dirancang dengan perhatian yang tinggi terhadap
kebenaran program, tetapi kebenaran itu kompleks dan tidak mudah dibuktikan. Sistem
tipe Rust menanggung sebagian besar beban ini, tetapi sistem tipe tidak bisa
menangkap segalanya. Karena itu, Rust menyediakan dukungan untuk menulis tes
perangkat lunak otomatis.

Misalnya, kita menulis fungsi `add_two` yang menambahkan 2 ke angka apa pun yang
diteruskan kepadanya. Signature fungsi ini menerima sebuah integer sebagai parameter
dan mengembalikan sebuah integer sebagai hasil. Ketika kita mengimplementasikan dan
mengompilasi fungsi itu, Rust melakukan semua pemeriksaan tipe dan pemeriksaan
peminjaman yang sudah kamu pelajari sejauh ini untuk memastikan, misalnya, bahwa kita
tidak mengirim nilai `String` atau referensi yang tidak valid ke fungsi ini. Tetapi
Rust _tidak bisa_ memeriksa bahwa fungsi ini akan melakukan persis apa yang kita
maksudkan, yaitu mengembalikan parameter ditambah 2, bukan misalnya parameter ditambah
10 atau parameter dikurangi 50! Di sinilah tes berperan.

Kita bisa menulis tes yang menegaskan, misalnya, bahwa ketika kita memberikan `3` ke
fungsi `add_two`, nilai yang dikembalikan adalah `5`. Kita bisa menjalankan tes-tes ini
setiap kali kita mengubah kode untuk memastikan perilaku benar yang sudah ada tidak
berubah.

Menguji adalah keterampilan yang kompleks: meskipun kita tidak bisa membahas di satu bab
setiap detail tentang cara menulis tes yang baik, di bab ini kita akan membahas mekanisme
fasilitas pengujian Rust. Kita akan membahas anotasi dan makro yang tersedia saat kamu
menulis tes, perilaku default dan opsi yang disediakan untuk menjalankan tes, serta cara
mengorganisasi tes menjadi tes unit dan tes integrasi.
