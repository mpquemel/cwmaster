# CW Master Pro — Amatör Telsizciler İçin Erişilebilir Mors Alfabesi Eğitmeni

- **Yazar:** Melhym Quemel (`mpquemel@gmail.com`)
- **Sürüm:** 1.0.0
- **Uyumluluk:** NVDA 2026.1 ila 2026.3.3 (64-bit, Windows, Python 3.13+)
- **Lisans:** GNU General Public License v2 (GPL v2)
- **Proje sayfası:** [https://github.com/mpquemel/cwmaster](https://github.com/mpquemel/cwmaster)

---

## İçindekiler

- [1. CW Master Pro Nedir ve Kimler İçindir](#içindekiler)
- [2. Hızlı Başlangıç](#1-cw-master-pro-nedir-ve-kimler-içindir)
- [3. Eğitim İstasyonu Penceresi](#2-hızlı-başlangıç)
- [4. Eğitim Modları: Gönderim, Alım ve Koch Yöntemi](#3-eğitim-istasyonu-penceresi)
- [5. PARIS Zamanlaması, ARRL Farnsworth Yöntemi ve Yükseltilmiş Kosinüs Sesi](#4-eğitim-modları-gönderim-alım-ve-koch-yöntemi)
- [6. Bant Koşulları: QRN Gürültüsü, QSB Sönümleme ve Kötü Koşullar](#5-paris-zamanlaması-arrl-farnsworth-yöntemi-ve-yükseltilmiş-kosinüs-sesi)
- [7. Ayarlanabilir Rastgele Alıştırma Grupları](#6-bant-koşulları-qrn-gürültüsü-qsb-sönümleme-ve-kötü-koşullar)
- [8. Alıştırma QSO'ları, Yarışma Seri Numaraları ve İstasyon Çağrı İşareti](#7-ayarlanabilir-rastgele-alıştırma-grupları)
- [9. Mors Sesini WAV Olarak Dışa Aktarma](#8-alıştırma-qsoları-yarışma-seri-numaraları-ve-istasyon-çağrı-işareti)
- [10. Klavye Kısayolları Başvuru Kılavuzu](#9-mors-sesini-wav-olarak-dışa-aktarma)
- [11. İstatistikler ve Kayıtlı Ön Ayarlar](#10-klavye-kısayolları-başvuru-kılavuzu)
- [12. Veri Depolama ve Gizlilik](#11-istatistikler-ve-kayıtlı-ön-ayarlar)
- [13. Sorun Giderme ve Sıkça Sorulan Sorular](#12-veri-depolama-ve-gizlilik)
- [14. Lisans ve Katkıda Bulunanlar](#13-sorun-giderme-ve-sıkça-sorulan-sorular)

---

## 1. CW Master Pro Nedir ve Kimler İçindir

CW Master Pro, özellikle NVDA ekran okuyucu için tasarlanmış erişilebilir bir Mors Alfabesi (CW) eğitmeni ve saf Python PCM ses sentezleyicisidir. Temiz yükseltilmiş kosinüs Mors kodunu dinlemekten karakter bazlı puanlamalı kör dinleme alıştırmaları yapmaya, Koch yönteminin 40 dersinin tamamını çalışmaktan gerçekçi amatör telsiz QSO'ları uygulamaya ve WAV alıştırma kayıtları dışa aktarmaya kadar her iş akışı; akıcı klavye, konuşma ve Braille kullanımı için oluşturulmuştur.

CW Master Pro şu kullanıcılar için tasarlanmıştır:

- **Görme engelli ve az gören amatör telsiz operatörleri:** Sıfırdan CW öğrenen, kafadan kopyalama hızını geliştiren veya gerçekçi HF bant gürültüsü (QRN) ve iyonosferik sönümleme (QSB) altında yarışmalara hazırlanan kullanıcılar.
- **Gören ve görme engelli Mors meraklıları:** Matematiksel olarak tam PARIS zamanlaması ve resmi ARRL Farnsworth aralığıyla NVDA içinde hafif, sıfır bağımlılıklı bir CW istasyonu isteyen kullanıcılar.
- **Eğitmenler ve kulüp çalıştırıcıları:** Çevrimdışı dinleme için özel alıştırma metinleri, rastgele karakter grupları ve 44100 Hz WAV dosyaları oluşturmak isteyenler.

### Sistem Gereksinimleri

- **Ekran okuyucu:** NVDA `2026.1` ila `2026.3.3` (64-bit, Python 3.13+).
- **İşletim sistemi:** Microsoft Windows (64-bit, NVDA kurulumunuzla uyumlu).
- **Harici bağımlılık yok:** Mors kodlayıcı, PCM ses sentezleyici, oturum yöneticisi ve WAV dışa aktarıcı 100% saf Python standart kütüphanesiyle yazılmıştır. İnternet erişimi veya harici paket gerekmez.

### Kurulum

#### NVDA Eklenti Mağazasından Kurulum

1. `NVDA+N` tuşlarına basarak NVDA menüsünü açın.
2. **Araçlar** öğesine gidin, ardından **Eklenti Mağazası...** seçeneğini seçin.
3. **Kullanılabilir eklentiler** sekmesine geçin, `cwMaster` veya `CW Master Pro` araması yapın ve **CW Master Pro** eklentisini seçin.
4. **Kur** düğmesini etkinleştirin, indirme işleminin tamamlanmasını bekleyin ve istendiğinde NVDA'yı yeniden başlatın.

#### `.nvda-addon` Dosyasından Kurulum

1. `cwMaster-1.0.0.nvda-addon` dosyasını uygun bir klasöre indirin.
2. Dosyayı doğrudan Dosya Gezgini'nden `Enter` tuşuna basarak açın **veya** **NVDA menüsü → Araçlar → Eklenti Mağazası...** yolunu açın, **Harici kaynaktan kur...** seçeneğini etkinleştirin ve `cwMaster-1.0.0.nvda-addon` dosyasını seçin.
3. **Evet** seçeneğini etkinleştirerek kurulumu onaylayın, ardından eklentinin, Araçlar menüsü öğesinin, Ayarlar panelinin ve klavye kısayolunun yüklenmesi için NVDA'yı yeniden başlatın.

---

## 2. Hızlı Başlangıç

Bir dakikadan kısa sürede ilk Mors kodu gönderiminizi duymak için şu adımları izleyin:

1. Windows'ta herhangi bir yerden `NVDA+Alt+Shift+M` tuşlarına basın **veya** **NVDA menüsü (`NVDA+N`) → Araçlar → CW Master Pro...** yolunu açın.
2. **CW Master Pro - Mors Alfabesi Eğitim İstasyonu** penceresi, klavye odağı doğrudan **Gönderilecek metin:** kutusunda olacak şekilde açılır.
3. Örneğin `CQ CQ DE W1AW K` gibi bir alıştırma ifadesi yazın veya hemen rastgele alıştırma grupları oluşturmak için `Ctrl+G` tuşlarına basın.
4. Mors sesini sentezleyip dinlemek için `F5` tuşuna basın (veya **Oynat (F5)** düğmesini etkinleştirin). NVDA `Transmitting (X.X seconds).` mesajını seslendirir ve oynatmayı başlatır.
5. Oynatmayı hemen durdurmak için istediğiniz anda `F6` tuşuna basın (veya **Durdur (F6)** düğmesini etkinleştirin).
6. Hızı 2 WPM azaltmak için `F7` tuşuna veya 2 WPM artırmak için `F8` tuşuna basın; işiniz bittiğinde `Esc` tuşuna basın (veya **Kapat** düğmesini etkinleştirin) — tercihleriniz otomatik olarak kaydedilir.

---

## 3. Eğitim İstasyonu Penceresi

**CW Master Pro - Mors Alfabesi Eğitim İstasyonu** iletişim kutusu açıldığında odak **Gönderilecek metin:** alanına yerleşir. Tüm denetimler arasında `Tab` ve `Shift+Tab` tuşlarıyla gezinebilir veya standart Windows `Alt` erişim tuşlarını kullanarak doğrudan istediğiniz denetime atlayabilirsiniz.

### Bölüme Göre Denetimler

| Denetim | Aralık / Seçenekler | Amaç |
|---|---|---|
| `Training mode:` | `Transmit`, `Receive (listening copy)`, `Koch method` | Etkin eğitim iş akışını seçer. `Koch method` moduna geçildiğinde alfabe olarak otomatik biçimde `Current Koch lesson` seçilir. |
| `Mask text (blind copy)` | Onay kutusu (varsayılan: işaretli değil) | `Receive` veya `Koch` modundayken konuşma ve Braille çıktısının cevabı açığa çıkarmaması için `Text to transmit:` alanındaki gönderilen metni gizler (`[Hidden in blind copy mode]` gösterir ve düzenlemeyi kilitler). |
| `Text to transmit:` | Çok satırlı metin kutusu | Sentezlenecek kaynak metin veya kör kopyalama sırasında gizli yer tutucu. Pencere açıldığında başlangıç odağını alır. |
| `Your copied text (Receive / Koch):` | Çok satırlı metin kutusu | Alım ve Koch alıştırmaları sırasında kulaktan duyduklarınızı yazdığınız alan. |
| `Check Answer` | Düğme | Kopyaladığınız metni gönderilen metne göre puanlar, doğruluk raporunu seslendirir, en iyi Koch puanlarını günceller ve oturumu günlüğe kaydeder. |
| `Start Lesson` | Düğme | Koch moduna geçer, geçerli Koch dersi için gruplar oluşturur, odağı kopyalanan metin kutusuna taşır, ders karakterlerini seslendirir ve oynatmayı otomatik olarak başlatır. |
| `Next Lesson` | Düğme | Sonraki Koch dersine ilerler (Ders 40'a kadar), ilerlemeyi kaydeder ve dersin karakterlerini seslendirir. |
| `Previous Lesson` | Düğme | Önceki Koch dersine geri döner (Ders 1'e kadar), ilerlemeyi kaydeder ve dersin karakterlerini seslendirir. |
| Koch durum etiketi | Salt okunur metin | Etkin Koch dersi için `Lesson N/40: <chars> (Best: X%)` bilgisini gösterir. |
| `Groups:` | `1` ile `100` arası (varsayılan `20`) | **Grup Oluştur** veya **Dersi Başlat** ile oluşturulan rastgele alıştırma grubu sayısı. |
| `Size:` | `1` ile `8` arası (varsayılan `5`) | Oluşturulan her bir grup içindeki karakter sayısı. |
| `Alphabet:` | 5 karakter kümesi (varsayılan `Letters (A-Z)`) | **Grup Oluştur** düğmesinin hangi karakterlerden seçim yapacağını belirler. |
| `Generate Groups (Ctrl+G)` | Düğme | Seçilen sayı, boyut ve alfabeyi kullanarak rastgele alıştırma grupları oluşturur ve kopyaladığınız metin kutusunu temizler. |
| `Practice QSO` | Düğme | Gerçekçi bir amatör telsiz CW QSO'su veya `Contest serial` işaretliyse bir yarışma bilgi alışverişi oluşturur. |
| `Contest serial` | Onay kutusu (varsayılan: işaretli değil) | İşaretlendiğinde, **Alıştırma QSO** 3 basamaklı ardışık seri numaralı (`599 001`, `599 002`, ...) yarışma bilgi alışverişleri oluşturur. |
| `Save Preset (Ctrl+S)` | Düğme | Bir ad sorar ve geçerli metni yeniden kullanılabilir bir ön ayar olarak kaydeder. |
| `Manage Presets...` | Düğme | Kayıtlı ön ayarları yüklemek veya silmek için **CW Ön Ayarlarını Yönet** iletişim kutusunu açar. |
| `Char WPM:` | `5` ile `60` arası (varsayılan `20`) | Dakikada kelime cinsinden karakter hızı (tekil nokta/çizgi uzunluğunu belirler). |
| `Farnsworth WPM:` | `5` ile `60` arası (varsayılan `12`) | `Char WPM` değerinden düşük ayarlandığında ARRL Farnsworth aralığı kullanılarak elde edilen etkin genel kelime hızı. |
| `Tone (Hz):` | `300` ile `1200` arası (varsayılan `700`) | Hertz cinsinden CW ses tonu perdesi frekansı. |
| `Volume (%):` | `0` ile `100` arası (varsayılan `80`) | Sentezlenen CW sesinin çıkış genliği yüzdesi. |
| `QRN / Noise (%):` | `0` ile `100` arası (varsayılan `0`) | Atmosferik beyaz arka plan gürültüsü düzeyi. |
| `QSB fading` | Onay kutusu (varsayılan: işaretli değil) | Sürekli sinüzoidal iyonosferik sinyal sönümlemesini etkinleştirir. |
| `QSB period (s):` | `1` ile `30` arası (varsayılan `6`) | Saniye cinsinden tam bir QSB sönümleme döngüsünün süresi. |
| `Poor Conditions` | Düğme | Benzetimli kötü HF koşulları (`QRN 40%` + `QSB` açık) ile temiz koşullar (`QRN 0%`, `QSB` kapalı) arasında tek tıklamayla geçiş yapar. |
| `WPM Down (F7)` | Düğme | `Char WPM` değerini `2` azaltır (en az `5`) ve yeni hızı seslendirir. |
| `WPM Up (F8)` | Düğme | `Char WPM` değerini `2` artırır (en fazla `60`) ve yeni hızı seslendirir. |
| `Play (F5)` | Düğme | `Text to transmit:` alanındaki metni sentezler ve NVDA'nın `WavePlayer` bileşeni üzerinden oynatır. |
| `Stop (F6)` | Düğme | Etkin tüm sentez işlemlerini hemen iptal eder ve oynatmayı durdurur. |
| `Export WAV...` | Düğme | Sentezlenen Mors sesini 16-bit mono 44100 Hz `.wav` dosyasına akışla yazar. |
| `Statistics...` | Düğme | Genel toplamları ve son 10 oturumu gösteren **CW Master Pro - İstatistikler** iletişim kutusunu açar. |
| `Settings...` | Düğme | Geçerli ayarları kaydeder ve **NVDA Ayarları → CW Master Pro** panelini açar. |
| `Help (F1)` | Düğme | Bu kılavuzu (`readme.html`) varsayılan tarayıcınızda açar. |
| `Close` | Düğme | Oynatmayı durdurur, tüm tercihleri kaydeder ve pencereyi kapatır. |

---

## 4. Eğitim Modları: Gönderim, Alım ve Koch Yöntemi

CW Master Pro, **Eğitim modu:** bölümünden seçilebilen üç yapılandırılmış eğitim modu sunar.

### Gönderim Modu

Girdiğiniz, bir ön ayardan yüklediğiniz ya da **Grup Oluştur** veya **Alıştırma QSO** ile ürettiğiniz herhangi bir metni dinlemek için **Gönderim** modunu kullanın. Gönderim modunda **Gönderilecek metin:** alanı her zaman görünür ve düzenlenebilirdir. Oynatma normal şekilde tamamlandığında oturum süresi ve hızı **İstatistikler...** bölümüne kaydedilir.

### Alım Modu (Dinleyerek Kopyalama)

Kulağınızı sınamak ve kopyalama doğruluğunuzu ölçmek için **Alım (dinleyerek kopyalama)** modunu kullanın:

1. **Eğitim modu:** bölümünden `Receive (listening copy)` seçeneğini seçin.
2. Gönderilen metnin kaynak kutuda `[Hidden in blind copy mode]` ile değiştirilmesi ve NVDA konuşması ya da Braille tarafından yanlışlıkla okunmaması için isteğe bağlı olarak **Metni gizle (kör kopyalama)** seçeneğini işaretleyin.
3. Alıştırma grupları oluşturun (`Ctrl+G`), bir **Alıştırma QSO** üretin veya bir ön ayar yükleyin. Kör kopyalama etkinken odak otomatik olarak **Kopyaladığınız metin (Alım / Koch):** alanına taşınır.
4. Oynatmak için `F5` tuşuna basın. Alım modu, NVDA'nın konuşma duyurusunun ilk Mors karakteriyle çakışmaması için başa kısa bir 350 ms ön bekleme ekler.
5. Duyduklarınızı **Kopyaladığınız metin (Alım / Koch):** alanına yazın (büyük/küçük harf ve boşluklar puanlamayı etkilemez).
6. **Cevabı Kontrol Et** düğmesini etkinleştirin. CW Master Pro, dizi eşleştirme kullanarak metninizi gönderilen metinle hizalar (böylece tek bir harfin atlanması sonraki her harfi cezalandırmaz; buna karşın fazladan eklenen karakterler doğru biçimde cezalandırılır) ve şunu seslendirir: `You copied X of Y characters correctly, Z percent.`. Sonuç **İstatistikler...** bölümüne kaydedilir.

### Koch Yöntemi (40 Aşamalı Ders)

**Koch yöntemi**, nokta ve çizgileri saymak yerine karakter ritimlerini sesten tanımanız için Mors alfabesini ilk günden itibaren tam karakter hızında (genellikle `20 WPM`) öğretir.

- **40 aşamalı ders (G4FON / LCWO sırası):** Ders 1, 2 karakterle (`K M`) başlar. Sonraki her ders 1 yeni karakter ekler ve Ders 40 tüm 41 karakteri kapsar:

```
Lesson 1:  K M
Order:     K M R S U A P T L O W I . N J E F 0 Y ,
           V G 5 / Q 9 Z H 3 8 B ? 4 2 7 C 1 D 6 X =
```

- **Bir dersi başlatma:** **Dersi Başlat** düğmesini etkinleştirin. CW Master Pro etkin tüm sesleri durdurur, `Koch method` ve `Current Koch lesson` seçeneklerine geçer, geçerli **Gruplar:** ve **Boyut:** değerlerinizi kullanarak gruplar oluşturur, **Kopyaladığınız metin (Alım / Koch):** alanını temizleyip odaklar, `Lesson N: <chars>` duyurusunu yapar ve 350 ms ön beklemenin ardından oynatmayı otomatik olarak başlatır.
- **90% ilerleme ölçütü:** Kopyaladıklarınızı yazdıktan sonra **Cevabı Kontrol Et** düğmesini etkinleştirin. Doğruluğunuz **90% veya daha yüksek** ise NVDA `Lesson N passed! You may advance to lesson N+1.` duyurusunu yapar (Ders 40'ta `Final lesson 40 mastered!`). 90% altındaysa NVDA sizi `Reach 90 percent to advance.` mesajıyla teşvik eder.
- **Elle ders gezintisi:** İlerleme hiçbir zaman bilginiz dışında zorunlu tutulmaz. İlerlemeye veya önceki bir dersi tekrar etmeye hazır olduğunuzda **Sonraki Ders** ve **Önceki Ders** düğmelerini kullanın. Geçerli dersiniz ve her ders için en iyi doğruluk puanınız `koch_progress.json` dosyasında otomatik olarak saklanır.

---

## 5. PARIS Zamanlaması, ARRL Farnsworth Yöntemi ve Yükseltilmiş Kosinüs Sesi

### Tam PARIS Zamanlama Standardı

CW Master Pro, referans sözcük `PARIS ` ifadesinin tam olarak **50 nokta birimine** (31 birim ton ve karakter içi boşluk artı 19 birim karakterler arası ve kelimeler arası boşluk) eşit olduğu uluslararası **PARIS** zamanlama standardını uygular:

- **Nokta (dit):** `1200 / Char WPM` milisaniye (örneğin `20 WPM` hızında `60 ms`).
- **Çizgi (dah):** `3` nokta birimi (`20 WPM` hızında `180 ms`).
- **Karakter içi boşluk** (aynı karakterin nokta ve çizgileri arasında): `1` nokta birimi.
- **Karakterler arası boşluk** (aynı kelimenin karakterleri arasında): `3` nokta birimi.
- **Kelimeler arası boşluk** (kelimeler arasında): `7` nokta birimi.

### Resmi ARRL Farnsworth Yöntemi (W1NJM)

**Farnsworth WPM** değeri **Karakter WPM** değerinden düşük ayarlandığında, her bir harf yine **Karakter WPM** değerinin net ritmiyle gönderilirken, karakterler ve kelimeler arasındaki sessiz boşluklar orantılı biçimde uzatılır; böylece genel kelime hızı tam olarak **Farnsworth WPM** değerine eşit olur:

- **PARIS kelimesi başına ek boşluk bütçesi:** `Ta = (60000 / Farnsworth WPM) - (37200 / Char WPM)` milisaniye.
- **Uzatılmış karakterler arası boşluk:** `3 * Ta / 19` ms.
- **Uzatılmış kelimeler arası boşluk:** `7 * Ta / 19` ms.

**Çözümlü örnek (`20/10` WPM):** `Char WPM = 20` ve `Farnsworth WPM = 10` ile her nokta `60 ms` (20 WPM karakter ritmi), `Ta = 6000 - 1860 = 4140 ms`, karakterler arası boşluklar `653.7 ms` ve kelimeler arası boşluklar `1525.3 ms` olur — bu da tam **10 WPM** etkin hız sağlar. `Farnsworth WPM` değeri `Char WPM` değerine eşit veya ondan büyük olduğunda, `Char WPM` hızında standart PARIS aralığı kullanılır.

### Yükseltilmiş Kosinüs Tıklamasız Zarf

Sert biçimde açılıp kapanan sinüs dalgaları her nokta ve çizginin başında ve sonunda sert duyulabilir tıklamalar ("key clicks") oluşturur. CW Master Pro, her tonu pürüzsüz bir **yükseltilmiş kosinüs** (`cos^2` / Hann yarım penceresi) 5 ms yükselme ve sönümlenme rampasıyla şekillendirir ve yüksek WPM değerlerinde bunu otomatik olarak sınırlandırır; böylece her ton sıfır genlikte pürüzsüzce başlar ve biter.

### Desteklenen Mors Karakterleri, Prosign İşaretleri ve Aksanlar

CW Master Pro, tam **ITU-R M.1677-1** Uluslararası Mors tablosunu uygular:

- **Harfler ve rakamlar:** `A–Z` ve `0–9`.
- **18 standart noktalama işareti:** `. , ? ' ! / ( ) & : ; = + - _ " $ @`.
- **9 açılı ayraçlı prosign işareti** (karakterler arası boşluk olmadan kesintisiz diziler halinde gönderilir): `<AR>`, `<SK>`, `<VA>`, `<BT>`, `<KN>`, `<AS>`, `<BK>`, `<SOS>` ve `<HH>`.
- **13 Latin aksanlı CW karakteri:** `À`, `Å`, `Ä`, `Æ`, `Ç`, `Ć`, `É`, `È`, `Ñ`, `Ö`, `Ø`, `Ü` ve `ß`. Diğer Latin aksanlı harfler otomatik olarak temel ASCII harflerine dönüştürülür; desteklenmeyen semboller temiz biçimde atlanır.

---

## 6. Bant Koşulları: QRN Gürültüsü, QSB Sönümleme ve Kötü Koşullar

Gerçek amatör telsiz HF bantları nadiren sessizdir. CW Master Pro, kulağınızı gerçek dünya koşullarında kopyalamaya hazırlamanızı sağlar:

- **QRN / Gürültü (%) (`0–100%`):** Tekrarlayan döngü bozulmaları hiç duymamanız için düzensiz adımlı, önceden ölçeklenmiş rastgele bir havuz kullanarak hem tonlara hem de boşluklara gerçekçi sürekli beyaz atmosferik parazit karıştırır. Temiz stüdyo sesi için `0%` olarak ayarlayın.
- **QSB sönümleme ve QSB periyodu (sn) (`1–30` s, varsayılan `6` s):** Tüm gönderim boyunca pürüzsüz sinüzoidal iyonosferik sönümleme uygulayarak yapılandırılan döngü süresi boyunca sinyal genliğini `10%` ile `100%` arasında yumuşakça salındırır.
- **Kötü Koşullar hızlı geçişi:** Zorlu HF koşullarına (**40% QRN** artı **QSB sönümleme açık**) hemen geçmek için **Kötü Koşullar** düğmesini etkinleştirin. Temiz bant koşullarını (**QRN 0%**, **QSB kapalı**) geri yüklemek için **Kötü Koşullar** düğmesini ikinci kez etkinleştirin.

---

## 7. Ayarlanabilir Rastgele Alıştırma Grupları

Mevcut hedefinize uygun sınırsız rastgele alıştırmalar oluşturmak için grup üretecini kullanın:

- **Gruplar:** `1` ile `100` arasında grup seçin (varsayılan `20`).
- **Boyut:** Grup başına `1` ile `8` arasında karakter seçin (varsayılan `5`).
- **Alfabe:** Beş karakter kümesinden birini seçin:
  - `Letters (A-Z)` — büyük harfli İngiliz alfabesi.
  - `Numbers (0-9)` — yalnızca rakamlar; RST raporları ve seri numaraları için idealdir.
  - `Letters and numbers` — çağrı işareti eğitimi için alfasayısal karışım.
  - `Letters, numbers, and punctuation` — `A–Z`, `0–9` artı `.,?/=+-@`.
  - `Current Koch lesson` — grupları yalnızca etkin Koch dersinizin karakterleriyle sınırlar (`Training mode` değeri `Koch method` olduğunda otomatik olarak uygulanır).

Yeni bir alıştırma oluşturmak için `Ctrl+G` tuşlarına basın veya **Grup Oluştur (Ctrl+G)** düğmesini etkinleştirin. NVDA `Generated N groups of M characters.` mesajını seslendirir.

---

## 8. Alıştırma QSO'ları, Yarışma Seri Numaraları ve İstasyon Çağrı İşareti

CW Master Pro, tek bir düğmeyle gerçekçi canlı yayın amatör telsiz görüşmeleri üretebilir:

- **Standart Alıştırma QSO'su:** **Yarışma seri numarası** onay kutusunu işaretsiz bırakın ve **Alıştırma QSO** düğmesini etkinleştirin. CW Master Pro; `CQ`, `CQ DX`, DX çağrı işaretleri, RST raporları (`599`, `589`, `579`, `559`), operatör adları, QTH şehirleri, telsiz cihazları, `73` ve prosign işaretleri (`<KN>`, `<BT>`, `<AR>`, `<SK>`) içeren gerçekçi görüşmeler üretir. NVDA `Practice QSO generated with <callsign>.` mesajını seslendirir.
- **Ardışık Seri Numaralı Yarışma QSO'su:** Sıfırla doldurulmuş 3 basamaklı ardışık seri numarası içeren yarışma bilgi alışverişleri üretmek için (örneğin `TEST DE W1AW 599 001 001 BK`) **Yarışma seri numarası** seçeneğini işaretleyin ve **Alıştırma QSO** düğmesini etkinleştirin. Her yarışma QSO'su bir sonraki seri numarasını otomatik olarak artırır ve kaydeder (`001`, `002`, `003`, ...); NVDA `Contest QSO generated with serial NNN.` mesajını seslendirir.
- **İstasyon Çağrı İşareti (İsteğe Bağlı):** **NVDA menüsü → Tercihler → Ayarlar → CW Master Pro** yolunu açın (veya eğitmen penceresinde **Ayarlar...** düğmesini etkinleştirin) ve **İstasyon çağrı işareti (isteğe bağlı):** alanına çağrı işaretinizi girin (ipucu: `e.g., W1AW`). Bu alan varsayılan olarak **boştur** ve siz kendi çağrı işaretinizi girene kadar Alıştırma QSO'ları nötr `TEST` yer tutucusunu kullanır.

### NVDA Ayarları Paneli Başvuru Kılavuzu

Tüm varsayılanlar **NVDA Ayarları → CW Master Pro** bölümünden de yapılandırılabilir:

| Ayar | Varsayılan | Aralık / Seçenekler |
|---|---|---|
| `Station callsign (optional):` | Boş (`""`) | En fazla 16 büyük harfli alfasayısal / `/` / `-` karakteri |
| `Character WPM:` | `20` | `5` ile `60` arası |
| `Farnsworth WPM:` | `12` | `5` ile `60` arası |
| `Tone pitch (Hz):` | `700` | `300` ile `1200` arası |
| `Volume (%):` | `80` | `0` ile `100` arası |
| `QRN / Noise (%):` | `0` | `0` ile `100` arası |
| `Enable QSB fading` | İşaretli değil | İşaretli / İşaretli değil |
| `QSB fading period (seconds):` | `6` | `1` ile `30` arası |
| `Default group count:` | `20` | `1` ile `100` arası |
| `Default group size:` | `5` | `1` ile `8` arası |
| `Default character set:` | `Letters (A-Z)` | 5 karakter kümesi |
| `Next contest serial number:` | `1` | `1` ile `99999` arası |
| `Mask transmitted text in receive mode (blind copy)` | İşaretli değil | İşaretli / İşaretli değil |

---

## 9. Mors Sesini WAV Olarak Dışa Aktarma

Telefon, MP3 çalar veya ses düzenleyicide alıştırma yapmak için girdiğiniz, oluşturduğunuz veya ön ayardan yüklediğiniz herhangi bir metni standart bir ses dosyası olarak kaydedebilirsiniz:

1. Alıştırma metninizi girin veya oluşturun ve hız, ton, ses düzeyi, QRN ve QSB ayarlarını istediğiniz gibi yapılandırın.
2. **WAV Dışa Aktar...** düğmesini etkinleştirin, hedef dosya adını seçin ve onaylayın.
3. CW Master Pro arka plan iş parçacığında sesi işlerken NVDA `Exporting WAV file...` duyurusunu yapar ve işlem tamamlandığında `WAV file exported successfully.` mesajını seslendirir.

### Ses Özellikleri ve Güvenlik

- **Biçim:** Standart RIFF WAVE, `44100 Hz`, mono (1 kanal), 16-bit işaretli PCM (`s16le`).
- **Akış ve atomik yazma:** Ses parça parça geçici bir dosyaya akışla yazılır ve tamamlandığında atomik olarak yeniden adlandırılır; böylece uzun alıştırmalar bile en az düzeyde bellek kullanır ve iletişim kutusunu kapatmak bozuk bir dosya bırakmadan dışa aktarmayı temiz biçimde iptal eder.
- **Güvenli masaüstü koruması:** Windows güvenli masaüstünde WAV dosyası dışa aktarma otomatik olarak devre dışı bırakılır.

---

## 10. Klavye Kısayolları Başvuru Kılavuzu

### Genel NVDA Kısayolları

| Kısayol | Eylem | Notlar |
|---|---|---|
| `NVDA+Alt+Shift+M` | CW Master Pro Mors Alfabesi Eğitim penceresini açar | NVDA `2026.3.3` sürümünde çakışmasız olduğu doğrulanmıştır. Zaten açıksa pencereyi öne getirir ve odaklar. |
| *(Varsayılan olarak atanmamış)* | CW Master Pro ayarlarını açar | **NVDA menüsü → Tercihler → Girdi Hareketleri → CW Master Pro** bölümünden dilediğiniz özel kısayolu atayabilirsiniz. |

### Eğitmen Penceresi Kısayolları

Tüm pencere kısayolları, **CW Master Pro - Mors Alfabesi Eğitim İstasyonu** içinde odağın hangi denetimde olduğundan bağımsız olarak çalışır:

| Kısayol | Eylem |
|---|---|
| `F5` | Geçerli metni oynat / gönder |
| `F6` | Ses oynatmayı hemen durdur |
| `F7` | WPM Azalt — Karakter WPM değerini `2` azalt |
| `F8` | WPM Artır — Karakter WPM değerini `2` artır |
| `Ctrl+G` | Rastgele alıştırma grupları oluştur |
| `Ctrl+S` | Geçerli metni adlandırılmış bir ön ayar olarak kaydet |
| `F1` | Yardım belgelerini (`readme.html`) aç |
| `Esc` | Oynatmayı durdur, ayarları kaydet ve pencereyi kapat |

---

## 11. İstatistikler ve Kayıtlı Ön Ayarlar

### Oturum İstatistikleri

**CW Master Pro - İstatistikler** penceresini açmak için **İstatistikler...** düğmesini etkinleştirin:

- **Genel özet satırı:** Kaydedilen tüm oturumlar genelinde (dahili olarak en fazla 500 oturum saklanır) `Total sessions`, `Average accuracy`, `Best speed` (WPM) ve `Total practice` (saniye) bilgilerini gösterir.
- **Son oturumlar (son 10):** En son 10 oturumu (en yenisi en üstte olacak şekilde) **Tarih**, **Mod** (Koch alıştırmaları için `Koch L<N>` dahil), **WPM** (`Char/Farnsworth`), **Doğruluk** (`correct/total (pct%)` veya Gönderim oturumları için `N/A`) ve **Süre** sütunlarıyla gösteren erişilebilir rapor tablosu.
- **Geçmişi Temizle:** Erişilebilir bir Evet/Hayır onay iletişim kutusundan sonra kaydedilmiş tüm istatistikleri siler.

### Kayıtlı Metin Ön Ayarları

- **Ön ayar kaydetme:** `Ctrl+S` tuşlarına basın veya **Ön Ayarı Kaydet (Ctrl+S)** düğmesini etkinleştirin, açıklayıcı bir ad girin (örneğin `CQ DX Call` veya `My Callsign`) ve `Enter` tuşuna basın.
- **Ön ayar yükleme veya silme:** **CW Ön Ayarlarını Yönet** iletişim kutusunu açmak için **Ön Ayarları Yönet...** düğmesini etkinleştirin. **Kayıtlı ön ayarlar:** listesinden bir ön ayar seçin ve eğitmene yerleştirmek için **Yükle** düğmesini ya da kalıcı olarak kaldırmak için **Sil** düğmesini (Evet/Hayır onayıyla) etkinleştirin.

---

## 12. Veri Depolama ve Gizlilik

### Verilerinizin Depolandığı Yer

Tüm kullanıcı ayarları ve verileri NVDA'nın kendi yapılandırma dizini içinde kalır (`<configPath>`: kurulu NVDA'da `%APPDATA%\nvda\` veya taşınabilir kopyalarda `<NVDA portable folder>\userConfig\`):

| Konum | İçerik |
|---|---|
| `config.conf["cwmaster"]` | Skaler kullanıcı tercihleri (NVDA `2026.3+` sürümlerinde `config.configSections`, NVDA `2026.1`–`2026.2` sürümlerinde `config.conf.spec` aracılığıyla kaydedilir). |
| `<configPath>\cwmaster\config.json` | Skaler tercihlerinizin atomik JSON yedeği / geri dönüş dosyası. |
| `<configPath>\cwmaster\koch_progress.json` | Geçerli Koch ders numarası (`1–40`) ve ders başına en iyi doğruluk puanı. |
| `<configPath>\cwmaster\stats.json` | Eğitim oturumu geçmişi (en fazla 500 kayıt). |
| `<configPath>\cwMaster_presets.json` | Kayıtlı adlandırılmış CW metin ön ayarları. |

### Gizlilik, Güvenlik ve Kaldırma

- **100% çevrimdışı:** CW Master Pro sıfır ağ isteği yapar ve sıfır telemetri gönderir.
- **Salt okunur ve güvenli masaüstü güvenliği:** Disk yazma işlemleri `NVDAState.shouldWriteToDisk()` denetimine uyar; WAV dışa aktarma ve harici tarayıcı yardımı Windows güvenli masaüstünde otomatik olarak devre dışı bırakılır.
- **Kaldırma sırasında veriler korunur:** CW Master Pro eklentisini kaldırmak yapılandırma bölümünün kaydını temiz biçimde siler ve ön ayarlarınızı, Koch ilerlemenizi veya istatistik dosyalarınızı **asla** sessizce silmez.

---

## 13. Sorun Giderme ve Sıkça Sorulan Sorular

### Oynat (F5) düğmesine basıyorum ama hiçbir şey duymuyorum

1. Eğitmen penceresindeki **Ses düzeyi (%)** ayarını kontrol edin (`0` değerinden büyük olmalıdır, varsayılan `80`).
2. **Ton (Hz)** ayarını kontrol edin (insan işitme aralığının tam ortasındaki `700 Hz` değerini deneyin).
3. Metninizin geçerli Mors karakterleri (`A–Z`, `0–9`, desteklenen noktalama işaretleri veya prosign işaretleri) içerdiğinden emin olun. İçermiyorsa NVDA `No transmittable Morse characters found.` duyurusunu yapar.
4. NVDA'nın seçili ses çıkış aygıtını ve Windows Ses Düzeyi Karıştırıcısı'nı kontrol edin — CW Master Pro sesi NVDA'nın `WavePlayer` (`AudioPurpose.SOUNDS`) bileşeni üzerinden oynatır.

### Ses erken duruyor, üst üste biniyor veya ikinci kez başlamıyor

CW Master Pro çakışan gönderimleri önler: ses zaten oynatılıyorken `F5` tuşuna basarsanız NVDA `Playback is already in progress. Press F6 to stop.` duyurusunu yapar. Oynatmayı hemen iptal etmek için önce `F6` tuşuna basın, ardından yeniden `F5` tuşuna basın.

### "Gönderilecek metin:" alanındaki metin neden sesli okunmuyor veya "[Kör kopyalama modunda gizlendi]" olarak görünüyor?

**Alım (dinleyerek kopyalama)** veya **Koch yöntemi** modundayken **Metni gizle (kör kopyalama)** seçeneğiniz işaretlidir. Bu özellik, yalnızca kulaktan kopyalama yapabilmeniz için cevabı bilinçli olarak gizler. Kaynak metni doğrudan okumak veya düzenlemek istediğinizde **Metni gizle (kör kopyalama)** seçeneğinin işaretini kaldırın ya da **Gönderim** moduna geçin.

### CW Master Pro, NVDA 2026.1 ila 2026.3.3 sürümleriyle nasıl çalışır?

CW Master Pro 1.0.0, özellikle 64-bit NVDA `2026.1`–`2026.3.3` (Python 3.13+) için geliştirilmiştir. NVDA `2026.3+` sürümlerinde otomatik olarak `config.configSections` kullanır, NVDA `2026.1`/`2026.2` sürümlerinde temiz biçimde `config.conf.spec` yapısına geri döner, modern `gui.message.MessageDialog` onay iletişim kutularını kullanır ve çakışmasız genel kısayol `NVDA+Alt+Shift+M` ile çalışır.

### Farnsworth WPM değerini Karakter WPM değerinden yüksek ayarladığımda Farnsworth hızı neden değişmiyor?

Tanım gereği, Farnsworth aralığı yalnızca `Farnsworth WPM` değeri `Char WPM` değerinden **düşük** olduğunda karakterler ve kelimeler arasındaki boşlukları yavaşlatır. `Farnsworth WPM` değeri `Char WPM` değerine eşit veya ondan yüksekse `Char WPM` hızında standart PARIS zamanlaması kullanılır.

### Kilit ekranında veya UAC isteminde neden WAV dosyası dışa aktaramıyorum ya da Yardım'ı açamıyorum?

Güvenlik nedeniyle NVDA, Windows güvenli masaüstünde harici dosya iletişim kutularını ve tarayıcı başlatma işlemlerini kısıtlar. WAV dosyalarını dışa aktarmak veya tarayıcınızda yardımı görüntülemek için normal masaüstü oturumunuza dönün.

---

## 14. Lisans ve Katkıda Bulunanlar

- **Yazar:** Melhym Quemel (`mpquemel@gmail.com`)
- **Sürüm:** 1.0.0
- **Proje sayfası:** [https://github.com/mpquemel/cwmaster](https://github.com/mpquemel/cwmaster)
- **Uygulanan standartlar ve yöntemler:** ITU-R M.1677-1 Uluslararası Mors Kodu, resmi ARRL (W1NJM) Farnsworth zamanlaması ve klasik 40 derslik G4FON / LCWO Koch karakter sırası.
- **Lisans:** CW Master Pro, **GNU General Public License sürüm 2 (GPL v2)** kapsamında dağıtılan özgür bir yazılımdır. Eklentiyle birlikte gelen `LICENSE` dosyasına bakın veya [https://www.gnu.org/licenses/gpl-2.0.html](https://www.gnu.org/licenses/gpl-2.0.html) adresini ziyaret edin.
