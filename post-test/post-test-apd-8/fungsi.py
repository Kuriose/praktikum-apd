import os
import time 
from prettytable import PrettyTable

akun = {
    "acc1": {
        "username": "Chryse", 
        "password": "79-Au",  
        "role": "admin", 
        "game": {
            "g1": {"nama": "Armored Core Verdict Day", "tahun": "2007", "dev": "Fromsoftware", "status": "Tamat"},  
            "g2": {"nama": "Armored Core 4: For Answer", "tahun": "2008", "dev": "Fromsoftware", "status": "Belum tamat"}
            }
        },

    "acc2": {
        "username": "Dapupu", 
        "password": "Ketua_Nibung", 
        "role": "member", 
        "game": {
            "g1": {"nama": "MudRunner", "tahun": "2017", "dev": "Saber Interactive", "status": "Belum Tamat"},  
            }
        },
    
    "acc3": {
        "username": "Nabubu", 
        "password": "Krotago", 
        "role": "admin", 
        "game": {}
        }
}

kesempatan = 4

# Fungsi Dasar
def clear(): # Fungsi Untuk Membersihkan Terminal
    time.sleep(1)
    os.system('clear')
    os.system('cls')

def login(): # Fungsi Untuk Login ke Program
    while True:
        try: 
            global konfirmasi_login, kesempatan
            konfirmasi_login = False

            # Bagian Display Menu Login
            print(f"+{'-' * 78}+")
            print(f"| {'MENU LOGIN':^76} |")
            print(f"+{'-' * 78}+")
            username_login = input(f"| {'Masukkan Username : ':<10}")
            password_login = input(f"| {'Masukkan Password : ':<10}")

            if len(username_login) == 0 or len(password_login) == 0: 
                raise ValueError ("Username atau Password tidak Boleh Kosong!") 

            for id_akun, info in akun.items(): 
                if username_login == info['username'] and password_login == info['password']: # Bagian ini akan berjalan jika informasi yang dimasukkan pengguna sama dengan informasi yang tersimpan di dictionary
                    global role_anda, id_anda, username_anda
                    konfirmasi_login = True # Mengubah status menjadi 'berhasil login'
                    username_anda = info["username"]
                    role_anda = info['role'] # Mengambil role dari pengguna yang login 
                    id_anda = id_akun # Mengambil id akun dari pengguna yang login

                    print(f"+{'-' * 78}+")
                    print(f"| {'LOGIN BERHASIL':^76} |")
                    print(f"+{'-' * 78}+")
                    clear()

            if konfirmasi_login == True:
                break
            else: 
                print(f"+{'-' * 78}+")
                print("Login gagal, silahkan coba lagi!")
                kesempatan -= 1
                print(f"Sisa kesempatan : {kesempatan}")
                
                clear()

                if kesempatan == 0: # Memeriksa apakah kesempatan login pengguna sudah habis
                    print("Kesempatan Login habis, silahkan anda membuat sebuah akun!")


                    clear()

                    print(f"+{'-' * 78}+")
                    pergi_register = input("Apakah anda ingin membuat akun (y/n)? ")
                    print(f"+{'-' * 78}+")
                    clear()

                    register(pergi_register)
                    kesempatan = 4
                    break
        except ValueError as e: 
            print(f"+{'-' * 78}+")
            print(e)
            print(f"+{'-' * 78}+")
            time.sleep(1)
            clear()
    
    return konfirmasi_login

def register(pergi_register): # Fungsi untuk membuat sebuah akun
    if pergi_register == "y":
        while True:
            try:
                print(f"+{'-' * 78}+")
                print(f"{'MEMBUAT AKUN BARU':^78}")
                print(f"+{'-' * 78}+")

                # Input Username dan Password
                username_baru = input("| Masukkan Username : ")
                password_baru = input("| Masukkan Password : ")
                print(f"+{'-' * 78}+")

                clear()
                
                # Bagian yang memeriksa apakah ada elemen yang kosong
                if len(username_baru) != 0 and len(password_baru) != 0:
                    print(f"+{'-' * 78}+")
                    print(f"{'KONFIRMASI AKUN BARU':^78}")
                    print(f"+{'-' * 78}+")

                    print(f"{'Username':<20}: {username_baru}")
                    print(f"{'Password':<20}: {password_baru}")

                    # Bagian Konfirmasi akun
                    print(f"+{'-' * 78}+")
                    print("Apakah informasi akun sudah benar? (y/n)")
                    print(f"+{'-' * 78}+")
                    konfirmasi_regis = input("> ")
                    print(f"+{'-' * 78}+")

                    clear()

                    if konfirmasi_regis == "y": # Akan mendaftarkan aku ketika pengguna mengetik 'y'
                        id_akun = f"acc{len(akun) + 1}"

                        akun[id_akun] = {
                            "username": username_baru, 
                            "password": password_baru, 
                            "role": "member",
                            "game": {}
                        }
                        print(f"+{'-' * 78}+")
                        print("Akun berhasil dibuat!")
                        input("Tekan 'Enter' untuk Kembali")
                        print(f"+{'-' * 78}+")
                        clear()
                        return akun
                        
                    elif konfirmasi_regis == "n": # Jika mengetik 'n' maka pengguna akan mengulang proses registrasi
                        print("Mengulang Proses")
                        clear()
                    else: # Akan berjalan jika pengguna salah input
                        print("Pilihan tidak valid")
                        clear()
                
                elif len(username_baru) == 0: # Akan berjalan jika ada elemen yang kosong
                    raise ValueError("Username Tidak Boleh Kosong")
                elif len(password_baru) == 0: 
                    raise ValueError("Password Tidak Boleh Kosong")
                elif len(username_baru) == 0 and len(password_baru) == 0:
                    raise ValueError("Username dan Password Tidak boleh kosong")
            
            except ValueError as e: 
                print(e)
                clear()
    elif pergi_register == "n": 
        print("Kembali ke menu utama")
    else: 
        print("Pilihan tidak valid")

# Fungsi Untuk Member
def tambah_game(): # Fungsi untuk menambahkan game baru ke direktori
    while True:
        try:
            # Bagian Display Menu
            print(f"+{'-' * 78}+")
            print(f"{'MENAMBAHKAN GAME KE DIREKTORI':^78}")
            print(f"+{'-' * 78}+")

            # Bagian Input game beserta beberapa elemen lainnya
            game_baru = input(f"{'Masukkan Judul Game':<35}: ")
            tahun_rilis = input(f"{'Masukkan Tahun Rilis Game':<35}: ")
            developer_game = input(f"{'Masukkan Developer Game':<35}: ")
            status_game = input(f"{'Masukkan Status Game':<35}: ")
            print(f"+{'-' * 78}+")

            clear()

            if len(game_baru) != 0 and len(tahun_rilis) != 0 and len(developer_game) != 0 and len(status_game) != 0: # Jika semua data terisi, program lanjut ke bagian ini
                # Bagian ini menampilkan informasi terkait game baru yang akan dimasukkan ke direktori
                print(f"+{'-' * 78}+")
                print(f"{'INFORMASI GAME BARU':^78}")
                print(f"+{'-' * 78}+")
                print(f"{'Judul Game':<30} {'Tahun Rilis':<15} {'Developer':<20} {'Status':<10}")
                print(f"{game_baru:<30} {tahun_rilis:<15} {developer_game:<20} {status_game:<10}")

                print(f"+{'-' * 78}+")
                input("Tekan 'Enter' untuk kembali...")
                print(f"+{'-' * 78}+")

                clear()

                id_game_baru = f"g{len(akun[id_anda]['game']) + 1}" # Membuat ID baru untuk game yang baru ditambahkan

                # Menambahkan game ke dalam direktori
                akun[id_anda]['game'][id_game_baru] = {
                    "nama": game_baru, 
                    "tahun": tahun_rilis, 
                    "dev": developer_game, 
                    "status": status_game
                }
                break
            
            else: # Bagian ini akan dijalankan jika ada informasi game yang kosong
                raise ValueError("Tidak Boleh ada yang kosong!")
            
        except ValueError as e:
            print(f"+{'-' * 78}+")
            print(e)
            print(f"+{'-' * 78}+")

            clear() 

def lihat_game(): # Fungsi untuk melihat game yang terdapat di direktori
    # Bagian Display menu
    print(f"+{'-' * 93}+")
    print(f"{'KOLEKSI GAME':^93}")

    tabel_game = PrettyTable()
    tabel_game.field_names = ["ID", "Judul Game", "Tahun Rilis", "Developer", "Status"]

    for gid, game in akun[id_anda]['game'].items():
        tabel_game.add_row([gid, game['nama'], game['tahun'], game['dev'], game['status']])

    # Mengatur lebar kolom dan alignment
    tabel_game.align["ID"] = "c"
    tabel_game.align["Judul Game"] = "l"
    tabel_game.align["Tahun Rilis"] = "c"
    tabel_game.align["Developer"] = "l"
    tabel_game.align["Status"] = "c"

    tabel_game.min_width["Judul Game"] = 40
    tabel_game.min_width["Developer"] = 15

    # Menampilkan tabel
    print(tabel_game)

    input("Tekan 'Enter' untuk kembali ke menu utama...")
    print(f"+{'-' * 93}+")

    clear()

def update_game(): 
    while True: 
        try: 
            game_update_benar = False # Merupakan parameter yang melihat apakah id game yang dimasukkan pengguna benar atau tidak
            # Display menu
            print(f"+{'-' * 93}+")
            print(f"{'MENU UPDATE':^93}")

            tabel_game = PrettyTable()
            tabel_game.field_names = ["ID", "Judul Game", "Tahun Rilis", "Developer", "Status"]

            for gid, game in akun[id_anda]['game'].items():
                tabel_game.add_row([gid, game['nama'], game['tahun'], game['dev'], game['status']])

            # Mengatur lebar kolom dan alignment
            tabel_game.align["ID"] = "c"
            tabel_game.align["Judul Game"] = "l"
            tabel_game.align["Tahun Rilis"] = "c"
            tabel_game.align["Developer"] = "l"
            tabel_game.align["Status"] = "c"

            tabel_game.min_width["Judul Game"] = 40
            tabel_game.min_width["Developer"] = 15

            # Menampilkan tabel
            print(tabel_game)

            print("0 - Keluar")
            print(f"+{'-' * 93}+")

            # Input ID game yang ingin diupdate
            print("Pilih ID Game yang Ingin Anda Update :")
            print(f"+{'-' * 93}+")
            pilih_update = input("> ")

            clear()

            if pilih_update == "0": # Jika input == 0, maka pengguna akan dikeluarkan dari Menu Update
                break

            # Bagian ini digunakan untuk memeriksa apakah ID game yang dimasukkan oleh pengguna ada di dictionary
            for gid, game in akun[id_anda]["game"].items(): 
                if pilih_update == gid: # Program ini akan berjalan jika ID game yang dimasukkan oleh pengguna sama dengan ID game yang ada di dictionary
                    while True: 
                        # Display menu
                        print(f"+{'-' * 93}+")
                        print(f"{'GAME YANG INGIN DIUPDATE':^93}")
                        print(f"+{'-' * 93}+")

                        print(f"{'1 - Judul Game':<25}: {game['nama']}")
                        print(f"{'2 - Tahun Rilis':<25}: {game['tahun']}")
                        print(f"{'3 - Developer':<25}: {game['dev']}")
                        print(f"{'4 - Status':<25}: {game['status']}")
                        game_update_benar = True # Memberi tahu ke program kalau ID game yang dimasukkan benar

                        print(f"+{'-' * 93}+")
                        print("0 - Keluar")
                        print(f"+{'-' * 93}+")

                        # Bagian Input Informasi game yang ingin di ubah
                        print("Masukkan bagian yang ingin diubah:")
                        print(f"+{'-' * 93}+")
                        menu_update = input("> ")
                        print(f"+{'-' * 93}+")

                        clear()
                        if menu_update == "0": # Jika pengguna memasukkan 0, maka pengguna akan kembali ke Menu Update
                            break
                        elif menu_update == "1": # Bagian ini berfungsi untuk mengganti judul game
                            while True:
                                # Display Menu
                                print(f"+{'-' * 93}+")
                                print(f"{'MENGUBAH JUDUL GAME':^93}")
                                print(f"+{'-' * 93}+")

                                # Bagian Input judul game yang baru
                                print(f"{'Judul game lama':<30} : {game['nama']}") # Menampilkan judul game yang lama
                                ganti_judul = input(f"{'Masukkan judul game baru':<30} : ") # Pengguna memasukkan judul game yang baru

                                if len(ganti_judul) != 0: # Memeriksa apakah panjang karakter dari judul yang dimasukkan
                                    akun[id_anda]['game'][pilih_update].update({'nama': ganti_judul}) # Mengganti judul game dengan judul yang telah dimasukkan oleh pengguna
                                    
                                    clear()
                                    break

                                else: # Bagian ini akan berjalan jika pengguna tidak memasukkan apa apa ke bagian ganti judul
                                    print(f"+{'-' * 93}+")
                                    print("Tidak boleh kosong!")
                                    print(f"+{'-' * 93}+")

                                    clear()

                        elif menu_update == "2": # Bagian ini berfungsi untuk mengganti tahun rilis dari game
                            while True: 
                                # Display menu
                                print(f"+{'-' * 93}+")
                                print(f"{'MENGUBAH TAHUN RILIS GAME':^93}")
                                print(f"+{'-' * 93}+")

                                # Bagian Input tahun rilis yang baru
                                print(f"{'Tahun Rilis Awal':<30} : {game['tahun']}") # Menampilkan tahun rilis yang lama
                                ganti_tahun = input(f"{'Masukkan Tahun Rilis baru':<30} : ") # Pengguna memasukkan tahhun rilis yang baru

                                if len(ganti_tahun) != 0: # Memeriksa panjang karakter dari tahun yang telah diisi oleh penggun
                                    akun[id_anda]['game'][pilih_update].update({'tahun': ganti_tahun}) # Mengganti tahun rilis dengan tahun yang telah dimasukkan oleh pengguna
                                    
                                    clear()
                                    break
                                else: # Bagian akan berjalan jika pengguna tidak mengisi Tahun rilis yang baru
                                    print(f"+{'-' * 93}+")
                                    print("Tidak Boleh Kosong")
                                    print(f"+{'-' * 93}+")

                                    clear()

                        elif menu_update == "3": # Bagian ini berfungsi untuk mengganti developer game
                            while True:
                                print(f"+{'-' * 93}+")
                                print(f"{'MENGUBAH DEVELOPER GAME':^93}")
                                print(f"+{'-' * 93}+")

                                print(f"{'Developer Awal':<30} : {game['dev']}")
                                ganti_developer = input(f"{'Masukkan Developer yang baru':<30} : ")
                                
                                if len(ganti_developer) != 0: 
                                    akun[id_anda]['game'][pilih_update].update({'dev': ganti_developer})
                                    
                                    clear()
                                    break
                                else: 
                                    print(f"+{'-' * 93}+")
                                    print("Tidak Boleh Kosong")
                                    print(f"+{'-' * 93}+")

                                    clear()

                        elif menu_update == "4": # Bagian ini berfungsi untuk mengganti status game
                            while True:    
                                print(f"+{'-' * 93}+")
                                print(f"{'MENGUBAH STATUS GAME':^93}")
                                print(f"+{'-' * 93}+")

                                print(f"{'Status Awal':<30} : {game['status']}")
                                ganti_status = input(f"{'Masukkan status yang baru':<30} : ")

                                if len(ganti_status) != 0: 
                                    akun[id_anda]['game'][pilih_update].update({'status': ganti_status})
                                    
                                    clear()
                                    break
                                else: 
                                    print(f"+{'-' * 93}+")
                                    print("Tidak Boleh Kosong")
                                    print(f"+{'-' * 93}+")

                                    clear()
                        else: 
                            raise ValueError("Pilihan Tidak Valid!")

            if game_update_benar == False: # Bagian ini akan berjalan jika pengguna memasukkan ID yang salah
                print(f"+{'-' * 93}+")
                print("Pilihan tidak valid")
                print(f"+{'-' * 93}+")

                clear()
            
        except ValueError as e:
            print(f"+{'-' * 93}+")
            print(e)
            print(f"+{'-' * 93}+")
            clear()

def hapus_game(): # Fungsi untuk menghapus game yang dimiliki pengguna
    while True: 
        try: 
            selesai_delete = False # Merupakan parameter yang mengatur apakah pengguna sudah selesai menghapus atau belum
            # Display Menu
            print(f"+{'-' * 93}+")
            print(f"{'MENU HAPUS':^93}")

            tabel_game = PrettyTable()
            tabel_game.field_names = ["ID", "Judul Game", "Tahun Rilis", "Developer", "Status"]

            for gid, game in akun[id_anda]['game'].items():
                tabel_game.add_row([gid, game['nama'], game['tahun'], game['dev'], game['status']])

            # Mengatur lebar kolom dan alignment
            tabel_game.align["ID"] = "c"
            tabel_game.align["Judul Game"] = "l"
            tabel_game.align["Tahun Rilis"] = "c"
            tabel_game.align["Developer"] = "l"
            tabel_game.align["Status"] = "c"

            tabel_game.min_width["Judul Game"] = 40
            tabel_game.min_width["Developer"] = 15

            # Menampilkan tabel
            print(tabel_game)

            print("0 - Keluar")
            print(f"+{'-' * 93}+")

            # Bagian input ID game yang ingin dihapus
            print("Masukkan ID Game yang ingin Anda hapus :")
            print(f"+{'-' * 93}+")
            pilih_hapus = input("> ")

            clear()

            if pilih_hapus == "0": 
                break
            
            # Bagian ini memeriksa apakah ID yang dimasukkan pengguna ada di dictionary atau tidak
            for gid, game in akun[id_anda]["game"].items(): 
                if pilih_hapus == gid:
                    while True: 
                        # Menampilkan game yang ingin dihapus
                        print(f"+{'-' * 93}+")
                        print(f"{'GAME YANG INGIN DIHAPUS':^93}")
                        print(f"+{'-' * 93}+")
                        print(f"{'ID':<5} {'Judul Game':<30} {'Tahun Rilis':<15} {'Developer':<20} {'Status':<10}")
                        print(f"{gid:<5} {game['nama']:<30} {game['tahun']:<15} {game['dev']:<20} {game['status']:<10}")

                        # Bagian konfirmasi apakah pengguna yakin ingin menghapus game
                        print(f"+{'-' * 93}+")
                        print("Apakah anda yakin ingin menghapus game ini? (y/n):")
                        print(f"+{'-' * 93}+")
                        konfirmasi_hapus = input("> ")
                        print(f"+{'-' * 93}+")

                        if konfirmasi_hapus == "y": # Bagian ini akan menghapus game yang sudah dipilih secara permanen
                            del akun[id_anda]['game'][pilih_hapus] # Menghapus game

                            # Bagian ini merupakan bagian reordering ID game yang tersisa
                            games_lama = akun[id_anda]['game']
                            games_baru = {}
                            nomor = 1

                            # Bagian ini berfungsi untuk membuat ulang ID game setelah ada satu game yang dihapus
                            for _, data in games_lama.items(): 
                                new_id = f"g{nomor}"
                                games_baru[new_id] = data
                                nomor += 1
                            
                            # Menyatukan perubahan yang ada pada proses sebelumnya
                            akun[id_anda]['game'] = games_baru
                            selesai_delete = True # Memberikan tanda kalau proses delete sudah selesai

                            clear()
                            break
                        elif konfirmasi_hapus == "n": # Akan berjalan jika pengguna tidak jadi menghapus game
                            print("Tidak jadi hapus!")
                            clear()
                            break
                        else: 
                            raise ValueError("Pilihan tidak valid!")

                if selesai_delete == True: # Akan berjalan jika penggguna selesai melakukan proses delete
                    break
            
        except ValueError as e: 
            print(e)
            print(f"+{'-' * 93}+")
            clear()

# Fungsi Untuk Admin
def menu_admin(): # Fungsi untuk memperlihatkan menu admin
    while True: 
        try: 
            # Display menu
            print(f"+{'-' * 93}+")
            print(f"{'MENU ADMIN':^93}")

            # Buat tabel menu admin
            menu_tabel = PrettyTable()
            menu_tabel.field_names = ["No", "Deskripsi Menu"]
            menu_tabel.align["No"] = "c"
            menu_tabel.align["Deskripsi Menu"] = "l"

            # Tambahkan data menu ke tabel
            menu_tabel.add_row(["1", "Tambahkan Akun"])
            menu_tabel.add_row(["2", "Lihat Akun"])
            menu_tabel.add_row(["3", "Update Info Akun"])
            menu_tabel.add_row(["4", "Hapus Akun"])
            menu_tabel.add_row(["0", "Keluar"])

            # Atur lebar kolom
            menu_tabel.min_width["Deskripsi Menu"] = 86

            # Cetak tabel
            print(menu_tabel)

            print("Pilih Menu yang Anda Inginkan :")
            print(f"+{'-' * 93}+")
            menu_admin = input("> ")

            clear()

            if menu_admin == "0": # Keluar dari Menu Admin 
                break
            elif menu_admin == "1": 
                print(f"+{'-' * 93}+")
                pergi_register = input("Apakah anda ingin membuat akun (y/n)? ")
                print(f"+{'-' * 93}+")
                clear()

                register(pergi_register)
            elif menu_admin == "2":
                lihat_akun()
            elif menu_admin == "3": 
                update_akun()
            elif menu_admin == "4":
                hapus_akun()
            else:
                raise ValueError("Pilihan Tidak Valid")
        except ValueError as e: 
            print(e)

def lihat_akun(): # Fungsi untuk melihat akun yang terdapat di direktori
    # Menampilkan semua informasi aku yang ada pada dictionary
    print(f"+{'-' * 71}+")
    print(f"{'AKUN-AKUN YANG TERDAFTAR':^71}")

    # Membuat tabel
    tabel_akun = PrettyTable()
    tabel_akun.field_names = ["ID", "Nama Akun", "Password", "Role"]

    # Tambahkan data akun ke tabel
    for id_acc, info_akun in akun.items():
        tabel_akun.add_row([
            id_acc,
            info_akun["username"],
            info_akun["password"],
            info_akun["role"]
        ])

    # Atur tampilan tabel
    tabel_akun.align["ID"] = "c"
    tabel_akun.align["Nama Akun"] = "l"
    tabel_akun.align["Password"] = "l"
    tabel_akun.align["Role"] = "c"

    # Atur lebar maksimum kolom
    tabel_akun.min_width["Nama Akun"] = 25
    tabel_akun.min_width["Password"] = 25

    # Tampilkan tabel
    print(tabel_akun)

    input("Tekan 'Enter' untuk kembali ke Menu Admin... ")
    print(f"+{'-' * 71}+")

    clear()

def update_akun(): # Fungsi untuk mengupdate Informasi Akun
    while True:
        try: 
            # Bagian ini berfungsi untuk mengganti Username, Password, dan juga role dari akun-akun yang ada
            # Prinsip kerjanya kurang lebih sama dengan proses Update yang ada pada menu "Update Informasi Game"
            print(f"+{'-' * 71}+")
            print(f"{'UPDATE INFORMASI AKUN':^71}")

            # Membuat tabel
            tabel_akun = PrettyTable()
            tabel_akun.field_names = ["ID", "Nama Akun", "Password", "Role"]

            # Tambahkan data akun ke tabel
            for id_acc, info_akun in akun.items():
                tabel_akun.add_row([
                    id_acc,
                    info_akun["username"],
                    info_akun["password"],
                    info_akun["role"]
                ])

            # Atur tampilan tabel
            tabel_akun.align["ID"] = "c"
            tabel_akun.align["Nama Akun"] = "l"
            tabel_akun.align["Password"] = "l"
            tabel_akun.align["Role"] = "c"

            # Atur lebar maksimum kolom
            tabel_akun.min_width["Nama Akun"] = 25
            tabel_akun.min_width["Password"] = 25

            # Tampilkan tabel
            print(tabel_akun)

            print("0 - Keluar")
            print(f"+{'-' * 71}+")
            print("Masukkan ID Pengguna yang Ingin Anda Ubah:")
            admin_update = input("> ")
            print(f"+{'-' * 71}+")

            clear()

            if admin_update == "0": 
                break

            for id_acc, info_akun in akun.items(): 
                if admin_update == id_acc:
                    while True: 
                        print(f"+{'-' * 71}+")
                        print(f"{'INFORMASI AKUN YANG DIUBAH':^71}")
                        print(f"+{'-' * 71}+")

                        print(f"{'1 - Username Pengguna':<30}: {info_akun['username']}")
                        print(f"{'2 - Password Pengguna':<30}: {info_akun['password']}")
                        print(f"{'3 - Role Pengguna':<30}: {info_akun['role']}")

                        print(f"+{'-' * 71}+")
                        print("0 - Keluar")
                        print(f"+{'-' * 71}+")
                        print("Masukkan bagian yang ingin diubah :")
                        print(f"+{'-' * 71}+")
                        menu_update = input("> ")
                        print(f"+{'-' * 71}+")

                        clear()

                        if menu_update == "0": 
                            break
                        elif menu_update == "1": 
                            while True:
                                print(f"+{'-' * 71}+")
                                print(f"{'UPDATE USERNAME':^70}")
                                print(f"+{'-' * 71}+")
                                print(f"{'Username Lama':<30} : {info_akun['username']}")
                                ganti_username = input(f"{'Masukkan username baru':<30} : ")
                                print(f"+{'-' * 71}+")

                                clear()

                                if len(ganti_username) != 0: 
                                    akun[id_acc].update({'username': ganti_username})
                                    break
                                else: 
                                    print(f"+{'-' * 71}+")
                                    print("Tidak Boleh Kosong!")
                                    print(f"+{'-' * 71}+")
                                    clear()

                        elif menu_update == "2": 
                            while True: 
                                print(f"+{'-' * 71}+")
                                print(f"{'UPDATE PASSWORD':^70}")
                                print(f"+{'-' * 71}+")
                                print(f"{'Password Lama':<30} : {info_akun['password']}")
                                ganti_password = input(f"{'Masukkan Password Baru':<30} : ")
                                print(f"+{'-' * 71}+")

                                clear()

                                if len(ganti_password) != 0:
                                    akun[id_acc].update({'password': ganti_password})
                                    break
                                else:
                                    print(f"+{'-' * 71}+")
                                    print("Tidak Boleh Kosong!")
                                    print(f"+{'-' * 71}+")
                                    clear()

                        elif menu_update == "3": 
                            while True:
                                print(f"+{'-' * 71}+")
                                print(f"{'UPDATE ROLE':^70}")
                                print(f"+{'-' * 71}+")
                                print(f"{'Role Sebelumnya':<35} : {info_akun['role']}")
                                ganti_role = input(f"{'Ubah role akun ini (member/admin)':<35} : ")
                                print(f"+{'-' * 71}+")

                                clear()

                                if len(ganti_role) != 0 and (ganti_role == "admin" or ganti_role == "member"):
                                    akun[id_acc].update({'role': ganti_role})
                                    break 
                                else:
                                    print(f"+{'-' * 71}+")
                                    print("Pastikan anda memasukkan data dengan benar!") 
                                    print(f"+{'-' * 71}+")
                                    clear()
                        else: 
                            raise ValueError("Pilihan Tidak Valid")
            
        except ValueError as e: 
            print(f"+{'-' * 71}+")
            print(e)
            print(f"+{'-' * 71}+")
            clear()

def hapus_akun(): # Fungsi untuk menghapus akun yang terdaftar
    while True:
        try: 
            global akun
            selesai_delete = False
            print(f"+{'-' * 71}+")
            print(f"{'HAPUS AKUN':^71}")

            # Membuat tabel
            tabel_akun = PrettyTable()
            tabel_akun.field_names = ["ID", "Nama Akun", "Password", "Role"]

            # Tambahkan data akun ke tabel
            for id_acc, info_akun in akun.items():
                tabel_akun.add_row([
                    id_acc,
                    info_akun["username"],
                    info_akun["password"],
                    info_akun["role"]
                ])

            # Atur tampilan tabel
            tabel_akun.align["ID"] = "c"
            tabel_akun.align["Nama Akun"] = "l"
            tabel_akun.align["Password"] = "l"
            tabel_akun.align["Role"] = "c"

            # Atur lebar maksimum kolom
            tabel_akun.min_width["Nama Akun"] = 25
            tabel_akun.min_width["Password"] = 25

            # Tampilkan tabel
            print(tabel_akun)

            print("0 - Kembali")
            print(f"+{'-' * 71}+")
            print("Masukkan ID akun yang ingin dihapus :")
            print(f"+{'-' * 71}+")
            pilih_hapus = input("> ")
            print(f"+{'-' * 71}+")

            clear()

            if pilih_hapus == "0": 
                break

            for id_acc, info_akun in akun.items(): 
                if pilih_hapus == id_acc: 
                    print(f"+{'-' * 71}+")
                    print(f"{'KONFIRMASI HAPUS AKUN':^71}")
                    print(f"+{'-' * 71}+")

                    print(f"{'ID':<5} {'Nama Akun':<25} {'Password':<25} {'Role'}")
                    print(f"{pilih_hapus:<5} {info_akun['username']:<25} {info_akun['password']:<25} {info_akun['role']}")
                    print(f"+{'-' * 71}+")

                    print("Apakah Anda yakin ingin menghapus akun ini (y/n)?")
                    print(f"+{'-' * 71}+")
                    konfirmasi_hapus = input("> ")
                    print(f"+{'-' * 71}+")

                    clear()

                    if konfirmasi_hapus == "y": 
                        del akun[pilih_hapus]
                        akun_lama = akun
                        akun_baru = {}
                        nomor = 1

                        for _, data in akun_lama.items(): 
                            new_id = f"acc{nomor}"
                            akun_baru[new_id] = data
                            nomor += 1
                        
                        akun = akun_baru
                        selesai_delete = True
                        break
                    elif konfirmasi_hapus == "n": 
                        print("Tidak jadi hapus!")
                        clear()
                        break
                    else: 
                        raise ValueError("Pilihan Tidak Valid")
                
            if selesai_delete == True:
                break     
        except ValueError as e: 
            print(f"+{'-' * 71}+")
            print(e)
            print(f"+{'-' * 71}+")
            clear()
