# Membuat class Node untuk merepresentasikan setiap anggota keluarga
class Node:
    def __init__(self, nama):
        # Menyimpan nama anggota keluarga
        self.nama = nama

        # Menyimpan daftar anak dari anggota keluarga tersebut
        self.children = []


# Fungsi untuk menampilkan pohon keluarga
def tampilkan_keluarga(root, level=0):
    
    # Menampilkan nama anggota keluarga sesuai levelnya
    print(" " * level + "- " + root.nama)

    # Mengunjungi semua anak yang dimiliki node
    for child in root.children:

        # Rekursi untuk menampilkan anak dan keturunannya
        tampilkan_keluarga(child, level + 4)


# ==========================
# MEMBUAT POHON KELUARGA
# ==========================

# Root (akar pohon keluarga)
kakek = Node("Kakek")

# Anak-anak Kakek
ayah = Node("Ayah")
paman = Node("Paman")
bibi = Node("Bibi")

# Menambahkan anak ke Kakek
kakek.children.append(ayah)
kakek.children.append(paman)
kakek.children.append(bibi)

# Anak-anak Ayah
aku = Node("Aku")
adik = Node("Adik")

# Menambahkan anak ke Ayah
ayah.children.append(aku)
ayah.children.append(adik)

# Anak Paman
sepupu1 = Node("Sepupu 1")
sepupu2 = Node("Sepupu 2")

# Menambahkan anak ke Paman
paman.children.append(sepupu1)
paman.children.append(sepupu2)

# Anak Bibi
sepupu3 = Node("Sepupu 3")

# Menambahkan anak ke Bibi
bibi.children.append(sepupu3)

# ==========================
# MENAMPILKAN POHON KELUARGA
# ==========================

print("POHON KELUARGA")
tampilkan_keluarga(kakek)
