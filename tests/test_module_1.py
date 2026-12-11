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

    # Kullanıcının üyelik seviyesine göre oynayabileceği oyunları deneyen test.
    def test_uygun_oyunlari_getir(self):
        oyun1 = SinglePlayerGame(1,"Escape From Library","Parkour",1,4,status="published")
        oyun2 = MultiplayerGame(2,"Chained Together","Adventure",2,4,status="published")
        oyun3 = VirtualRealityGame(3,"Beat Saber","VR",3,"Meta Quest 3",status="published")
        oyun4 = SinglePlayerGame(4,"Dont Starve","Adventure",1,6)
        self.servis.oyun_ekle(oyun1)
        self.servis.oyun_ekle(oyun2)
        self.servis.oyun_ekle(oyun3)
        self.servis.oyun_ekle(oyun4)
        self.assertEqual(len(self.servis.uygun_oyunlari_getir(1)),1)
        self.assertIn(oyun1,self.servis.uygun_oyunlari_getir(1))
        self.assertNotIn(oyun4,self.servis.uygun_oyunlari_getir(1))
        self.assertEqual(len(self.servis.uygun_oyunlari_getir(2)),2)
        self.assertIn(oyun1,self.servis.uygun_oyunlari_getir(2))
        self.assertIn(oyun2,self.servis.uygun_oyunlari_getir(2))
        self.assertNotIn(oyun4,self.servis.uygun_oyunlari_getir(2))
        self.assertEqual(len(self.servis.uygun_oyunlari_getir(3)),3)
        self.assertIn(oyun1,self.servis.uygun_oyunlari_getir(3))
        self.assertIn(oyun2,self.servis.uygun_oyunlari_getir(3))
        self.assertIn(oyun3,self.servis.uygun_oyunlari_getir(3))
        self.assertNotIn(oyun4,self.servis.uygun_oyunlari_getir(3))
        for hatali in [0,-1,True,"iki"]:
            with self.assertRaises(ValueError):
                self.servis.uygun_oyunlari_getir(hatali)

    # Birden fazla kritere göre arama yapmayı deneyen test.
    def test_gelismis_ara(self):
        oyun1 = SinglePlayerGame(1,"Hades","Action",1,10,status="published")
        oyun2 = SinglePlayerGame(2,"Hollow Knight","Action",1,12,status="draft")
        oyun3 = MultiplayerGame(3,"Helldivers 2","Action",3,4,status="published")
        oyun4 = StrategyGame(4,"Civilization","Strategy",1,64,status="published")
        self.servis.oyun_ekle(oyun1)
        self.servis.oyun_ekle(oyun2)
        self.servis.oyun_ekle(oyun3)
        self.servis.oyun_ekle(oyun4)
        self.assertEqual(len(self.servis.gelismis_ara()),4)
        aksiyon = self.servis.gelismis_ara(genre="action")
        self.assertEqual(len(aksiyon),3)
        self.assertNotIn(oyun4,aksiyon)
        filtreli = self.servis.gelismis_ara(genre="Action",status="published",max_tier=2)
        self.assertEqual(filtreli,[oyun1])
        self.assertEqual(self.servis.gelismis_ara(status="removed"),[])
        with self.assertRaises(ValueError):
            self.servis.gelismis_ara(genre="")
        with self.assertRaises(ValueError):
            self.servis.gelismis_ara(status="yanlis")
        with self.assertRaises(ValueError):
            self.servis.gelismis_ara(status=123)
        with self.assertRaises(ValueError):
            self.servis.gelismis_ara(max_tier=0)

    # Boş ve dolu katalog için istatistik raporunu deneyen test.
    def test_katalog_istatistikleri(self):
        bos = self.servis.katalog_istatistikleri()
        self.assertEqual(bos["toplam_oyun"],0)
        self.assertEqual(bos["toplam_oynanma"],0)
        self.assertIsNone(bos["en_populer_oyun"])
        oyun1 = SinglePlayerGame(1,"Hades","Action",1,10,status="published")
        oyun2 = MultiplayerGame(2,"Valorant","FPS",1,10,status="published")
        oyun3 = VirtualRealityGame(3,"Beat Saber","VR",1,"Meta Quest 3",status="maintenance")
        oyun4 = StrategyGame(4,"Chess","Strategy",1,8,status="removed")
        oyun5 = SinglePlayerGame(5,"Celeste","Action",1,9,status="draft")
        for o in [oyun1,oyun2,oyun3,oyun4,oyun5]:
            self.servis.oyun_ekle(o)
        self.servis.oyun_oynat(oyun1.game_id)
        self.servis.oyun_oynat(oyun1.game_id)
        self.servis.oyun_oynat(oyun1.game_id)
        self.servis.oyun_oynat(oyun2.game_id)
        ist = self.servis.katalog_istatistikleri()
        self.assertEqual(ist["toplam_oyun"],5)
        self.assertEqual(ist["toplam_oynanma"],4)
        self.assertEqual(ist["durum_dagilimi"]["published"],2)
        self.assertEqual(ist["durum_dagilimi"]["draft"],1)
        self.assertEqual(ist["durum_dagilimi"]["maintenance"],1)
        self.assertEqual(ist["durum_dagilimi"]["removed"],1)
        self.assertEqual(ist["tur_dagilimi"]["Action"],2)
        self.assertEqual(ist["en_populer_oyun"],"Hades")

    # Servis üzerinden JSON yedekleme ve yükleme işlemlerini deneyen test.
    def test_katalog_yedekle_ve_yukle(self):
        oyun1 = SinglePlayerGame(1,"Hades","Action",1,10,status="published")
        oyun2 = StrategyGame(2,"Age of Empires","Strategy",2,64,status="published")
        self.servis.oyun_ekle(oyun1)
        self.servis.oyun_ekle(oyun2)
        dosya = "servis_yedek_test.json"
        try:
            kaydedilen = self.servis.katalog_yedekle(dosya)
            self.assertEqual(kaydedilen,2)
            yeni_repo = GameRepository()
            yeni_servis = CatalogService(yeni_repo)
            yuklenen = yeni_servis.katalog_yukle(dosya)
            self.assertEqual(yuklenen,2)
            self.assertEqual(yeni_servis.oyun_getir(1).title,"Hades")
            self.assertIsInstance(yeni_servis.oyun_getir(2),StrategyGame)
        finally:
            if os.path.exists(dosya):
                os.remove(dosya)
        with self.assertRaises(ValueError):
            self.servis.katalog_yedekle("")
        with self.assertRaises(ValueError):
            self.servis.katalog_yukle("   ")

    # Tüm oyun alt sınıflarının aynı arayüz üzerinden çok biçimli çalışmasını deneyen test.
    def test_cok_bicimlilik(self):
        oyunlar = [
            SinglePlayerGame(1,"Hades","Action",1,20,status="published"),
            MultiplayerGame(2,"Valorant","FPS",1,10,status="published"),
            VirtualRealityGame(3,"Alyx","VR",1,"Meta Quest 3",status="published"),
            StrategyGame(4,"Civilization","Strategy",2,64,status="published")
        ]
        for oyun in oyunlar:
            self.servis.oyun_ekle(oyun)
        bilgiler = [oyun.oyun_bilgisi() for oyun in self.repo.tumunu_getir()]
        gereksinimler = [oyun.sistem_gereksinimleri() for oyun in self.repo.tumunu_getir()]
        sozlukler = [oyun.sozluk_yap() for oyun in self.repo.tumunu_getir()]
        self.assertEqual(len(bilgiler),4)
        self.assertEqual(len(gereksinimler),4)
        self.assertEqual(len(sozlukler),4)
        for bilgi in bilgiler:
            self.assertIsInstance(bilgi,str)
        for ger in gereksinimler:
            self.assertIn("ram_gb",ger)
        self.assertEqual([s["tur"] for s in sozlukler],["singleplayer","multiplayer","vr","strategy"])

    # Servis ve depo yardımcı metotları ile sınır durumlarını deneyen test.
    def test_servis_yardimcilari_ve_sinir_durumlari(self):
        with self.assertRaises(TypeError):
            CatalogService("yanlis depo")
        oyun1 = SinglePlayerGame(1,"Portal","Puzzle",1,8,status="maintenance")
        oyun2 = MultiplayerGame(2,"Dota 2","MOBA",1,10,status="published")
        self.servis.oyun_ekle(oyun1)
        self.servis.oyun_ekle(oyun2)
        self.assertEqual(self.repo.toplam_kayit(),2)
        self.assertFalse(self.servis.oyun_yayinda_mi(1))
        self.assertTrue(self.servis.oyun_yayinda_mi(2))
        self.assertEqual(self.servis.duruma_gore_listele("maintenance"),[oyun1])
        with self.assertRaises(InvalidGameStateError):
            self.servis.oyun_oynat(1)
        self.servis.oyun_guncelle(1)
        self.assertEqual(oyun1.title,"Portal")
        with self.assertRaises(ValueError):
            self.servis.oyun_guncelle(1,title="")
        with self.assertRaises(ValueError):
            self.servis.oyun_guncelle(1,min_tier=0)
        with self.assertRaises(ValueError):
            self.servis.basliga_gore_ara("   ")
        self.servis.oyun_sil(1)
        self.assertEqual(self.repo.toplam_kayit(),1)
        with self.assertRaises(GameNotFoundError):
            self.servis.oyun_getir(1)
        self.repo.temizle()
        self.assertEqual(self.repo.toplam_kayit(),0)

    # Toplu yayınlama, tekil oyun istatistiği ve str çıktısını deneyen test.
    def test_toplu_yayinla_ve_oyun_istatistigi(self):
        oyun1 = SinglePlayerGame(1,"Hades","Action",1,10)
        oyun2 = MultiplayerGame(2,"Valorant","FPS",2,10)
        oyun3 = StrategyGame(3,"Chess","Strategy",1,8,status="removed")
        for oyun in [oyun1,oyun2,oyun3]:
            self.servis.oyun_ekle(oyun)
        with self.assertRaises(TypeError):
            self.servis.toplu_yayinla("1,2")
        with self.assertRaises(InvalidGameStateError):
            self.servis.toplu_yayinla([1,3])
        self.assertEqual(oyun1.status,"draft")
        yayinlananlar = self.servis.toplu_yayinla([1,2])
        self.assertEqual(len(yayinlananlar),2)
        self.assertEqual(oyun1.status,"published")
        self.assertEqual(oyun2.status,"published")
        detay = self.servis.oyun_istatistigi(1)
        self.assertEqual(detay["title"],"Hades")
        self.assertTrue(detay["yayinda_mi"])
        self.assertIn("depolama_gb",detay["gereksinimler"])
        self.assertEqual(str(oyun1),oyun1.oyun_bilgisi())

    # Tier dağılım raporu ve yardımcı doğrulama uç değerlerini deneyen test.
    def test_tier_raporu_ve_dogrulama_uclari(self):
        self.assertEqual(self.servis.tier_raporu(),{})
        oyun1 = SinglePlayerGame(1,"Hades","Action",1,10)
        oyun2 = MultiplayerGame(2,"Valorant","FPS",1,10)
        oyun3 = VirtualRealityGame(3,"Alyx","VR",3,"Meta Quest 3")
        for oyun in [oyun1,oyun2,oyun3]:
            self.servis.oyun_ekle(oyun)
        rapor = self.servis.tier_raporu()
        self.assertEqual(rapor[1],2)
        self.assertEqual(rapor[3],1)
        with self.assertRaises(KeyError):
            SinglePlayerGame.sozlukten_olustur({"game_id":1})
        self.assertFalse(GameBase.sayi_gecerli_mi(True))
        self.assertFalse(GameBase.sayi_gecerli_mi(False,minimum=0))
        self.assertTrue(GameBase.sayi_gecerli_mi(0,minimum=0))
        self.assertFalse(GameBase.metin_gecerli_mi("   "))
        self.assertFalse(GameBase.metin_gecerli_mi(None))
        self.assertTrue(GameBase.metin_gecerli_mi("  Test  "))

if __name__ == "__main__":
    unittest.main()