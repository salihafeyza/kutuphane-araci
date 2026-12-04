"""Kütüphane raporlarını TXT ve JSON olarak oluşturur."""

import json
from datetime import date
from pathlib import Path

from kutuphane.model.odunc import Odunc
from kutuphane.cekirdek.hesaplama import (
    gecikme_gunu_hesapla,
    ceza_hesapla
)


def rapor_verisi_olustur(
    oduncler: list[Odunc],
    bugun: date
) -> list[dict[str, str | int]]:
    """Ödünç kayıtlarından rapor verisi oluşturur."""

    raporlar = []

    for odunc in oduncler:
        gecikme = gecikme_gunu_hesapla(
            odunc.alis_tarihi, bugun
        )

        ceza = ceza_hesapla(
            odunc.alis_tarihi, bugun
        )

        raporlar.append({
            "odunc_id": odunc.odunc_id,
            "uye_no": odunc.uye_no,
            "kitap_id": odunc.kitap_id,
            "alis_tarihi": odunc.alis_tarihi.isoformat(),
            "gecikme_gunu": gecikme,
            "ceza_tl": str(ceza)
        })

    return raporlar


def txt_raporu_yaz(
    raporlar: list[dict[str, str | int]],
    dosya_yolu: str
) -> None:
    """Rapor verilerini TXT dosyasına yazar."""

    with open(dosya_yolu, "w", encoding="utf-8") as dosya:
        dosya.write("KÜTÜPHANE ÖDÜNÇ RAPORU\n")
        dosya.write("=" * 40 + "\n")

        for rapor in raporlar:
            dosya.write(
                f"Ödünç No: {rapor['odunc_id']}\n"
                f"Üye No: {rapor['uye_no']}\n"
                f"Kitap ID: {rapor['kitap_id']}\n"
                f"Alış Tarihi: {rapor['alis_tarihi']}\n"
                f"Gecikme: {rapor['gecikme_gunu']} gün\n"
                f"Ceza: {rapor['ceza_tl']} TL\n"
                + "-" * 40 + "\n"
            )


def json_raporu_yaz(
    raporlar: list[dict[str, str | int]],
    dosya_yolu: str
) -> None:
    """Rapor verilerini JSON dosyasına yazar."""

    with open(dosya_yolu, "w", encoding="utf-8") as dosya:
        json.dump(
            raporlar,
            dosya,
            ensure_ascii=False,
            indent=4
        )


def rapor_olustur(
    oduncler: list[Odunc],
    bugun: date,
    json_yolu: str
) -> tuple[str, str]:
    """Hem JSON hem TXT raporu oluşturur."""

    raporlar = rapor_verisi_olustur(oduncler, bugun)

    json_dosyasi = Path(json_yolu)
    txt_dosyasi = json_dosyasi.with_suffix(".txt")

    json_raporu_yaz(raporlar, str(json_dosyasi))
    txt_raporu_yaz(raporlar, str(txt_dosyasi))

    return str(json_dosyasi), str(txt_dosyasi)