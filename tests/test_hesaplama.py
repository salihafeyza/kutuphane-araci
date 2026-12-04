
from datetime import date
from decimal import Decimal

from kutuphane.cekirdek.hesaplama import (
    gecikme_gunu_hesapla,
    ceza_hesapla
)


def test_gecikme_yok():
    alis = date(2026, 11, 20)
    bugun = date(2026, 11, 30)

    sonuc = gecikme_gunu_hesapla(alis, bugun)

    assert sonuc == 0


def test_tam_14_gun():
    alis = date(2026, 11, 20)
    bugun = date(2026, 12, 4)

    sonuc = gecikme_gunu_hesapla(alis, bugun)

    assert sonuc == 0


def test_gecikme_hesaplama():
    alis = date(2026, 11, 10)
    bugun = date(2026, 12, 4)

    sonuc = gecikme_gunu_hesapla(alis, bugun)

    assert sonuc == 10


def test_ceza_hesaplama():
    alis = date(2026, 11, 10)
    bugun = date(2026, 12, 4)

    sonuc = ceza_hesapla(alis, bugun)

    assert sonuc == Decimal("25.00")
