import os


def printLogo():
    with open("files/logo.txt") as file:
        print(file.read())