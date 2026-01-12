import datetime
#VARIABEL
tanggal = datetime.datetime.now().strftime("%d-%m-%Y")
tahun = datetime.datetime.now().year
bonus = 0
#FORM INPUT
nama = input("masukan nama anda : ")
ttl = int(input("Masukkan tahun lahir Anda: "))
jabatan = input("Masukan Jabatan:")
masa_kerja = int(input("masukan masa kerja: (tahun)"))
gaji_pokok = int(input("Gaji Pokok:          Rp."))

#Logika
umur = tahun - ttl
tunjangan = 0.10 * gaji_pokok
pajak = 0.05 * gaji_pokok



if jabatan.lower() == "it" and masa_kerja >= 2:
    bonus = 1_000_000

gaji_bersih = gaji_pokok + tunjangan + bonus - pajak
if ttl > tahun:
    print("Tahun lahir melebihi tahun sekarang).")
elif umur >= 0:
    print("")
    print("="*30)
    print(f"SLIP GAJI   :{tanggal}")
    print("="*30)
    print("nama     : " + nama)
    print(f"Umur     : {umur} tahun.")
    print("="*30)
    print(f"Gaji Pokok      :{gaji_pokok}")
    print(f"Tunjangan  10%  :{tunjangan}")
    print(f"Bonus           :{bonus}")
    print(f"pajak 5%        :{pajak}")
    print(f"Gaji Bersih     :{gaji_bersih}")
    print("="*30)
else:
    print("Input tidak valid.")
