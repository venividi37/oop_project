# Hitit University OOP Project

## Bu proje nedir?
Hitit Üniversitesi Bilgisayar Mühendisliği Bölümü Nesne Yönelimli Programlama Dersi için Bulut Oyun Platformu Yönetim Sistemi projesidir.
Seçtiğim Modül Oyun Katalog Modülüdür (Modul 1).

## Çalıştırmak için ne lazım?
Ekstra bir paket yok. Kullanılan paketler python'da built-in gelmektedir. Python3 yeterlidir.

## Nasıl çalıştırılır?
Demoyu çalıştırmak için :
```
python -m app.modules.module_1.demo
```

Entegrasyon senaryosunu çalıştırıp Modül 4 için `katalog.json` üretmek için (Modül 4 aynı klasördeyse canlı entegrasyon otomatik çalışır) :
```
python main.py
```

Testi çalıştırmak için :
```
python -m unittest discover -s tests -v
```