from datetime import date

class Odunc:
    """Kitap ödünç kayıtlarını temsil eden sınıf."""

    def __init__(
        self,
        odunc_id: str,
        uye_no: str,
        kitap_id: str,
        alis_tarihi:date
    ):

        self.odunc_id = odunc_id
        self.uye_no = uye_no
        self.kitap_id = kitap_id
        self.alis_tarihi = alis_tarihi

    def bilgileri_goster(self) -> str:
        """Ödünç kaydının bilgilerini döndürür."""
        return(
            f"Ödünç No: {self.odunc_id}, "
            f"Üye No: {self.uye_no}, "
            f"Kitap ID: {self.kitap_id}, "
            f"Alış Tarihi: {self.alis_tarihi}"
        )
    