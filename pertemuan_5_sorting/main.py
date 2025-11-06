import random

def generate_data(jumlah_data):
    data  = []
    for index in range(jumlah_data):
        value = random.randint(0,100)
        data.append(value)
    return data


# ASC urutan data dari A ~ Z
# Des urutna data dari Z ~ A

def bubbleSort(data):
    jumlah_data = len(data)
    for index in range(jumlah_data):
        for value in range(0,jumlah_data - index - 1):
            if data[value] > data[value + 1]:
                temp = data[value]
                data[value] = data[value +1]
                data[value + 1] = temp
def selectionSort(data):
    jumlah_data = len(data)
    for index in range(jumlah_data):
        min_index = index
        for value in range(index+1,jumlah_data):
            if data[value] < data[min_index]:
                min_index = value
        data[index], data[min_index] = data[min_index],data[index]
def insertSort(data):
    for index in range(1,len(data)):
        min_value = data[index]
        value = index - 1
        while value >= 0 and min_value < data[value]:
            data[value + 1] = data[value]
            value -= 1
        data[value + 1] = min_value
def mergeSort(data):
    if len(data) > 1:
        nilai_tengah_data = len(data) // 2
        data_kiri = data[:nilai_tengah_data]
        data_kanan = data[nilai_tengah_data:]

        mergeSort(data_kiri) #rekursif memanggil functionnya sendiri
        mergeSort(data_kanan)

        index = value = real = 0
        while index < len(data_kiri) and value < len(data_kanan):
            if data_kiri[index] < data_kanan[value]:
                data[real] = data_kiri[index]
                index += 1
            else:
                data[real] = data_kanan[value]
                value += 1
            real += 1

        while index < len(data_kiri):
            data[real] = data_kiri[index]
            index += 1
            real += 1

        while value < len(data_kanan):
            data[real] = data_kanan[value]
            value += 1
            real += 1

def main():
    jumlah_data = int(input("Masukan jumlah data yang akan di generate : "))
    data = generate_data(jumlah_data)
    print("List data random")
    print(data)
    input("Please enter to next step ........")
    #bubbleSort(data)
    #selectionSort(data)
    #insertSort(data)
    mergeSort(data)
    print("List data setelah di sorting")
    print(data)




if __name__ == "__main__":
    main()
