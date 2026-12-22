# DESIGN.md — GitHub Profile RahmannCH v2

Design read: indeks produk nyata mahasiswa Ilmu Komputer. Hero `profile.ts`, screenshot program asli sebagai bukti, hierarki ukuran tegas, satu aksen cyan, nol dekorasi tanpa bukti.
Dial: variance 4, motion 2, density 7 desktop / 5 mobile.

## Shared language (terkunci)
- **PortoRawman** = portfolio utama, tampil paling besar. Nama repo `porto3.0` hanya di link source.
- **Flagship** hanya Zadify.
- **Grid** = CodeChrome, ClassTon, PRD-Studio, Why-FI, Game-Farm-2.0 (dua kolom).
- **Strip** = Pandu Beasiswa, Warung Rawman, VirtualPet DFA, SiLumbung (tabel ringkas).
- Dilarang: Corion, Kabinet, istilah Selected/Supporting Systems, Tech Constellation, Telemetry, kartu project abstrak generate, klaim tanpa bukti (cybersecurity, super-app, comprehensive, immersive).

## Aturan bukti (Anti-Slop Hard Gate)
- Setiap gambar project = screenshot program asli dari live demo atau aset repo resmi.
- Setiap klaim copy bisa ditunjuk buktinya di demo/repo.
- Analytics hanya data GitHub asli; bila layanan down, cabut section, jangan ganti data karangan.
- Guestbook termoderasi label `approved`; tidak ada pesan seed dari diri sendiri.

## Koreksi Man yang jadi rule
- 2026-12-22: kartu abstrak generate = AI slop, ditolak. Screenshot asli adalah pattern yang benar.
- ClassTon versi sekarang; rebuild media belajar programming interaktif dibahas terpisah.

## v3 (22 Dec 2026, koreksi Man)
- Keluhan: badge/stats eksternal tidak ke-render di preview, tidak ada snake dan recent activity, v2 kurang maksimal dibanding profil asli yang full interaktif.
- Rule baru: nol gambar eksternal di README. Semua badge, typing, stats, tech matrix, now-playing adalah SVG lokal; snake dari data kontribusi asli repo profil; recent activity dan health di-refresh Actions; stats di-generate dari API publik.
- Gimmick profil asli yang dipertahankan/dihidupkan: hero IDE animasi klik, snake dark/light, recent activity, stats, now-playing, tech matrix, guestbook, badge, collapsible, health.
- Yang sengaja tidak dibawa: visitor counter eksternal, WakaTime kosong, marker ACTIVITY/HEALTH kosong, klaim 99.9% dan REALTIME, npx rahmannch (tidak terverifikasi di npm), seed guestbook diri sendiri.

## v4 (22 Dec 2026, usulan Man)
- SiLumbung tetap masuk strip memakai screenshot dashboard Java Swing asli dari paket `SiLumbung_v3/docs/dashboard.png`, sejajar Pandu Beasiswa, Warung Rawman, dan VirtualPet DFA.
- SiLumbung tidak punya live demo/Vercel; gambar dan tombolnya hanya mengarah ke Repository. Copy membedakan demo web live dari aplikasi desktop Java.

## v5 (22 Dec 2026, audit mendalam)
- Router: utama anti_slop_filter, pendukung impeccable_design dan matt_pocock_skills.
- Temuan v4 yang diperbaiki: tabel Academic tanpa separator dan overflow mobile, health-check memanggil tests/ yang tidak ada, generate_assets menimpa stats asli dengan snapshot basi, health hanya 5 dari 10 demo, activity belum escape Markdown dan belum filter repo sendiri, guestbook belum escape Markdown penuh, snake terpicu tiap push main, hero/stats tidak terbaca mobile, animasi tanpa fallback reduced-motion selain hero, preview PNG 1,2 MB.
- V5: hero dan stats varian mobile, static reduced-motion untuk typing/tech-matrix/now-playing, screenshot WebP kecuali SiLumbung PNG teks, aset total turun dari 1,2 MB ke 572 KB, health 10/10 demo, workflow concurrency dan timeout, sanitasi activity/guestbook, 7 unit test, checker SVG/alt/budget/forbidden term.
- Batas jujur: workflow Actions, snake regenerasi, guestbook label, dan render PR dark/light/mobile baru terbukti sesudah push branch. README GitHub tidak mendukung JavaScript, hover, parallax, atau tabel yang collapse otomatis di mobile.

## v6 packaging note (2026-12-22)
Preview screenshots are the same real captures as v5, wrapped as SVG files with the original WebP/PNG embedded, because the GitHub connector snapshot push accepts UTF-8 text only. Render on GitHub must be verified in the PR before merge; if embedded images do not render there, upload the binary previews from v5 through the GitHub web UI instead.
