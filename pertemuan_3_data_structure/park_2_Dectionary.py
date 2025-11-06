#instansiasi
profile = {
    "kelas" : 12,
    "jurusan" : ["IPA","IPS"],
    "nama_ketua_kelas" : "Ucup",
}

# Read
print(f"Profile kelas : {profile}")
print(f"Ruangan kelas ini di gunakan oleh kelas ? : {profile["kelas"]}")
print(f"Tampilkan jurusan IPS : {profile["jurusan"][1]}")
# create / add
profile["total"] = 40
print(f"Profile kelas : {profile}")
# update 
profile["total"] = 30
print(f"Profile kelas : {profile}")
# delete
del profile["total"]
print(f"Profile kelas : {profile}")
#
