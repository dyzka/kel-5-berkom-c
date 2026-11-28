import time
import sys

KAPASITAS_TABUNG = 55
BATAS_BERAT_PAKAIAN = 8
DEBIT_AIR = 6  # Liter/Menit

JENIS_PUTARAN = ["Regular", "Delicates", "Mixed", "Wool","Heavy Duty", "Bedding", "Quick Wash"]

# Durasi pengeringan (detik) dan kekuatan putaran
PENGERINGAN_STANDAR = {1: (7 * 60, "cepat"), 2: (5 * 60, "lambat"), 3: (7 * 60, "sedang"), 4: (3 * 60, "lambat"), 5: (9 * 60, "cepat"), 6: (9 * 60, "sangat cepat"), 7: (3 * 60, "cepat")}


def input_int(isi_input, min=None, max=None):
    # meminta bilangan bulat dan harus sesuai rentang
    while True:
        try:
            nilai = int(input(isi_input))
            if min is not None and nilai < min:
                print(f"Masukkan angka minimal {min}.")
                continue
            if max is not None and nilai > max:
                print(f"Masukkan angka maksimal {max}.")
                continue
            return nilai
        except ValueError:
            print("Masukkan bilangan bulat yang valid.")


def input_ya_tidak(isi_input):
    while True:
        jawaban = input(isi_input).strip().lower()
        if jawaban in ("yes", "no"):
            return jawaban
        print("Masukkan yes atau no.")


def hitung_mundur(total_detik, pesan="Sisa waktu"):
    #agar 1 detik menjadi 0.01 detik
    while total_detik > 0:
        menit, detik = divmod(total_detik, 60)
        print(f"\r{pesan}: {menit:02d}:{detik:02d}", end="", flush=True)
        time.sleep(0.01)
        total_detik -= 1
    print()

def timer_proses_cuci(jumlah_bilasan,durasi_cuci,target_volume,volume_pakaian ):
    bilasan_berapa_kali=0
    while True:
        if bilasan_berapa_kali < jumlah_bilasan:
            volume_air_target = target_volume - volume_pakaian
            volume_air = 0.0
            print("\nMengisi air...")
            while volume_air < volume_air_target:
                volume_air = min(volume_air + DEBIT_AIR / 60, volume_air_target)
                print(f"\rVolume air: {volume_air:.1f} liter", end="", flush=True)
                time.sleep(0.01)
            print("\nPengisian air selesai.")

            menit_cuci=durasi_cuci*60
            hitung_mundur(menit_cuci,f"durasi bilasan ke - {bilasan_berapa_kali+1}")

            volume_air = volume_air_target
            print("\nMembuang air...")
            while volume_air > 0:
                volume_air = max(volume_air - DEBIT_AIR / 60, 0)
                print(f"\rVolume air: {volume_air:.1f} liter", end="", flush=True)
                time.sleep(0.01)
            print("\nPembuangan air selesai.")
            bilasan_berapa_kali = bilasan_berapa_kali+1
        else:
            break

def input_proses_pencucian():
    while True:
        try:
            berat_pakaian = float(input("Berat pakaian (kg): "))
            if 0 < berat_pakaian <= BATAS_BERAT_PAKAIAN:
                break
            print(f"Berat harus lebih dari 0 dan maksimal {BATAS_BERAT_PAKAIAN} kg.")
        except ValueError:
            print("Masukkan angka yang valid.")

    volume_pakaian = berat_pakaian * 2.5
    print(f"Perkiraan volume pakaian: {volume_pakaian:.1f} liter")

    level_air = [0.25, 0.5, 0.75, 1]
    while True:
        pilihan_air = input_int("Pilih water level: 1) 1/4  2) 1/2  3) 3/4  4) Penuh: ", 1, 4)
        target_volume = KAPASITAS_TABUNG * level_air[pilihan_air - 1]
        if target_volume > volume_pakaian:
            break
        print("Water level terlalu rendah. Pilih yang lebih tinggi.")

    rinse_hold = input("Aktifkan Rinse Hold? (iya/tidak): ").strip().lower()
    while rinse_hold not in ("iya", "tidak"):
        print("Ketik iya atau tidak.")
        rinse_hold = input("Aktifkan Rinse Hold? (iya/tidak): ").strip().lower()

    if rinse_hold == "iya":
        waktu_rendam = input_int("Waktu rendam (menit): ", 1)
        print(f"Rinse Hold aktif selama {waktu_rendam} menit.")
    else:
        print("Rinse Hold tidak aktif.")
        waktu_rendam=0

    jumlah_bilasan = input_int("Jumlah bilasan (1-3): ", 1, 3)
    durasi_cuci = input_int("Durasi tiap proses (15-40 menit): ", 15, 40)

    print("\nPilih jenis putaran:")
    for nomor, nama in enumerate(JENIS_PUTARAN, start=1):
        print(f"{nomor}. {nama}")
    pilihan_putaran = input_int("Pilih jenis putaran (1-7): ", 1, 7)

    # Pengaturan Putaran dan RPM
    pengaturan_putaran = {
        1: ("Sedang", 800,25),
        2: ("Pelan", 400,35),
        3: ("Sedang", 800,40),
        4: ("Sangat pelan", 400,25),
        5: ("Kuat", 1200,40),
        6: ("Kuat", 1200,35),
        7: ("sangat kuat", 1000,25),
    }
    kekuatan_putaran, rpm_putaran, suhu_air = pengaturan_putaran[pilihan_putaran]
    return pilihan_putaran,kekuatan_putaran,rpm_putaran,target_volume,volume_pakaian,berat_pakaian,jumlah_bilasan,durasi_cuci,waktu_rendam,suhu_air

def proses_pencucian(kekuatan_putaran,rpm_putaran,target_volume,volume_pakaian,berat_pakaian,jumlah_bilasan,durasi_cuci,pilihan_putaran,waktu_rendam,suhu_air):
    print("Jenis putaran:", JENIS_PUTARAN[pilihan_putaran - 1])
    print("Kekuatan putaran cuci:", kekuatan_putaran)
    print("Kecepatan putaran cuci:", rpm_putaran, "RPM")
    print("suhu air:", suhu_air,"°C")
    takaran_detergen = berat_pakaian * 5
    print(f"Takaran detergen: {takaran_detergen:.1f} ml")


    total_detik = int(jumlah_bilasan * durasi_cuci * 60 + (target_volume - volume_pakaian)*jumlah_bilasan*2*10)
    print("Proses pencucian dimulai...")
    timer_proses_cuci(jumlah_bilasan,durasi_cuci,target_volume,volume_pakaian )
    print(f"proses pencucian selesai, total waktu cuci adalah {total_detik//60} menit {total_detik%60} detik")
    hitung_mundur(waktu_rendam * 60, "Sisa waktu rendam")
    print("Proses pencucian selesai.")

def input_putaran_proses_pengeringan():
    print("\nPilih jenis putaran:")
    for nomor, nama in enumerate(JENIS_PUTARAN, start=1):
        print(f"{nomor}. {nama}")
    pilihan_putaran = input_int("Pilih jenis putaran (1-7): ", 1, 7)
    return pilihan_putaran

def input_proses_pengeringan(pilihan_putaran):
    durasi_standar, kekuatan_standar = PENGERINGAN_STANDAR[pilihan_putaran]
    durasi_detik = durasi_standar
    kekuatan = kekuatan_standar

    print(f"Program: {JENIS_PUTARAN[pilihan_putaran - 1]}")
    print(f"Pengaturan awal pengeringan: {durasi_detik // 60} menit, putaran {kekuatan}")

    if input_ya_tidak("Apakah ingin mengubah waktu pengeringan? (yes/no): ") == "yes":
        while True:
            menit_baru = input_int("Berapa lama waktu pengeringan? (1-15 menit, 0 untuk tetap standar): ",0, 15)
            if menit_baru == 0:
                print("Durasi tetap menggunakan pengaturan awal.")
                break
            durasi_detik = menit_baru * 60
            break

    if input_ya_tidak("Apakah ingin mengubah kekuatan pemerasan? (yes/no): ") == "yes":
        pilihan_kekuatan = ["lambat", "sedang", "cepat", "sangat cepat"]
        print("1. Lambat\n2. Sedang\n3. Cepat\n4. Sangat cepat")
        nomor_kekuatan = input_int("Pilih kekuatan (1-4, 0 untuk tetap standar): ", 0, 4)
        if nomor_kekuatan != 0:
            kekuatan = pilihan_kekuatan[nomor_kekuatan - 1]
        else:
            print("Kekuatan tetap menggunakan pengaturan awal.")
    if kekuatan == "lambat":
        kode_kekuatan = 1
    elif kekuatan == "sedang":
        kode_kekuatan = 2
    elif kekuatan == "cepat":
        kode_kekuatan = 3
    else:
        kode_kekuatan = 4

    return durasi_detik,kekuatan,kode_kekuatan


def proses_pengeringan(durasi_detik,kekuatan):
    print(f"Pengeringan berjalan dengan putaran {kekuatan}.")
    hitung_mundur(durasi_detik, "Pengeringan selesai dalam")
    print("Proses pengeringan selesai. Pakaian siap disimpan.")


def proses_clean_tub():
    while True:
        isi_mesin = input("Apakah mesin cuci sedang ada isinya? (yes/no): ").strip().lower()
        if isi_mesin == "yes":
            print("Program Clean Tub tidak bisa digunakan jika mesin berisi pakaian.")
            rpm_putaran=800
            durasi_cuci=8
            jumlah_bilasan=0
            suhu_air=20
            durasi_detik=0
            kekuatan=0
            return
        if isi_mesin == "no":
            print("Proses Clean Tub dimulai.")
            hitung_mundur(8 * 60, "Pembersihan selesai dalam")
            print("Proses Clean Tub selesai. Mesin cuci siap digunakan kembali.")
            rpm_putaran=800
            durasi_cuci=8
            jumlah_bilasan=1
            suhu_air=20
            durasi_detik=0
            kekuatan=0
            return
        print("Input tidak valid, masukkan yes atau no.")

        return durasi_detik,rpm_putaran,kekuatan,jumlah_bilasan,durasi_cuci,suhu_air


def penggunaan_daya(durasi_detik,rpm_putaran,kode_kekuatan,jumlah_bilasan,durasi_cuci,suhu_air):
    daya = rpm_putaran*durasi_cuci*jumlah_bilasan//192+(int(suhu_air-20))*20+(durasi_detik//60)*(kode_kekuatan)*10
    return daya

def efek_mode_eco(daya):
    daya = int(daya)
    print(f"daya yang digunakan adalah {daya*4/5} watt")


print("PROGRAM MESIN CUCI")
print("1. Pencucian saja")
print("2. Pencucian dan pengeringan")
print("3. Pengeringan saja")
print("4. Clean Tub")

mode = input_int("Pilih mode (1-4): ", 1, 4)

if mode == 1:
    jawaban = input_ya_tidak("Apakah ingin menggunakan mode Eco? (yes/no): ")
    pilihan_putaran,kekuatan_putaran,rpm_putaran,target_volume,volume_pakaian,berat_pakaian,jumlah_bilasan,durasi_cuci,waktu_rendam,suhu_air = input_proses_pencucian()
    proses_pencucian(kekuatan_putaran,rpm_putaran,target_volume,volume_pakaian,berat_pakaian,jumlah_bilasan,durasi_cuci,pilihan_putaran,waktu_rendam,suhu_air)
    durasi_detik,kekuatan = 0,0
    if jawaban == "yes":
        kode_kekuatan = 0
        print("mode eco aktif")
        daya = penggunaan_daya(durasi_detik,rpm_putaran,kode_kekuatan,jumlah_bilasan,durasi_cuci,suhu_air)
        efek_mode_eco(daya)
    else:
        daya = penggunaan_daya(durasi_detik,rpm_putaran,kekuatan,jumlah_bilasan,durasi_cuci,suhu_air)
        print(f"daya yang dikeluarkan adalah {daya} watt")

elif mode == 2:
    jawaban = input_ya_tidak("Apakah ingin menggunakan mode Eco? (yes/no): ")
    pilihan_putaran,kekuatan_putaran,rpm_putaran,target_volume,volume_pakaian,berat_pakaian,jumlah_bilasan,durasi_cuci,waktu_rendam,suhu_air = input_proses_pencucian()
    # Memanggil fungsi pengeringan
    durasi_detik,kekuatan,kode_kekuatan= input_proses_pengeringan(pilihan_putaran)
    proses_pencucian(kekuatan_putaran,rpm_putaran,target_volume,volume_pakaian,berat_pakaian,jumlah_bilasan,durasi_cuci,pilihan_putaran,waktu_rendam,suhu_air)
    proses_pengeringan(durasi_detik,kekuatan)
    if jawaban == "yes":
        print("mode eco aktif")
        daya = penggunaan_daya(durasi_detik,rpm_putaran,kode_kekuatan,jumlah_bilasan,durasi_cuci,suhu_air)
        efek_mode_eco(daya)
    else:
        daya = penggunaan_daya(durasi_detik,rpm_putaran,kekuatan,jumlah_bilasan,durasi_cuci,suhu_air)
        print(f"daya yang dikeluarkan adalah {daya} watt")

elif mode == 3:
    jawaban = input_ya_tidak("Apakah ingin menggunakan mode Eco? (yes/no): ")
    pilihan_putaran = input_putaran_proses_pengeringan()
    durasi_detik,kekuatan,kode_kekuatan= input_proses_pengeringan(pilihan_putaran)
    proses_pengeringan(durasi_detik,kekuatan)
    pilihan_putaran,kekuatan_putaran,rpm_putaran,target_volume,volume_pakaian,berat_pakaian,jumlah_bilasan,durasi_cuci,waktu_rendam=0,0,0,0,0,0,0,0,0
    suhu_air = 20
    if jawaban == "yes":
        print("mode eco aktif")
        daya = penggunaan_daya(durasi_detik,rpm_putaran,kode_kekuatan,jumlah_bilasan,durasi_cuci,suhu_air)
        efek_mode_eco(daya)
    else:
        daya = penggunaan_daya(durasi_detik,rpm_putaran,kode_kekuatan,jumlah_bilasan,durasi_cuci,suhu_air)
        print(f"daya yang dikeluarkan adalah {daya} watt")

elif mode == 4:
    jawaban = input_ya_tidak("Apakah ingin menggunakan mode Eco? (yes/no): ")
    kode_kekuatan,jumlah_bilasan,durasi_detik,rpm_putaran,suhu_air=0,1,0,0,20
    durasi_cuci,rpm_putaran=8,800
    proses_clean_tub()
    if jawaban == "yes":
        print("mode eco aktif")
        daya = penggunaan_daya(durasi_detik,rpm_putaran,kode_kekuatan,jumlah_bilasan,durasi_cuci,suhu_air)
        efek_mode_eco(daya)
    else:
        daya = penggunaan_daya(durasi_detik,rpm_putaran,kode_kekuatan,jumlah_bilasan,durasi_cuci,suhu_air)
        print(f"daya yang dikeluarkan adalah {daya} watt")