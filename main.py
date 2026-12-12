
def cek_login(gagal):
    if gagal < 3:
        return "Aman"
    elif gagal < 5:
        return "Mencurigakan"
    else:
        return "Batas percobaan tercapai"


gagal = int(input("Masukkan jumlah login gagal: "))

status = cek_login(gagal)
print("Status keamanan:", status)

riwayat = [
    "gagal", "gagal", "gagal",
    "berhasil",
    "gagal", "gagal", "gagal"
]

berhasil = 0
total_gagal = 0
peringatan = 0
gagal_berurutan = 0

for hasil in riwayat:
    if hasil == "berhasil":
        berhasil += 1
        gagal_berurutan = 0

    elif hasil == "gagal":
        total_gagal += 1
        gagal_berurutan += 1

        if gagal_berurutan == 3:
            peringatan += 1

print("Total berhasil:", berhasil)
print("Total gagal:", total_gagal)
print("Gagal berurutan:", gagal_berurutan)
print("Jumlah peringatan:", peringatan)

status_keamanan = cek_login(total_gagal)
print("Status keamanan:", status_keamanan)
