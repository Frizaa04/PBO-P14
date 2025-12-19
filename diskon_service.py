import pdb

class DiskonCalculator:
    """Menghitung harga akhir setelah diskon"""
    def hitung_diskon(self, harga_awal: float, persentase_diskon: int)-> float:
        #pdb.set_trace() # <-- untuk debugging: tempatkan disini
        # --- BUG LOGIKA DISINI ---
        # Persentase tidak dibagi 100, sehingga diskon 10% dihitung sebagai 1000%]
        # jumlah_diskon = harga_awal * persentase diskkon

        # code perbaikan
        jumlah_diskon = harga_awal * persentase_diskon / 100

        harga_akhir = harga_awal - jumlah_diskon

        # BUG: ppn 10% yang dihitung dua kali 
        ppn = harga_akhir * 0.10
        harga_setelah_ppn = harga_akhir + ppn
        #harga_setelah_ppn += ppn #-> Bug yang disengaja

        return harga_setelah_ppn

# Uji coba (ini adalah test yang akan gagal)
if __name__ == "__main__":
    calc =  DiskonCalculator()
    hasil = calc.hitung_diskon(1000,10)
    print(f"hasil: {hasil}")
    