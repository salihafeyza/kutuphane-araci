class Kitap:
    """Kütüphanedeki kitapları temsil eden sınıf."""

    def __init__(
        self,
        kitap_id: str,
        kitap_adi: str,
        yazar: str,
        tur: str,  
    ):  
        self.kitap_id = kitap_id
        self.kitap_adi = kitap_adi
        self.yazar = yazar
        self.tur = tur

    def bilgileri_goster(self) -> str:
        """Kitap bilgilerini metin olarak döndürür."""
        return(f"Kitap ID: {self.kitap_id}, "
               f"Kitap Adı: {self.kitap_adi}, "
               f"Yazar: {self.yazar}, "
               f"Tür: {self.tur}"
        )
       