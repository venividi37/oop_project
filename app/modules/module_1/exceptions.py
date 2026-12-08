# Aranan oyun depoda bulunamadığında fırlatılan hata.
class GameNotFoundError(ValueError):
    pass

# Aynı ID ile tekrar oyun eklenmeye çalışıldığında fırlatılan hata.
class DuplicateGameError(ValueError):
    pass

# Oyunun durumu yapılacak işleme uygun olmadığında fırlatılan hata.
class InvalidGameStateError(ValueError):
    pass

# Geçersiz veya bozuk oyun verisinde fırlatılan hata.
class InvalidGameDataError(ValueError):
    pass
