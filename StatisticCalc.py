def input_angka():
    data = input("Masukkan daftar angka (pisahkan dengan koma): ")
    angka = [float(x.strip()) for x in data.split(",")]
    return angka

def hitung_statistik(angka):
    rata = sum(angka) / len(angka)
    maksimum = max(angka)
    minimum = min(angka)
    jumlah = len(angka)
    return rata, maksimum, minimum, jumlah

def hitung_genap_ganjil(angka):
    genap = sum(1 for x in angka if x % 2 == 0)
    ganjil = sum(1 for x in angka if x % 2 != 0)
    return genap, ganjil

def tampilkan_hasil(rata, maksimum, minimum, jumlah, genap, ganjil):
    print(f"\nRata-rata   : {rata}")
    print(f"Maksimum    : {maksimum}")
    print(f"Minimum     : {minimum}")
    print(f"Jumlah angka: {jumlah}")
    print(f"Angka genap : {genap}")
    print(f"Angka ganjil: {ganjil}")

def main():
    angka = input_angka()
    rata, maksimum, minimum, jumlah = hitung_statistik(angka)
    genap, ganjil = hitung_genap_ganjil(angka)
    tampilkan_hasil(rata, maksimum, minimum, jumlah, genap, ganjil)

if __name__ == "__main__":
    main()