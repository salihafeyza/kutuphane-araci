
from kutuphane.model.kitap import Kitap


def kitap_ara(
    kitaplar: list[Kitap],
    aranan: str
) -> list[Kitap]:
    """Kitap adı veya yazar adına göre arama yapar."""

    aranan = aranan.strip().replace("İ", "i").casefold()

    if not aranan:
        return []

    bulunan_kitaplar = []

    for kitap in kitaplar:
        if (
            aranan in kitap.kitap_adi.casefold()
            or aranan in kitap.yazar.casefold()
        ):
            bulunan_kitaplar.append(kitap)

    return bulunan_kitaplar
