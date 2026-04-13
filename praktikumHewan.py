class Hewan:
  def __init__(self, id_hewan, nama):
    self.id_hewan = id_hewan
    self.nama = nama

  def tampilkan_info(self):
    print(f"ID: {self.id_hewan}, Nama: {self.nama}")

class Kucing(Hewan):
  def __init__(self, id_hewan, nama, asal):
    super().__init__(id_hewan, nama)
    self.asal = asal

  def tampilkan_kucing(self):
    self.tampilkan_info()
    print(f"asal: {self.asal}")

class Paus(Hewan):
  def __init__(self, id_hewan, nama, warna):
    super().__init__(id_hewan, nama)
    self.warna = warna

  def tampilkan_paus(self):
    self.tampilkan_info()
    print(f"Warna: {self.warna}") # Corrected from self.asal to self.warna and added parentheses to tampilkan_info

class Singa(Hewan):
  def __init__(self, id_hewan, nama, asal, warna, jumlah_kaki):
    super().__init__(id_hewan, nama)
    self.asal = asal
    self.warna = warna
    self.jumlah_kaki = jumlah_kaki

  def tampilkan_singa(self):
    self.tampilkan_info()
    print(f"Asal: {self.asal}, Warna: {self.warna}, Jumlah Kaki: {self.jumlah_kaki}")

kucing1 = Kucing("001", "kucing anggora", "indonesia")
paus1 = Paus("002", "paus biru", "biru")
singa1 = Singa("003", "singa hijau", "indonesia", "hijau", 4)

kucing1.tampilkan_kucing()
paus1.tampilkan_paus()
singa1.tampilkan_singa()
