from abc import ABC, abstractmethod


# 1. Interface / Abstract Class — ini adalah KONTRAK
class GameUnit(ABC):

    @abstractmethod
    def serang(self, target):
        pass

    @abstractmethod
    def info(self):
        pass


# 2. Implementasi pada Class Konkret
class Hero(GameUnit):
    def __init__(self, nama):
        self.nama = nama

    # WAJIB diimplementasikan, kalau tidak akan TypeError saat instansiasi
    def serang(self, target):
        print(f"Hero {self.nama} menebas {target}!")

    def info(self):
        print(f"Saya adalah Hero: {self.nama}")


class Monster(GameUnit):
    def __init__(self, jenis):
        self.jenis = jenis

    def serang(self, target):
        print(f"Monster {self.jenis} menggigit {target}!")

    def info(self):
        print(f"Saya adalah Monster: {self.jenis}")


# -- Uji Coba --
# unit = GameUnit()   # ERROR! Abstract class tidak bisa jadi objek

h = Hero("Alucard")
m = Monster("Serigala")

h.info()
m.info()
h.serang("Serigala")
m.serang("Alucard")

# --- Tugas Analisis 5 ---

# Percobaan 1 — Melanggar Kontrak
# Jika method serang() di class Hero dihapus lalu Hero("Alucard") dipanggil:
#   TypeError: Can't instantiate abstract class Hero with abstract method serang
# Artinya: Python melarang pembuatan objek dari class yang belum melengkapi
# semua method abstrak yang dijanjikan di Interface.
# Konsekuensi: programmer dipaksa menepati kontrak — tidak bisa lupa.

# Percobaan 2 — Mencetak Cetakan
# unit = GameUnit() akan menghasilkan:
#   TypeError: Can't instantiate abstract class GameUnit with abstract methods info, serang
# GameUnit tidak dimaksudkan menjadi objek nyata — ia hanya blueprint/kontrak.
# Kegunaannya: memastikan SEMUA turunannya konsisten memiliki method yang sama,
# sehingga kode pemanggil tidak perlu khawatir method tidak ada.
