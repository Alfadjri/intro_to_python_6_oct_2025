print("======for=====")
# perulangan atau loop yang bisa di gunakan jika kamu tau syarat mulai sampai syarat berakhir
for index in range(2):
    print(f"{index}.I love you")
print("====list===")
makanan = ['nasi', 'Ayam Bakar', 'Melon', 'Mie Ayam']
for value in makanan:
    print(f"{value}")

print("====While====")
# perulangan atau loop yang bisa di gunakan saat kondisi di ketahui dan di check di awal 
count = 0
while count < 5:
    print("Bangsat")
    count += 1


print("====continue and break====")
count = 1
while count <= 100:
    if count % 2 == 0:
        count +=1
        continue # untuk skip 1 putaran
    print(count)
    count += 1
    if count == 30 :
        break # memakasa berhetinya perulangan atau loop

