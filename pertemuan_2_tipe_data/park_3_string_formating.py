tanggal = "Bekasi, 13 Oct 2025"
hrd = "Gabriela marsella"
pt = "PT Semua Mahir Teknologi"
nama = "Alfadjri Dwi Fadhilah"
alamat = "PT Semua Mahir Teknologi Depan Mall Grand Galaxy Park, Jl. Boulevard Raya RGJ 532, Kota Bekasi"



# posisinal Argument
print("{0}\nKepada Yth.\n{1}\n{2}\ndi Tempat\n\nDengah Hormat\nnama : {3}\nalamat:{4}".format(tanggal,pt,hrd,alamat,nama))
print("===========")
# keyword argument
print("{tanggal}\nKepada Yth.\n{hrd}\n{pt}\ndi Tempat\n\nDengah Hormat\nnama : {nama}\nalamat:{alamat}".format(tanggal = tanggal,pt = pt,hrd = hrd,alamat = alamat,nama = nama))
print("===========")
# cara mudah nya 
print(f"{tanggal}\nKepada Yth.\n{hrd}\n{pt}\ndi Tempat\n\nDengah Hormat\nnama : {nama}\nalamat:{alamat}")
