from abc import ABC, abstractclassmethod

class Mobil(ABC):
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
    
    @abstractclassmethod 
    def getKelakson(self):
        pass 

class Mitsubisi(Mobil):
    def __init__(self, merek, seris, warna):
        super().__init__(merek, seris, warna)
    def getKelakson(self): 
        print("BimmBimmm")
        
class Honda(Mobil):
    def __init__(self, merek, seris, warna):
        super().__init__(merek, seris, warna)
    def getKelakson(self): 
        print("Tottotttt")


def getKelakson(Mobil): #Polymorphisme
    Mobil.getKelakson()


lancer = Mitsubisi("Mitsubisi","Lancer","Putih")
honda = Honda ("Honda", "Civc" , "Hitam")
print("====== Profile Mobil =====")
lancer.kenalpot = "4 slilinder"
print(lancer)
getKelakson(lancer) # ini cara manggilnya
print("=============")
honda.kenalpot = "4 slilinder"
honda.setVelg("Konig") 
honda.setLogo("Honda")
print(honda)
getKelakson(honda)





