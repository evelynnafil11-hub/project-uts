#numbers = [90,80,70,40]

#total = sum(numbers)
#length = len(numbers)  #Mencari banyak datanya

#print("Total : {total} & Banyak Data :{length}")

def rata_rata(nilai):
    total = sum(nilai)
    length = len(nilai)         

    return total/length

def cek_predikat (rata_rata):
    if rata_rata >= 90:
        return "A"
    elif rata_rata >= 80:
        return "B"
    elif rata_rata >= 70:
        return "C"
    return "D"

def cetak_hasil(nama,nilai)
    rata = hitung_rata_rata(nilai)
    predikat = cek_ predikat(rata)
     
    
    print(f"Nama: {nama}")
    print(f"Rata-rata: {rata}")
    print(f"Predikat: {predikat}")
    
    
print(rata_rata(numbers))   




    
