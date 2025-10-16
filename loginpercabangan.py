username = input("Masukkan username: ")
password = input("Masukkan password: ")

if username == "admin" and password == "12345":
    print("Login berhasil!")
elif username == "admin":
    print("Password salah!")
else:
    print("Username tidak ditemukan!")