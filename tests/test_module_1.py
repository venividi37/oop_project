import unittest
from app.modules.module_1.base import GameBase
from app.modules.module_1.implementations import SinglePlayerGame, MultiplayerGame, VirtualRealityGame, CatalogService
from app.modules.module_1.repository import GameRepository

# Modulleri test etmemizi sağlayacak sınıf.
class TestModule1(unittest.TestCase):
    # Kurulum.
    def setUp(self):
        self.repo = GameRepository()
        self.servis = CatalogService(self.repo)

    # Oyun oluşturma testleri
    def test_gecerli_oyun_olusturma(self):
        oyun1 = SinglePlayerGame(1," Prototype ","Adventure",1,7)
        oyun2 = MultiplayerGame(2,"Escape the Backrooms","Horror",1,4)
        oyun3 = VirtualRealityGame(3,"Half-Life: Alyx","FPS",1,"Metaquest 3")
        self.assertEqual(oyun1.title, "Prototype")
        self.assertEqual(oyun1.play_count, 0)
        self.assertEqual(oyun1.status, "draft")
        self.assertEqual(oyun2.max_players, 4)
        self.assertEqual(oyun3.required_vr_headset, "Metaquest 3")

    # Soyut sınıfın çağrılamayacağını gösteren test.
    def test_soyut_sinif_olusturulamaz(self):
        with self.assertRaises(TypeError):
            GameBase(1,"Test","Action",1)

    # Oyun verilini geçirsiz verilerle değiştirince ortaya çıkan sonuçları gösteren test.
    def test_gecersiz_oyun_verileri(self):
        oyun = SinglePlayerGame(1,"Test","Action",1,4)
        oyun2 = MultiplayerGame(2,"Multi_Test","Horror",1,8)
        oyun3 = VirtualRealityGame(3,"VR_Test","RPG",1,"Metaquest 3")
        with self.assertRaises(ValueError):
            oyun.game_id = 0
        with self.assertRaises(ValueError):
            oyun.game_id = -1
        with self.assertRaises(ValueError):
            oyun.game_id = ""
        with self.assertRaises(ValueError):
            oyun.game_id = None
        with self.assertRaises(ValueError):
            oyun.title = None
        with self.assertRaises(ValueError):
            oyun.title = ""
        with self.assertRaises(ValueError):
            oyun.genre = None
        with self.assertRaises(ValueError):
            oyun.genre = ""
        with self.assertRaises(ValueError):
            oyun.min_tier = 0
        with self.assertRaises(ValueError):
            oyun.play_count = -1
        with self.assertRaises(ValueError):
            oyun.status = "yanlis"
        with self.assertRaises(ValueError):
            oyun.chapter_count = 0
        with self.assertRaises(ValueError):
            oyun2.max_players = -1
        with self.assertRaises(ValueError):
            oyun3.required_vr_headset = ""

    # Alt sınıf methodlarını deneyen test.
    def test_alt_sinif_methodlari(self):
        oyun1 = SinglePlayerGame(1,"Hades","Action",1,20)
        oyun2 = MultiplayerGame(2,"Valorant","FPS",1,10)
        oyun3 = VirtualRealityGame(3,"Alyx","VR",1,"Metaquest 3")
        g1 = oyun1.sistem_gereksinimleri()
        self.assertEqual(g1["ram_gb"],16)
        self.assertEqual(g1["depolama_gb"],55)
        g2 = oyun2.sistem_gereksinimleri()
        self.assertEqual(g2["internet_mbps"],30)
        self.assertEqual(g2["ram_gb"],18)
        self.assertEqual(g2["cevrimici_baglanti"],True)
        g3 = oyun3.sistem_gereksinimleri()
        self.assertEqual(g3["gerekli_gozluk"],"Metaquest 3")
        self.assertEqual(g3["ram_gb"],32)
        self.assertIn("Hades",oyun1.oyun_bilgisi())
        self.assertIn("Valorant",oyun2.oyun_bilgisi())
        self.assertIn("Alyx",oyun3.oyun_bilgisi())

if __name__ == "__main__":
    unittest.main()