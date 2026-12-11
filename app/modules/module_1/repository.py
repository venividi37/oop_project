from app.modules.module_1.base import GameBase
from app.modules.module_1.exceptions import DuplicateGameError, GameNotFoundError, InvalidGameDataError
import json

# Oyunlar hakkında işlem yapmamızı sağlayacak sınıf.
class GameRepository:
    # Oyun kayıtlarını sağlayacak boş sözlüğü başlatır.
    def __init__(self):
        self._oyunlar = {}

    # Sözlüğe yeni oyun ekler.
    def ekle(self,oyun):
        if not isinstance(oyun,GameBase):
            raise TypeError("Yalnızca GameBase türünde nesne eklenebilir.")
        if oyun.game_id in self._oyunlar:
            raise DuplicateGameError("Bu oyun zaten ekli.")
        self._oyunlar[oyun.game_id] = oyun

    # ID'ye göre sözlükten oyunu siler.
    def sil(self,game_id):
        self.id_ile_bul(game_id)
        del self._oyunlar[game_id]

    # Oyun numarasına ait bilgileri getirir.
    def id_ile_bul(self,game_id):
        if not GameBase.sayi_gecerli_mi(game_id):
            raise ValueError("Geçersiz numara girdiniz.")
        if game_id not in self._oyunlar:
            raise GameNotFoundError("Girdiğiniz numara listede yok.")
        return self._oyunlar[game_id]

    # Sözlükteki tüm oyunları getirir.
    def tumunu_getir(self):
        liste = []
        for i in self._oyunlar:
            liste.append(self._oyunlar[i])
        return liste

    # İstenilen türe ait oyunları getirir.
    def ture_gore_listele(self,genre):
        if not GameBase.metin_gecerli_mi(genre):
            raise ValueError("Geçerli bir tür girmediniz.")
        aranan = genre.strip().lower()
        liste = []
        for oyun in self._oyunlar.values():
            if aranan == oyun.genre.strip().lower():
                liste.append(oyun)
        return liste

    # İstenilen duruma ait oyunları getirir.
    def duruma_gore_filtrele(self,status):
        if not GameBase.metin_gecerli_mi(status):
            raise ValueError("Geçerli bir durum girmediniz.")
        aranan = status.strip().lower()
        liste = []
        if aranan not in GameBase.desteklenen_durumlar():
            raise ValueError("Geçerli bir durum girmediniz")
        for oyun in self._oyunlar.values():
            if aranan == oyun.status.strip().lower():
                liste.append(oyun)
        return liste

    # Oyunları dosyaya kaydeder.
    def json_kaydet(self,dosya_yolu):
        if not GameBase.metin_gecerli_mi(dosya_yolu):
            raise ValueError("Geçersiz bir dosya yolu girdiniz.")
        liste = []
        for oyun in self.tumunu_getir():
            liste.append(oyun.sozluk_yap())
        with open(dosya_yolu,"w",encoding="utf-8") as dosya:
            json.dump(liste, dosya, ensure_ascii=False, indent=2)

    # Dosyadan oyunları okur ve yükler.
    def json_yukle(self,dosya_yolu):
        from app.modules.module_1.implementations import SinglePlayerGame, MultiplayerGame, VirtualRealityGame, StrategyGame
        if not GameBase.metin_gecerli_mi(dosya_yolu):
            raise ValueError("Geçersiz bir dosya yolu girdiniz.")
        with open(dosya_yolu,"r",encoding="utf-8") as dosya:
            veriler = json.load(dosya)
            if not isinstance(veriler,list):
                raise InvalidGameDataError("JSON verisi liste olmalı.")
            self._oyunlar.clear()
            for veri in veriler:
                tur = veri.get("tur")
                if tur == "singleplayer":
                    oyun = SinglePlayerGame.sozlukten_olustur(veri)
                elif tur == "multiplayer":
                    oyun = MultiplayerGame.sozlukten_olustur(veri)
                elif tur == "vr":
                    oyun = VirtualRealityGame.sozlukten_olustur(veri)
                elif tur == "strategy":
                    oyun = StrategyGame.sozlukten_olustur(veri)
                else:
                    raise InvalidGameDataError("Bilinmeyen bir tür girdiniz.")
                self.ekle(oyun)

    # Depodaki toplam oyun sayısını döndürür.
    def toplam_kayit(self):
        return len(self._oyunlar)

    # Depodaki tüm kayıtları temizler.
    def temizle(self):
        self._oyunlar.clear()