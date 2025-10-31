mahasiswa = [
    {"nim" : "23109101", "nama" : "Ahmed", "prodi" : "TI", "ipk" : 2.50},
    {"nim" : "23109102", "nama" : "Ben", "prodi" : "TIF", "ipk" : 2.75},
    {"nim" : "23109103", "nama" : "Charlie", "prodi" : "SI", "ipk" : 1.80},
    {"nim" : "23109104", "nama" : "Furusawa", "prodi" : "PTI", "ipk" : 3.65},
    {"nim" : "23109105", "nama" : "Rosie", "prodi" : "TEKKOM", "ipk" : 4.00},
    {"nim" : "23109106", "nama" : "Eleanore", "prodi" : "TI", "ipk" : 3.75}
]

cond = True

while cond:
    print("\n===== PILIH MENU =====")
    print("1. Tambah Mahasiswa")
    print("2. Tampilkan Semua Data")
    print("3. Cari mahasiswa")
    print("4. Hapus mahasiswa")
    print("5. Keluar")

    pilihMenu = input("\nPilih menu (1 - 5): ")

    match pilihMenu:
        case "1" :
            print("\n===== MASUKKAN DATA MAHASISWA =====")
            inNim = input("Masukkan nim mahasiswa: ")
            inNama = input("Masukkan nama mahasiswa: ")
            inProdi = input("Masukkan prodi mahasiswa: ")
            inIpk = input("Masukkan ipk mahasiswa: ")

            exists = False
            for m in mahasiswa:
                if m["nim"] == inNim:
                    exists = True
                    break

            if exists:
                print(f"\nMahasiswa dengan NIM {inNim} sudah terdaftar!")
            elif(len(inNim) != 8):
                print("Panjang NIM melebihi standar!")
            else:
                mahasiswa.append({
                    "nim" : inNim,
                    "nama" : inNama,
                    "prodi" : inProdi,
                    "ipk" : inIpk
                })
                print("Data mahasiswa berhasil ditambahkan")
    
        case "2" :
            print("\n===== DAFTAR MAHASISWA =====")
            if not mahasiswa:
                print("Belum ada data")
            else:
                for m in mahasiswa:
                    print(f"NIM: {m['nim']}, Nama: {m['nama']}, Prodi: {m['prodi']}, IPK: {m['ipk']}")

        case "3" :
            print("\n=====CARI MAHASISWA=====")
            findNim = input("\nMasukkan NIM mahasiswa: ")

            found = False
            for m in mahasiswa:
                if m["nim"] == findNim:
                    print("\n===== DATA DITEMUKAN =====")
                    print(f"NIM   : {m['nim']}")
                    print(f"Nama  : {m['nama']}")
                    print(f"Prodi : {m['prodi']}")
                    print(f"IPK   : {m['ipk']}")
                    found = True
                    break
                
            if not found:
                print(f"\nMahasiswa dengan NIM {inNim} tidak ditemukan!")    
                                                      
        case "4" :
            print("\n===== HAPUS DATA MAHASISWA =====")
            deleteNim = input("\nMasukkan NIM mahasiswa yang ingin dihapus: ")
            
            found = False
            for m in mahasiswa:
                if m["nim"] == deleteNim:
                    mahasiswa.remove(m)
                    found = True
                    break
                
                if not found:
                    print("Mahasiswa tidak ditemukan/terdaftar!")
            
        case "5" :
            print("===== KELUAR DARI PROGRAM =====")
            cond = False
            break