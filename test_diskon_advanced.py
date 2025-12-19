import unittest
from diskon_service import DiskonCalculator

class TestDiskonLanjut(unittest.TestCase):
    def setUp(self):
        self.calc = DiskonCalculator()

    def test_diskon_float_33_persen(self):
        """
        tes 5: Diskon 33% pada 999
        """
        hasil = self.calc.hitung_diskon(999,33)
        self.assertAlmostEqual(hasil,736.262, places=2)

    def test_harga_awal_nol(self):
        """
        Tes 6 : edge case  harga awal 0
        """
    
        hasil  = self.calc.hitung_diskon(0,50)
        self.assertEqual(hasil, 0.0)

if __name__ == "__main__":
    unittest.main()