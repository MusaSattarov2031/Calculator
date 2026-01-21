import math

class calc:
    def __init__(self):
        pass

    @staticmethod
    def add(a, b):
        return a+b

    @staticmethod
    def substract(a, b):
        return a-b

    @staticmethod
    def divide(a, b):
        if b!=0:
            return a/b
        else:
            raise ZeroDivisionError

    @staticmethod
    def multiply(a, b):
        return a*b