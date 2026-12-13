
#inheitance
class Parent:
    def func1(self):
        print("This function is in parent class.")
    def show(self):
        print("This function is in parent class.")
class Child:
    def func2(self):
        print("This function is in child class.")
    def show(self):
        print("This function is in child class.")

class GrandChild(Parent, Child):
    def func3(self):
        print("This function is in grandchild class.")
    # def show(self):
    #     print("This function is in grandchild class.")

obj1 = Parent()
obj2 = Child()
obj3 = GrandChild()

obj3.show()