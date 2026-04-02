import sys
import os
from PyQt5.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, 
                             QPushButton, QLabel, QMessageBox, QTableWidget, QLineEdit,
                             QTableWidgetItem, QHeaderView, QAbstractItemView, QComboBox, QStackedWidget,
                             QDialog, QScrollArea)
from PyQt5.QtCore import Qt, QRect
from PyQt5.QtGui import QPixmap, QPainter, QColor, QFont, QBrush, QPen

from models import Kullanici, Bilgisayar
from strategies import KolayStrateji, OrtaStrateji
from data_reader import VeriOkuyucu
from game_manager import OyunYonetici

class PuanDetayDialog(QDialog):
    def __init__(self, detay_dict_k, k_kart_ismi, k_net, detay_dict_b, b_kart_ismi, b_net, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Dinamik Puan Hesaplama Paneli")
        self.setMinimumWidth(600)
        layout = QHBoxLayout(self)
        
        # Oyuncu Paneli
        v1 = QVBoxLayout()
        lbl_k_isim = QLabel(f"Sizin Kartınız:\n{k_kart_ismi}")
        lbl_k_isim.setAlignment(Qt.AlignCenter)
        lbl_k_isim.setStyleSheet("font-size: 16px; font-weight: bold; color: #4CAF50;")
        
        lbl_k_net = QLabel(f"{k_net} PUAN")
        lbl_k_net.setAlignment(Qt.AlignCenter)
        lbl_k_net.setStyleSheet("font-size: 28px; font-weight: bold; color: white;")
        
        lbl_k_detay = QLabel(
            f"Temel Özellik: +{detay_dict_k['temel']}\n"
            f"Moral Bonusu: {detay_dict_k['moral']}\n"
            f"Özel Yetenek: +{detay_dict_k['yetenek']}\n"
            f"Seviye Bonusu: +{detay_dict_k['seviye']}\n"
            f"Enerji Kaybı Cezası: -{detay_dict_k['ceza']}"
        )
        lbl_k_detay.setStyleSheet("font-size: 15px; padding: 15px; border: 2px solid #4CAF50; border-radius: 10px;")
        
        v1.addWidget(lbl_k_isim)
        v1.addWidget(lbl_k_net)
        v1.addWidget(lbl_k_detay)
        
        # VS Label
        lbl_vs = QLabel("VS")
        lbl_vs.setAlignment(Qt.AlignCenter)
        lbl_vs.setStyleSheet("font-size: 36px; font-weight: bold; color: #FFEB3B;")
        
        # Bot Paneli
        v2 = QVBoxLayout()
        lbl_b_isim = QLabel(f"Bilgisayar:\n{b_kart_ismi}")
        lbl_b_isim.setAlignment(Qt.AlignCenter)
        lbl_b_isim.setStyleSheet("font-size: 16px; font-weight: bold; color: #F44336;")
        
        lbl_b_net = QLabel(f"{b_net} PUAN")
        lbl_b_net.setAlignment(Qt.AlignCenter)
        lbl_b_net.setStyleSheet("font-size: 28px; font-weight: bold; color: white;")
        
        lbl_b_detay = QLabel(
            f"Temel Özellik: +{detay_dict_b['temel']}\n"
            f"Moral Bonusu: {detay_dict_b['moral']}\n"
            f"Özel Yetenek: +{detay_dict_b['yetenek']}\n"
            f"Seviye Bonusu: +{detay_dict_b['seviye']}\n"
            f"Enerji Kaybı Cezası: -{detay_dict_b['ceza']}"
        )
        lbl_b_detay.setStyleSheet("font-size: 15px; padding: 15px; border: 2px solid #F44336; border-radius: 10px;")
        
        v2.addWidget(lbl_b_isim)
        v2.addWidget(lbl_b_net)
        v2.addWidget(lbl_b_detay)
        
        layout.addLayout(v1)
        layout.addWidget(lbl_vs)
        layout.addLayout(v2)
        
        self.setLayout(layout)

class AnaPencere(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Sporcu Kart Oyunu")
        self.resize(1100, 800)
        
        self.stacked_widget = QStackedWidget()
        self.setCentralWidget(self.stacked_widget)
        
        # ---------- 0. GİRİŞ SAYFASI ----------
        self.page_login = QWidget()
        self.layout_login = QVBoxLayout()
        self.page_login.setLayout(self.layout_login)
        
        login_baslik = QLabel("SİSTEME GİRİŞ")
        login_baslik.setAlignment(Qt.AlignCenter)
        login_baslik.setStyleSheet("font-size: 32px; font-weight: bold; color: #00E676;")
        
        lbl_kullanici = QLabel("Kullanıcı Adı:")
        lbl_kullanici.setStyleSheet("font-size: 16px; font-weight: bold;")
        self.txt_kullanici = QLineEdit()
        self.txt_kullanici.setPlaceholderText("Lütfen adınızı giriniz...")
        
        lbl_sifre = QLabel("Şifre:")
        lbl_sifre.setStyleSheet("font-size: 16px; font-weight: bold;")
        self.txt_sifre = QLineEdit()
        self.txt_sifre.setEchoMode(QLineEdit.Password)
        self.txt_sifre.setPlaceholderText("Şifrenizi giriniz...")
        
        self.btn_giris = QPushButton("GİRİŞ YAP")
        self.btn_giris.setStyleSheet("font-size: 18px; font-weight: bold;")
        self.btn_giris.clicked.connect(self.giris_yap)
        self.btn_giris.setCursor(Qt.PointingHandCursor)
        
        self.btn_kayit = QPushButton("KAYIT OL")
        self.btn_kayit.setStyleSheet("font-size: 18px; font-weight: bold;")
        self.btn_kayit.clicked.connect(self.kayit_ol)
        self.btn_kayit.setCursor(Qt.PointingHandCursor)
        
        h_btns = QHBoxLayout()
        h_btns.addWidget(self.btn_kayit)
        h_btns.addWidget(self.btn_giris)
        
        v_login_center = QVBoxLayout()
        v_login_center.addWidget(login_baslik)
        v_login_center.addSpacing(30)
        v_login_center.addWidget(lbl_kullanici)
        v_login_center.addWidget(self.txt_kullanici)
        v_login_center.addSpacing(10)
        v_login_center.addWidget(lbl_sifre)
        v_login_center.addWidget(self.txt_sifre)
        v_login_center.addSpacing(30)
        v_login_center.addLayout(h_btns)
        
        h_login = QHBoxLayout()
        h_login.addStretch()
        h_login.addLayout(v_login_center)
        h_login.addStretch()
        
        self.layout_login.addStretch()
        self.layout_login.addLayout(h_login)
        self.layout_login.addStretch()
        
        self.stacked_widget.addWidget(self.page_login)

        # ---------- 1. ANA MENÜ SAYFASI ----------
        self.page_menu = QWidget()
        self.layout_menu = QVBoxLayout()
        self.page_menu.setLayout(self.layout_menu)
        
        self.m_baslik = QLabel("SPORCU KART OYUNU")
        self.m_baslik.setAlignment(Qt.AlignCenter)
        self.m_baslik.setStyleSheet("font-size: 52px; font-weight: bold; color: white;")
        
        self.lbl_editions = QLabel("Football Edition • Basketball Edition • Volleyball Edition")
        self.lbl_editions.setAlignment(Qt.AlignCenter)
        self.lbl_editions.setStyleSheet("font-size: 18px; color: #00E676; margin-bottom: 30px;")
        
        self.bilgi_lbl = QLabel("Rakip Zorluk Seviyesini Seçiniz:")
        self.bilgi_lbl.setAlignment(Qt.AlignCenter)
        self.bilgi_lbl.setStyleSheet("font-size: 18px; font-weight: bold;")
        
        self.zorluk_combo = QComboBox()
        self.zorluk_combo.addItems(["Kolay", "Orta"])
        self.zorluk_combo.setStyleSheet("font-size: 18px; padding: 5px;")
        
        self.btn_basla = QPushButton("OYUNA BAŞLA")
        self.btn_basla.setStyleSheet("font-size: 24px; font-weight: bold; background-color: #E0E0E0; color: #121212; padding: 20px; border-radius: 10px;")
        self.btn_basla.setCursor(Qt.PointingHandCursor)
        self.btn_basla.clicked.connect(self.oyunu_baslat)
        
        self.btn_ayarlar = QPushButton("Ayarlar")
        self.btn_ayarlar.clicked.connect(self.ayarlari_goster)
        self.btn_istatistik = QPushButton("İstatistikler")
        self.btn_istatistik.clicked.connect(self.istatistikleri_goster)
        
        v_center = QVBoxLayout()
        v_center.addWidget(self.m_baslik)
        v_center.addWidget(self.lbl_editions)
        v_center.addSpacing(30)
        v_center.addWidget(self.bilgi_lbl)
        
        combo_h = QHBoxLayout()
        combo_h.addStretch()
        combo_h.addWidget(self.zorluk_combo)
        combo_h.addStretch()
        v_center.addLayout(combo_h)
        v_center.addSpacing(30)
        
        btn_h = QHBoxLayout()
        btn_h.addStretch()
        v_btn_stack = QVBoxLayout()
        v_btn_stack.addWidget(self.btn_basla)
        v_btn_stack.addSpacing(10)
        v_btn_stack.addWidget(self.btn_ayarlar)
        v_btn_stack.addWidget(self.btn_istatistik)
        btn_h.addLayout(v_btn_stack)
        btn_h.addStretch()
        v_center.addLayout(btn_h)
        
        h_layout = QHBoxLayout()
        h_layout.addStretch()
        h_layout.addLayout(v_center)
        h_layout.addStretch()
        
        self.layout_menu.addStretch()
        self.layout_menu.addLayout(h_layout)
        self.layout_menu.addStretch()
        
        self.stacked_widget.addWidget(self.page_menu)
        
        # ---------- 2. OYUN SAYFASI ----------
        self.page_oyun = QWidget()
        self.layout_oyun = QVBoxLayout()
        self.page_oyun.setLayout(self.layout_oyun)
        self.stacked_widget.addWidget(self.page_oyun)
        
        self.kartlar = []
        try:
            dosya_yolu = os.path.join(os.path.dirname(os.path.abspath(__file__)), "sporcular.csv")
            self.kartlar = VeriOkuyucu.dosya_oku(dosya_yolu)
        except Exception as e:
            QMessageBox.critical(self, "Hata", f"sporcular.csv okunamadı:\n{e}")
            sys.exit()

    def istatistikleri_goster(self):
        dosya = "mac_sonucu.txt"
        if os.path.exists(dosya):
            with open(dosya, "r", encoding="utf-8") as f:
                icerik = f.read()
            dialog = QDialog(self)
            dialog.setWindowTitle("İstatistikler / Maç Geçmişi")
            dialog.setMinimumSize(600, 400)
            dialog.setStyleSheet("background-color: #2b2b2b; color: white;")
            layout = QVBoxLayout(dialog)
            etiket = QLabel(icerik)
            etiket.setWordWrap(True)
            scroll = QScrollArea()
            scroll.setWidget(etiket)
            scroll.setWidgetResizable(True)
            layout.addWidget(scroll)
            kapat = QPushButton("Kapat")
            kapat.clicked.connect(dialog.accept)
            layout.addWidget(kapat)
            dialog.exec_()
        else:
            QMessageBox.information(self, "İstatistikler", "Henüz tamamlanmış bir maç kaydı bulunmuyor.")

    def ayarlari_goster(self):
        dialog = QDialog(self)
        dialog.setWindowTitle("Ayarlar")
        dialog.setMinimumSize(350, 200)
        dialog.setStyleSheet("background-color: #2b2b2b; color: white;")
        layout = QVBoxLayout(dialog)
        lbl = QLabel("Sistem Ayarları")
        lbl.setAlignment(Qt.AlignCenter)
        lbl.setStyleSheet("font-size: 20px; font-weight:bold; color: #4CAF50;")
        layout.addWidget(lbl)
        
        btn_sifirla = QPushButton("Kayıtları ve İstatistikleri Sıfırla")
        btn_sifirla.setStyleSheet("background-color: #F44336; font-size: 14px; padding: 15px; color: white;")
        def sifirla():
            if os.path.exists("kullanicilar.txt"): os.remove("kullanicilar.txt")
            if os.path.exists("mac_sonucu.txt"): os.remove("mac_sonucu.txt")
            QMessageBox.information(dialog, "Bilgi", "Kullanıcılar ve İstatistikler başarıyla sıfırlandı!")
            dialog.accept()
        btn_sifirla.clicked.connect(sifirla)
        layout.addWidget(btn_sifirla)
        
        kapat = QPushButton("Geri Çık")
        kapat.setStyleSheet("padding: 10px; background-color: #555555; color: white;")
        kapat.clicked.connect(dialog.accept)
        layout.addWidget(kapat)
        dialog.exec_()

    def dinamik_brans_degistir(self):
        yeni_brans = self.combo_brans_dinamik.currentText()
        if hasattr(self, 'oyun'):
            self.oyun.manuel_brans = yeni_brans
            QMessageBox.information(self, "Branş Değiştirildi", f"Sıradaki tur branşı dinamik olarak '{yeni_brans}' ayarlandı!")
            self.ekrani_guncelle()

    def get_kullanici_dosyasi(self):
        return os.path.join(os.path.dirname(os.path.abspath(__file__)), "kullanicilar.txt")

    def kayit_ol(self):
        kullanici_adi = self.txt_kullanici.text().strip()
        sifre = self.txt_sifre.text().strip()
        
        if not kullanici_adi or len(sifre) < 3:
            QMessageBox.warning(self, "Uyarı", "Kullanıcı adı boş olamaz ve şifre en az 3 haneli olmalıdır!")
            return
            
        dosya = self.get_kullanici_dosyasi()
        
        if os.path.exists(dosya):
            with open(dosya, "r", encoding="utf-8") as f:
                for satir in f:
                    if satir.strip() and "," in satir:
                        kayitli_isim = satir.strip().split(",")[0]
                        if kayitli_isim == kullanici_adi:
                            QMessageBox.warning(self, "Hata", "Bu kullanıcı adı zaten sistemde kayıtlı!")
                            return
                            
        with open(dosya, "a", encoding="utf-8") as f:
            f.write(f"{kullanici_adi},{sifre}\n")
            
        QMessageBox.information(self, "Başarılı", "Kayıt işlemi başarıyla tamamlandı! Giriş yapabilirsiniz.")
        self.txt_sifre.clear()

    def giris_yap(self):
        kullanici_adi = self.txt_kullanici.text().strip()
        sifre = self.txt_sifre.text().strip()
        
        if not kullanici_adi or not sifre:
            QMessageBox.warning(self, "Uyarı", "Boş alan bırakılamaz!")
            return
            
        dosya = self.get_kullanici_dosyasi()
        if not os.path.exists(dosya):
            QMessageBox.critical(self, "Hata", "Sistemde kullanıcı yok.")
            return
            
        giris_basarili = False
        with open(dosya, "r", encoding="utf-8") as f:
            for satir in f:
                if satir.strip() and "," in satir:
                    k_isim, k_sifre = satir.strip().split(",")
                    if k_isim == kullanici_adi and k_sifre == sifre:
                        giris_basarili = True
                        break
                        
        if giris_basarili:
            self.stacked_widget.setCurrentWidget(self.page_menu)
        else:
            QMessageBox.critical(self, "Hata", "Kullanıcı adı veya şifre eşleşmiyor!")

    def oyunu_baslat(self):
        zorluk = self.zorluk_combo.currentText()
        if zorluk == "Kolay":
            strateji = KolayStrateji()
        else:
            strateji = OrtaStrateji()
            
        kullanici_adi = self.txt_kullanici.text().strip()
        if not kullanici_adi: kullanici_adi = "Oyuncu"
        
        kullanici = Kullanici(1, kullanici_adi)
        bilgisayar = Bilgisayar(2, "Bilgisayar", strateji)
        self.oyun = OyunYonetici(kullanici, bilgisayar, self.kartlar)
        
        self.arayuzu_olustur()
        self.stacked_widget.setCurrentWidget(self.page_oyun)
        
    def arayuzu_olustur(self):
        for i in reversed(range(self.layout_oyun.count())): 
            widget = self.layout_oyun.itemAt(i).widget()
            if widget is not None:
                widget.setParent(None)
                
        # ÜST BİLGİ PANELİ
        h_bilgi = QHBoxLayout()
        
        v_tur_bilgi = QVBoxLayout()
        self.lbl_bilgi = QLabel(f"TUR: {self.oyun.siradaki_brans()}  |  KALAN TUR: {self.oyun.kalan_tur}")
        self.lbl_bilgi.setStyleSheet("font-size: 20px; font-weight: bold; color: #3498DB;")
        v_tur_bilgi.addWidget(self.lbl_bilgi)
        
        h_dinamik_brans = QHBoxLayout()
        self.combo_brans_dinamik = QComboBox()
        self.combo_brans_dinamik.addItems(["Futbol", "Basketbol", "Voleybol"])
        self.btn_brans_dinamik = QPushButton("Turu Değiştir")
        self.btn_brans_dinamik.setStyleSheet("background-color: #FFA000; color: black; font-weight: bold; font-size: 11px;")
        self.btn_brans_dinamik.clicked.connect(self.dinamik_brans_degistir)
        h_dinamik_brans.addWidget(QLabel("Dinamik Branş:"))
        h_dinamik_brans.addWidget(self.combo_brans_dinamik)
        h_dinamik_brans.addWidget(self.btn_brans_dinamik)
        v_tur_bilgi.addLayout(h_dinamik_brans)
        
        o_adi = self.oyun.kullanici.oyuncuAdi
        self.lbl_skor = QLabel(f"SKOR  =>  {o_adi}: {self.oyun.kullanici.skor}   |   Bilgisayar: {self.oyun.bilgisayar.skor}")
        self.lbl_skor.setStyleSheet("font-size: 18px; font-weight: bold; color: #2ECC71;")
        self.lbl_moral = QLabel(f"MORAL  =>  {o_adi}: {self.oyun.kullanici.moral}   |   Bilgisayar: {self.oyun.bilgisayar.moral}")
        self.lbl_moral.setStyleSheet("font-size: 18px; font-weight: bold; color: #F1C40F;")
        
        v_stats = QVBoxLayout()
        v_stats.addWidget(self.lbl_skor)
        v_stats.addWidget(self.lbl_moral)
        
        h_bilgi.addLayout(v_tur_bilgi)
        h_bilgi.addStretch()
        h_bilgi.addLayout(v_stats)
        
        self.layout_oyun.addLayout(h_bilgi)
        self.layout_oyun.addSpacing(20)

        # Kart Görselleri Alanı
        self.layout_resimler = QHBoxLayout()
        
        self.lbl_kullanici_resim = QLabel(f"{o_adi}\nKart Seçimi")
        self.lbl_kullanici_resim.setAlignment(Qt.AlignCenter)
        self.lbl_kullanici_resim.setFixedSize(180, 240)
        self.lbl_kullanici_resim.setStyleSheet("border: 2px solid #555555; background-color: #2b2b2b;")
        
        lbl_v = QLabel("VS")
        lbl_v.setAlignment(Qt.AlignCenter)
        lbl_v.setStyleSheet("font-size: 32px; font-weight: bold; color: #E0E0E0;")
        
        self.lbl_bot_resim = QLabel("Bilgisayar\nKartı Gizli")
        self.lbl_bot_resim.setAlignment(Qt.AlignCenter)
        self.lbl_bot_resim.setFixedSize(180, 240)
        self.lbl_bot_resim.setStyleSheet("border: 2px solid #555555; background-color: #2b2b2b;")
        
        self.layout_resimler.addStretch()
        self.layout_resimler.addWidget(self.lbl_kullanici_resim)
        self.layout_resimler.addSpacing(40)
        self.layout_resimler.addWidget(lbl_v)
        self.layout_resimler.addSpacing(40)
        self.layout_resimler.addWidget(self.lbl_bot_resim)
        self.layout_resimler.addStretch()
        
        self.layout_oyun.addLayout(self.layout_resimler)
        self.layout_oyun.addSpacing(20)
        
        # KULLANICI TABLOSU ----------
        lbl_user_table = QLabel(f"{o_adi} Destesi:")
        lbl_user_table.setStyleSheet("font-weight: bold; font-size: 16px;")
        self.layout_oyun.addWidget(lbl_user_table)
        
        self.list_kartlar = QTableWidget()
        self.list_kartlar.setColumnCount(6)
        self.list_kartlar.setHorizontalHeaderLabels(["S.Adı", "Branş", "Temel Güç", "Enerji %", "Lvl", "Yetenek"])
        self.list_kartlar.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.list_kartlar.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.list_kartlar.setSelectionMode(QAbstractItemView.SingleSelection)
        self.list_kartlar.setEditTriggers(QAbstractItemView.NoEditTriggers)
        self.list_kartlar.itemSelectionChanged.connect(self.kart_secimi_degisti)
        self.layout_oyun.addWidget(self.list_kartlar)
        self.kart_listesini_guncelle()
        
        h_oyna_btn = QHBoxLayout()
        self.btn_oyna = QPushButton("KARTI OYNA (Turu Tamamla)")
        self.btn_oyna.setStyleSheet("background-color: #00E676; color: black; font-weight: bold; padding: 12px; font-size: 18px; min-width: 300px;")
        self.btn_oyna.clicked.connect(self.kart_oyna)
        h_oyna_btn.addStretch()
        h_oyna_btn.addWidget(self.btn_oyna)
        h_oyna_btn.addStretch()
        self.layout_oyun.addLayout(h_oyna_btn)
        
        # BİLGİSAYAR TABLOSU VE GİZLE/GÖSTER ----------
        h_bot_btn = QHBoxLayout()
        self.btn_bot_kart_goster = QPushButton("Bilgisayarın Kartlarını ve Hamlesini Göster/Gizle (Test Modu)")
        self.btn_bot_kart_goster.setStyleSheet("background-color: #444444; font-weight: bold;")
        self.btn_bot_kart_goster.clicked.connect(self.bot_kart_goster)
        h_bot_btn.addWidget(self.btn_bot_kart_goster)
        h_bot_btn.addStretch()
        self.layout_oyun.addLayout(h_bot_btn)
        
        self.list_bot_kartlar = QTableWidget()
        self.list_bot_kartlar.setColumnCount(6)
        self.list_bot_kartlar.setHorizontalHeaderLabels(["S.Adı", "Branş", "Temel Güç", "Enerji %", "Lvl", "Yetenek"])
        self.list_bot_kartlar.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.list_bot_kartlar.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.list_bot_kartlar.setSelectionMode(QAbstractItemView.SingleSelection)
        self.list_bot_kartlar.setEditTriggers(QAbstractItemView.NoEditTriggers)
        self.list_bot_kartlar.itemSelectionChanged.connect(self.bot_kart_secimi_degisti)
        self.layout_oyun.addWidget(self.list_bot_kartlar)
        self.list_bot_kartlar.hide()

    def kart_listesini_guncelle(self):
        uygun_kartlar = [k for k in self.oyun.kullanici.kartListesi if k.enerji > 0 and not k.kartKullanildiMi]
        self.list_kartlar.setRowCount(len(uygun_kartlar))
        for row, k in enumerate(uygun_kartlar):
            self.list_kartlar.setItem(row, 0, QTableWidgetItem(k.sporcuAdi))
            self.list_kartlar.setItem(row, 1, QTableWidgetItem(k.brans))
            self.list_kartlar.setItem(row, 2, QTableWidgetItem(str(k.temelGuc)))
            self.list_kartlar.setItem(row, 3, QTableWidgetItem(f"%{k.enerji}"))
            self.list_kartlar.setItem(row, 4, QTableWidgetItem(str(k.seviye)))
            yetenek = k.ozelYetenek.isim if k.ozelYetenek else "Yok"
            self.list_kartlar.setItem(row, 5, QTableWidgetItem(yetenek))

    def asimile_edilmis_kart_row(self, row, tablo_obj, is_bot=False):
        secilen_isim = tablo_obj.item(row, 0).text()
        hedef_liste = self.oyun.bilgisayar.kartListesi if is_bot else self.oyun.kullanici.kartListesi
        for k in hedef_liste:
            if k.sporcuAdi == secilen_isim:
                return k
        return None

    def kart_secimi_degisti(self):
        secili = self.list_kartlar.selectedItems()
        if not secili:
            self.lbl_kullanici_resim.clear()
            self.lbl_kullanici_resim.setText("Seçim Yapılmadı")
            return
            
        kullanici_kart = self.asimile_edilmis_kart_row(secili[0].row(), self.list_kartlar, False)
        if kullanici_kart:
            self.resim_yukle(self.lbl_kullanici_resim, kullanici_kart)

    def bot_kart_secimi_degisti(self):
        secili = self.list_bot_kartlar.selectedItems()
        if not secili:
            self.lbl_bot_resim.clear()
            self.lbl_bot_resim.setText("Bilgisayar\nKartı Gizli")
            return
            
        bot_kart = self.asimile_edilmis_kart_row(secili[0].row(), self.list_bot_kartlar, True)
        if bot_kart:
            self.resim_yukle(self.lbl_bot_resim, bot_kart)

    def resim_yukle(self, label, kart):
        temel_klasor = os.path.dirname(os.path.abspath(__file__))
        dosya_yolu = os.path.join(temel_klasor, "images", f"{kart.sporcuID}.jpg")
        
        pixmap = QPixmap(180, 240)
        if os.path.exists(dosya_yolu):
            Orijinal = QPixmap(dosya_yolu)
            pixmap = Orijinal.scaled(180, 240, Qt.KeepAspectRatioByExpanding)
        else:
            if kart.brans == "Futbol": renk = QColor(27, 94, 32)
            elif kart.brans == "Basketbol": renk = QColor(230, 81, 0)
            else: renk = QColor(1, 87, 155)
            pixmap.fill(renk)
            
        painter = QPainter(pixmap)
        
        # Karartma filtresi arkayapı
        painter.fillRect(0, 140, 180, 100, QColor(0, 0, 0, 200))
        
        # Çerçeve
        renk_cerceve = QColor(255, 215, 0) if kart.seviye > 1 else Qt.white
        painter.setPen(QPen(renk_cerceve, 4 if kart.seviye > 1 else 2))
        painter.drawRect(1, 1, 178, 238)
        
        painter.setPen(Qt.white)
        font = QFont("Arial", 12, QFont.Bold)
        painter.setFont(font)
        
        painter.drawText(QRect(5, 145, 170, 25), Qt.AlignCenter | Qt.TextWordWrap, kart.sporcuAdi)
        
        # Özellikler Kutusu
        font_ozellik = QFont("Arial", 9, QFont.Bold)
        painter.setFont(font_ozellik)
        painter.drawText(QRect(10, 175, 160, 15), Qt.AlignLeft, f"GÜÇ: {kart.temelGuc}  LVL: {kart.seviye}")
        yetenek_adi = kart.ozelYetenek.isim if kart.ozelYetenek else 'Yok'
        painter.drawText(QRect(10, 190, 160, 15), Qt.AlignLeft, f"YETENEK: {yetenek_adi}")
        
        # Enerji Barı Çizimi
        painter.setPen(Qt.NoPen)
        painter.setBrush(QColor(40, 40, 40))
        painter.drawRect(10, 215, 160, 12)
        
        if kart.enerji > 70: e_renk = QColor(0, 255, 0)
        elif kart.enerji >= 40: e_renk = QColor(255, 165, 0)
        else: e_renk = QColor(255, 0, 0)
        
        painter.setBrush(e_renk)
        painter.drawRect(10, 215, int(160 * (kart.enerji / 100)), 12)
        
        painter.setPen(Qt.white)
        font_bar = QFont("Arial", 8, QFont.Bold)
        painter.setFont(font_bar)
        painter.drawText(QRect(10, 215, 160, 12), Qt.AlignCenter, f"%{kart.enerji} Enerji")
        
        # Branş Başlığı
        painter.setBrush(QColor(0, 0, 0, 180))
        painter.drawRect(0, 0, 180, 25)
        painter.drawText(QRect(0, 0, 180, 25), Qt.AlignCenter, kart.brans.upper())
        
        painter.end()
        label.setPixmap(pixmap)

    def guncelle_bot_gorunumu(self):
        bot_kartlar = [k for k in self.oyun.bilgisayar.kartListesi if k.enerji > 0 and not k.kartKullanildiMi]
        self.list_bot_kartlar.setRowCount(len(bot_kartlar))
        for row, k in enumerate(bot_kartlar):
            self.list_bot_kartlar.setItem(row, 0, QTableWidgetItem(k.sporcuAdi))
            self.list_bot_kartlar.setItem(row, 1, QTableWidgetItem(k.brans))
            self.list_bot_kartlar.setItem(row, 2, QTableWidgetItem(str(k.temelGuc)))
            self.list_bot_kartlar.setItem(row, 3, QTableWidgetItem(f"%{k.enerji}"))
            self.list_bot_kartlar.setItem(row, 4, QTableWidgetItem(str(k.seviye)))
            yetenek = k.ozelYetenek.isim if k.ozelYetenek else "Yok"
            self.list_bot_kartlar.setItem(row, 5, QTableWidgetItem(yetenek))
            
        brans = self.oyun.siradaki_brans()
        hedef_kart = self.oyun.bilgisayar.kartSec(brans)
        if hedef_kart:
            self.resim_yukle(self.lbl_bot_resim, hedef_kart)
        else:
            self.lbl_bot_resim.clear()
            self.lbl_bot_resim.setText("Uygun Kartı Yok")

    def bot_kart_goster(self):
        if self.list_bot_kartlar.isHidden():
            self.list_bot_kartlar.show()
            self.guncelle_bot_gorunumu()
        else:
            self.list_bot_kartlar.hide()
            self.lbl_bot_resim.clear()
            self.lbl_bot_resim.setText("Bilgisayar\nKartı Gizli")
                
    def kart_oyna(self):
        if self.oyun.kalan_tur == 0:
            QMessageBox.information(self, "Oyun Bitti", "Tüm turlar tamamlandı!")
            self.oyun_sonu()
            return

        brans = self.oyun.siradaki_brans()
        uygun_kart_var_mi = any(k.brans == brans and k.enerji > 0 and not k.kartKullanildiMi for k in self.oyun.kullanici.kartListesi)
        
        kullanici_kart = None
        
        if not uygun_kart_var_mi:
            QMessageBox.warning(self, "Hükmen Tur Kaybı", f"Elinizde {brans} kartı bulunmuyor! Turu hükmen kaybediyorsunuz.")
        else:
            secili_satirlar = self.list_kartlar.selectedItems()
            if not secili_satirlar:
                QMessageBox.warning(self, "Uyarı", "Lütfen bir kart seçiniz!")
                return
                
            secilen_isim = self.list_kartlar.item(secili_satirlar[0].row(), 0).text()
            
            for k in self.oyun.kullanici.kartListesi:
                if k.sporcuAdi == secilen_isim and not k.kartKullanildiMi:
                    kullanici_kart = k
                    break
                    
            if kullanici_kart.brans != brans:
                QMessageBox.critical(self, "Geçersiz Hamle", f"Sıradaki branş '{brans}'. Oynamak için sadece {brans} oyuncusu seçmelisiniz!")
                return
                
        bot_kart = self.oyun.bilgisayar.kartSec(brans)
        
        if bot_kart:
            self.resim_yukle(self.lbl_bot_resim, bot_kart)
            b_kart_ismi = bot_kart.sporcuAdi
        else:
            self.lbl_bot_resim.clear()
            self.lbl_bot_resim.setText("Bilgisayarda uygun kart yok")
            b_kart_ismi = "YOK"
            
        sonuc_mesaji = self.oyun.tur_oyna(kullanici_kart, bot_kart, brans)
        
        # Puan Pop-Up Gösterimi
        sd = self.oyun.son_karsilasma_detaylari
        if sd: # Hükmen galibiyet/Mağlubiyette detay dictionary oluşmaz
            k_detay = sd["oyuncu"]["detay"]
            b_detay = sd["bilgisayar"]["detay"]
            dialog = PuanDetayDialog(
                k_detay, sd["oyuncu"]["kart"], sd["oyuncu"]["puan"],
                b_detay, sd["bilgisayar"]["kart"], sd["bilgisayar"]["puan"], self
            )
            dialog.exec_()
        else:
            QMessageBox.information(self, "Hamle Skoru Yok", sonuc_mesaji)
            
        # Maç Sonucu
        if sd:
            QMessageBox.information(self, "Tur Sonucu", sonuc_mesaji)

        self.oyun.tur_ilerlet()
        self.ekrani_guncelle()
        
        if self.oyun.kalan_tur == 0:
            self.oyun_sonu()
            
    def ekrani_guncelle(self):
        self.lbl_bilgi.setText(f"TUR: {self.oyun.siradaki_brans()}  |  KALAN TUR: {self.oyun.kalan_tur}")
        o_adi = self.oyun.kullanici.oyuncuAdi
        self.lbl_skor.setText(f"SKOR  =>  {o_adi}: {self.oyun.kullanici.skor}   |   Bilgisayar: {self.oyun.bilgisayar.skor}")
        self.lbl_moral.setText(f"MORAL  =>  {o_adi}: {self.oyun.kullanici.moral}   |   Bilgisayar: {self.oyun.bilgisayar.moral}")
        
        self.kart_listesini_guncelle()
        
        self.lbl_kullanici_resim.clear()
        self.lbl_kullanici_resim.setText("Sıradaki kartı\nseçin")
        
        if self.list_bot_kartlar.isHidden():
            self.lbl_bot_resim.clear()
            self.lbl_bot_resim.setText("Bilgisayar\nKartı Gizli")
        else:
            self.guncelle_bot_gorunumu()

    def oyun_sonu(self):
        o_adi = self.oyun.kullanici.oyuncuAdi
        if self.oyun.kullanici.skor > self.oyun.bilgisayar.skor:
            kazanan = f"{o_adi} (Oyuncu)"
        elif self.oyun.kullanici.skor < self.oyun.bilgisayar.skor:
            kazanan = "Bilgisayar"
        else:
            kazanan = "Berabere"
            
        self.oyun.istatistik.log_ekle(f"Oyun Bitti. Kazanan: {kazanan}")
        self.oyun.istatistik.rapor_olustur("mac_sonucu.txt")
        QMessageBox.information(self, "Lig Bitti", f"Oyun Sona Erdi!\nKazanan: {kazanan}\nRapor mac_sonucu.txt olarak güncellendi.")
        self.close()

if __name__ == '__main__':
    app = QApplication(sys.argv)
    
    # Tüm uygulama genelinde (Ana pencere ve QMessageBox'lar dahil)
    # Koyu Temanın tüm formlarda hatasız okunmasını sağlayan Kök Stiller
    app.setStyleSheet("""
        QMainWindow, QDialog, QMessageBox { background-color: #121212; }
        QWidget { color: #E0E0E0; font-family: 'Segoe UI', Arial, sans-serif; font-size: 14px; }
        QLabel { color: #E0E0E0; }
        QPushButton { background-color: #333333; border: 1px solid #555555; color: white; padding: 10px; border-radius: 5px; }
        QPushButton:hover { background-color: #4CAF50; border: 1px solid #4CAF50; }
        QTableWidget { background-color: #1a1a1a; color: white; gridline-color: #333333; border: none; selection-background-color: #4CAF50; }
        QHeaderView::section { background-color: #2b2b2b; color: white; border: 1px solid #555555; padding: 5px; font-weight: bold; }
        QLineEdit { background-color: #2b2b2b; color: white; border: 1px solid #555555; border-radius: 4px; padding: 8px; }
        QComboBox { background-color: #2b2b2b; color: white; border: 1px solid #555555; padding: 5px; }
        QComboBox QAbstractItemView { background-color: #2b2b2b; color: white; selection-background-color: #4CAF50; }
        QScrollBar:vertical { background-color: #1a1a1a; width: 15px; }
        QScrollBar::handle:vertical { background-color: #555555; border-radius: 5px; }
    """)
    
    pencere = AnaPencere()
    pencere.show()
    sys.exit(app.exec_())
