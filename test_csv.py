from kutuphane.veri.okuyucu import (
    uyeleri_oku,
    kitaplari_oku,
    oduncleri_oku
)

uyeler, uye_hata = uyeleri_oku("data/uyeler.csv")
kitaplar, kitap_hata = kitaplari_oku("data/kitaplar.csv")
oduncler, odunc_hata = oduncleri_oku("data/odunc.csv")

print("Üye sayısı:", len(uyeler))
print("Kitap sayısı:", len(kitaplar))
print("Ödünç sayısı:", len(oduncler))

print("Atlanan üye satırı:", uye_hata)
print("Atlanan kitap satırı:", kitap_hata)
print("Atlanan ödünç satırı:", odunc_hata)

print("\nÜyeler:")
for uye in uyeler:
    print(uye.bilgileri_goster())