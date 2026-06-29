from database import Database


def main():

    db = Database()

    data = db.semua_data()

    print("=" * 60)
    print("        LAPORAN DETEKSI JUMLAH WAJAH")
    print("=" * 60)

    if len(data) == 0:
        print("\nBelum ada data.\n")

    else:

        for row in data:

            print(f"ID           : {row[0]}")
            print(f"Tanggal      : {row[1]}")
            print(f"Jam          : {row[2]}")
            print(f"Jumlah Wajah : {row[3]}")
            print(f"Status       : {row[4]}")
            print(f"Screenshot   : {row[5]}")
            print(f"Video        : {row[6]}")


    print("=" * 60)
    print("STATISTIK")
    print("=" * 60)

    print(f"Total Deteksi         : {db.total_data()}")
    print(f"Jumlah Maksimum Wajah : {db.jumlah_maksimum()}")
    print(f"Rata-rata Wajah       : {db.rata_rata()}")
    print(f"Status Terbanyak      : {db.status_terbanyak()}")

    print("=" * 60)

    db.tutup()


if __name__ == "__main__":
    main()