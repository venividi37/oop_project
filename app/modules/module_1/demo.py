from app.modules.module_1.repository import GameRepository
from app.modules.module_1.implementations import CatalogService, SinglePlayerGame, MultiplayerGame, VirtualRealityGame

# Modullerin çalıştığını test eden method.
def demo_calistir():
    repo = GameRepository()
    servis = CatalogService(repo)
    oyun1 = SinglePlayerGame(1,"Escape From Library","Parkour",1,4)
    oyun2 = MultiplayerGame(2,"Chained Togeter","Adventure",1,4)
    oyun3 = VirtualRealityGame(3,"Beat Saber ","VR",1,"Meta Quest 3")
    oyun4 = SinglePlayerGame(4,"Dont Starve","Adventure",1,6)
    servis.oyun_ekle(oyun1)
    servis.oyun_ekle(oyun2)
    servis.oyun_ekle(oyun3) 
    servis.oyun_ekle(oyun4)
    servis.oyunu_yayinla(oyun1.game_id)
    servis.oyunu_yayinla(oyun2.game_id)
    servis.oyunu_yayinla(oyun3.game_id)
    servis.oyun_guncelle(oyun2.game_id,title="Chained Together Reworked")
    servis.oyun_oynat(oyun1.game_id)
    servis.oyun_oynat(oyun1.game_id)
    servis.oyun_oynat(oyun1.game_id)
    servis.oyun_oynat(oyun2.game_id)
    servis.oyun_oynat(oyun2.game_id)
    servis.oyun_oynat(oyun3.game_id)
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

    try:
        servis.oyunu_yayinla(oyun1.game_id)
    except ValueError as hata:
        print("\nHata yakalandı : ",hata)

if __name__ == "__main__":
    demo_calistir()
    