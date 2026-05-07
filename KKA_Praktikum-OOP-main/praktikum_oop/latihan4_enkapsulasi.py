class Hero:
    def __init__(self, nama, hp_awal):
        self.nama = nama
        # Enkapsulasi: HP bersifat Private
        self.__hp = hp_awal

    # GETTER: Cara resmi melihat HP
    def get_hp(self):
        return self.__hp

    # SETTER: Cara resmi mengubah HP (dengan validasi)
    def set_hp(self, nilai_baru):
        if nilai_baru < 0:
            self.__hp = 0               # HP tidak boleh negatif
        elif nilai_baru > 1000:
            print("Cheat terdeteksi! HP dimaksimalkan ke 1000 saja.")
            self.__hp = 1000
        else:
            self.__hp = nilai_baru

    def diserang(self, damage):
        sisa_hp = self.get_hp() - damage
        self.set_hp(sisa_hp)
        print(f"{self.nama} terkena damage {damage}. Sisa HP: {self.get_hp()}")


# -- Uji Coba --
hero1 = Hero("Layla", 100)

# hero1.__hp = 9999    # GAGAL (tidak mengubah hp asli karena name mangling)
# print(hero1.__hp)    # ERROR jika diakses langsung seperti ini

hero1.set_hp(-50)           # Coba set negatif → dicegat setter
print(hero1.get_hp())       # Output: 0

hero1.set_hp(9999)          # Coba cheat → dicegat setter
print(hero1.get_hp())       # Output: 1000

# --- Tugas Analisis 4 ---

# Percobaan 1 — Name Mangling
# Python menyimpan __hp sebagai _Hero__hp di balik layar.
# Baris berikut BERHASIL menampilkan nilai (tidak error):
print(f"\n[Analisis 4-1] Akses paksa via name mangling: {hero1._Hero__hp}")
# Ini disebut Name Mangling. Meskipun bisa diakses, praktik ini melanggar
# konvensi OOP dan tidak boleh dilakukan dalam kode yang baik.

# Percobaan 2 — Validasi Setter
# Jika logika if/elif di set_hp dihapus (hanya self.__hp = nilai_baru),
# maka hero1.set_hp(-100) akan membuat HP menjadi -100 tanpa peringatan.
# Setter adalah "penjaga gerbang" yang menjaga integritas data.
