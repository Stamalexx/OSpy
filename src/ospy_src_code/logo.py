import os


def printLogo():
    with open(os.getcwd() + "/OSpy/files/logo.txt") as file:
        print(file.read())