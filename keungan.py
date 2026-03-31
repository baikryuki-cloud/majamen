# ============================================
# KALKULATOR RASIO KEUANGAN — VERSI FIXED
# Memperbaiki bug: DER negatif, insolvensi,
# dan kondisi status yang tidak akurat
# ============================================

def analisis_keuangan():
    print("=== ANALISIS KESEHATAN KEUANGAN ===")

    nama    = input("Nama perusahaan  : ")
    rev     = float(input("Pendapatan (Rp)  : "))
    laba    = float(input("Laba bersih (Rp) : "))
    aset    = float(input("Total aset (Rp)  : "))
    utang   = float(input("Total utang (Rp) : "))

    print(f"\n=== HASIL: {nama} ===")

    # ── PERBAIKAN BUG 1 & 2: Cek insolvensi DULU ──
    ekuitas = aset - utang

    if ekuitas <= 0:
        print("⛔ INSOLVEN — Utang melebihi total aset!")
        print(f"   Ekuitas negatif: Rp{ekuitas:,.0f}")
        print(f"   Kelebihan utang : Rp{abs(ekuitas):,.0f}")
        print("   Perusahaan ini secara teknis BANGKRUT.")
        print("   Tidak ada rasio yang bermakna untuk dihitung.")
        return   # stop — tidak lanjut hitung rasio

    # ── Baru hitung rasio kalau ekuitas positif ──
    margin  = laba / rev * 100
    roa     = laba / aset * 100
    der     = utang / ekuitas   # FIXED: pakai ekuitas, bukan (aset-utang)

    print(f"Profit Margin : {margin:.2f}%")
    print(f"ROA           : {roa:.2f}%")
    print(f"DER           : {der:.2f}x")
    print(f"Ekuitas       : Rp{ekuitas:,.0f}")

    # ── PERBAIKAN BUG 3: Status mempertimbangkan DER ──
    if der > 3:
        print("⚠️  BERISIKO TINGGI — DER terlalu besar")
    elif margin >= 15 and roa >= 5 and der <= 2:
        print("✅ SEHAT — Keuangan solid")
    elif margin >= 5 and der <= 3:
        print("⚠️  CUKUP — Ada yang perlu diperbaiki")
    else:
        print("❌ PERHATIAN — Margin tipis atau utang besar")


analisis_keuangan()