# -*- coding: utf-8 -*-
"""
Created on Thu Dec  3 12:07:42 2026

@author: USER
"""

class ScubaTank:
    def __init__(self, label, bar):
        self.label = label
        self.__bar = bar

    def get_bar(self):
        return self.__bar

    def set_bar(self, bar):
        if 0 <= bar <= 300:
            self.__bar = bar
        else:
            print("Invalid pressure.")

    def fill(self, amount):
        if amount > 0:
            self.__bar += amount
        else:
            print("Invalid amount.")

    def release(self, amount):
        if amount <= 0:
            print("Invalid amount.")
            return False
        elif amount > self.__bar:
            print("Not enough air.")
            return False
        else:
            self.__bar -= amount
            return True

    def __str__(self):
        return f"Tank {self.label}: {self.__bar} bar"


def transfer_air(source, target, amount):
    if source.release(amount):
        target.fill(amount)