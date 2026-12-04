KÜTÜPHANE YÖNETİM ARACI

Bu projeyi Python dersi içerisinde bir ders saatlik kapsamı bulunan proje olarak hazırladım. Amacım Pythonda öğrendiğimiz 8 haftalık konuları tek bir projede kullanmak ve basit bir kütüphane yönetim sistemi oluşturmak.
Projeyi yaparken tek bir dosyada bütün kodları yazmak yerine, işlemlerin farklı dosya ve modüllere bölünmesi gerektiğinden o şekilde hazırladım.

PROJEDE NELER VAR?

*Üyeleri listeleme
*Kitapları Listeleme
*Ödünç Kayıtlarını Listeleme
*Kitapların Gecikme Sürelerini Hesaplama
*Ceza Yazma
*TXT ve JSON Formatında rapor oluşturma
*Hatalı CSV Kayıtlarını Atlama
*Terminal Üzerinden Komutlarla İşlem Yapma
*Kitap veya Yazar Adı ile Kitap Arama

PROJE NASIL HAZIRLANDI?

Öncelikle proje klasörünü oluşturdum. Python sanal ortmaını kurdum(venv). Uye, Kitap, Odunc sınıflarını hazırladım iligli bilgileri tuttum nesneler olusturarak metotlar yazdım ve Test dosyalarını yazdım.

Gecikme ve ceza hesaplamasını eklenen proje dosyasında verilen bilgilerle tanımladım. Para hesaplarında sorun yaşamamak için Decimal kullandım.

Örnek CVS dosyalarını Üye, Kitap, ve Ödünç için ekledim. Python tarafında bu dosyaların okunmasını ve nesnelere dönüşmesini sağladım. Dosyalarda boş alan gibi hata durumlarında kullanılması için try-except kullandım. Hatalı satıralrı atlayıp kaç satır atlanıldığını da gösterdim.

Menü yapısını oluşturdum. İşlemlere atanan belirli rakamlarla kullanıcı rahat bir kullanım sağlayabiliyor. Hatalı girişte yine uyarı gönderiliyor.

Yapay zeka yardımıyla argparse ekledim.

Yapay zeka yardımıyla TXT ve JSON formatında gecikme günü ve ceza formatlarından oluşan raporlamaları yazdım.

Pytest ile test işlemlerini her adımda gerçekleştirdim.

KULLANILAN TEKNOLOJİLER

Python
CSV
JSON
Argparse
Decimal
Pytest
Git ve GitHub

PROJENİN ÇALIŞTIRILMASI

Proje klasörüne girilerek sanal ortamda aktif edilmesi gerekmektedir;
"python -m venv .venv"
".venv\ScriptsActivate.ps1"

Test paketi için ise;
"pip install pytest"

Menu olarak çalıştırmak için;
"python -m kutuphane"

Geciken kitapların listelenmesi için;
"python -m kutuphane --gecikenler"

JSON ve TXT raporu oluşturmak için;
"python -m kutuphane --json rapor.json"

Testleri çalıştırmak için;
"python -m pytest -v"

kullanılır.

Bu projeyi yaparken yapay zeka yardımı aldım. Temel dosya formatlarını Uye, Kitap ,Odunc classlarının tanımlaması ve testi, dosya acma islemleri bana ait olup kalan büyük test istlemlerinde yapay zeka yardımı aldım.


SONUÇ

Bu projeyi hazırlarken Python konularının genel hatlarını anladım. Özellikle dosya açma işlemlerinde, sanal ortamda terminal kullanılarak işlem yapılmasının kullanılmasını ve kolaylığını, CSV ve JSON dosyalarının okunması, çekilmesi işlemlerini uygulamalı yaptığım için daha iyi kavradım.

