import os
from app.modules.module_1.repository import GameRepository
from app.modules.module_1.implementations import CatalogService, SinglePlayerGame, MultiplayerGame, VirtualRealityGame, StrategyGame

# Modullerin çalıştığını test eden method.
def demo_calistir():
    repo = GameRepository()
    servis = CatalogService(repo)
    oyun1 = SinglePlayerGame(1,"Escape From Library","Parkour",1,4)
    oyun2 = MultiplayerGame(2,"Chained Togeter","Adventure",1,4)
    oyun3 = VirtualRealityGame(3,"Beat Saber ","VR",1,"Meta Quest 3")
    oyun4 = SinglePlayerGame(4,"Dont Starve","Adventure",1,6)
    oyun5 = StrategyGame(5,"Age of Empires","Strategy",2,64)
    servis.oyun_ekle(oyun1)
    servis.oyun_ekle(oyun2)
    servis.oyun_ekle(oyun3) 
    servis.oyun_ekle(oyun4)
    servis.oyun_ekle(oyun5)
    servis.oyunu_yayinla(oyun1.game_id)
    servis.oyunu_yayinla(oyun2.game_id)
    servis.oyunu_yayinla(oyun3.game_id)
    servis.oyunu_yayinla(oyun5.game_id)
    servis.oyun_guncelle(oyun2.game_id,title="Chained Together Reworked")
    servis.oyun_oynat(oyun1.game_id)
    servis.oyun_oynat(oyun1.game_id)
    servis.oyun_oynat(oyun1.game_id)
    servis.oyun_oynat(oyun2.game_id)
    servis.oyun_oynat(oyun2.game_id)
    servis.oyun_oynat(oyun3.game_id)
    servis.oyun_oynat(oyun5.game_id)
    servis.oyun_oynat(oyun5.game_id)
    servis.oyunu_bakima_al(oyun3.game_id)
    servis.oyunu_kaldir(oyun1.game_id)

    print("\n--- Oyun Bilgileri ---")
    for oyun in repo.tumunu_getir():
        print(oyun.oyun_bilgisi())

    print("\n--- Sistem Gereksinimleri ---")
    for oyun in repo.tumunu_getir():
        print(oyun.title, oyun.sistem_gereksinimleri())

    print("\n--- Türe Göre Listele (Adventure)---")
    for oyun in servis.ture_gore_listele("Adventure"):
        print(oyun.title," : ",oyun.oyun_bilgisi())
    
    print("\n--- En Çok Oynananlar ---")
    for satir in servis.en_cok_oynananlar_raporu(limit=3):
        print(satir)

    print("\n--- Başlığa Göre Ara (Escape) ---")
    for satir in servis.basliga_gore_ara(kelime="Escape"):
        print(satir.title)

    print("\n--- Uygun Oyunları Getir (min_tier = 1) ---")
    for satir in servis.uygun_oyunlari_getir(1):
        print(satir.title)

    print("\n--- Uygun Oyunları Getir (min_tier = 2) ---")
    for satir in servis.uygun_oyunlari_getir(2):
        print(satir.title)

    print("\n--- Gelişmiş Arama (genre=Adventure, status=Published) ---")
    for satir in servis.gelismis_ara(genre="Adventure",status="published"):
        print(satir.title)

    print("\n--- Katalog İstatistikleri ---")
    print(servis.katalog_istatistikleri())

    try:
        servis.oyunu_yayinla(oyun1.game_id)
    except ValueError as hata:
        print("\nHata yakalandı : ",hata)

    try:
        servis.katalog_yedekle("demo_yedek.json")
        yeni_repo = GameRepository()
        yeni_servis = CatalogService(yeni_repo)
        print("JSON'dan geri yüklenen oyun sayısı : ",yeni_servis.katalog_yukle("demo_yedek.json"))
    finally:
        if os.path.exists("demo_yedek.json"):
            os.remove("demo_yedek.json")

if __name__ == "__main__":
    demo_calistir()
    