import unittest, os, json
from app.modules.module_1.base import GameBase
from app.modules.module_1.implementations import SinglePlayerGame, MultiplayerGame, VirtualRealityGame, StrategyGame, CatalogService
from app.modules.module_1.repository import GameRepository
from app.modules.module_1.exceptions import GameNotFoundError, DuplicateGameError, InvalidGameStateError, InvalidGameDataError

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

    # Eklenen oyunu çağıran test.
    def test_repository_ekle_ve_bul(self):
        oyun1 = SinglePlayerGame(1,"Undertale","Indie",1,6)
        oyun2 = MultiplayerGame(2,"Minecraft","Sandbox",1,4)
        oyun3 = VirtualRealityGame(3,"Pavlov","FPS",1,"Metaquest 3")
        self.repo.ekle(oyun1)
        self.repo.ekle(oyun2)
        self.repo.ekle(oyun3)
        g1 = self.repo.id_ile_bul(oyun1.game_id)
        self.assertEqual(g1.game_id,1)
        g2 = self.repo.id_ile_bul(oyun2.game_id)
        self.assertEqual(g2.game_id,2)
        g3 = self.repo.id_ile_bul(oyun3.game_id)
        self.assertEqual(g3.game_id,3)
        g4 = self.repo.tumunu_getir()
        self.assertEqual(len(g4),3)

    # Eklenen oyunu silen test.
    def test_repository_sil(self):
        oyun = SinglePlayerGame(1,"Undertale","Indie",1,6)
        self.repo.ekle(oyun)
        self.repo.sil(oyun.game_id)
        self.assertEqual(len(self.repo.tumunu_getir()),0)
        with self.assertRaises(ValueError):
            self.repo.id_ile_bul(oyun.game_id)

    # Repodaki hataları deneyen test.
    def test_repository_hatalari(self):
        oyun1 = SinglePlayerGame(1,"Undertale","Indie",1,6) 
        oyun2 = MultiplayerGame(1,"Minecraft","Sandbox",1,4)
        self.repo.ekle(oyun1)
        with self.assertRaises(TypeError):
            self.repo.ekle("rastgele yazı")
        with self.assertRaises(ValueError):
            self.repo.ekle(oyun2)
        with self.assertRaises(ValueError):
            self.repo.sil(999)
        with self.assertRaises(ValueError):
            self.repo.sil(0)
        with self.assertRaises(ValueError):
            self.repo.sil(-1)
        with self.assertRaises(ValueError):
            self.repo.id_ile_bul(999)
        with self.assertRaises(ValueError):
            self.repo.id_ile_bul(0)
        with self.assertRaises(ValueError):
            self.repo.id_ile_bul(-1)

    # Filtreleri deneyen test.
    def test_repository_filtreleme(self):
        oyun1 = SinglePlayerGame(1,"Hades","Action",1,20)
        oyun2 = MultiplayerGame(2,"Helldivers 2","Action",1,10,status="published")
        oyun3 = VirtualRealityGame(3,"Dungeons of Eternity","RPG",1,"Metaquest 3",status="published")
        self.repo.ekle(oyun1)
        self.repo.ekle(oyun2)
        self.repo.ekle(oyun3)
        sonuc = self.repo.ture_gore_listele("action")
        self.assertEqual(len(sonuc),2)
        self.assertIn(oyun1,sonuc)
        self.assertIn(oyun2,sonuc)
        self.assertNotIn(oyun3,sonuc)
        self.assertEqual(self.repo.ture_gore_listele("spor"),[])
        with self.assertRaises(ValueError):
            self.repo.ture_gore_listele("")
        yayindekiler = self.repo.duruma_gore_filtrele("published")
        self.assertEqual(len(yayindekiler),2)
        self.assertIn(oyun2,yayindekiler)
        self.assertIn(oyun3,yayindekiler)
        self.assertNotIn(oyun1,yayindekiler)
        with self.assertRaises(ValueError):
            self.repo.duruma_gore_filtrele("")
        with self.assertRaises(ValueError):
            self.repo.duruma_gore_filtrele("geçersiz durum")

    # Eklenen oyunun durumunu değiştiren test.
    def test_durum_gecisleri(self):
        oyun = SinglePlayerGame(1,"Undertale","Indie",1,6)
        self.servis.oyun_ekle(oyun)
        self.assertEqual(oyun.status,"draft")
        self.servis.oyunu_yayinla(oyun.game_id)
        self.assertEqual(oyun.status,"published")
        self.servis.oyunu_bakima_al(oyun.game_id)
        self.assertEqual(oyun.status,"maintenance")
        self.servis.oyunu_yayinla(oyun.game_id)
        self.assertEqual(oyun.status,"published")
        self.servis.oyunu_kaldir(oyun.game_id)
        self.assertEqual(oyun.status,"removed")

    # Kaldırılmış oyun hakkında işlem yapan test.
    def test_kaldirilmis_oyun_hatalari(self):
        oyun = SinglePlayerGame(1,"Undertale","Indie",1,6)
        self.servis.oyun_ekle(oyun)
        self.servis.oyunu_kaldir(oyun.game_id)
        with self.assertRaises(ValueError):
            self.servis.oyunu_yayinla(oyun.game_id)
        with self.assertRaises(ValueError):
            self.servis.oyunu_bakima_al(oyun.game_id)
        with self.assertRaises(ValueError):
            self.servis.oyun_guncelle(oyun.game_id,title="Undertale 2")
        with self.assertRaises(ValueError):
            self.servis.oyun_oynat(oyun.game_id)

    # Eklenen oyunun bilgilerini güncelleyen test.
    def test_oyun_guncelle(self):
        oyun = SinglePlayerGame(1,"Undertale","Indie",1,6)
        self.servis.oyun_ekle(oyun)
        self.servis.oyun_guncelle(oyun.game_id,title="Undertale 2",min_tier=2)
        self.assertEqual(oyun.genre,"Indie")
        self.assertEqual(oyun.title,"Undertale 2")
        self.assertEqual(oyun.min_tier,2)

    # Girilen kelimeye göre repoda eşleşen oyunu bulan test.
    def test_basliga_gore_ara(self):
        oyun1 = SinglePlayerGame(1,"Cyberpunk 2077","Adventure",1,12)
        oyun2 = SinglePlayerGame(2,"Cyber Shadow","Action",1,8)
        oyun3 = SinglePlayerGame(3,"Undertale","Indie",1,6)
        self.servis.oyun_ekle(oyun1)
        self.servis.oyun_ekle(oyun2)
        self.servis.oyun_ekle(oyun3)
        sonuc = self.servis.basliga_gore_ara("cyber")
        self.assertEqual(len(sonuc),2)
        self.assertIn(oyun1,sonuc)
        self.assertIn(oyun2,sonuc)
        self.assertNotIn(oyun3,sonuc)
        self.assertEqual(self.servis.basliga_gore_ara("valorant"),[])
        with self.assertRaises(ValueError):
            self.servis.basliga_gore_ara("")

    # Eklenen oyunları oynatıp raporlayan test.
    def test_oyun_oynat_ve_rapor(self):
        oyun1 = SinglePlayerGame(1,"Cyberpunk 2077","Adventure",1,12)
        oyun2 = SinglePlayerGame(2,"Cyber Shadow","Action",1,8,status="published")
        oyun3 = SinglePlayerGame(3,"Undertale","Indie",1,6,status="published")
        oyun4 = MultiplayerGame(4,"Helldivers 2","Action",1,10,status="published")
        self.servis.oyun_ekle(oyun1)
        self.servis.oyun_ekle(oyun2)
        self.servis.oyun_ekle(oyun3)
        self.servis.oyun_ekle(oyun4)
        with self.assertRaises(ValueError):
            self.servis.oyun_oynat(oyun1.game_id)
        self.servis.oyun_oynat(oyun2.game_id)
        self.servis.oyun_oynat(oyun2.game_id)
        self.servis.oyun_oynat(oyun2.game_id)
        self.servis.oyun_oynat(oyun3.game_id)
        self.servis.oyun_oynat(oyun4.game_id)
        self.servis.oyun_oynat(oyun4.game_id) 
        rapor = self.servis.en_cok_oynananlar_raporu(limit=2)
        self.assertEqual(len(rapor),2)
        self.assertIn(oyun2.title,rapor[0])
        self.assertIn(oyun4.title,rapor[1])
        with self.assertRaises(ValueError):
            self.servis.en_cok_oynananlar_raporu(limit=0)

    # Dosya sistemini ve sınıf methodlarını deneyen test.
    def test_json_ve_classmethod(self):
        oyun1 = SinglePlayerGame(1," Prototype ","Adventure",1,7)
        oyun2 = MultiplayerGame(2,"Escape the Backrooms","Horror",1,4)
        oyun3 = VirtualRealityGame(3,"Half-Life: Alyx","FPS",1,"Metaquest 3")
        oyun4 = StrategyGame(4,"Age of Empires","Strategy",1,64)
        dosya = "gecici_test.json"
        self.servis.oyun_ekle(oyun1)
        self.servis.oyun_ekle(oyun2)
        self.servis.oyun_ekle(oyun3)
        self.servis.oyun_ekle(oyun4)
        self.assertEqual(len(GameBase.desteklenen_durumlar()),4)
        self.assertIn("draft", GameBase.desteklenen_durumlar())
        self.assertIn("published", GameBase.desteklenen_durumlar())
        self.assertIn("maintenance", GameBase.desteklenen_durumlar())
        self.assertIn("removed", GameBase.desteklenen_durumlar())
        with self.assertRaises(TypeError):
            SinglePlayerGame.sozlukten_olustur("yanlış sözlük")
        with self.assertRaises(TypeError):
            MultiplayerGame.sozlukten_olustur("yanlış sözlük")
        with self.assertRaises(TypeError):
            VirtualRealityGame.sozlukten_olustur("yanlış sözlük")
        with self.assertRaises(TypeError):
            StrategyGame.sozlukten_olustur("yanlış sözlük")
        try:
            self.repo.json_kaydet(dosya)
            yeni_repo = GameRepository()
            yeni_repo.json_yukle(dosya)
        finally:
            if os.path.exists(dosya): os.remove(dosya)
        self.assertEqual(len(yeni_repo.tumunu_getir()), 4)
        y1 = yeni_repo.id_ile_bul(1)
        y2 = yeni_repo.id_ile_bul(2)
        y3 = yeni_repo.id_ile_bul(3)
        y4 = yeni_repo.id_ile_bul(4)
        self.assertEqual(y1.title, "Prototype")
        self.assertEqual(y2.max_players, 4)
        self.assertEqual(y3.required_vr_headset, "Metaquest 3")
        self.assertEqual(y4.map_size, 64)
        self.assertIsInstance(y1, SinglePlayerGame)
        self.assertIsInstance(y2, MultiplayerGame)
        self.assertIsInstance(y3, VirtualRealityGame)
        self.assertIsInstance(y4, StrategyGame)

    # Strateji türündeki oyunları deneyen test.
    def test_strategy_game(self):
        oyun1 = StrategyGame(1,"Starcraft II","Strategy",1,30)
        oyun2 = StrategyGame(2,"Age of Empires","Strategy",1,64)
        self.servis.oyun_ekle(oyun1)
        self.servis.oyun_ekle(oyun2)
        g1 = oyun1.sistem_gereksinimleri()
        self.assertEqual(g1["ram_gb"],8)
        self.assertEqual(g1["depolama_gb"],64)
        g2 = oyun2.sistem_gereksinimleri()
        self.assertEqual(g2["ram_gb"],16)
        self.assertEqual(g2["depolama_gb"],132)
        self.assertIn("Starcraft II",oyun1.oyun_bilgisi())
        self.assertIn("Age of Empires",oyun2.oyun_bilgisi())
        with self.assertRaises(ValueError):
            oyun1.map_size = 0

    # Özel hataları deneyen test.
    def test_ozel_hatalar(self):
        oyun1 = SinglePlayerGame(1," Prototype ","Adventure",1,7)
        oyun2 = MultiplayerGame(1,"Escape the Backrooms","Horror",1,4)
        self.servis.oyun_ekle(oyun1)
        with self.assertRaises(GameNotFoundError):
            self.repo.id_ile_bul(999)
        with self.assertRaises(DuplicateGameError):
            self.repo.ekle(oyun2)
        with self.assertRaises(InvalidGameStateError):
            self.servis.oyun_oynat(1)
        self.servis.oyunu_kaldir(1)
        with self.assertRaises(InvalidGameStateError):
            self.servis.oyunu_yayinla(1)

    # Json dosya sistemini deneyen test.
    def test_bozuk_json_hatalari(self):
        with self.assertRaises(FileNotFoundError):
            self.repo.json_yukle("olmayan.json")
        dosya_adi = "bozuk_test.json"
        try:
            with open(dosya_adi,"w",encoding="utf-8") as dosya:
                json.dump({"a":1}, dosya)
            with self.assertRaises(InvalidGameDataError):
                self.repo.json_yukle(dosya_adi)
            with open (dosya_adi,"w",encoding="utf-8") as dosya:
                json.dump([{"tur":"yok"}], dosya)
            with self.assertRaises(InvalidGameDataError):
                self.repo.json_yukle(dosya_adi)
        finally:
            if os.path.exists(dosya_adi):
                os.remove(dosya_adi)

if __name__ == "__main__":
    unittest.main()