"""Experiment 3: Configurable Payment Processing using Strategy Pattern."""
from abc import ABC, abstractmethod


class PaymentStrategy(ABC):
    @abstractmethod
    def pay(self, amount):
        pass


class CreditCardPayment(PaymentStrategy):
    def pay(self, amount):
        print(f"Paid Rs. {amount:.2f} using Credit Card.")


class UpiPayment(PaymentStrategy):
    def pay(self, amount):
        print(f"Paid Rs. {amount:.2f} using UPI.")


class PayPalPayment(PaymentStrategy):
    def pay(self, amount):
        print(f"Paid Rs. {amount:.2f} using PayPal.")


class PaymentProcessor:
    def __init__(self, strategy):
        self.strategy = strategy

    def set_strategy(self, strategy):
        self.strategy = strategy

    def checkout(self, amount):
        self.strategy.pay(amount)


if __name__ == "__main__":
    processor = PaymentProcessor(UpiPayment())
    processor.checkout(1250)

    processor.set_strategy(CreditCardPayment())
    processor.checkout(2500)

    processor.set_strategy(PayPalPayment())
    processor.checkout(999)
