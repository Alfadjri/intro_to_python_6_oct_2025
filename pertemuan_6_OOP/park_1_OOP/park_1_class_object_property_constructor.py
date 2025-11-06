#CASE
#Mobil

class Mobil: # ini di sebut class 
    # property public
    # di gunakan pada object yang boleh di ubah dan gampang di ubah
    kenalpot = "1 silinder"
    # property private
    # di gunakan pada object yang boleh di buah tapi sulit untuk menggantinya
    _velg_ban = "T37"
    # property protected
    # di gunakan pada object yang tidak boleh di ubah atau sulit
    __logo_mobil = "Mitsubisi"
    
    def __init__(self, merek , seris , warna): #ini di sebut contructor
        self._merek = merek
        self._seris = seris
        self._warna = warna

    def __str__(self):
        return f"Merek: {self._merek}\nSeris: {self._seris}\nWarna: {self._warna}\nKenalpot: {self.kenalpot}\nVelg: {self._velg_ban}\nLogo Mobil: {self.__logo_mobil}"



# cara memanggil 
lancer = Mobil("Mitsubisi","Lancer","Putih")
honda = Mobil ("Honda", "Civc" , "Hitam")
print("====== Profile Mobil =====")
lancer.kenalpot = "4 slilinder" # change attribut
print(lancer)
print("=============")
honda.kenalpot = "4 slilinder"
print(honda)
