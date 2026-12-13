
from abc import ABC, abstractmethod
class PaymentGateWay(ABC):
    @abstractmethod
    def pay(self):
        pass

class Teluspay:
    def pay(self):
        print("payning using Teluspay")

class RazorPay:
    def pay(self):
        print("Payment using ERazor");

class Purchase:
    def __init__(self, gateway):
        self.gateway =gateway;
        pass
    def checkout(self):
        print("checking out...")

        self.gateway.pay();

gateway1 = RazorPay();
purchase1 = Purchase(gateway1);
p2 = Purchase()
purchase1.checkout();


