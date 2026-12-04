class Uye:
    """Kütüphane üyelerini temsil eden sınıf."""

    def __init__(self, uye_no: str, ad: str, soyad: str):
        self.uye_no = uye_no
        self.ad = ad
        self.soyad = soyad

    def bilgileri_goster(self) -> str:
        """Üyenin bilgilerini metin olarak döndürür.""" 
        return f"Üye No: {self.uye_no}, Ad: {self.ad}, Soyad: {self.soyad}"   