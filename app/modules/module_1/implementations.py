from app.modules.module_1.base import GameBase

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