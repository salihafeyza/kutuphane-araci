"""CSV dosyalarından kütüphane verilerini okur."""

import csv
from datetime import date 
from pathlib import Path

from kutuphane.model.uye import Uye
from kutuphane.model.kitap import Kitap
from kutuphane.model.odunc import Odunc



def csv_satirlarini_oku(
    dosya_yolu: str,
    gerekli_basliklar: list[str]
) -> list[dict[str, str]]:
    """CSV dosyalarını okur ve başlıklarını kontrol eder."""


    with open(dosya_yolu,"r", encoding="utf-8-sig", newline="") as dosya:
        okuyucu = csv.DictReader(dosya)

        if not okuyucu.fieldnames:
            raise ValueError("CSV dosyasında başlık bulunamadı.")

        if not all(baslik in okuyucu.fieldnames for baslik in gerekli_basliklar):
            raise ValueError("CSV dosyasının başlıkları hatalı.")

        return list(okuyucu)



def uyeleri_oku(dosya_yolu: str) -> tuple[list[Uye], int]:
    """CSV dosyasından üyeleri okur, bozuk satırları atlar."""

    
    satirlar = csv_satirlarini_oku(
        dosya_yolu, ["uye_no", "ad", "soyad"]
    )

    uyeler = []
    atlanan = 0

    for satir in satirlar:
        try:
            uye_no = satir["uye_no"].strip()
            ad = satir["ad"].strip()
            soyad = satir["soyad"].strip()

            if not all([uye_no, ad, soyad]):
                raise ValueError("Boş alan")

            uyeler.append(Uye(uye_no, ad, soyad))

        except (ValueError, AttributeError, TypeError):
            atlanan += 1

    return uyeler, atlanan


def kitaplari_oku(dosya_yolu: str) -> tuple[list[Kitap], int]:
    """CSV dosyasından kitapları okur, bozuk satırları atlar."""

    satirlar = csv_satirlarini_oku(
        dosya_yolu, ["kitap_id", "kitap_adi", "yazar", "tur"]
    )

    kitaplar = []
    atlanan = 0

    for satir in satirlar:
        try:
            kitap_id = satir["kitap_id"].strip()
            kitap_adi = satir["kitap_adi"].strip()
            yazar = satir["yazar"].strip()
            tur = satir["tur"].strip()

            if not all([kitap_id, kitap_adi, yazar, tur]):
                raise ValueError("Boş alan")

            kitaplar.append(Kitap(kitap_id, kitap_adi, yazar, tur))

        except (ValueError, AttributeError, TypeError):
            atlanan += 1

    return kitaplar, atlanan


def oduncleri_oku(dosya_yolu: str) -> tuple[list[Odunc], int]:
    """CSV dosyasından ödünç kayıtlarını okur, bozuk satırları atlar."""

    satirlar = csv_satirlarini_oku(
        dosya_yolu,
        ["odunc_id", "uye_no", "kitap_id", "alis_tarihi"]
    )

    oduncler = []
    atlanan = 0

    for satir in satirlar:
        try:
            odunc_id = satir["odunc_id"].strip()
            uye_no = satir["uye_no"].strip()
            kitap_id = satir["kitap_id"].strip()
            tarih_metni = satir["alis_tarihi"].strip()

            if not all([odunc_id, uye_no, kitap_id, tarih_metni]):
                raise ValueError("Boş alan")

            alis_tarihi = date.fromisoformat(tarih_metni)

            oduncler.append(
                Odunc(odunc_id, uye_no, kitap_id, alis_tarihi)
            )

        except (ValueError, AttributeError, TypeError):
            atlanan += 1

    return oduncler, atlanan
