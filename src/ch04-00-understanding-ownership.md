# Memahami Kepemilikan (*Ownership*)

Kepemilikan (*ownership*) adalah fitur Rust yang paling unik dan memiliki dampak mendalam pada seluruh bagian bahasa ini. Fitur ini memungkinkan Rust memberikan jaminan keamanan memori tanpa membutuhkan *garbage collector*, jadi penting untuk memahami cara kerja kepemilikan. Dalam bab ini, kita akan membahas kepemilikan serta beberapa fitur terkait: peminjaman (*borrowing*), *slice*, dan bagaimana Rust menata data di dalam memori.
