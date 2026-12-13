class Abc:
    def __new__(cls):
        print("constructor called")
        return super().__new__(cls)
        
    def __init__(self):
        print("init called")

        
    def show(self):
        print("show")

object = Abc()
object.show()

obj2 = Abc.__new__(Abc)
obj2.show()

