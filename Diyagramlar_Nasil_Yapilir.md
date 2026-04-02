# PROJE DİYAGRAMLARI (UML)
*(Aşağıdaki kodları https://mermaid.live sitesinin sol tarafına yapıştırdığınız an sağ tarafta sizin için harika resimler oluşturacak, o resimleri PNG olarak indirip Word dosyanıza koyabilirsiniz.)*

## 1. ACTIVITY DİYAGRAMI (Aktivite / Akış Diyagramı)

```mermaid
stateDiagram-v2
    [*] --> SistemeGiris : Oyunu Başlat
    SistemeGiris --> ZorlukSecimi : Doğrulama Başarılı
    ZorlukSecimi --> KartDagitimi : 12'şer Kart Verilir
    KartDagitimi --> TurBaslagici
    
    TurBaslagici --> BransKontrolu : Sıradaki Sabit/Dinamik Branş
    
    BransKontrolu --> KartOyna : Elde Uygun Branş Var
    BransKontrolu --> HukmenKayip : Uygun Branş Yok (Pas)
    
    KartOyna --> OzelYetenek_ve_EnerjiFormulu
    HukmenKayip --> OzelYetenek_ve_EnerjiFormulu
    
    OzelYetenek_ve_EnerjiFormulu --> PuanKarsilastirmasi : Kullanıcı VS Bilgisayar
    PuanKarsilastirmasi --> SkorBord_ve_XP_Guncelleme
    
    SkorBord_ve_XP_Guncelleme --> TurlarBittiMi
    
    TurlarBittiMi --> TurBaslagici : Kalan Tur > 0
    TurlarBittiMi --> OyunBitti : Kalan Tur = 0
    
    OyunBitti --> txtDosyasinaRaporlama
    txtDosyasinaRaporlama --> [*]
```

## 2. CLASS DİYAGRAMI (Sınıf Diyagramı)

```mermaid
classDiagram
    class Oyuncu {
        <<abstract>>
        +int oyuncuID
        +String oyuncuAdi
        +int skor
        +int moral
        +list kartListesi
        +kartSec()
    }
    
    class Kullanici {
        +kartSec(kart)
    }
    class Bilgisayar {
        +kartSec(brans)
    }
    
    Oyuncu <|-- Kullanici
    Oyuncu <|-- Bilgisayar

    class Sporcu {
        <<abstract>>
        +String sporcuAdi
        +String brans
        +int temelGuc
        +int enerji
        +int seviye
        +int deneyimPuani
        +performansHesapla()
        +seviye_yukselt_kontrol()
    }

    class Futbolcu
    class Basketbolcu
    class Voleybolcu

    Sporcu <|-- Futbolcu
    Sporcu <|-- Basketbolcu
    Sporcu <|-- Voleybolcu

    class OzelYetenek {
        <<interface>>
        +etki_hesapla(kart, oyun_durumu)
    }
    
    class ClutchPlayer
    class Finisher
    class Legend
    class Defender
    
    OzelYetenek <|.. ClutchPlayer
    OzelYetenek <|.. Finisher
    OzelYetenek <|.. Legend
    OzelYetenek <|.. Defender
    
    Sporcu o-- OzelYetenek : Sahiptir
```
