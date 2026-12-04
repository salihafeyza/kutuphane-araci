from kutuphane.model.kitap import Kitap
from kutuphane.cekirdek.arama import kitap_ara


def test_kitap_adiyla_arama():
    kitaplar = [
        Kitap("K01", "Kürk Mantolu Madonna", "Sabahattin Ali", "Roman"),
        Kitap("K02", "1984", "George Orwell", "Distopya")
    ]

    sonuc = kitap_ara(kitaplar, "madonna")

    assert len(sonuc) == 1
    assert sonuc[0].kitap_id == "K01"


def test_yazar_adiyla_arama():
    kitaplar = [
        Kitap("K01", "Kürk Mantolu Madonna", "Sabahattin Ali", "Roman")
    ]

    sonuc = kitap_ara(kitaplar, "SABAHATTİN")

    assert len(sonuc) == 1


def test_bulunamayan_kitap():
    kitaplar = [
        Kitap("K01", "1984", "George Orwell", "Distopya")
    ]

    sonuc = kitap_ara(kitaplar, "Harry Potter")

    assert len(sonuc) == 0