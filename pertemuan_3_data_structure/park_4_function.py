# function 
# di gunakan untuk merapihkan code 

profile_anggota = [
    {
        "nama" : "Ucup",
        "jabatan" : "programming",
        "gaji" : 8000000
    },
    {
        "nama" : "Siti",
        "jabatan" : "Desinger",
        "gaji" : 0
    },
    {
        "nama" : "Budi",
        "jabatan" : "DevOps",
        "gaji" : 0
    }
]

# function void
# funciton yang tidak mengeluarkan nilai apapun 
# function bisa di berikan syarat atau parameter
# def namaFunction (paramter):
#    apa yang akan di kalukan
def template_profile(nama , jabatan , gaji):
    print(f"nama : {nama}")
    print(f"jabatan : {jabatan}")
    print(f"gaji : {gaji}")
    print("================")

print("=====Profile anggota=====")
for value in profile_anggota:
    template_profile(value["nama"],value["jabatan"],value["gaji"])

# function non void
def penjumlahan(a , b):
    hasil = a + b
    return hasil

hasil_kalkulasi = penjumlahan(10,10)
print(f"hasil dari kalkulasi : {hasil_kalkulasi}")
