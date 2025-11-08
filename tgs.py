import random, os, time
while True:
    print("=== tebak angka ===")
    print("-- menu --")
    print("1. main")
    print("2. keluar")
    pilihan = int(input("= "))
    os.system("cls")
    if pilihan == 1:
        angka_rahasia = random.randint(1, 5)
        kesempatan = 5
        print("aku sudah pilih angka antara 1 sampai 30.")
        print("kamu punya 5 kesempatan menebak!\n")
        while True:
            if kesempatan == 0:
                print("kesempatan habis! angkanya adalah")
                time.sleep(5)
                print(angka_rahasia)
                time.sleep(2)
                input("tekan enter untuk lanjut.")
                os.system("cls")
                break
            tebakan = int(input("tebak angkanya: "))                          
            os.system("cls")
            kesempatan = kesempatan - 1
            if tebakan == angka_rahasia:
                print("selamat! tebakanmu benar angkanya adalah", angka_rahasia)
                time.sleep(2)
                input("tekan enter untuk lanjut")
                os.system("cls")
                break
            elif tebakan < angka_rahasia:
                print("terlalu kecil! tambahin lagi.")
                print("sisa kesempatan:", kesempatan, "\n")
            else:
                print("terlalu besar! kurangin lagi.")
                print("sisa kesempatan:", kesempatan, "\n")
    elif pilihan == 2:
        print("papay ❤❤")
        break
    else:
        print("salah input! coba lagi.\n")
