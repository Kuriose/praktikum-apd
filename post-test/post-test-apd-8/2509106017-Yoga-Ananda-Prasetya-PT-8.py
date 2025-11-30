# Import library yang diperlukan
import os
import time
import fungsi
from fungsi import *
from prettytable import PrettyTable

# Deklarasi Dictionary yang diperlukan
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

# Perulangan Utama yang akan terus mengulang program sampai pengguna memilih untuk berhenti 
while True:
    try: 
        clear()
        konfirmasi_login = False # Mengatur apakah pengguna sudah login atau belum (Sudah = True, Belum = False)
        kesempatan = 4 # Mengatur kesempatan login yang dimiliki pengguna
        gagal_login = False # Merupakan parameter yang akan digunakan apabila pengguna menghabiskan kesempatan loginnya
        
        # Tampilan Header Program
        print(f"+{'-' * 78}+")
        print(f"| {'{:^76}'.format("PROGRAM DIREKTORI GAME")} |")        

        # Tampilan Menu
        tabel_menu = PrettyTable()
        tabel_menu.field_names = ["No", "Deskripsi Menu"]
        tabel_menu.align["No"] = "c"
        tabel_menu.align["Deskripsi Menu"] = "l"

        # Menambahkan baris ke tabel
        tabel_menu.add_row(["1", "Login Akun"])
        tabel_menu.add_row(["2", "Register Akun"])
        tabel_menu.add_row(["0", "Akhiri Program"])
        tabel_menu.min_width["Deskripsi Menu"] = 71

        print(tabel_menu)

        # Input Pilihan Pengguna
        print("Silakan pilih menu yang anda inginkan:")
        aksi = input("> ")
        print(f"+{'-' * 78}+")
        clear()

        if aksi == "0":
            break
        elif aksi == "1": 
            login()
        elif aksi == "2": 
            print(f"+{'-' * 78}+")
            pergi_register = input("Apakah anda ingin membuat akun (y/n)? ")
            print(f"+{'-' * 78}+")
            clear()
            
            register(pergi_register)
            fungsi.konfirmasi_login = False
        else: 
            raise ValueError("Pilihan Tidak valid")
        
        if fungsi.konfirmasi_login == True: 
            while True:
                # Bagian Display Menu
                print(f"+{'-' * 78}+")
                print(f"Selamat datang kembali, {fungsi.username_anda}")
                print(f"Anda login sebagai: {fungsi.role_anda}")

                # Membuat tabel menu utama
                menu_table = PrettyTable()
                menu_table.field_names = ["No", "Deskripsi Menu"]

                # Tambahkan daftar menu ke tabel
                menu_table.add_row(["1", "Tambah Game Baru"])
                menu_table.add_row(["2", "Lihat List Game"])
                menu_table.add_row(["3", "Update Informasi Game"])
                menu_table.add_row(["4", "Hapus Game dari Direktori"])
                menu_table.add_row(["0", "Logout"])

                # Jika pengguna adalah admin, tambahkan menu admin
                if fungsi.role_anda == "admin":
                    menu_table.add_row(["5", "Menu Admin"])
                menu_table.min_width["Deskripsi Menu"] = 71

                # Rata tengah isi tabel
                menu_table.align["No"] = "c"
                menu_table.align["Deskripsi Menu"] = "l"
                print(menu_table)

                print("Masukkan Menu yang Anda Inginkan :")
                print(f"+{'-' * 78}+")
                pilih_menu = input("> ")
                print(f"+{'-' * 78}+")

                clear()

                if pilih_menu == "0":
                    break
                elif pilih_menu == "1": 
                    tambah_game()
                elif pilih_menu == "2": 
                    lihat_game()
                elif pilih_menu == "3": 
                    update_game()
                elif pilih_menu == "4": 
                    hapus_game()
                elif pilih_menu == "5" and fungsi.role_anda == "admin": 
                    menu_admin()
                else: 
                    print("Pilihan tidak valid!")
                    clear()

    except ValueError as e: 
        print(f"+{'-' * 78}+")
        print(e)
        print(f"+{'-' * 78}+")
        clear()

print("Program Selesai!")
print("Terimakasih telah menggunakan program ini!")

    