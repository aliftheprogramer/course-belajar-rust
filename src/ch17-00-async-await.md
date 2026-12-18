# Dasar-Dasar Pemrograman Asinkron: Async, Await, Future, dan Stream

Banyak operasi yang kita minta untuk dilakukan komputer bisa memakan waktu cukup lama untuk selesai. Akan menyenangkan jika kita bisa melakukan hal lain sambil menunggu proses yang berjalan lama itu selesai. Komputer modern menawarkan dua teknik untuk mengerjakan lebih dari satu operasi sekaligus: paralelisme dan konkurensi. Namun, logika program kita sebagian besar ditulis secara linear. Kita ingin bisa menentukan operasi apa yang harus dilakukan program dan titik-titik di mana sebuah fungsi bisa berhenti sejenak dan bagian lain dari program bisa berjalan sebagai gantinya, tanpa perlu menentukan di awal secara persis urutan dan cara setiap bagian kode harus dijalankan. _Pemrograman asinkron_ adalah sebuah abstraksi yang memungkinkan kita menyatakan kode kita dalam bentuk titik-titik jeda yang potensial dan hasil yang akan datang, sambil mengurus detail koordinasi untuk kita.

Bab ini membangun di atas penggunaan *thread* untuk paralelisme dan konkurensi yang sudah dibahas di Bab 16 dengan memperkenalkan cara alternatif untuk menulis kode: *future* Rust, *stream*, serta sintaks `async` dan `await` yang memungkinkan kita menyatakan bagaimana operasi bisa bersifat asinkron, dan *crate* pihak ketiga yang mengimplementasikan *runtime* asinkron: kode yang mengelola dan mengoordinasikan eksekusi operasi asinkron.

Mari kita pertimbangkan sebuah contoh. Misalkan kamu sedang mengekspor video yang kamu buat dari sebuah perayaan keluarga, operasi yang bisa memakan waktu dari beberapa menit hingga berjam-jam. Ekspor video akan menggunakan daya CPU dan GPU sebanyak mungkin. Jika kamu hanya memiliki satu inti CPU dan sistem operasimu tidak menjeda ekspor itu sampai selesai—yaitu, jika ia menjalankan ekspor secara _sinkron_—kamu tidak bisa melakukan apa pun lagi di komputermu selama tugas itu berjalan. Itu akan menjadi pengalaman yang sangat menyebalkan. Untungnya, sistem operasi komputermu dapat, dan memang, menginterupsi ekspor secara tak kasat mata dengan cukup sering untuk membiarkanmu menyelesaikan pekerjaan lain secara bersamaan.

Sekarang misalkan kamu sedang mengunduh video yang dibagikan oleh orang lain, yang juga bisa memakan waktu cukup lama tetapi tidak banyak menggunakan waktu CPU. Dalam kasus ini, CPU harus menunggu data datang dari jaringan. Meskipun kamu bisa mulai membaca data begitu mulai datang, mungkin butuh waktu sampai semuanya tiba. Bahkan setelah semua data ada, jika videonya cukup besar, memuatnya seluruhnya bisa memakan waktu setidaknya satu atau dua detik. Itu mungkin tidak terdengar lama, tetapi bagi prosesor modern, yang dapat melakukan miliaran operasi setiap detik, itu adalah waktu yang sangat lama. Sekali lagi, sistem operasimu akan menginterupsi programmu secara tak kasat mata untuk memungkinkan CPU melakukan pekerjaan lain sambil menunggu pemanggilan jaringan selesai.

Ekspor video adalah contoh operasi yang _terikat CPU_ (*CPU-bound*) atau _terikat komputasi_ (*compute-bound*). Operasi ini dibatasi oleh potensi kecepatan pemrosesan data komputer di dalam CPU atau GPU, dan seberapa banyak dari kecepatan itu yang dapat dialokasikan untuk operasi tersebut. Unduhan video adalah contoh operasi yang _terikat I/O_ (*I/O-bound*), karena dibatasi oleh kecepatan _input dan output_ komputer; operasi ini hanya bisa secepat data yang dapat dikirim melalui jaringan.

Dalam kedua contoh ini, interupsi tak kasat mata dari sistem operasi memberikan bentuk konkurensi. Namun, konkurensi itu hanya terjadi pada tingkat keseluruhan program: sistem operasi menginterupsi satu program agar program lain bisa menyelesaikan pekerjaannya. Dalam banyak kasus, karena kita memahami program kita pada tingkat yang jauh lebih rinci dibanding sistem operasi, kita dapat menemukan peluang konkurensi yang tidak bisa dilihat oleh sistem operasi.

Misalnya, jika kita sedang membangun alat untuk mengelola unduhan file, kita seharusnya bisa menulis program sehingga memulai satu unduhan tidak akan membuat UI macet, dan pengguna seharusnya bisa memulai beberapa unduhan pada waktu yang sama. Namun, banyak API sistem operasi untuk berinteraksi dengan jaringan bersifat _blocking_ (memblokir); artinya, mereka menghentikan kemajuan program sampai data yang sedang mereka proses benar-benar siap sepenuhnya.

> Catatan: Jika dipikir-pikir, ini adalah cara _sebagian besar_ pemanggilan fungsi bekerja. Namun, istilah _blocking_ biasanya disimpan untuk pemanggilan fungsi yang berinteraksi dengan file, jaringan, atau sumber daya lain di komputer, karena itulah kasus di mana sebuah program individu akan diuntungkan jika operasinya bersifat _non_-blocking.

Kita bisa menghindari pemblokiran *thread* utama kita dengan meng-*spawn* sebuah *thread* khusus untuk mengunduh setiap file. Namun, beban (*overhead*) sumber daya sistem yang digunakan oleh *thread-thread* tersebut pada akhirnya akan menjadi masalah. Akan lebih baik jika pemanggilan itu tidak memblokir sejak awal, dan sebaliknya kita dapat mendefinisikan sejumlah tugas yang ingin kita selesaikan oleh program kita dan membiarkan *runtime* memilih urutan serta cara terbaik untuk menjalankannya.

Itulah yang persis ditawarkan oleh abstraksi _async_ (singkatan dari _asynchronous_) Rust. Di bab ini, kamu akan mempelajari semua tentang async saat kita membahas topik-topik berikut:

- Cara menggunakan sintaks `async` dan `await` Rust serta menjalankan fungsi asinkron dengan sebuah *runtime*
- Cara menggunakan model async untuk menyelesaikan beberapa tantangan yang sama dengan yang kita bahas di Bab 16
- Bagaimana *multithreading* dan async menyediakan solusi yang saling melengkapi yang dapat kamu gabungkan dalam banyak kasus

Namun, sebelum kita melihat bagaimana async bekerja dalam praktik, kita perlu sedikit menyimpang untuk membahas perbedaan antara paralelisme dan konkurensi.

## Paralelisme dan Konkurensi

Sejauh ini kita telah memperlakukan paralelisme dan konkurensi sebagian besar sebagai hal yang dapat dipertukarkan. Sekarang kita perlu membedakan keduanya dengan lebih presisi, karena perbedaannya akan muncul saat kita mulai bekerja.

Pertimbangkan berbagai cara sebuah tim dapat membagi pekerjaan dalam proyek perangkat lunak. Kamu bisa menugaskan satu anggota dengan beberapa tugas, menugaskan setiap anggota dengan satu tugas, atau menggunakan campuran dari kedua pendekatan tersebut.

Ketika seorang individu mengerjakan beberapa tugas berbeda sebelum salah satunya selesai, ini disebut _konkurensi_. Salah satu cara untuk mengimplementasikan konkurensi mirip dengan memiliki dua proyek berbeda yang terbuka di komputermu, dan ketika kamu bosan atau buntu di satu proyek, kamu beralih ke proyek yang lain. Kamu hanya satu orang, jadi kamu tidak bisa membuat kemajuan pada kedua tugas tepat pada waktu yang sama, tetapi kamu bisa melakukan multitugas, membuat kemajuan pada satu tugas dalam satu waktu dengan berpindah di antara keduanya (lihat Gambar 17-1).

<figure>

<img src="img/trpl17-01.svg" class="center" alt="Diagram dengan kotak-kotak bertumpuk berlabel Task A dan Task B, dengan belah ketupat di dalamnya yang mewakili subtugas. Panah mengarah dari A1 ke B1, B1 ke A2, A2 ke B2, B2 ke A3, A3 ke A4, dan A4 ke B3. Panah di antara subtugas melintasi kotak-kotak antara Task A dan Task B." />

<figcaption>Gambar 17-1: Alur kerja konkuren, berpindah antara Task A dan Task B</figcaption>

</figure>

Ketika tim membagi sekelompok tugas dengan membiarkan setiap anggota mengambil satu tugas dan mengerjakannya sendiri, ini disebut _paralelisme_. Setiap orang di tim dapat membuat kemajuan pada waktu yang persis sama (lihat Gambar 17-2).

<figure>

<img src="img/trpl17-02.svg" class="center" alt="Diagram dengan kotak-kotak bertumpuk berlabel Task A dan Task B, dengan belah ketupat di dalamnya yang mewakili subtugas. Panah mengarah dari A1 ke A2, A2 ke A3, A3 ke A4, B1 ke B2, dan B2 ke B3. Tidak ada panah yang melintasi antara kotak-kotak Task A dan Task B." />

<figcaption>Gambar 17-2: Alur kerja paralel, di mana pekerjaan pada Task A dan Task B berlangsung secara independen</figcaption>

</figure>

Dalam kedua alur kerja ini, kamu mungkin harus mengoordinasikan antara tugas-tugas yang berbeda. Mungkin kamu mengira tugas yang diberikan kepada satu orang sepenuhnya independen dari pekerjaan orang lain, tetapi ternyata tugas itu membutuhkan anggota tim lain untuk menyelesaikan tugasnya terlebih dahulu. Sebagian pekerjaan bisa dilakukan secara paralel, tetapi sebagian lainnya sebenarnya bersifat _serial_: hanya bisa terjadi secara berurutan, satu tugas setelah yang lain, seperti pada Gambar 17-3.

<figure>

<img src="img/trpl17-03.svg" class="center" alt="Diagram dengan kotak-kotak bertumpuk berlabel Task A dan Task B, dengan belah ketupat di dalamnya yang mewakili subtugas. Di Task A, panah mengarah dari A1 ke A2, dari A2 ke sepasang garis vertikal tebal seperti simbol “jeda”, dan dari simbol itu ke A3. Di task B, panah mengarah dari B1 ke B2, dari B2 ke B3, dari B3 ke A3, dan dari B3 ke B4." />

<figcaption>Gambar 17-3: Alur kerja sebagian paralel, di mana pekerjaan pada Task A dan Task B berlangsung secara independen sampai Task A3 terhenti menunggu hasil dari Task B3.</figcaption>

</figure>

Demikian pula, kamu mungkin menyadari bahwa salah satu tugasmu sendiri bergantung pada tugasmu yang lain. Sekarang pekerjaan konkurenmu juga menjadi serial.

Paralelisme dan konkurensi juga bisa saling berpotongan. Jika kamu mengetahui bahwa seorang rekan kerja terhenti sampai kamu menyelesaikan salah satu tugasmu, kamu mungkin akan memusatkan seluruh usahamu pada tugas itu untuk “membebaskan” rekan kerjamu. Kamu dan rekan kerjamu tidak lagi bisa bekerja secara paralel, dan kamu juga tidak lagi bisa mengerjakan tugasmu sendiri secara konkuren.

Dinamika dasar yang sama berlaku pada perangkat lunak dan perangkat keras. Pada mesin dengan satu inti CPU, CPU hanya dapat melakukan satu operasi dalam satu waktu, tetapi ia tetap bisa bekerja secara konkuren. Dengan menggunakan alat seperti *thread*, *process*, dan async, komputer dapat menjeda satu aktivitas dan beralih ke aktivitas lain sebelum akhirnya kembali lagi ke aktivitas pertama tadi. Pada mesin dengan banyak inti CPU, ia juga bisa mengerjakan pekerjaan secara paralel. Satu inti dapat menjalankan satu tugas sementara inti lain menjalankan tugas yang sepenuhnya tidak berhubungan, dan kedua operasi tersebut benar-benar terjadi pada waktu yang sama.

Menjalankan kode async di Rust biasanya terjadi secara konkuren. Bergantung pada perangkat keras, sistem operasi, dan *runtime* async yang kita gunakan (lebih lanjut tentang *runtime* async sebentar lagi), konkurensi itu mungkin juga menggunakan paralelisme di balik layar.

Sekarang, mari kita selami bagaimana pemrograman async di Rust sebenarnya bekerja.
