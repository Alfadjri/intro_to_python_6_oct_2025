class Mobil:
    kenalpot = "1 silinder"
    _velg_ban = "T37" #enkapsulasi nilai
    __logo_mobil = "Mitsubisi"
    
    def __init__(self, merek , seris , warna):
        self._merek = merek
        self._seris = seris
        self._warna = warna

    def __str__(self):
        return f"Merek: {self._merek}\nSeris: {self._seris}\nWarna: {self._warna}\nKenalpot: {self.kenalpot}\nVelg: {self._velg_ban}\nLogo Mobil: {self.__logo_mobil}"

    # Getter and Setter
    # Get di gunakan untuk mengambil nilai
    # Set di gunakan untuk merubah nilai
    # yang bisa di ubah hanya nilai private atau protected
    def setLogo(self,logo_mobil):
        self.__logo_mobil = logo_mobil

    def setVelg(self,velg):
        self._velg_ban = velg
     


lancer = Mobil("Mitsubisi","Lancer","Putih")
honda = Mobil ("Honda", "Civc" , "Hitam")
print("====== Profile Mobil =====")
lancer.kenalpot = "4 slilinder"
print(lancer)
print("=============")
honda.kenalpot = "4 slilinder"
honda.setVelg("Konig") # cara memanggil method
honda.setLogo("Honda") # cara memanggil method
print(honda)





