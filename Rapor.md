# KOCAELİ SAĞLIK VE TEKNOLOJİ ÜNİVERSİTESİ PROJE FORMATI

*(Logonuzu Buraya Ekleyebilirsiniz)*

**T.C KOCAELİ SAĞLIK VE TEKNOLOJİ ÜNİVERSİTESİ** 
**MÜHENDİSLİK VE DOĞA BİLİMLERİ FAKÜLTESİ** 
**BİLGİSAYAR/YAZILIM MÜHENDİSLİĞİ** 

**PROJE KONUSU:** Akıllı Sporcu Kart Ligi Simülasyonu

**ÖĞRENCİ ADI:** [Adınızı Yazınız]
**ÖĞRENCİ NUMARASI:** [Numaranızı Yazınız]

**ÖĞRENCİ ADI:** (Varsa) [Adınızı Yazınız]
**ÖĞRENCİ NUMARASI:** (Varsa) [Numaranızı Yazınız]

**ÖĞRENCİ ADI:** (Varsa) [Adınızı Yazınız]
**ÖĞRENCİ NUMARASI:** (Varsa) [Numaranızı Yazınız]

**DERS SORUMLUSU:** PROF. DR./DR. ÖĞR. ÜYESİ ………… 

**TARİH:** 02.04.2026

---

## 1. GİRİŞ 

**Projenin amacı:** 
Bu projenin amacı, Nesne Yönelimli Programlama (OOP) kavramlarını (Soyutlama, Kalıtım, Polimorfizm, Kapsülleme) tam kapasiteyle kullanarak modern ve kullanıcı arayüzlü (GUI) bir Kutu Oyunu / Kart Oyunu motoru geliştirmektir. Aynı zamanda temel veri yapılarının şifrelenmesi ve makineye karşı (Yapay Zeka) oynanabilir stratejilerin oluşturulması hedeflenmektedir.

**Projede gerçekleştirilmesi beklenenler:** 
* 3 Ana branşın (Futbol, Basketbol, Voleybol) alt sınıf kalıtımlarıyla modellenmesi. Karta dayalı 24 elit oyuncu veriseti içeren dış bir simülasyon veri tabanı (`sporcular.csv`) okunması.
* Kullanıcıların maç esnasında "Enerji Kaybı (-%20, -%10), Bonus Moral (+5,+10,-5) ve XP (Deneyim Puanı/Level) sistemini içeren interaktif bir matematiksel altyapının (`Güncel Puan = Temel Özellik + Moral + Özel Yetenek + Seviye - Enerji Cezası`) entegrasyonu.
* PyQt5 kullanılarak sistem yapısına tamamen uygun siyah-neon temalı, gerçekçi bir mobil oyun hissiyatı sağlayan Arayüzün, Dinamik Puan Popup kartlarının ve çizimlerin (`QPainter`) ayarlanması.
* Yapay zekaya (Bilgisayara) kolay ve orta dereceli mantıksal kart seçme özelliklerinin strateji design pattern aracılığı ile kodlanması.

---

## 2. GEREKSİNİM ANALİZİ 

**Arayüz gereksinimleri:** 
* Kullanıcı adı ve şifreyle güvenli otantikasyon sağlayan "Kayıt Ol ve Giriş Yap" oturum ekranları (`QStackedWidget`).
* "SPORCU KART OYUNU" başlığıyla neon aydınlatmalı "Football Edition, Basketball Edition..." alt etiketlerine sahip Koyu Temalı ana yönlendirme masası.
* Kartlarda sporcu ismi, seviyesi (Lvl), enerji yüzdesi (% Barı), gücü ve özel yeteneğini anlık render eden çizim sınıfları (`QPainter`, `QPixmap`, `QRect`).
* Masadaki her karşılaştırmada matematik hesaplamalarını alt alta detaylandıran `QDialog` tabanlı merkez VS (Gösterge) ekranı.
* *Donanım Arayüzü:* Gündelik bir mouse, klavye ve işletim sistemi ortamı programın verimli çalışması için yeterlidir.

**Fonksiyonel gereksinimler:** 
* Sistemde 24 kart mevcuttur. Başlangıçta algoritma ile Kart karıştırma işlemi (`random.shuffle`) yapılarak kullanıcıya ve bilgisayara 12'şer kart (en az 4'er farklı branş olacak şekilde rastgele) dağıtılır.
* Sabit Futbol -> Basketbol -> Voleybol tur şeması veya sisteme sonradan ilave edilen "Dinamik Branş / Turu Değiştir" fonksiyonu aracılığıyla zorunlu eşleştirmeler yaratılır. Bu eşleşmede pass geçen veya elinde o branş kartı olmayan oyuncu o raund için "Hükmen Mağlup (8 Puan kaybı)" ile yaptırıma uğratılır.
* 4 XP ve 8 XP ulaşımlarında oyuncu statüsü Seviye 2 ve Seviye 3'e atlatılır ve altın çerçeveli parlama bonusu (+5/10 güç) kazanılır.
* Maç sonunda kazanan logları `mac_sonucu.txt` text-base sistemine kaydedilir, İstatistikler arayüzünden görüntülenir.

---

## 3. DİYAGRAMLAR 

*Aşağıya projenin teknik çizim diyagramlarını yerleştiriniz.*

**1. Use-Case Diagramı:**
*[Buraya Use-Case (Kullanım Durumu) Diyagramınızın görsel ekran alıntısını yerleştiriniz. Örn: "Oyuncu -> Oyuna Başla, Kart Oyna, Ayarları Sıfırla"]*

**2. Class Diagramı (Sınıf Diyagramı) veya ER Diyagramı:**
*[Buraya "Model -> Sporcu -> Futbolcu" ve OzelYetenek Polymorphism taslağını özetleyen Sınıf Diyagramınızı veya Veri Akışlarınızı gösteren görselleri yerleştiriniz]*

---

## 4. TASARIM 

**Mimari tasarım:** 
Projemiz MVC-benzeri parçalı dosyalar hiyerarşisinde yapılandırılmıştır:
1. `models.py`: Soyut sınıf kalıtımlarını, stat niteliklerini, Seviye atlama kodlarını ve `performansHesapla(...)` iç fonksiyonunu yönetir.
2. `game_manager.py`: Sahne kontrolcüsüdür. Puan dağıtımı, moral işlemleriştirilmesi (Captain/Veteran kartlarının aktivasyonu), branş kontrolünü sağlar.
3. `strategies.py`: Yapay zekanın "Kolay (Rastgele)" ve "Orta (En Zeki Hamle)" karar modüllerini Strategy Design Pattern olarak verir. 
4. `main.py`: Kullanıcının etki edebildiği tüm GUI denetleyicileri ve olay yakalayıcıları (Listeners) bu bölmededir.

**Kullanılacak teknolojiler:** 
* **Yazılım Dili:** Python 3.
* **Görsel Tasarım:** Tasarım hiyerarşisi oluşturmak ve formlar yaratmak için geniş çaplı `PyQt5` kütüphanesi ve modern CSS stylesheet'leri (Koyu Tema) kullanıldı.
* **Depolama:** `.csv` veri tabloları ve `.txt` güvenlik modülleri kullanıldı. 

**Veri tabanı tasarımı:** 
Veri mimarisi iki uçlu metin sistemine dayanır: 
- `sporcular.csv`: İçinde 24 elit (Ronaldo, Vargas vb.) tanımlı oyuncuyu ID, Branş, Temel Güç, Özel Yetenek gibi listeli şekilde taşır. `data_reader.py` tarafından nesneye dönüştürülürler.
- `kullanicilar.txt`: Uygulama içinden kaydedilen kullanıcı isimlerini ve şifrelerini metinsel veri tabanı ilkesiyle biriktiren Auth katmanıdır.

**Kullanıcı arayüzü tasarımı:** 
* UI tasarımları karanlık/neon temalarına dayalı olarak sıfırdan oluşturulmuş ve esnek özelliklerle doldurulmuştur.
* `QTableWidget` kullanılarak destemizde olan ve kalan kartların tüm istatistiklerini (Örn: Enerji %20, Lvl 2, Legend vs.) incelediğimiz satır ve sütunlar tasarlanmıştır.

*[BURAYA PROGRAMI ÇALIŞTIRIP GİRİŞ EKRANININ, VE KARTI OYNADIĞINIZ AN ÇIKAN "DİNAMİK VS EKRANI"NIN RESİMLERİNİ EKLERSENİZ ÇOK ETKİLEYİCİ OLUR]*

---

## 5. UYGULAMA 

**Kodlanan bileşenlerin açıklamaları:** 
* OYUNCU POLİMORFİZMİ: Soyut `Sporcu` sınıfını temel alan `Futbolcu`, `Basketbolcu` ve `Voleybolcu` sınıfları tasarlanmış, hepsinde maç performansını matematiksel hesaplayan `performansHesapla()` adlı aynı fonksiyona farklı parametreler okutturulmuştur.
* YETENEK POLİMORFİZMİ: Soyut `OzelYetenek` sınıfı ve onun altına konumlandırılmış "ClutchPlayer, Legend, Defender, Veteran, Finisher ve Captain" isimli sınıflar, farklı tur sayılarında (`oyun_durumu['kalan_tur']`), ve farklı enerji şartlarında polimorfik olarak dinamik bonus sağlamaktadır.

**Görev dağılımı:** 
* Sistemin OOP alt yapısının kodlanması.
* Grafiksel kullanıcı arayüzü ile modern kart oyununun bütünleştirilmesi ve test edilmesi.
* Formüle dayalı (Moral, Ceza) matematik dökümlerinin yazılması. Makine bilgisayarına özgü "Orta Strateji" adlı veri okuyucu yapay zeka taslaklarının yapılandırılması. 
*(Eğer projeyi 2-3 kişi yaptıysanız buraya aranızda hangi arkadaşın nereyi yaptığını maddeler hâlinde açıkça belirtiniz, eğer tek kişi yaptıysanız bu kısmını dilediğiniz gibi formata göre özetleyiniz.)*

**Karşılaşılan zorluklar ve çözüm yöntemleri:** 
* **Zorluk:** "Arayüz görsel detaylarında kartın üzerinde enerji barının, sporcunun adı, branşı, yeteneği bulunmalıdır." Ancak projenin klasör boyutlarında 24 ayrı oyuncunun yüksek boyutlu resimlerinin tutulması imkansızlaşıyor, bellek sorunları yaratıyordu.
  *Çözüm:* İmage modülüne varsayılan resim bulunamadığında devreye giren çok akıllı bir `QPainter` sistemi geliştirildi. Arka plana branşa özel koyu bir zemin atılarak, kenarlarına beyaz çizgiler çekildi ve "Güç, Seviye, % Enerji İlerleme Çubuğu (Progress Bar)" arayüze özel olarak yazılımla dinamik çizdirildi.
* **Zorluk:** Yapay zekanın gizlice ne hamle yaptığını, bizim hangi hatayı (Defender yeteneği ile) kesip kesemediğimizi görmek/test etmek projede zorluk çıkartıyordu. 
  *Çözüm:* Ortaya "Test Modu: Bilgisayarın Kartını Gizle/Göster" tuşu eklendi. Oyuncu bu tuşla arayüzü manipüle ederek kapalı uçlu listeleri görebilmektedir.

**Proje isterlerine göre eksik yönler:** 
Verilen ödev yönergesi dokümanındaki; 24 oyuncunun branş kuralı dağılımları, koyu-mobil oyun modern arayüz hissiyatlı GUI, "Dinamik Puan Hesaplama Paneli" penceresi, Legend / Clutch Player vb. 6 özel yeteneğin tamamı, Seviye Atlama Matematikleri, XP Mantıkları ve İstatistik sistemi vs. harfi harfine (%100) sisteme implemente edilmiş olup herhangi bir eksik bırakılmamıştır. 

---

## 6. TEST VE DOĞRULAMA 

**Yazılımın test süreci:** 
* Sınır değerleri analizi ve modüler yapı testi üzerinden yazılım defalarca derlenmiştir.
* Bilinçli olarak farklı sporculardan (`Futbol` eldeyken `Basketbol`) kartları zorlanarak atılarak "Hamle Engelleme" algoritmasının hata tölore etme eşiği ölçülmüştür.
* Uygulamanın ayarlar menüsüne **Sıfırlama İşlevi (Formatlama Modülü)** eklenerek, log kayıtlarının test süreçleri bitiminde kolaylıkla temizlenmesine imkan tanınmıştır.
* `mevcut_tur` algoritması üzerinden sisteme eklenen **Dinamik Tur ve Branş Tuşu**, projenin kalıpların dışında da bir esneklikte çalıştığını doğrulamak amacıyla test aracına döndürülmüştür.

**Yazılımın doğrulanması:** 
Test edilmiş arayüzün doğrulama çıktıları şöyledir:
* Puanlama sistematiğinin formülünde (`Temel Özellik + Moral + Özel Yetenek + Seviye - Enerji Cezası`) rakamların matematiksel popup ekranlarında %100 doğruluğunun uyuştuğu hesaplanmıştır.
* Legend yeteneği kart gücünü ikiye başarıyla katlayıp, Defender rakip statlarını tam yarıya düşürüp doğrulamasını sorunsuz şekilde gerçekleştirmiştir. (Özel yetenekler tam kapsamlı şekilde uyumludur).

---

## 7. GITHUB BAĞLANTILARI 

**Proje Depo Linki:** 
[Buraya Github linkinizi ekleyiniz: örn https://github.com/KullaniciAdiniz/Lab2Proje1] 
*(Hocalarınızın projeyi kolaylıkla inceleyebilmesi adına deponuzu "Public" durumunda barındırmayı unutmayınız)* 
