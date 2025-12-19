**ALUR SEDERHANA**
1. Pertama kita akan menjalan program di file diskon service dan program akan berhenti di pdb.set.trace()

2. Kita akan menggunakan n untuk mencari untuk lanjut mengecek variabel-variabel selanjutnya.

3. Setelah menemukan harga_setelah_ppn += ppn dan kita panggil variabel harga_setelah_ppn dengan cara p [variabel] dan dia akan menjadi 990. 

4. lakukan n sekali lagi maka akan berhenti di return

5. setelah itu kita cek  harga_setelah_ppn lagi dan akan terjadi bug dimana kita menambahkan lagi ppn kedalam harganya jadi ppnnya double sekarang.

6. solusinya  kita hilangkan penambahan  ppn kedua jadi harganya kebali ke 990.

**ALUR DALAM PENCARIAN BUG**
1. Jalankan Program.
    Berhenti di pdb.set_trace()

2. Lakukan n pada  pdb
    Berhenti di jumlah_diskon = harga_awal * persentase_diskon / 100

3. Lakukan n hingga berheti di harga_setelah_ppn += ppn dan jalankan p [harga_setelah_ppn lagi]
    Hasilnya 990

4. Lanjut ke return
    Hasil 1080 (Kesalahan berpikir)