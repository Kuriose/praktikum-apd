print("-" * 80)
print("Program Menghitung Kapan Fatin dan Fani Casting bersama".center(80))
print("-" * 80)
angka_1 = int(input("Berapa hari sekali Fatin casting? "))
angka_2 = int(input("Berapa hari sekali Fani casting? "))

print("-" * 80)
print(f"Fatin casting setiap {angka_1} hari sekali")
print(f"Fani latihan setiap {angka_2} hari sekali")
print("-" * 80)

a = angka_1
b = angka_2

while a % b != 0:
    faktor_terkecil = a % b
    a = b
    b = faktor_terkecil
    print(faktor_terkecil)

kpk = int((angka_1 * angka_2) / faktor_terkecil)
print(f"KPK = {kpk}")
print(f"Hari ini merupakan hari pertama mereka casting bersama")
print(f"Fatin dan Fani akan casting bersama untuk kedua kalinya di hari ke-{kpk}")
print("-" * 80)