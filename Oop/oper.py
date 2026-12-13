 
a = 5
b = 8
c = 3

#c = int.__add__(a,b)

c = a.__add__(b)

print(c)

class Account:
    def __init__(self, name, balance):
        self.name = name
        self.balance = balance
    def __str__(self):
        return f'{self.name}: {self.balance}'
    def __add__(self, other):
        return Account('combined', self.balance + other.balance)
    
user1 = Account("keshav", 5000)
user21 = Account("keshav2", 4000)

combined = user1 + user21

print(user1.__str__())
print(user21)
print(combined)
