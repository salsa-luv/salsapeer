def konversi_huruf(huruf):
    if huruf == "A":
        bobot = 4.0
    elif huruf == "B+":
        bobot = 3.5
    elif huruf == "B":
        bobot = 3.0
    elif huruf == "C+":
        bobot = 2.5
    elif huruf == "C":
        bobot = 2.0
    elif huruf == "D":
        bobot = 1.0
    elif huruf == "E":
        bobot = 0.0
    else:
        bobot = 0
        print("Huruf mutu tidak valid.")
    return bobot

print("=== Program Perhitungan IPK (Huruf Mutu) ===")
jumlah_mk = int(input("Masukkan jumlah mata kuliah: "))

total_sks = 0
total_bobot = 0

for i in range(1, jumlah_mk + 1):
    print("Mata Kuliah", i)
    sks = int(input("Masukkan jumlah SKS: "))
    huruf = input("Masukkan huruf mutu (A, B+, B, C+, C, D, E): ")
    
    bobot = konversi_huruf(huruf)
    total_sks += sks
    total_bobot += bobot * sks

ipk = total_bobot / total_sks
dua_angka = int(ipk * 100) / 100

print("IPK Anda adalah:", dua_angka)
