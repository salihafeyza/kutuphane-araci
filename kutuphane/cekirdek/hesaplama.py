from datetime import date
from decimal import Decimal

GUN_LIMITI = 14
GUNLUK_CEZA = Decimal("2.50")

def gecikme_gunu_hesapla(
    alis_tarihi: date,
    bugun: date,
    gun_limiti: int = GUN_LIMITI
) -> int:
    """Kİtabın kaç gün geciktiğini hesaplar."""

    gecen_gun = (bugun - alis_tarihi).days
    gecikme = max(0, gecen_gun - gun_limiti)

    return gecikme



def ceza_hesapla(
    alis_tarihi: date,
    bugun:date,
) -> Decimal:
    """Kitabın gecikme cezasını TL olarak hesaplar."""


    gecikme = gecikme_gunu_hesapla(alis_tarihi, bugun)

    ceza = Decimal(gecikme) * GUNLUK_CEZA

    return ceza.quantize(Decimal("0.01")) 

