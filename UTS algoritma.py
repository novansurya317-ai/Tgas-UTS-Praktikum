# Fungsi untuk menghitung jumlah digit dari sebuah bilangan
def sum_of_digits(n):
    # Mengambil nilai absolut untuk menangani bilangan negatif
    # Misal: -123 menjadi 123
    n = abs(n)
    
    # Basis kasus: jika bilangan kurang dari 10 (hanya 1 digit)
    # Maka jumlah digitnya adalah bilangan itu sendiri
    # Contoh: 7 -> return 7
    if n < 10:
        return n
    
    # Rekurens: jumlah digit = digit terakhir + jumlah digit dari sisa bilangan
    # n % 10 mengambil digit terakhir (contoh: 123 % 10 = 3)
    # n // 10 membuang digit terakhir (contoh: 123 // 10 = 12)
    # Fungsi memanggil dirinya sendiri untuk sisa bilangan
    # Contoh: sum_of_digits(123) = 3 + sum_of_digits(12)
    return n % 10 + sum_of_digits(n // 10)


# Fungsi untuk menghitung perpangkatan (eksponensial) secara rekursif
def power(base, exp):
    # Basis kasus 1: semua bilangan pangkat 0 hasilnya 1
    # Contoh: 5^0 = 1
    if exp == 0:
        return 1
    
    # Basis kasus 2: bilangan pangkat 1 hasilnya bilangan itu sendiri
    # Contoh: 5^1 = 5
    if exp == 1:
        return base
    
    # Rekurens: base^exp = base * base^(exp-1)
    # Contoh: 5^3 = 5 * 5^2
    # Fungsi memanggil dirinya sendiri dengan pangkat berkurang 1
    return base * power(base, exp - 1)


# Mencetak garis pemisah dekoratif sebanyak 40 karakter '='
print("=" * 40)
print("=" * 40)


# Meminta input dari user untuk bilangan yang akan dihitung jumlah digitnya
angka = int(input("Masukkan bilangan: "))
# Memanggil fungsi sum_of_digits dan menampilkan hasilnya
# Fungsi f-string digunakan untuk format string yang lebih rapi
print(f"Jumlah digit dari {angka} = {sum_of_digits(angka)}")


# Meminta input dari user untuk basis (angka yang akan dipangkatkan)
basis = int(input("Masukkan basis: "))
# Meminta input dari user untuk pangkat (eksponen)
pangkat = int(input("Masukkan pangkat: "))
# Memanggil fungsi power dan menampilkan hasil perpangkatan
# Contoh: basis=2, pangkat=3 -> output "2^3 = 8"
print(f"{basis}^{pangkat} = {power(basis, pangkat)}")