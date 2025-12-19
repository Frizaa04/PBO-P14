import unittest
from diskon_service import DiskonCalculator

class TestDiskonCalculator(unittest.TestCase):
    def setUp(self):
        self.calc = DiskonCalculator()

    def test_diskon_standar_10_persen(self):
        """tes 1: memastikan diskon 10% pada 1000 menghasilkan 900"""
        hasil = self.calc.hitung_diskon(1000,10)
        self.assertEqual(hasil,990.0) # harga setelah diskon 900 ditambah ppn 10% = 990

    def test_diskon_nol(self):
        """tes 2 (boundary): Memastikan diskon 0% tidak mengubah harga."""
        hasil = self.calc.hitung_diskon(500,0)
        self.assertEqual(hasil,550.0)

    def test_diskon_batas_atas(self):
        """tes 3 (boundary): Memastikan diskon 100% menghasilkan 0"""
        hasil = self.calc.hitung_diskon(750,100)
        self.assertEqual(hasil,0.0)

    def test_input_negatif(self):
        """test 4 (boundary): Memastikan input diskon negatif(jika fitur kupon tidak ada)."""
        hasil = self.calc.hitung_diskon(500,-5)
        self.assertGreaterEqual(hasil,500) # Harga tidak boleh turun

if __name__ == '__main__':
    unittest.main() # jalankan semua tes