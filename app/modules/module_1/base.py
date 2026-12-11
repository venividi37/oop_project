from abc import ABC, abstractmethod

# Oyun türleri için şablon görevi gören soyut sınıf.
class GameBase(ABC):
    GECERLI_DURUMLAR = ("draft", "published", "maintenance", "removed")

    # Temel değerleri başlangıç değerleriyle atar.
    def __init__(self,game_id,title,genre,min_tier,play_count=0,status="draft"):
        self.game_id = game_id
        self.title = title
        self.genre = genre
        self.min_tier = min_tier
        self.play_count = play_count
        self.status = status

    # Oyunun numarasını döndürür.
    @property
    def game_id(self):
        return self._game_id

    # Oyunun numarasının pozitif tam sayı olduğunu doğrulayıp günceller.
    @game_id.setter
    def game_id(self,deger):
        if not self.sayi_gecerli_mi(deger):
            raise ValueError("Oyun id'si pozitif tam sayı olmalı.")
        self._game_id = deger

    # Oyunun başlığını döndürür.
    @property
    def title(self):
        return self._title

    # Oyunun başlığının boş olmadığını doğrulayıp günceller.
    @title.setter
    def title(self,deger):
        if not self.metin_gecerli_mi(deger):
            raise ValueError("Başlık boş olamaz.")
        self._title = deger.strip()

    # Oyunun türünü döndürür.
    @property
    def genre(self):
        return self._genre

    # Oyunun türünün boş olmadığını doğrular ve günceller.
    @genre.setter
    def genre(self,deger):
        if not self.metin_gecerli_mi(deger):
            raise ValueError("Tür boş olamaz.")
        self._genre = deger.strip()

    # Oyun için gereken minimum üyelik seviyesini döndürür.
    @property
    def min_tier(self):
        return self._min_tier

    # Minimum üyelik seviyesinin pozitif tam sayı olduğunu doğrular ve günceller.
    @min_tier.setter
    def min_tier(self,deger):
        if not self.sayi_gecerli_mi(deger):
            raise ValueError("Minimum tier pozitif tam sayı olmalı.")
        self._min_tier = deger

    # Oyunun toplam oynanma sayısını döndürür.
    @property
    def play_count(self):
        return self._play_count

    # Oynanma sayısının negatif olmadığını doğrular ve günceller.
    @play_count.setter
    def play_count(self,deger):
        if not self.sayi_gecerli_mi(deger,minimum=0):
            raise ValueError("Oynama sayısı negatif olamaz.")
        self._play_count = deger

    # Oyunun mevcut durumunu döndürür.
    @property
    def status(self):
        return self._status

    # Oyunun durumunun desteklenen durumlardan biri olup olmadığını doğrular ve günceller.
    @status.setter
    def status(self,deger):
        if deger not in self.desteklenen_durumlar():
            raise ValueError("Desteklenen durumlar : draft, published, maintenance, removed")
        self._status = deger

    # Alt sınıfların sistem gereksinimini vermesini zorunlu kılar.
    @abstractmethod
    def sistem_gereksinimleri(self):
        pass

    # Alt sınıfların oyun hakkında bilgi vermesini zorunlu kılar.
    @abstractmethod
    def oyun_bilgisi(self):
        pass

    # Verilen sayının minimum sınıra uyan bir tam sayı olup olmadığını doğrular ve döndürür.
    @staticmethod
    def sayi_gecerli_mi(sayi,minimum=1):
        if isinstance(sayi,bool) or not isinstance(sayi,int) or sayi < minimum:
            return False
        return True

    # Verilen metnin boş olmadığını doğrular ve döndürür.
    @staticmethod
    def metin_gecerli_mi(metin):
        if not isinstance(metin,str) or len(metin.strip()) == 0:
            return False
        return True

    # Desteklenen durumları liste halinde döndürür.
    @classmethod
    def desteklenen_durumlar(cls):
        return list(cls.GECERLI_DURUMLAR)

    # Oyun hakkında bilgileri sözlük olarak döndürür.
    def sozluk_yap(self):
        return {"game_id": self.game_id, "title": self.title, "genre": self.genre, "min_tier": self.min_tier, "play_count": self.play_count, "status": self.status}

    # Nesne yazdırıldığında oyunun özet bilgisini döndürür.
    def __str__(self):
        return self.oyun_bilgisi()