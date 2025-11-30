cek_member = (input("Apakah anda adalah member? (y/n)\n"))

if cek_member == "y": 
    print("Menu Login")
    username = input("Masukkan username anda : ")
    password = input("Masukkan password anda : ")

    login = True if password.isdigit and len(password) == 3 and len(username) == 8 else False
    
    if login == True: 
        print("Menu Belanja")
    
    else: 
        print("Gagal Login, silahkan coba lagi nanti")

elif cek_member == "n": 
    print("Menu Belanja")
    print("Menu-Menu Belanja")
    print("1 - Nasi Goreng Jumbo - 16k")
    print("2 - Mie Ayam - 15k")
    print("3 - Nasi Padang - 16k")

    nasi_goreng = 1
    mie_ayam = 2
    nasi_padang = 3
    pesan = int(input("Silahkan pilih menu yang ingin anda pesan : "))


else: 
    print("Input tidak valid")