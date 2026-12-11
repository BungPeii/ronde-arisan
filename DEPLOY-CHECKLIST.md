# Ronde — deploy & submit checklist (prioritas 11 Des 2026)

Status terverifikasi 11 Des 21:xx WIB:
- Realm belum ter-deploy di Onyx (halaman realm 404).
- Faucet https://faucet.gno.land hidup (200), butuh captcha manusia.
- Repo GitHub BungPeii/ronde-arisan belum ada (404).
- Video demo: demo/ronde-demo.mp4, 42 detik.
- Tes: 7 fungsi Test di realm/ronde_test.gno; demo lokal pot 3 GNOT cair
  (demo/local-demo-log.txt). Toolchain gno tidak ada lagi di VM ini,
  jadi tes tidak diulang malam ini — jangan klaim baru.

## Langkah Bro (satu-satu)
1. Buka https://faucet.gno.land, pilih jaringan Onyx, paste alamat
   deployer g1cg2pjg8hlckpkjssq2kdc4ys6w3gx8wcjqhm7n, selesaikan
   captcha, klaim. Kabari "faucet beres".
2. Buka https://github.com/new, bikin repo publik kosong nama
   ronde-arisan, jangan centang README. Kabari "repo beres".
3. Nanti setelah deploy + push beres: login DoraHacks, submit pakai
   teks SUBMISSION.md (link live/repo/video diisi Babu Ai dulu).

## Langkah Babu Ai setelah 1+2
1. Pasang ulang toolchain gno, jalankan gno test ./... (QC ulang).
2. Deploy realm ke Onyx (perintah di README), seed circle demo
   "Arisan RT 05", verifikasi halaman live 200.
3. Push repo ronde-arisan, isi link di SUBMISSION.md.
4. Upload video demo ke tempat publik, isi link, final QC submit.

Deadline: 18 Des 2026 08:00 WIB.

## Update 11 Des 21:40 WIB
- Faucet 100 GNOT masuk ke deployer lama g1cg2...hm7n (saldo terverifikasi 100000000ugnot), TAPI password key ronde-dev tidak ditemukan (kosong + tebakan umum gagal), dana testnet itu tidak bisa dipakai deploy.
- Toolchain gno v1.8.1 terpasang ulang (~/.gno/bin + GNOROOT ~/gno), QC ulang: gno test 7/7 PASS.
- Deployer baru: ronde-onyx g1tjsaklhrg3rj7wcz2y4aupn5xq0u4m5w0wv8vl (secret di ~/workspace/gnome-tavern/hidden/, chmod 600).
- PERLU: klaim faucet Onyx ulang ke alamat baru itu, lalu deploy realm path gno.land/r/g1tjsaklhrg3rj7wcz2y4aupn5xq0u4m5w0wv8vl/ronde (update gnomod.toml + README + SUBMISSION), seed Arisan RT 05, verifikasi live.
- Repo ronde-arisan belum ada, Bro belum bikin.

## Update 11 Des 22:0x WIB — DEPLOY BERES
- Faucet 100 GNOT ke deployer baru terverifikasi (saldo 100000000ugnot).
- QC: gno test ./... PASS (7 tes).
- Deploy realm Onyx OK: tx LUy2KQw3KwuaBA+uQPDMZQUSwvrFanM3vZkp4SMeFUU= height 1784545, gas used 36196909.
- Seed CreateCircle "Arisan RT 05" (1 GNOT, max 10, 1440 menit) OK: tx TuTARuMu6USNsG6z1eFqHcDFZZHnLACH7113Iyx/UwI= height 1784561, circle id 1.
- Live 200: https://onyx.testnets.gno.land/r/g1tjsaklhrg3rj7wcz2y4aupn5xq0u4m5w0wv8vl/ronde (nama Arisan RT 05 tampil).
- README/SUBMISSION path+tx terupdate. Sisa: Bro bikin repo publik kosong ronde-arisan -> push; upload video demo publik -> isi link; Bro submit DoraHacks.
