# buah = {"Apel", "Jeruk", "Mangga", "Apel"}
# # print buah

# # for i in buah: 
# #     print(i, end=" ")

# # angka = [1,1,2,5,2,4,5,6]
# # print(set(angka))

# daftar_buku = {
#     "Novel" : "Bumi Manusia", 
#     "Buku2" : "Laut Bercerita"
# }

# print(daftar_buku["Buku1"])

Biodata = {
"Nama" : "Ananda Daffa Harahap",
"NIM" : 2409106050,
"KRS" : ["Pemrograman Web", "Struktur Data", "Basis Data"],
"Mahasiswa Aktif" : True,
"Social Media" : {
"Instagram" : "daffahrhap"
}, 
"alamat" : "tes"
}

# for key, elemen in Biodata.items():
#     print(f"{key:20}: {elemen}")

# print(Biodata.get("Nama"))
# print(Biodata.get("alamat"))
# print(Biodata.get("Alamat"))

# print(f"nama saya adalah {Biodata["Nama"]}")
# print(f"Instagram : {Biodata['Social Media']['Instagram']}")
# print(f"nama saya adalah {Biodata.get("Nama")}")
# print(Biodata.get("Nama"))

# Film = {
# "Avenger Endgame" : "Action",
# "Sherlock Holmes" : "Mystery",
# "The Conjuring" : "Horror"
# }

# # hapus = Film.pop("The Conjuring")
# # print(Film)
# # print(hapus)

# print(Film)
# Film["Zombieland"] = "Comedy"
# Film.update({"Hours" : "Thriller"})
# #Setelah Ditambah
# print(Film)

# Musik = {
#     "The Chainsmoker": ["All we Know", "The Paris"],
#     "Alan Walker": ["Alone", "Lily"],
#     "Neffex": ["Best of Me",['tes','halo'], "Memories"],
#     'Paramore' : ["Misery Business", "Ain't It Fun", ['All We Know Is Falling', ['Here We Go Again', 'My Heart'] ],'This Is Why' ]
# }

# print(Musik['Paramore'][2][1][0])

# angka = {""}
# print(type(angka))

# a = {10, 11, 12}
# b = {11, 13, 14}
# c = a | b

# print(c)

Nilai = {
"MTK" : 80,
"Bindo" : 90,
"Bing" : 81
}

# U
key = input("Key : ")


# R
# pilih = input("Key : ")
# print(Nilai[pilih])

# C
# key = input("Key: ")
# value = input("Value: ")
# Nilai.setdefault(key, value)
# print(Nilai)

# D
# key = input("Key : ")
# del Nilai[key]
# print(Nilai)