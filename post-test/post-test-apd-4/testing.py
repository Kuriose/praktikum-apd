# akun = {
#     "acc1": {"username": "user1", "pass": "1234", "role": "admin", "games": ["Armored core", "Armored Core V"]}, 
#     "acc2": {"username": "user2", "pass": "4321", "role": "user", "games": ["GTA", "GTA V"]}
# }

# jumlah_akun = 2
# akun_baru = "acc" + str(jumlah_akun)
# print(akun_baru)

# jumlah_akun = 3
# akun_baru = "acc" + str(jumlah_akun)
# print(akun_baru)

# username_baru = "tes"
# pass_baru = "987"
# role_baru = "admin"

# akun[akun_baru] = {
#     "username": username_baru, 
#     "pass": pass_baru, 
#     "role": role_baru
# }

# print(akun)

# update = {"acc3": {"username": "user1", "pass": "987", "role": "admin", "games": ["aabbaba"]}}
# akun.update(update)

# for info in akun.values(): 
#   if info['username'] and info['pass'] and info['games'] != update: 
#     print("Hello")
  
#   print(info['username'], info['pass'])
  
#   for i in info['games']: 
#     print(i)

akun = {
    "acc1": {
        "username": "user1", 
        "password": "1234", 
        "role": "admin", 
        "game": {
            "g1": {"nama": "Armored Core Verdict Day", "tahun": "2007", "dev": "Fromsoftware", "status": "Tamat"},  
            "g2": {"nama": "Armored Core 4: For Answer", "tahun": "2008", "dev": "Fromsoftware", "status": "Belum tamat"}
            }
        },

    "acc2": {
        "username": "user2", 
        "password": "4321", 
        "role": "member", 
        "game": {
            "g1": {"nama": "Armored Core Verdict Day", "tahun": "2007", "dev": "Fromsoftware", "status": "Tamat"},  
            "g2": {"nama": "Armored Core 4: For Answer", "tahun": "2008", "dev": "Fromsoftware", "status": "Tamat"}
            }
        }
}

username_login = input("Masukkan Username : ")
password_login = input("Masukkan Password : ")

for akun_id, info in akun.items(): 
    if username_login == info['username'] and password_login == info['password']: 
        print("Berhasil Login!")
        konfirmasi_login = True
        role_anda = info['role']
        id_anda = akun_id

while True:
    menu = input("Masukkan menu yang anda pilih : ")
    if menu == "1": 
        print("MENAMBAHKAN GAME KE DIREKTORI")
        game_baru = input(f"{'Masukkan Judul Game':30}: ")
        tahun_rilis = input(f"{'Masukkan Tahun Rilis Game':30}: ")
        developer_game = input(f"{'Masukkan Developer Game':30}: ")
        status_game = input(f"{'Masukkan Status Game':30}: ")

        if game_baru and tahun_rilis and developer_game and status_game != 0: # Jika semua data terisi, program lanjut ke bagian ini
            # Bagian ini menampilkan informasi terkait game baru yang akan dimasukkan ke direktori
            print(f"{'Judul Game':45} {'Tahun Rilis':20} {'Developer':25} {'Status'}")
            print(f"{game_baru:45} {tahun_rilis:20} {developer_game:25} {status_game}")
            input("Tekan 'enter' untuk melanjutkan")

            id_game_baru = f"g{len(akun[id_anda]['game']) + 1}"
            print(id_game_baru)

            akun[id_anda]['game'][id_game_baru] = {
                "nama": game_baru, 
                "tahun": tahun_rilis, 
                "dev": developer_game, 
                "status": status_game
            }
    
    elif menu == "0": 
        break

    elif menu == "2": 
        print(akun)
    
    # elif menu == "3": 
    #     while True: 
    #         print(f"{'1 - Judul Game':20}: {game['nama']}")
    #         print(f"{'2 - Tahun Rilis':20}: {game['tahun']}")
    #         print(f"{'3 - Developer':20}: {game['dev']}")
    #         print(f"{'4 - Status':20}: {game['status']}")
    #         game_update_benar = True
            
    #         print("0 - Keluar")
    #         menu_update = input("Masukkan bagian yang ingin diubah : ")

    #         if menu_update == "0": 
    #             break
    #         elif menu_update == "1": 
    #             while True:
    #                 print("Mengubah Judul Game")
    #                 print(f"Judul game lama : {game['nama']}")
    #                 ganti_judul = input("Masukkan Judul game baru : ")

    #                 if len(ganti_judul) != 0: 
    #                     print(ganti_judul)
    #                     break

    #                 else: 
    #                     print("Tidak boleh kosong!")

# print("=" * 74)
# print(f"{'MENGUBAH JUDUL GAME':^74}")
# print("=" * 74)

# print(f"{'Judul game lama':<30} : {game['nama']}")
# ganti_judul = input(f"{'Masukkan judul game baru':<30} : ")

# ... (Ada kode dibagian sini)



# ... (Ada kode dibagian sini)