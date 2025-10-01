# 1. Variabel dan Tipe Data
print("=== Variabel dan Tipe Data ===")
x = 10              # int
y = 3.14            # float
z = "Halo Dunia"    # str
w = [1, 2, 3]       # list

print(type(x))
print(type(y))
print(type(z))
print(type(w))

# 2. List dan Manipulasi
print("\n=== List dan Manipulasi ===")
belanja = ["beras", "minyak", "telur"]

# fungsi untuk menambah item
def tambah_item(item):
    belanja.append(item)

tambah_item("gula")
tambah_item("kopi")

# tampilkan semua item dengan perulangan
for item in belanja:
    print(item)

# 3. Dictionary
print("\n=== Dictionary ===")
harga_belanja = {
    "beras": 12000,
    "minyak": 17000,
    "telur": 24000,
    "gula": 15000,
    "kopi": 20000
}

# tampilkan dictionary
for barang, harga in harga_belanja.items():
    print(f"{barang}: Rp{harga}")

# hitung total harga
total = sum(harga_belanja.values())
print(f"Total harga belanja: Rp{total}")

# 4. Fungsi luas lingkaran
print("\n=== Fungsi Luas Lingkaran ===")
import math

def hitung_lingkaran(r):
    luas = math.pi * r**2
    keliling = 2 * math.pi * r
    return luas, keliling

jari2 = 7
luas, keliling = hitung_lingkaran(jari2)
print(f"Luas lingkaran (r={jari2}) = {luas:.2f}")
print(f"Keliling lingkaran (r={jari2}) = {keliling:.2f}")

# 5. Percabangan usia
print("\n=== Percabangan Usia ===")
usia = int(input("Masukkan usia: "))

if 0 <= usia <= 13:
    print("Anak")
elif 14 <= usia <= 24:
    print("Remaja")
elif 25 <= usia <= 49:
    print("Dewasa")
elif usia > 50:
    print("Lansia")
else:
    print("Usia tidak valid")