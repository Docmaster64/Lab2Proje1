import csv
from models import Futbolcu, Basketbolcu, Voleybolcu, ClutchPlayer, Captain, Legend, Defender, Veteran, Finisher

class VeriOkuyucu:
    @staticmethod
    def yetenek_nesnesi_olustur(yetenek_adi):
        yetenekler = {
            "ClutchPlayer": ClutchPlayer(),
            "Captain": Captain(),
            "Legend": Legend(),
            "Defender": Defender(),
            "Veteran": Veteran(),
            "Finisher": Finisher()
        }
        return yetenekler.get(yetenek_adi, None)

    @staticmethod
    def dosya_oku(dosya_yolu):
        sporcular = []
        with open(dosya_yolu, mode='r', encoding='utf-8') as dosya:
            okuyucu = csv.reader(dosya)
            next(okuyucu)  # Başlığı atla
            for satir in okuyucu:
                id_ = int(satir[0])
                isim = satir[1]
                brans = satir[2]
                guc = int(satir[3])
                yetenek = VeriOkuyucu.yetenek_nesnesi_olustur(satir[4])
                
                if brans == "Futbol":
                    sporcular.append(Futbolcu(id_, isim, brans, guc, yetenek))
                elif brans == "Basketbol":
                    sporcular.append(Basketbolcu(id_, isim, brans, guc, yetenek))
                elif brans == "Voleybol":
                    sporcular.append(Voleybolcu(id_, isim, brans, guc, yetenek))
        return sporcular
