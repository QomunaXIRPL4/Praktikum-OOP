class Hero:
    def __init__(self, nama):
        self.nama = nama

    def serang(self):
        print("Hero menyerang dengan tangan kosong.")


class Mage(Hero):
    def serang(self):
        print(f"{self.nama} (Mage) menembakkan Bola Api! Boom!")


class Archer(Hero):
    def serang(self):
        print(f"{self.nama} (Archer) memanah dari jauh! Jleb!")


class Fighter(Hero):
    def serang(self):
        print(f"{self.nama} (Fighter) memukul dengan pedang! Slash!")


# --- Tugas Analisis 6-1: Tambah Healer tanpa ubah loop ---
class Healer(Hero):
    def serang(self):
        print(f"{self.nama} tidak menyerang, tapi menyembuhkan teman!")


# -- Penerapan Polymorphism --
pasukan = [
    Mage("Eudora"),
    Archer("Miya"),
    Fighter("Zilong"),
    Mage("Gord"),
    Healer("Rafaela"),   # Ditambahkan tanpa mengubah kode loop di bawah
]

print("--- PERANG DIMULAI ---")
# Satu perintah loop, tapi respons berbeda-beda (Polymorphism)
for pahlawan in pasukan:
    pahlawan.serang()

# --- Tugas Analisis 6 ---

# Analisis 1 — Skalabilitas
# Program berjalan lancar setelah Healer ditambahkan ke list pasukan.
# Loop tidak perlu diubah sama sekali karena ia hanya memanggil serang()
# tanpa peduli siapa objeknya. Keuntungan: menambah karakter baru cukup
# dengan membuat class baru — logika utama tidak tersentuh.
# (Open/Closed Principle: terbuka untuk ekstensi, tertutup untuk modifikasi)

# Analisis 2 — Konsistensi Penamaan
# Jika serang() di class Archer diganti menjadi tembak_panah(), maka saat
# loop memanggil pahlawan.serang() pada objek Archer, Python tidak menemukan
# method bernama serang → AttributeError.
# Dalam Polymorphism, nama method HARUS identik antara Parent dan semua Child
# agar mekanisme override dan pemanggilan polimorfis bisa bekerja.
