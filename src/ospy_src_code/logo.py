import os


def printLogo():
    try:
        with open("files/logo.txt") as file:
            print(file.read())
    except FileNotFoundError:
        print("Error cannot find the logo file. CD to OSpy")
