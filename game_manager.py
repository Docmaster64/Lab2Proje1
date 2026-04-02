import random
import os

class IstatistikYonetici:
    def __init__(self):
        self.loglar = []
    
    def log_ekle(self, mesaj):
        self.loglar.append(mesaj)
        
    def rapor_olustur(self, dosya_adi="mac_sonucu.txt"):
        with open(dosya_adi, "w", encoding="utf-8") as f:
            for log in self.loglar:
                f.write(log + "\n")

class OyunYonetici:
    def __init__(self, kullanici, bilgisayar, kartlar):
        self.kullanici = kullanici
        self.bilgisayar = bilgisayar
        self.kalan_tur = 12
        self.mevcut_tur = 0
        self.istatistik = IstatistikYonetici()
        self.tur_sirasi = ["Futbol", "Basketbol", "Voleybol"]
        self.kart_gecmisi = [] # Son turları (clutch player için) bilmek için
        self.son_karsilasma_detaylari = None
        self.kartlari_dagit(kartlar)
        
    def kartlari_dagit(self, kartlar):
        futbol = [k for k in kartlar if k.brans == "Futbol"]
        basket = [k for k in kartlar if k.brans == "Basketbol"]
        voleybol = [k for k in kartlar if k.brans == "Voleybol"]
        
        random.shuffle(futbol)
        random.shuffle(basket)
        random.shuffle(voleybol)
        
        self.kullanici.kartListesi = futbol[:4] + basket[:4] + voleybol[:4]
        self.bilgisayar.kartListesi = futbol[4:] + basket[4:] + voleybol[4:]
        
    def siradaki_brans(self):
        if hasattr(self, 'manuel_brans') and self.manuel_brans:
            return self.manuel_brans
        return self.tur_sirasi[self.mevcut_tur % 3]
        
    def tur_ilerlet(self):
        self.kalan_tur -= 1
        self.mevcut_tur += 1
        self.manuel_brans = None
        
    def enerji_harca(self, kart):
        # Veteran yeteneği enerji kaybını yarı yarıya düşürür
        kayip = 10 if (kart.ozelYetenek and kart.ozelYetenek.isim == "Veteran") else 20
        kart.enerji = max(0, kart.enerji - kayip)

    def moral_guncelle(self, kazanan_oyuncu_adi):
        if kazanan_oyuncu_adi == self.kullanici.oyuncuAdi:
            self.kullanici.moral = min(100, self.kullanici.moral + 10)
            self.bilgisayar.moral = max(0, self.bilgisayar.moral - 10)
        elif kazanan_oyuncu_adi == "Bilgisayar":
            self.bilgisayar.moral = min(100, self.bilgisayar.moral + 10)
            self.kullanici.moral = max(0, self.kullanici.moral - 10)

    def kaptan_bonusu_uygula(self, kart, oyuncu):
        if kart and kart.ozelYetenek and kart.ozelYetenek.isim == "Captain":
            oyuncu.moral = min(100, oyuncu.moral + 5)
            self.istatistik.log_ekle(f"{oyuncu.oyuncuAdi}'nin Captain kartı ({kart.sporcuAdi}) oynandı, takıma +5 moral sağlandı!")

    def tur_oyna(self, k_kart, b_kart, brans):
        # Kaptan Modülünü kontrol et
        self.kaptan_bonusu_uygula(k_kart, self.kullanici)
        self.kaptan_bonusu_uygula(b_kart, self.bilgisayar)
        
        # Kart Kullanıldı mı işareti
        if k_kart: k_kart.kartKullanildiMi = True
        if b_kart: b_kart.kartKullanildiMi = True
        
        # Hükmen Kontrol (Pas Geçme veya 0 enerji)
        if not k_kart and not b_kart:
            self.istatistik.log_ekle(f"Tur {self.mevcut_tur}: İki tarafta da uygun kart yok. Berabere.")
            return "İki tarafta kart oynayamadı, BERABERE."
        elif not k_kart:
            self.bilgisayar.skor += 8
            self.istatistik.log_ekle(f"Tur {self.mevcut_tur}: {self.kullanici.oyuncuAdi} oynayamadı. Bilgisayar Hükmen Kazandı!")
            if b_kart: self.enerji_harca(b_kart)
            self.son_karsilasma_detaylari = None
            return "Hükmen Yenik Sayıldınız (8 Puan)"
        elif not b_kart:
            self.kullanici.skor += 8
            self.istatistik.log_ekle(f"Tur {self.mevcut_tur}: Bilgisayar oynayamadı. {self.kullanici.oyuncuAdi} Hükmen Kazandı!")
            self.enerji_harca(k_kart)
            self.son_karsilasma_detaylari = None
            return "Hükmen Kazandınız! (8 Puan)"

        # Puan Hesaplamaları
        oyun_durumu = {"kalan_tur": self.kalan_tur}
        k_puan, k_detay = k_kart.performansHesapla(oyun_durumu)
        b_puan, b_detay = b_kart.performansHesapla(oyun_durumu)
        
        # Defender modülü işleyişi
        if k_kart.ozelYetenek and k_kart.ozelYetenek.isim == "Defender":
            b_puan -= (b_detay["yetenek"] // 2)
            b_detay["yetenek"] = b_detay["yetenek"] // 2
        if b_kart.ozelYetenek and b_kart.ozelYetenek.isim == "Defender":
            k_puan -= (k_detay["yetenek"] // 2)
            k_detay["yetenek"] = k_detay["yetenek"] // 2

        # Puan Güncellemesi UI için SAKLA
        self.son_karsilasma_detaylari = {
            "oyuncu": {"kart": k_kart.sporcuAdi, "puan": k_puan, "detay": k_detay},
            "bilgisayar": {"kart": b_kart.sporcuAdi, "puan": b_puan, "detay": b_detay}
        }

        # Kıyaslama ve Skor/XP Aktarımı
        sonuc_mesaji = ""
        kazanan_yetenekle_mi = False
        
        if k_puan > b_puan:
            if k_detay["yetenek"] > 0:
                kazanan_yetenekle_mi = True
                self.kullanici.skor += 15
            else:
                self.kullanici.skor += 10
            k_kart.xp_kazan(2)
            self.moral_guncelle(self.kullanici.oyuncuAdi)
            self.istatistik.log_ekle(f"Tur {self.mevcut_tur}: {self.kullanici.oyuncuAdi} ({k_puan}) - Bilgisayar ({b_puan}) -> {self.kullanici.oyuncuAdi} Kazandı.")
            sonuc_mesaji = f"Siz Kazandınız! ({k_puan} > {b_puan})" + (" (Yetenek ile +15 Pnt)" if kazanan_yetenekle_mi else " (+10 Pnt)")
        elif b_puan > k_puan:
            if b_detay["yetenek"] > 0:
                kazanan_yetenekle_mi = True
                self.bilgisayar.skor += 15
            else:
                self.bilgisayar.skor += 10
            b_kart.xp_kazan(2)
            self.moral_guncelle("Bilgisayar")
            self.istatistik.log_ekle(f"Tur {self.mevcut_tur}: {self.kullanici.oyuncuAdi} ({k_puan}) - Bilgisayar ({b_puan}) -> Bilgisayar Kazandı.")
            sonuc_mesaji = f"Bilgisayar Kazandı! ({b_puan} > {k_puan})"
        else:
            k_kart.xp_kazan(1)
            b_kart.xp_kazan(1)
            self.istatistik.log_ekle(f"Tur {self.mevcut_tur}: {self.kullanici.oyuncuAdi} ({k_puan}) - Bilgisayar ({b_puan}) -> Berabere.")
            sonuc_mesaji = f"Berabere! Aynı puan: {k_puan}"
            
        self.enerji_harca(k_kart)
        self.enerji_harca(b_kart)
        
        return sonuc_mesaji
