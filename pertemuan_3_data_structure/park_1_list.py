# instansiasi
makanan = []

# CRUD
# C create
makanan.append("nasi")
makanan.append("ikan")
makanan.append("Melon")
makanan.append("Mie Ayam")
makanan.insert(1,"Ayam") #insert menambah nilai di depan index 
# R Read
print(f"Isi list {makanan}")
print(f"index ke 3 : {makanan[3]}")
# U Update
makanan[1] = "Ayam Bakar"
print(f"Isi list setelah di update : {makanan}")
# D Delete
del makanan[2]
print(f"Isi list setelah di delete : {makanan}")
