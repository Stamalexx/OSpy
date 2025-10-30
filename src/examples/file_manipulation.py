from datetime import datetime
import os

try:
    os.chdir("file_playground")
except FileNotFoundError:
    print("Change to the OSpy directory")

try:
    os.rename("test.txt","renamed.txt") #renames the file 
except FileNotFoundError:
    os.rename("renamed.txt","test.txt") #renames the file back    
print(os.listdir())

try:
    file_info = os.stat("test.txt") #gives info about the file
except FileNotFoundError:
    file_info = os.stat("renamed.txt")
print(file_info)
print(file_info.st_mtime) #Time of most recent content modification expressed in seconds. 
print(datetime.fromtimestamp(file_info.st_mtime)) #human readable format

