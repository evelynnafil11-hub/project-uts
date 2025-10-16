total_belanja = int(input("Masukkan total belanja: "))

if total_belanja >= 500000:
    diskon = 0.20
elif total_belanja >= 250000:
    diskon = 0.10
else:
    diskon = 0

total_bayar = total_belanja - (total_belanja * diskon)
print(f"Total bayar setelah diskon: Rp{total_bayar:,}")