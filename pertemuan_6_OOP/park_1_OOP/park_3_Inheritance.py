class Mobil:
    kenalpot = "1 silinder"
    _velg_ban = "T37"
    __logo_mobil = "Mitsubisi"
    
    def __init__(self, merek , seris , warna):
        self._merek = merek
        self._seris = seris
        self._warna = warna

    def __str__(self):
        return f"Merek: {self._merek}\nSeris: {self._seris}\nWarna: {self._warna}\nKenalpot: {self.kenalpot}\nVelg: {self._velg_ban}\nLogo Mobil: {self.__logo_mobil}"

    def setLogo(self,logo_mobil):
        self.__logo_mobil = logo_mobil

    def setVelg(self,velg):
        self._velg_ban = velg

class Mitsubisi(Mobil): # ini di sebut Inheritance
    def __init__(self, merek, seris, warna):
        super().__init__(merek, seris, warna) #ini artinya dari kelas utama
    def getKelakson(self):
        print("BimmBimmm")

lancer = Mitsubisi("Mitsubisi","Lancer","Putih")
print("====== Profile Mobil =====")
lancer.kenalpot = "4 slilinder"
print(lancer)





