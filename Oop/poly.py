class Laptop:
    def build(self):
        print("Laptop Build")

class Desktop:
    def build(self):
        print("Desktop print")

class Alien:
    def code(self, machine: Laptop):
        print("Alien Building")
        machine.build()


hp = Laptop()
desk = Desktop()
navin = Alien()
navin.code(desk)
