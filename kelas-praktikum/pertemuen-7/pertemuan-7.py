# x = 3 * 6

# def perkalian(): 
#     x = 3 * 5
#     print(x)

# perkalian()

# def perkenalan(nama): 
#     print(f"Halo {nama} selamat berbelanja!")

# perkenalan("Yoga")

# def luasPersegiPanjang(panjang, lebar): 
#     luas = panjang * lebar
#     print(f"Luas dari Persegi Panjang adalah {luas}")

# luasPersegiPanjang(3, 5)

# def luasPersegi(sisi): 
#     luas = sisi * sisi
#     return luas

# sisi = int(input("Masukkan sisi Persegi : "))
# print(luasPersegi(sisi))

# def luas_persegi(sisi): 
#     global luas 
#     luas = sisi * sisi
#     return luas

# def volume_persegi(sisi): 
#     volume = luas * sisi
#     print(volume)

# luas_persegi(4)
# volume_persegi(8)

# ERROR HANDLING

try:
    harga = int(input("Masukkan Harga : "))

except ValueError: 
    print("Salah")

else: 
    print(harga)

finally: 
    print("56")
