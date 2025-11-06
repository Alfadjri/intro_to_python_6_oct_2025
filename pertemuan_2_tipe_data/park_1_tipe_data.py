#tipe data numeric 
# ini dalah simbol untuk komentar(memberikan intruksi tampa di ekseskusi)

a = 12 #ini sebut tipe data integer
print("ini contoh tipe data integer (int) : {0}".format(a))
b = 3.14
print("ini contoh tipe data desimal (float) : {0}".format(b))
c = 2 + 3j
print("ini contoh tipe data complex (complex) : {0}".format(c))

# squensial type
# list 
d = [1,2,3,4,5] # tipe data ini bisa di ubah 
print("ini contoh tipe data list (list) : {0}".format(d))
e = (6,7,8,9) # truplet data nya tidak bisa di buah udah fix
print("ini contoh tipe data truplet (truplet) : {0}".format(e))
f = range(1,5) # range ada syarat format dasar range(start,end)
print("ini contoh tipe data range (range) : {0}".format(f))

# text
char = 'A' # ini di sebut char atau character
print("ini contoh tipe data char (char) : {0}".format(char))
nama_lengkap = "Alfajdri Dwi Fadhilah" # ciri-ciri dari string dia di apit oleh petik dua (")
print("ini contoh tipe data string (str) : {0}".format(nama_lengkap))

# maping type
#dict
profile = {
        "nama_lengkap" : "Alfadjri Dwi Fadhilah",
        "hp" : "08771861101",
        "umur" : 25,
}
print("ini contoh tipe data dictionary (dict) : {0}".format(profile["hp"]))

# set
g = {1,2,3}
print("ini contoh tipe data set: {0}".format(g))
# forzenset
h = frozenset({4,5,6})
print("ini contoh tipe data frozenset: {0}".format(h))


# tipe data kondisi
# bool (boolean)
# hanya memiliki nilai True (1) atau False (0)
kondisi = True
print("ini contoh tipe data boolean (bool) : {0}".format(kondisi));

# binary
binary = 0b01000001
#desimal = int(binary) #conversi 
#char = chr(desimal)
#print(char)
print(chr(int(binary)))
# bytearray
bit = bytearray(d)
print(bit)
# memory view
memo = memoryview(bit)
print(memo)
