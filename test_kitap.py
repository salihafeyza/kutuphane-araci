from kutuphane.model.kitap import Kitap

kitap1 = Kitap(
    "K01",
    "Bin Muhteşem Güneş",
    "Khalde Hosseini",
    "Roman"
)

kitap2 = Kitap(
    "K02",
    "1984",
    "George Orwell",
    "Distopya"
)

print(kitap1.bilgileri_goster())
print(kitap2.bilgileri_goster())