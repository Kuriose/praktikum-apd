print("Selamat datang di koleksi game")
print("")

menu_user = ["Lihat list game", "Tambah Game baru", "Update Informasi Game", "Hapus Game dari Koleksi"]


akun = [
    ["admin1", "1234", "admin", [["", "", "", ""]]],
    ["user1", "4321", "user", [["Armored Core V", "2008", "From", "Belum Tamat"]]],
]

# Indeks 1 -> Akun
# Indeks 2 -> Isi dari Akun
# Indeks 3 -> List Game
# Indeks 4 -> Isi dari List Game
# akun[indeks_akun][indeks_global][3][0]

while True: 
    jumlah_baris = 1
    kesempatan_login = 4
    role = ""
    register = False

    print("Landing Page")
    print("1 - Login")
    print("2 - Register")
    print("")

    print("0 - Keluar")

    menu_landing_page = int(input("Masukkan menu yang anda inginkan : "))
    if menu_landing_page == 0: 
        break
    
    if menu_landing_page == 1:
        while True:             
            autentifikasi_login = False
            ada_akun = False
            indeks_akun_aktif = -1

            print("MENU LOGIN")
            login_username = input("Masukkan Username Anda : ")
            login_password = input("Masukkan Password Anda : ")

            for data_akun in range(len(akun)): 
                if login_username == akun[data_akun][0] and login_password == akun[data_akun][1]:
                    print("Login Berhasil")
                    role = akun[data_akun][2]
                    ada_akun = True
                    autentifikasi_login = True 
                    indeks_akun_aktif = data_akun
                    break

            if ada_akun == False:
                kesempatan_login -= 1 
                print("Login Gagal!")
                print("Sisa Kesempatan :", kesempatan_login)
            
            if kesempatan_login == 0: 
                print("Kesempatan login habis!")
                print("Mengarahkan ke mode register akun")
                break

            if autentifikasi_login == True: 
                break

    if menu_landing_page == 2 or kesempatan_login == 0:  
        print("MENU REGISTER")
        pergi_register = input("Apakah anda ingin membuat akun baru (y/n)? ")

        if pergi_register == "y": 
            while True: 
                print("Membuat akun baru")
                username_baru = input("Masukkan Username yang anda inginkan : ")
                password_baru = input("Masukkan Password yang anda inginkan : ")
                print("")

                print("INFORMASI AKUN")
                print("Username : ", username_baru)
                print("Password : ", password_baru)

                cek_register = input("Apakah informasi diatas sudah benar (y/n)? ")
                if cek_register == "y": 
                    while True: 
                        konfirmasi_password = input("Masukkan password anda lagi : ")
                        if konfirmasi_password == password_baru: 
                            print("Membuat akun baru")
                            akun.append([username_baru, password_baru, "user", []])
                            register = True
                            break
                        else: 
                            print("Password salah! Coba lagi")
                    break
                else: 
                    print("Mengulang proses")
        
        else: 
            print("Mengembalikan ke landing page")
    
    while True:
        if role == "user": 
            print("=" * 25, "MENU USER", "=" * 25)
            print("Selamat datang,", akun[indeks_akun_aktif][0])
            
            for i in menu_user: 
                print(jumlah_baris, "-", i)
                jumlah_baris += 1
            
            print("")
            print("0 - Logout")

            print("=" * 61)
            pilih_menu = int(input("Masukkan menu yang ingin dipilih : "))
            print("")

            if pilih_menu == 0:
                print("Logout")
                break

            elif pilih_menu == 1:
                print("=" * 25, "KOLEKSI GAME", "=" * 25)

                indeks_global = 0
                print(f"{"No":5}{'Judul Game':45} {'Tahun Rilis':20} {'Developer':25} {'Status'}")
                
                koleksi_game = akun[indeks_akun_aktif][3]
                # akun[indeks_akun][indeks_global][3][0]
                for i in koleksi_game: 
                    print(f"{str(indeks_global + 1):5}{koleksi_game[indeks_global][0]:45} {koleksi_game[indeks_global][1]:20} {koleksi_game[indeks_global][2]:25} {koleksi_game[indeks_global][3]}")
                    indeks_global += 1
                
                print("=" * 61)
                input("Tekan 'enter' untuk kembali ke menu utama ")
                print("=" * 61)

            elif pilih_menu == 2:
                while True: 
                    print("=" * 25, "MENU TAMBAH", "=" * 25)
                    game_baru = input(f"{'Masukkan Judul Game':30}: ")
                    tahun_rilis = input(f"{'Masukkan Tahun Rilis Game':30}: ")
                    developer_game = input(f"{'Masukkan Developer Game':30}: ")
                    status_game = input(f"{'Masukkan Status Game':30}: ")
                    print("")

                    if game_baru and tahun_rilis and developer_game and status_game != 0:
                        print("INFORMASI GAME BARU")
                        print(f"{'Judul Game':45} {'Tahun Rilis':20} {'Developer':25} {'Status'}")
                        print(f"{game_baru:45} {tahun_rilis:20} {developer_game:25} {status_game}")
                        print("")

                        print("Menambahkan game baru ke direktori")
                        akun[indeks_akun_aktif][3].append([game_baru, tahun_rilis, developer_game, status_game])

                        print("List Game Sekarang :")
                        print(akun[indeks_akun_aktif][3])

                        input("Tekan 'enter' untuk kembali")
                        break

                    else: 
                        print("Tidak Boleh ada yang kosong!")        

            elif pilih_menu == 3: 
                while True: 
                    print("=" * 25, "MENU UPDATE", "=" * 25)
                    
                    indeks_global = 0
                    print(f"{"No":5}{'Judul Game':45} {'Tahun Rilis':20} {'Developer':25} {'Status'}")
                    
                    koleksi_game = indeks_akun_aktif[3]
                    for i in koleksi_game: 
                        print(f"{str(indeks_global + 1):5}{koleksi_game[indeks_global][0]:45} {koleksi_game[indeks_global][1]:20} {koleksi_game[indeks_global][2]:25} {koleksi_game[indeks_global][3]}")
                        indeks_global += 1
                    
                    print("=" * 61)
                    print(f"{'0':5}Keluar")
                    print("=" * 61)

                    pilih_update = int(input("Masukkan nomor game yang ingin diubah : "))
                    if pilih_update == 0: 
                        break

                    pilih_menu_update = pilih_update -1
                    print("")
                    
                    if 0 <= pilih_menu_update < len(koleksi_game):
                        while True: 
                            indeks_global = 0
                            print("1 - Judul Game :", koleksi_game[pilih_menu_update][0])
                            print("2 - Tahun Rilis :", koleksi_game[pilih_menu_update][1])
                            print("3 - Developer :", koleksi_game[pilih_menu_update][2])
                            print("4 - Status :", koleksi_game[pilih_menu_update][3])

                            print("")
                            print("0 - Keluar")
                            print("")
                            
                            menu_update = int(input("Masukkan bagian yang ingin diubah : "))
                            if menu_update == 0: 
                                break

                            elif menu_update == 1: 
                                while True:
                                    print("Mengubah Judul Game")
                                    print("Judul game lama :", koleksi_game[pilih_menu_update][0])
                                    ganti_judul = input("Judul game baru : ")

                                    if len(ganti_judul) != 0:
                                        koleksi_game[pilih_menu_update][0] = ganti_judul
                                        print("Judul Game Sekarang :", koleksi_game[pilih_menu_update][0])
                                        break
                                    else: 
                                        print("Judul Game Tidak Boleh kosong!")
                                
                                break

                            elif menu_update == 2: 
                                while True: 
                                    print("Mengubah Tahun Rilis")
                                    print("Tahun Rilis Awal :", koleksi_game[pilih_menu_update][1])
                                    ganti_tahun = input("Tahun Rilis baru : ")

                                    if len(ganti_tahun) != 0:
                                        koleksi_game[pilih_menu_update][1] = ganti_tahun
                                        print("Tahun rilis sekarang :", koleksi_game[pilih_menu_update][1])
                                        break
                                    else: 
                                        print("Bagian tahun rilis tidak boleh kosong!")
                                break

                            elif menu_update == 3:
                                while True: 
                                    print("Mengubah Developer")
                                    print("Developer Awal :", koleksi_game[pilih_menu_update][2])
                                    ganti_developer = input("Developer Baru : ")

                                    if len(ganti_developer) != 0: 
                                        koleksi_game[pilih_menu_update][2] = ganti_developer
                                        print("Developer sekarang:", koleksi_game[pilih_menu_update][2])
                                        break
                                    else: 
                                        print("Bagian Developer tidak boleh kosong!")
                                break

                            elif menu_update == 4: 
                                while True: 
                                    print("Mengubah Status")
                                    print("Status Awal :", koleksi_game[pilih_menu_update][3])
                                    ganti_status = input("Status Baru : ")

                                    if len(ganti_status) != 0: 
                                        koleksi_game[pilih_menu_update][3] = ganti_status
                                        print("Status Baru :", koleksi_game[pilih_menu_update][3])
                                        break
                                    else: 
                                        print("Bagian Status tidak boleh kosong!")
                                break

                            else: 
                                print("Pilihan Tidak Valid!")
                                    
                    else: 
                        print("Pilihan tidak valid")

            elif pilih_menu == 4: 
                while True:
                    print("=" * 25, "MENU HAPUS", "=" * 25)
                    
                    indeks_global = 0
                    print(f"{"No":5}{'Judul Game':45} {'Tahun Rilis':20} {'Developer':25} {'Status'}")
                    
                    for i in koleksi_game: 
                        print(f"{str(indeks_global + 1):5}{akun[indeks_akun_aktif][indeks_global][0]:45} {akun[indeks_akun_aktif][indeks_global][1]:20} {akun[indeks_akun_aktif][indeks_global][2]:25} {akun[indeks_akun_aktif][indeks_global][3]}")
                        indeks_global += 1
                    
                    print("=" * 61)
                    print("0 - Keluar")
                    print("=" * 61)

                    pilih_hapus = int(input("Masukkan nomor game yang ingin dihapus : "))
                    if pilih_hapus == 0: 
                        break
                    
                    pilih_menu_hapus = pilih_hapus -1
                    print("")

                    if 0 <= pilih_menu_hapus < len(koleksi_game): 
                        print("Judul Game :", koleksi_game[pilih_menu_hapus][0])
                        print("Tahun Rilis :", koleksi_game[pilih_menu_hapus][1])
                        print("Developer :", koleksi_game[pilih_menu_hapus][2])
                        print("Status :", koleksi_game[pilih_menu_hapus][3])
                        print("")

                        konfirmasi_hapus = input("Apakah anda ingin menghapus game ini dari direktori (y/n)? ")
                        if konfirmasi_hapus == "y": 
                            del koleksi_game[pilih_menu_hapus]
                            print(koleksi_game)
                            break

                        else:
                            print("Tidak jadi hapus!")
                            break

                    else: 
                        print("Pilihan tidak valid!")

            else: 
                print("Pilihan tidak valid!")

        elif role == "admin": 
            print("MODE ADMIN")
            break

print("Selesai!")