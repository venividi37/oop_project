from app.modules.module_1.base import GameBase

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
            raise ValueError("Bu oyun zaten ekli.")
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
            raise ValueError("Girdiğiniz numara listede yok.")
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
        if aranan not in ["draft", "published", "maintenance", "removed"]:
            raise ValueError("Geçerli bir durum girmediniz")
        for oyun in self._oyunlar.values():
            if aranan == oyun.status.strip().lower():
                liste.append(oyun)
        return liste