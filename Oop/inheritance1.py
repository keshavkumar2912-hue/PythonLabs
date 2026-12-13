
class A:    
    def __init__(self):
        print("In A init");
    
    def show(self):
        print("In A Show");
    
    def f1(self):
        print("In A f1");
class B(A):
    def __init__(self):
        super().__init__();
        print("In B init");
    
    def show(self):
        print("In b Show");
    
    def f1(self):
        super().f1();
        print("In B f1");

obj1 = B();
obj1.show();
obj1.f1();