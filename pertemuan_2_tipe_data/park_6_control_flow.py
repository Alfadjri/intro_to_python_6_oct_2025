# case
# nilai siswa
print("=======if=====")
# di pakai saat kamu punya syarat tertentu tapi tidak memperngaruhi program pada umumnya
nilai = 80
if nilai > 75 :
    print("Kamu lulus dalam ujian ini")
print("Tetap masuk sekolah")

print("======if-else====")
# di pakai saat kamu memaksa org
nilai = 60
if nilai > 75 :
    print("Kamu lulus dalam ujian ini")
else:
    print("Tidak lulus silahkan ulang lagi")
print("Tetap masuk sekolah")
print("====if-elif-else===")
# di saat nilai nya di ragukan 
nilai = 80
if nilai > 90:
    print("lulus dengan sempuran")
elif nilai > 75:
    print("lulus dalam standar")
else:
    print("Kamu tidak lulus")
print("Tetap masuk sekolah")
print("==== Switch Case ====")
print("====Menu====")
print("1.Start")
print("2.exit")
select = input("Selection ==> ")
match select:
    case "1":
        print("start game")
    case "2":
        print("game over")
    case _ :
        print("invalid type please select input 1 or 2")





