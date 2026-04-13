class Produk:
  def __init__(self, nama, harga):
    self.nama = nama
    self.harga = harga

  def hitung_harga_satuan(self):
    return self.harga

  def info(self):
    print(f"Produk: {self.nama}, Harga Satuan: {self.hitung_harga_satuan()}")


class Elektronik(Produk):
  def __init__(self, nama, harga, garansi):
    super().__init__(nama, harga)
    self.garansi = garansi

  def hitung_harga_satuan(self):
    return self.harga * 0.9

  def info(self):
    super().info()
    print(f"Info Tambahan:  Garansi {self.garansi} tahun")


class Pakaian(Produk):
  def __init__(self, nama, harga, ukuran):
    super().__init__(nama, harga)
    self.ukuran = ukuran

  def hitung_harga_satuan(self):
    return self.harga * 0.8

  def info(self):
    super().info()
    print(f"Info Tambahan: Ukuran {self.ukuran}")

def sistem_pembelian(produk, jumlah):
  total_harga = produk.hitung_harga_satuan() * jumlah
  print(f"Total Harga: {total_harga}")

produk1 = Elektronik("Laptop", 10000000, 2)
produk2 = Pakaian("Baju", 200000, "M")

produk1.info()
produk2.info()