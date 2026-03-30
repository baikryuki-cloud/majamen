# Input data perusahaan
nama = input("Nama perusahaan: ")
pendapatan = float(input("Pendapatan (Rp): "))
laba_bersih = float(input("Laba bersih (Rp): "))
total_aset = float(input("Total aset (Rp): "))
total_utang = float(input("Total utang (Rp): "))

# Hitung rasio — sama seperti hitung BMI
profit_margin = (laba_bersih / pendapatan) * 100
roa = (laba_bersih / total_aset) * 100
der = total_utang / (total_aset - total_utang)

# Analisis — sama seperti if/elif/else di BMI
print(f"\n=== HASIL ANALISIS: {nama} ===")
print(f"Profit Margin : {profit_margin:.1f}%")
print(f"ROA           : {roa:.1f}%")
print(f"DER           : {der:.2f}x")

# Kesimpulan FA
if profit_margin >= 15 and roa >= 5:
    print("Status: SEHAT — perusahaan menguntungkan")
elif profit_margin >= 5:
    print("Status: CUKUP — ada ruang untuk perbaikan")
else:
    print("Status: PERHATIAN — margin terlalu tipis")
