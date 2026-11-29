# SISTEM PENCARIAN BUKU
# Fungsi Hash Modulo dan Linear Probing

ukuran = 10
tabel = [None] * ukuran


def tambah_buku():
    id_buku = int(input("Masukkan ID buku: "))
    indeks = id_buku % ukuran
    awal = indeks

    # Mencari lokasi kosong dengan Linear Probing
    while tabel[indeks] is not None:
        print("Collision! Memeriksa indeks berikutnya...")
        indeks = (indeks + 1) % ukuran

        if indeks == awal:
            print("Tabel penuh!")
            return

    tabel[indeks] = {
        "id": id_buku,
        "judul": input("Judul buku: "),
        "penulis": input("Penulis: "),
        "tahun": input("Tahun terbit: ")
    }

    print("Buku berhasil disimpan pada indeks", indeks)


def cari_buku():
    id_buku = int(input("Masukkan ID buku yang dicari: "))
    indeks = id_buku % ukuran
    awal = indeks

    # Pencarian mengikuti urutan Linear Probing
    while tabel[indeks] is not None:
        if tabel[indeks]["id"] == id_buku:
            print("Buku ditemukan!")
            print("Judul:", tabel[indeks]["judul"])
            print("Penulis:", tabel[indeks]["penulis"])
            print("Tahun:", tabel[indeks]["tahun"])
            return

        indeks = (indeks + 1) % ukuran
        if indeks == awal:
            break

    print("Buku tidak ditemukan.")


def tampilkan_buku():
    print("\nDAFTAR BUKU")
    for indeks, buku in enumerate(tabel):
        if buku is not None:
            print(indeks, "-", buku["id"], buku["judul"],
                  buku["penulis"], buku["tahun"])


while True:
    print("\n=== SISTEM PENCARIAN BUKU ===")
    print("1. Tambah Buku")
    print("2. Cari Buku")
    print("3. Tampilkan Buku")
    print("4. Keluar")

    pilihan = input("Pilih menu: ")

    if pilihan == "1":
        tambah_buku()
    elif pilihan == "2":
        cari_buku()
    elif pilihan == "3":
        tampilkan_buku()
    elif pilihan == "4":
        print("Program selesai.")
        break
    else:
        print("Pilihan tidak valid.")
