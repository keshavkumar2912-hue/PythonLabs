
class Computer:
  brand = "keshav";

  def __init__(self, cpu="i7", ram="16GB", storage="1TB"):
    self.cpu = cpu
    self.ram = ram
    self.storage = storage


  def config(self):
    print(f"{self.cpu}, {self.ram}, {self.storage}")

  @classmethod
  def info(cls):
    return cls.brand;

  @staticmethod
  def go_to_bytes(gb):
    return gb * (1024 ** 3);

if __name__ == "__main__":
  com1 = Computer()
  com1.config()
  com1 = Computer("5","15GB","6TB")
  com1.config()
  print(Computer.brand)
  print(Computer.info())
  print(Computer.go_to_bytes(1))