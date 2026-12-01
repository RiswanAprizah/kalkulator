# kalkulator.py - Kalkulator sederhana
# Mengatur format keluaran melalui modul utilitas.
from utilitas import format_hasil, pangkat


def tambah(a, b):
    # Menjumlahkan dua bilangan numerik.
    return a + b


def kurang(a, b):
    return a - b


def kali(a, b):
    return a * b


def bagi(a, b):
    if b == 0:
        return "Error: pembagian dengan nol"
    return round(a / b, 2)


def maksimum(a, b):
    return a if a >= b else b

def akar(a):
    if a < 0:
        return "Error: akar bilangan negatif"
    return round(a ** 0.5, 2)


print(format_hasil("%", 17, 5, modulus(17, 5)))
print("akar 16 =", akar(16))