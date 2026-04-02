from abc import ABC, abstractmethod
import random

class KartSecmeStratejisi(ABC):
    @abstractmethod
    def kartSec(self, kartlar, brans, oyun_durumu=None):
        pass

class KolayStrateji(KartSecmeStratejisi):
    def kartSec(self, kartlar, brans, oyun_durumu=None):
        # Uygun branştan rastgele kart seçer
        uygun_kartlar = [k for k in kartlar if k.brans == brans and k.enerji > 0 and not k.kartKullanildiMi]
        if uygun_kartlar:
            return random.choice(uygun_kartlar)
        return None

class OrtaStrateji(KartSecmeStratejisi):
    def kartSec(self, kartlar, brans, oyun_durumu=None):
        uygun_kartlar = [k for k in kartlar if k.brans == brans and k.enerji > 0 and not k.kartKullanildiMi]
        if not uygun_kartlar:
            return None

        en_iyi_kart = None
        en_yuksek_puan = -100

        for kart in uygun_kartlar:
            # performansHesapla geriye (puan, detay) döner
            puan, detay = kart.performansHesapla(oyun_durumu)
            if puan > en_yuksek_puan:
                en_yuksek_puan = puan
                en_iyi_kart = kart

        return en_iyi_kart
