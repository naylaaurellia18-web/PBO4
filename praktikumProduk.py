class Produk:
  def __init__(self, nama, harga):
    self.nama = nama
    self.harga = harga

  def hitung_diskon(self):
    return self.harga

  def info(self):
    harga_akhir = self.hitung_diskon()
    print(f"Nama Produk   : {self.nama}")
    print(f"Harga Awal    : {self.harga}")
    print(f"Harga Diskon  : {harga_akhir}")
    print("-" * 30)

class  Elektronik(Produk):
  def __init__(self, nama, harga, garansi):
    super().__init__(nama, harga)
    self.garansi = garansi

  def hitung_diskon(self):
    return self.harga * 0.9

  def info(self):
    super().info()
    print(f"Garansi: {self.garansi} tahun")


class Pakaian(Produk):
  def __init__(self, nama, harga, ukuran):
    super().__init__(nama, harga)
    self.ukuran = ukuran

  def hitung_diskon(self):
    return self.harga * 0.8

  def info(self):
    super().info()
    print(f"Ukuran: {self.ukuran}")

produk1 = Elektronik("Laptop", 10000000, 2)
produk2 = Pakaian("Baju", 200000, "M")

produk1.info()
produk2.info()
