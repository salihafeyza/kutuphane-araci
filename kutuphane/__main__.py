"""Kütüphane uygulamasının başlangıç noktası."""

from kutuphane.rapor.raporcu import rapor_olustur
import argparse

from decimal import Decimal

from kutuphane.veri.okuyucu import (
    uyeleri_oku,
    kitaplari_oku,
    oduncleri_oku
)

from kutuphane.menu.ekran import menu_dongusu

from kutuphane.cekirdek.hesaplama import (
    gecikme_gunu_hesapla,
    ceza_hesapla
)

from datetime import date


def komutlari_ayarla() -> argparse.Namespace:
    """Terminal komutlarını tanımlar."""

    parser = argparse.ArgumentParser(
        description="Kütüphane Yönetim Aracı"
    )

    parser.add_argument(
        "--gecikenler",
        action="store_true",
        help="Geciken kitapları listeler."
    )

    parser.add_argument(
        "--ceza",
        type=str,
        metavar="UYE_NO",
        help="Üyenin toplam gecikme cezasını hesaplar."
    )

    parser.add_argument(
    "--json",
    type=str,
    metavar="DOSYA",
    help="JSON ve TXT raporu oluşturur."
)
    return parser.parse_args()


def main() -> None:
    """Verileri yükler ve uygun işlemi başlatır."""

    args = komutlari_ayarla()

    uyeler, uye_hata = uyeleri_oku("data/uyeler.csv")
    kitaplar, kitap_hata = kitaplari_oku("data/kitaplar.csv")
    oduncler, odunc_hata = oduncleri_oku("data/odunc.csv")

    print(
        "Atlanan satır sayısı:",
        uye_hata + kitap_hata + odunc_hata
    )

    bugun = date.today()

   
    if args.gecikenler:
        print("\n--- GECİKEN KİTAPLAR ---")

        bulunan = False

        for odunc in oduncler:
            gecikme = gecikme_gunu_hesapla(
                odunc.alis_tarihi, bugun
            )

            if gecikme > 0:
                bulunan = True
                print(
                    f"Üye: {odunc.uye_no} | "
                    f"Kitap: {odunc.kitap_id} | "
                    f"Gecikme: {gecikme} gün"
                )

        if not bulunan:
            print("Geciken kitap bulunamadı.")

    elif args.ceza:
        toplam_ceza = Decimal("0.00")

        for odunc in oduncler:
            if odunc.uye_no == args.ceza:
                toplam_ceza += ceza_hesapla(
                    odunc.alis_tarihi, bugun
                )

        print(
            f"{args.ceza} numaralı üyenin toplam cezası: "
            f"{toplam_ceza:.2f} TL"
        )

    elif args.json:
        json_dosyasi, txt_dosyasi = rapor_olustur(
            oduncler,
            bugun,
            args.json
        )

        print("Raporlar başarıyla oluşturuldu.")
        print("JSON:", json_dosyasi)
        print("TXT:", txt_dosyasi)

    else:
        menu_dongusu(uyeler, kitaplar, oduncler)



if __name__ == "__main__":
    main()