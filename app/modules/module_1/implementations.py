from app.modules.module_1.base import GameBase
from app.modules.module_1.repository import GameRepository

# Tek oyunculu modun özelliklerini belirleyen alt sınıf.
class SinglePlayerGame(GameBase):
    # Temel değerleri base.py'den çeker. Bölüm sayısını ise kendisine verilen değere göre günceller.
    def __init__(self,game_id, title, genre, min_tier, chapter_count, play_count=0, status="draft"):
        super().__init__(game_id,title,genre,min_tier,play_count,status)
        self.chapter_count = chapter_count

    # Bölüm sayısını döndürür.
    @property
    def chapter_count(self):
        return self._chapter_count

    # Bölüm sayısının pozitif tam sayı olduğunu doğrulayıp günceller.
    @chapter_count.setter
    def chapter_count(self,deger):
        if not GameBase.sayi_gecerli_mi(deger):
            raise ValueError("Bölüm sayısı pozitif tam sayı olmalı.")
        self._chapter_count = deger

    # Tek oyunculu mod için gerekli sistem gereksinimlerini döndürür.
    def sistem_gereksinimleri(self):
        sozluk = {}
        depolama = 15 + self.chapter_count * 2
        if self.chapter_count > 15:
            ram = 16
        else:
            ram = 8
        sozluk["depolama_gb"] = depolama
        sozluk["ram_gb"] = ram
        sozluk["bolum_sayisi"] = self.chapter_count
        return sozluk

    # Tek oyunculu mod hakkında bilgi verir.
    def oyun_bilgisi(self):
        return f"[Tek Oyunculu] #{self.game_id} : Oyun adı : {self.title} - Türü : {self.genre} - Üyelik Gereksinimi : {self.min_tier} - Bölüm Sayısı : {self.chapter_count} - Oynanma Sayısı : {self.play_count} - Durum : {self.status}"

    # Oyun hakkında bilgileri sözlük olarak döndürür.
    def sozluk_yap(self):
        veri = super().sozluk_yap()
        veri["tur"] = "singleplayer"
        veri["chapter_count"] = self.chapter_count
        return veri

    # Sözlüğü nesne olarak döndürür.
    @classmethod
    def sozlukten_olustur(cls,veri):
        if not isinstance(veri,dict):
            raise TypeError("Geçersiz veri tipi.")
        return cls(veri["game_id"], veri["title"], veri["genre"], veri["min_tier"], veri["chapter_count"], veri.get("play_count",0), veri.get("status","draft"))
        

# Çok oyunculu modun özelliklerini belirleyen alt sınıf.
class MultiplayerGame(GameBase):
    # Temel değerleri base.py'den çeker. Maks oyuncu sayısını ise kendisine verilen değere günceller.
    def __init__(self,game_id, title, genre, min_tier, max_players, play_count=0, status="draft"):
        super().__init__(game_id,title,genre,min_tier,play_count,status)   
        self.max_players = max_players

    # Oyuncu sayısını döndürür.
    @property
    def max_players(self):
        return self._max_players

    # Oyuncu sayısının 1'den büyük tam sayı olduğunu doğrular ve günceller.
    @max_players.setter
    def max_players(self,deger):
        if not GameBase.sayi_gecerli_mi(deger,minimum=2):
            raise ValueError("Oyuncu sayısı 1'den büyük tam sayı olmalı.")
        self._max_players = deger

    # Çok oyunculu mod için gerekli sistem gereksinimlerini döndürür.
    def sistem_gereksinimleri(self):
        sozluk = {}
        internet = 10 + self.max_players * 2
        ram = min(64, 8 + self.max_players)
        sozluk["internet_mbps"] = internet
        sozluk["ram_gb"] = ram
        sozluk["maks_oyuncu"] = self.max_players
        sozluk["cevrimici_baglanti"] = True
        return sozluk

    # Çok oyunculu mod hakkında bilgi verir.
    def oyun_bilgisi(self):
        return f"[Çok Oyunculu] #{self.game_id} : Oyun Adı : {self.title} - Oyun Türü : {self.genre} - Üyelik Gereksinimi : {self.min_tier} - Oynama Sayısı: {self.play_count} - Durum : {self.status} - Max Oyuncu Sayısı : {self.max_players}"

    # Oyun hakkında bilgileri sözlük olarak döndürür.
    def sozluk_yap(self):
        veri = super().sozluk_yap()
        veri["tur"] = "multiplayer"
        veri["max_players"] = self.max_players
        return veri

    # Sözlüğü nesne olarak döndürür.
    @classmethod
    def sozlukten_olustur(cls,veri):
        if not isinstance(veri,dict):
            raise TypeError("Geçersiz veri tipi.")
        return cls(veri["game_id"], veri["title"], veri["genre"], veri["min_tier"], veri["max_players"], veri.get("play_count",0), veri.get("status","draft"))
        

# VR Modun özelliklerini belirleyen alt sınıf.
class VirtualRealityGame(GameBase):
    # Temel değerleri base.py'den çeker. Gerekli VR gözlük türünü ise kendisine verilen değere göre günceller.
    def __init__(self,game_id, title, genre, min_tier, required_vr_headset, play_count=0, status="draft"):
        super().__init__(game_id,title,genre,min_tier,play_count,status)   
        self.required_vr_headset = required_vr_headset

    # Gerekli VR gözlük türünü döndürür.
    @property
    def required_vr_headset(self):
        return self._required_vr_headset

    # VR Gözlük türünün geçerli olduğunu doğrular ve günceller.
    @required_vr_headset.setter
    def required_vr_headset(self,deger):
        if not GameBase.metin_gecerli_mi(deger):
            raise ValueError("Gerekli VR gözlük bilgisi boş olamaz.")
        self._required_vr_headset = deger.strip()

    # VR Mod için gerekli sistem gereksinimlerini döndürür.
    def sistem_gereksinimleri(self):
        sozluk = {}
        ekran_karti = "RTX 3060"
        ram = 32
        gerekli_gozluk = self.required_vr_headset
        sozluk["ekran_karti"] = ekran_karti
        sozluk["ram_gb"] = ram
        sozluk["gerekli_gozluk"] = gerekli_gozluk
        return sozluk

    # VR Mod hakkında bilgi verir.
    def oyun_bilgisi(self):
        return f"[VR] #{self.game_id} : Oyun adı : {self.title} - Oyun Türü : {self.genre} - Minimum Üyelik Gereksinimi : {self.min_tier} - Oynama Sayısı : {self.play_count} - Durum : {self.status} - Gerekli VR Gözlüğü : {self.required_vr_headset}"

    # Oyun hakkında bilgileri sözlük olarak döndürür.
    def sozluk_yap(self):
        veri = super().sozluk_yap()
        veri["tur"] = "vr"
        veri["required_vr_headset"] = self.required_vr_headset
        return veri

    # Sözlüğü nesne olarak döndürür.
    @classmethod
    def sozlukten_olustur(cls,veri):
        if not isinstance(veri,dict):
            raise TypeError("Geçersiz veri tipi.")
        return cls(veri["game_id"], veri["title"], veri["genre"], veri["min_tier"], veri["required_vr_headset"], veri.get("play_count",0), veri.get("status","draft"))
        

# Oyunlar üzerinde işlem yapılmasını sağlayan sınıf.
class CatalogService:
    # Gerekli depo bilgilerini alır.
    def __init__(self,repository):
        if not isinstance(repository,GameRepository):
            raise TypeError("Geçersiz bir depo türü verdiniz.")
        self._repository = repository

    # Depoya oyun eklemeyi sağlar.
    def oyun_ekle(self,oyun):
        self._repository.ekle(oyun)
        return oyun

    # Depodaki oyunları türe göre listeleyip döndürür.
    def ture_gore_listele(self,genre):
        return self._repository.ture_gore_listele(genre)

    # Depodaki oyunun bilgilerini günceller.
    def oyun_guncelle(self,game_id,title=None,genre=None,min_tier=None):
        oyun = self._repository.id_ile_bul(game_id)
        if oyun.status == "removed":
            raise ValueError("Kaldırılmış oyun hakkında işlem yapılamaz.")
        if title is not None:
            oyun.title = title
        if genre is not None:
            oyun.genre = genre
        if min_tier is not None:
            oyun.min_tier = min_tier
        return oyun

    # Oyunun durumunu 'published' yapar.
    def oyunu_yayinla(self,game_id):
        return self.durum_degistir(game_id,durum="published")

    # Oyunun durumunu 'maintenance' yapar.
    def oyunu_bakima_al(self,game_id):
        return self.durum_degistir(game_id,durum="maintenance")

    # Oyunun durumunu 'removed' yapar.
    def oyunu_kaldir(self,game_id):
        return self.durum_degistir(game_id,durum="removed")

    # Durum değiştirmeyi sağlayan yardımcı method.
    def durum_degistir(self,game_id,durum):
        oyun = self._repository.id_ile_bul(game_id)
        if oyun.status == "removed":
            raise ValueError("Kaldırılmış oyun hakkında işlem yapılamaz.")
        oyun.status = durum
        return oyun

    # Verilen kelime geçerliyse depodaki oyun isimleriyle karşılaştırıp eşleşenleri liste halinde döndürür.
    def basliga_gore_ara(self,kelime):
        if not GameBase.metin_gecerli_mi(kelime):
            raise ValueError("Geçersiz bir kelime girdiniz.")
        bulunanlar = []
        aranan = kelime.strip().lower()
        for oyun in self._repository.tumunu_getir():
            if aranan in oyun.title.lower():
                bulunanlar.append(oyun)
        return bulunanlar

    # 'published' durumundaki oyunların oynanma sayısını +1 arttırır
    def oyun_oynat(self,game_id):
        oyun = self._repository.id_ile_bul(game_id)
        if oyun.status == "published":
            oyun.play_count += 1
            return oyun
        else:
            raise ValueError("Yalnızca yayındaki oyunlar oynanabilir.")

    # En cok oynanan oyunları sıralar ve bilgileriyle beraber döndürür.
    def en_cok_oynananlar_raporu(self, limit=5):
        if not GameBase.sayi_gecerli_mi(limit):
            raise ValueError("0'dan büyük bir tam sayı girmeniz gerek.")
        kalan_oyunlar = self._repository.tumunu_getir()
        rapor = []
        while len(kalan_oyunlar) > 0 and len(rapor) < limit:
            en_buyuk = kalan_oyunlar[0]
            for oyun in kalan_oyunlar:
                if oyun.play_count > en_buyuk.play_count:
                    en_buyuk = oyun
            rapor.append(en_buyuk.oyun_bilgisi())
            kalan_oyunlar.remove(en_buyuk)
        return rapor