"""Kütüphane uygulamasının konsol menüsünü yönetir."""

from kutuphane.model.uye import Uye
from kutuphane.model.kitap import Kitap
from kutuphane.model.odunc import Odunc
from kutuphane.cekirdek.arama import kitap_ara

def menu_goster() -> None:
    """Ana menüyü ekrana yazdırır."""

    print("\n========== KÜTÜPHANE YÖNETİM SİSTEMİ ==========")
    print("1 - Üyeleri listele")
    print("2 - Kitapları listele")
    print("3 - Ödünç kayıtlarını listele")
    print("4 - Kitap ara")
    print("0 - Çıkış")
    print("================================================")


def uyeleri_goster(uyeler: list[Uye]) -> None:
    """Kütüphane üyelerini listeler."""

    print("\n--- ÜYELER ---")

    for uye in uyeler:
        print(uye.bilgileri_goster())


def kitaplari_goster(kitaplar: list[Kitap]) -> None:
    """Kütüphanedeki kitapları listeler."""

    print("\n--- KİTAPLAR ---")

    for kitap in kitaplar:
        print(kitap.bilgileri_goster())


def oduncleri_goster(oduncler: list[Odunc]) -> None:
    """Ödünç kayıtlarını listeler."""

    print("\n--- ÖDÜNÇ KAYITLARI ---")

    for odunc in oduncler:
        print(odunc.bilgileri_goster())


def menu_dongusu(
    uyeler: list[Uye],
    kitaplar: list[Kitap],
    oduncler: list[Odunc]
) -> None:
    """Kullanıcı çıkış yapana kadar menüyü çalıştırır."""

    while True:
        menu_goster()

        secim = input("Yapmak istediğiniz işlemi seçin: ")

        if secim == "1":
            uyeleri_goster(uyeler)

        elif secim == "2":
            kitaplari_goster(kitaplar)

        elif secim == "3":
            oduncleri_goster(oduncler)

        elif secim == "4":
            aranan = input("Kitap adı veya yazar girin: ")

            bulunanlar = kitap_ara(kitaplar, aranan)

            if bulunanlar:
                print("\n--- BULUNAN KİTAPLAR ---")

                for kitap in bulunanlar:
                    print(kitap.bilgileri_goster())
            else:
                print("Aradığınız kitap bulunamadı.")

        elif secim == "0":
            print("Kütüphane sisteminden çıkış yapılıyor...")
            break

        else:
            print("Hatalı seçim! Lütfen tekrar deneyin.")