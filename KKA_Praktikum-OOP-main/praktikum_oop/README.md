# Praktikum OOP Python — SMK Telkom Malang
Modul Ajar: Koding dan Kecerdasan Artificial 

---

## Daftar File

| File                            | Topik                                          |
|---------------------------------|------------------------------------------------|
| latihan1_class_hero.py          | Class, Object, Attribute, Method               |
| latihan2_interaksi_objek.py     | Interaksi antar objek (method serang)          |
| latihan3_inheritance.py         | Pewarisan (Inheritance) & super()              |
| latihan4_enkapsulasi.py         | Enkapsulasi, Getter, Setter, Private Attribute |
| latihan5_abstraksi_interface.py | Abstraksi & Interface menggunakan ABC          |
| latihan6_polymorphism.py        | Polymorphism & skalabilitas kode               |

---

## Cara Menjalankan

```bash
python latihan1_class_hero.py
python latihan2_interaksi_objek.py
python latihan3_inheritance.py
python latihan4_enkapsulasi.py
python latihan5_abstraksi_interface.py
python latihan6_polymorphism.py
```

---

## Jawaban Tugas Analisis

---

### Latihan 1 — Tugas Analisis 1

**Pertanyaan:**
Apa yang terjadi jika kamu mengubah `hero1.hp` menjadi 500 setelah baris
`hero1 = Hero(...)`? Coba lakukan `print(hero1.hp)`.

**Jawaban:**
Output akan menampilkan `500`, bukan `100`. Hal ini terjadi karena atribut `hp`
bersifat **publik** — siapa pun dapat mengaksesnya dan mengubahnya secara
langsung dari luar class tanpa mekanisme kontrol apapun.

Inilah kelemahan mendasar yang nantinya diatasi pada Latihan 4 dengan
**Enkapsulasi**: atribut dibuat private (`__hp`) sehingga nilainya hanya bisa
diubah melalui method Setter yang sudah dilengkapi validasi. Tanpa enkapsulasi,
pemain bisa "cheat" dengan mengubah HP secara paksa dari luar class.

---

### Latihan 2 — Tugas Analisis 2

**Pertanyaan:**
Parameter `lawan` pada method `serang` menerima sebuah objek utuh, bukan hanya
string nama. Mengapa ini penting?

**Jawaban:**
Karena dengan menerima **objek utuh**, method `serang` mendapat akses ke
**seluruh data dan method** milik objek lawan — bukan hanya namanya.

Dalam contoh ini, baris `lawan.diserang(self.attack_power)` langsung memanggil
method milik objek lawan untuk mengurangi HP-nya secara langsung. Jika yang
dikirim hanya string nama (misal `"Zilong"`), kita tidak bisa melakukan itu
karena string tidak memiliki method `diserang()` dan tidak menyimpan data HP.

Pola ini merupakan inti dari OOP: objek berkomunikasi satu sama lain melalui
method mereka sendiri, membuat kode lebih modular, fleksibel, dan mudah
dikembangkan.

---

### Latihan 3 — Tugas Analisis 3

**Pertanyaan:**
Coba hapus baris `super().__init__(name, hp, attack_power)` di class Mage.
Error apa yang muncul saat memanggil `eudora.info()`? Mengapa? Jelaskan peran
`super()`!

**Error yang muncul:**
```
AttributeError: 'Mage' object has no attribute 'name'
```

**Penjelasan error:**
Ketika `super().__init__(...)` dihapus, constructor class `Hero` tidak pernah
dipanggil. Artinya, atribut `self.name`, `self.hp`, dan `self.attack_power`
**tidak pernah dibuat** di dalam objek `Mage`. Walau nilai "Eudora" dikirim
saat pembuatan objek, nilai tersebut tidak tersimpan ke atribut manapun. Saat
`info()` mencoba mengakses `self.name`, Python tidak menemukannya dan melempar
`AttributeError`.

**Peran fungsi `super()`:**
`super().__init__(...)` berfungsi untuk **memanggil constructor class induk
(Hero)** dari dalam class anak (Mage). Ini memastikan semua atribut dasar yang
didefinisikan di Hero (`name`, `hp`, `attack_power`) tetap terinisialisasi
dengan benar pada objek Mage. Tanpa `super()`, class anak harus mendefinisikan
ulang semua atribut induk secara manual — membuang seluruh keuntungan dari
Inheritance.

---

### Latihan 4 — Tugas Analisis 4

#### Percobaan 1 — Name Mangling

**Pertanyaan:**
Apakah `print(f"Mencoba akses paksa: {hero1._Hero__hp}")` menghasilkan error
atau menampilkan nilai?

**Jawaban:**
Nilai HP **tetap muncul** (tidak error).

Ini karena Python menerapkan mekanisme bernama **Name Mangling**: atribut
`__hp` secara internal diganti namanya menjadi `_Hero__hp` oleh Python (bukan
dihapus atau dikunci sepenuhnya). Jadi masih bisa diakses dari luar jika
programmer mengetahui pola penamaan tersebut.

Namun, mengaksesnya dengan cara ini **dianggap pelanggaran konvensi** dalam
standar pemrograman yang baik. Tanda garis bawah ganda (`__`) adalah sinyal
eksplisit kepada programmer lain: "jangan sentuh atribut ini dari luar class."
Melanggarnya berarti memutus kontrak desain yang sudah dibuat oleh penulis class.

#### Percobaan 2 — Validasi Setter

**Pertanyaan:**
Jika logika `if` dan `elif` di `set_hp` dihapus sehingga isinya hanya
`self.__hp = nilai_baru`, lalu `hero1.set_hp(-100)` dipanggil — apa yang
terjadi?

**Jawaban:**
HP hero akan menjadi **-100** — nilai yang tidak masuk akal dalam sebuah game.

Tanpa validasi di Setter, data dapat masuk dalam kondisi rusak: negatif, terlalu
besar, atau tidak valid secara logika bisnis. Method Setter adalah **penjaga
gerbang data**: setiap perubahan nilai harus melewati aturan yang telah
ditetapkan (HP tidak boleh negatif, tidak boleh di-cheat menjadi ribuan).
Inilah mengapa keberadaan Setter dengan validasi sangat penting untuk menjaga
**integritas data** sepanjang siklus hidup program.

---

### Latihan 5 — Tugas Analisis 5

#### Percobaan 1 — Melanggar Kontrak

**Pertanyaan:**
Hapus seluruh blok `def serang(self, target):` di class Hero, lalu jalankan.
Error apa yang muncul? Apa artinya?

**Error yang muncul:**
```
TypeError: Can't instantiate abstract class Hero with abstract method serang
```

**Penjelasan:**
Pesan ini berarti: "Kamu tidak bisa membuat objek dari class Hero karena masih
ada method abstrak (`serang`) yang belum diimplementasikan."

Ketika sebuah class mewarisi dari `ABC` dan terdapat `@abstractmethod` yang
belum dibuat ulang di class tersebut, Python menganggap class itu masih
"belum selesai" dan secara tegas melarang instansiasi.

Konsekuensinya nyata: jika programmer lupa membuat method yang sudah dijanjikan
di Interface, Python langsung menghentikan program dengan pesan yang jelas.
Ini adalah mekanisme **paksa-patuh** yang memastikan kontrak Interface selalu
ditepati — tidak ada celah untuk lupa.

#### Percobaan 2 — Mencetak Cetakan

**Pertanyaan:**
Coba aktifkan `unit = GameUnit()`. Mengapa class GameUnit dilarang menjadi
objek? Apa gunanya jika tidak bisa diinstansiasi?

**Jawaban:**
`GameUnit()` akan menghasilkan:
```
TypeError: Can't instantiate abstract class GameUnit with abstract methods info, serang
```

`GameUnit` dilarang diinstansiasi karena ia bukan entitas nyata dalam game —
ia hanya berperan sebagai **kontrak/standar**. Tidak ada "unit game" yang
berdiri sendiri; yang ada adalah Hero, Monster, dan karakter konkret lainnya.

Kegunaannya: dengan adanya `GameUnit` sebagai abstract class, kita dapat
**menjamin konsistensi antarmuka**. Kode yang menerima objek bertipe `GameUnit`
(misalnya sebuah fungsi battle) bisa langsung memanggil `serang()` dan `info()`
tanpa perlu memeriksa dulu apakah method itu ada — karena Python sudah
memastikannya saat class dibuat.

---

### Latihan 6 — Tugas Analisis 6

#### Analisis 1 — Skalabilitas (Kemudahan Menambah Fitur)

**Pertanyaan:**
Setelah menambah class `Healer(Hero)` dan memasukkan objeknya ke list `pasukan`
— apakah kode looping perlu diubah? Apa keuntungan Polymorphism?

**Jawaban:**
Program berjalan **lancar tanpa mengubah satu huruf pun** pada kode looping.

Ini adalah keunggulan utama Polymorphism. Loop hanya tahu satu hal: "setiap
objek di list ini punya method `serang()`." Ia tidak peduli apakah objeknya
Mage, Archer, Fighter, atau Healer — Python secara otomatis memanggil versi
`serang()` milik masing-masing objek.

Keuntungan bagi programmer: ketika game berkembang dan perlu menambahkan 10
karakter baru, cukup buat class baru tanpa menyentuh logika utama. Ini
menerapkan prinsip **Open/Closed Principle**: kode terbuka untuk ekstensi,
tetapi tertutup untuk modifikasi. Risiko memperkenalkan bug baru pun sangat
kecil karena kode yang sudah berjalan tidak diubah.

#### Analisis 2 — Konsistensi Penamaan

**Pertanyaan:**
Jika nama method `serang` di class `Archer` diubah menjadi `tembak_panah`,
apa yang terjadi? Mengapa nama harus sama?

**Error yang muncul:**
```
AttributeError: 'Archer' object has no attribute 'serang'
```

**Penjelasan:**
Saat loop memanggil `pahlawan.serang()` pada objek `Archer`, Python mencari
method bernama `serang` di class `Archer` — dan tidak menemukannya karena
sudah diganti menjadi `tembak_panah`.

Dalam Polymorphism, **nama method harus identik** antara Parent Class dan
semua Child Class. Inilah yang disebut **method overriding**: child class
"menimpa" implementasi method milik parent dengan nama yang sama persis. Loop
hanya mengenal satu nama (`serang`) dan bergantung pada nama itu untuk bekerja
secara polimorfis. Jika namanya berbeda, kontrak tersebut rusak dan
Polymorphism tidak dapat berfungsi.

---