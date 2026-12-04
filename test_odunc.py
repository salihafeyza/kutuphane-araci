from datetime import date
from kutuphane.model.odunc import Odunc

odunc1 = Odunc(
    "001",
    "U01",
    "K01",
    date(2026,11,10)
)

print(odunc1.bilgileri_goster())