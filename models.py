from abc import ABC, abstractmethod
import random

class OzelYetenek(ABC):
    @abstractmethod
    def etki_hesapla(self, kart, oyun_durumu=None):
        pass

class ClutchPlayer(OzelYetenek):
    def __init__(self):
        self.isim = "Clutch Player"
    def etki_hesapla(self, kart, oyun_durumu=None):
        if oyun_durumu and oyun_durumu.get("kalan_tur", 10) <= 3:
            return 10
        return 0

class Captain(OzelYetenek):
    def __init__(self):
        self.isim = "Captain"
    def etki_hesapla(self, kart, oyun_durumu=None):
        return 0 # Takım morali için Game Manager'da özel işlenir
        
class Legend(OzelYetenek):
    def __init__(self):
        self.isim = "Legend"
        self.kullanildi = False
    def etki_hesapla(self, kart, oyun_durumu=None):
        if not self.kullanildi:
            self.kullanildi = True
            return kart.temelGuc # Seçilen özelliği (temel gücü) 2 katına çıkarır
        return 0

class Defender(OzelYetenek):
    def __init__(self):
        self.isim = "Defender"
    def etki_hesapla(self, kart, oyun_durumu=None):
        return 0 # Rakip bonusunu yarıya indirir, (game_manager'da işlenir)
        
class Veteran(OzelYetenek):
    def __init__(self):
        self.isim = "Veteran"
    def etki_hesapla(self, kart, oyun_durumu=None):
        return 0 # Enerji kaybını yarı yarıya azaltır (game_manager'da)

class Finisher(OzelYetenek):
    def __init__(self):
        self.isim = "Finisher"
    def etki_hesapla(self, kart, oyun_durumu=None):
        if kart.enerji < 50:
            return 8
        return 0

class Sporcu(ABC):
    def __init__(self, sporcuID, sporcuAdi, brans, temelGuc=80, ozelYetenek=None):
        self.sporcuID = sporcuID
        self.sporcuAdi = sporcuAdi
        self.brans = brans
        self.temelGuc = temelGuc
        self.ozelYetenek = ozelYetenek
        
        self.enerji = 100
        self.moral = 50
        self.seviye = 1
        self.deneyimPuani = 0
        self.kartKullanildiMi = False
        
    def _moral_bonusu(self):
        if self.moral > 70: return 10
        elif self.moral > 40: return 5
        else: return -5
        
    def _seviye_bonusu(self):
        if self.seviye == 3: return 10
        elif self.seviye == 2: return 5
        return 0
        
    def _enerji_cezasi(self, puan):
        ceza = 0
        if 40 <= self.enerji <= 70:
            ceza = int(puan * 0.10)
        elif 0 < self.enerji < 40:
            ceza = int(puan * 0.20)
        return ceza

    def seviye_yukselt_kontrol(self):
        eski_seviye = self.seviye
        if self.deneyimPuani >= 8:
            self.seviye = 3
        elif self.deneyimPuani >= 4:
            self.seviye = 2
            
        if self.seviye > eski_seviye:
            self.temelGuc += 5

    def xp_kazan(self, miktar):
        self.deneyimPuani += miktar
        self.seviye_yukselt_kontrol()
        
    @abstractmethod
    def performansHesapla(self, oyun_durumu=None):
        pass

class Futbolcu(Sporcu):
    def performansHesapla(self, oyun_durumu=None):
        # Dinamik Formül: Temel Özellik + Moral + Yetenek + Seviye - Enerji Cezası
        bonus_moral = self._moral_bonusu()
        bonus_seviye = self._seviye_bonusu()
        
        y_bonus = 0
        if self.ozelYetenek:
            y_bonus = self.ozelYetenek.etki_hesapla(self, oyun_durumu)
            
        ara_toplam = self.temelGuc + bonus_moral + bonus_seviye + y_bonus
        ceza_enerji = self._enerji_cezasi(ara_toplam)
        
        son_puan = ara_toplam - ceza_enerji
        
        detay = {
            "temel": self.temelGuc,
            "moral": bonus_moral,
            "yetenek": y_bonus,
            "seviye": bonus_seviye,
            "ceza": ceza_enerji,
            "net": son_puan
        }
        return son_puan, detay

class Basketbolcu(Sporcu):
    def performansHesapla(self, oyun_durumu=None):
        return Futbolcu.performansHesapla(self, oyun_durumu)

class Voleybolcu(Sporcu):
    def performansHesapla(self, oyun_durumu=None):
        return Futbolcu.performansHesapla(self, oyun_durumu)

class SecimHatasi(Exception):
    pass

class Oyuncu(ABC):
    def __init__(self, oyuncuID, oyuncuAdi):
        self.oyuncuID = oyuncuID
        self.oyuncuAdi = oyuncuAdi
        self.skor = 0
        self.moral = 50
        self.kartListesi = []
    
    @abstractmethod
    def kartSec(self, brans=None):
        pass

class Kullanici(Oyuncu):
    def kartSec(self, kart):
        if kart not in self.kartListesi:
            raise SecimHatasi()
        if kart.enerji <= 0:
            raise SecimHatasi()
        return kart

class Bilgisayar(Oyuncu):
    def __init__(self, oyuncuID, oyuncuAdi, strateji):
        super().__init__(oyuncuID, oyuncuAdi)
        self.strateji = strateji
        
    def kartSec(self, brans=None):
        return self.strateji.kartSec(self.kartListesi, brans)
