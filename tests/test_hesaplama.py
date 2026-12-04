
from datetime import date
from decimal import Decimal

import pytest

from kutuphane.cekirdek.hesaplama import (
    gecikme_gunu_hesapla,
    ceza_hesapla
)


@pytest.mark.parametrize(
    "alis_tarihi, bugun, beklenen",
    [
        (date(2026, 11, 20), date(2026, 11, 30), 0),
        (date(2026, 11, 20), date(2026, 12, 4), 0),
        (date(2026, 11, 10), date(2026, 12, 4), 10),
        (date(2026, 11, 10), date(2026, 12, 5), 11),
    ]
)
def test_gecikme_hesaplama(alis_tarihi, bugun, beklenen):
    sonuc = gecikme_gunu_hesapla(alis_tarihi, bugun)

    assert sonuc == beklenen


def test_ceza_hesaplama():
    alis = date(2026, 11, 10)
    bugun = date(2026, 12, 4)

    sonuc = ceza_hesapla(alis, bugun)

    assert sonuc == Decimal("25.00")


def test_gecersiz_tarih_hatasi():
    with pytest.raises(TypeError):
        gecikme_gunu_hesapla(
            "2026-11-10",
            date(2026, 12, 4)
        )
