# ============================================
# KALKULATOR BMI — PRIA & WANITA
# Upgrade dari project BMI kamu di Udemy!
# ============================================

def kategori_who(bmi):
    """Kategori standar WHO — berlaku semua negara"""
    if bmi < 18.5:
        return "Kurus (Underweight)"
    elif bmi < 25.0:
        return "Normal (Healthy)"
    elif bmi < 30.0:
        return "Gemuk (Overweight)"
    else:
        return "Obesitas (Obese)"


def kategori_asia(bmi):
    """Kategori standar Asia — lebih ketat"""
    if bmi < 18.5:
        return "Kurus"
    elif bmi < 23.0:
        return "Normal"
    elif bmi < 27.5:
        return "Gemuk"
    else:
        return "Obesitas"


def berat_ideal(tinggi_m, jenis_kelamin):
    """Hitung berat ideal — berbeda pria & wanita"""
    if jenis_kelamin == "pria":
        # Rumus Broca untuk pria
        return (tinggi_m * 100 - 100) * 0.9
    else:
        # Rumus Broca untuk wanita
        return (tinggi_m * 100 - 100) * 0.85


def hitung_bmi():
    print("=== KALKULATOR BMI PRIA & WANITA ===")
    print("Pilih jenis kelamin:")
    print("  1. Pria")
    print("  2. Wanita")

    pilihan = input("Masukkan pilihan (1/2): ")

    if pilihan == "1":
        jk = "pria"
    elif pilihan == "2":
        jk = "wanita"
    else:
        print("Pilihan tidak valid!")
        return

    berat = float(input("Berat badan (kg): "))
    tinggi_cm = float(input("Tinggi badan (cm): "))
    tinggi_m = tinggi_cm / 100

    # Hitung BMI — rumus SAMA untuk pria & wanita
    bmi = berat / (tinggi_m ** 2)

    # Hitung berat ideal — BERBEDA pria & wanita
    ideal = berat_ideal(tinggi_m, jk)
    selisih = berat - ideal

    print(f"\n=== HASIL ({jk.upper()}) ===")
    print(f"BMI kamu      : {bmi:.2f}")
    print(f"Standar WHO   : {kategori_who(bmi)}")
    print(f"Standar Asia  : {kategori_asia(bmi)}")
    print(f"Berat ideal   : {ideal:.1f} kg")

    if selisih > 0:
        print(f"Perlu turun   : {selisih:.1f} kg")
    elif selisih < 0:
        print(f"Perlu naik    : {abs(selisih):.1f} kg")
    else:
        print("Berat sudah ideal!")


# Jalankan program
hitung_bmi()
