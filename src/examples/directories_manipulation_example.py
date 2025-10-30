import os

current_directory = os.getcwd() #gets the current directory of the
print('Current directory is ' + current_directory)

try:
    os.chdir("file_playground") #changes the current directory 
except FileNotFoundError:
    print("Change to the OSpy directory")

current_directory = os.getcwd()
print('Changed directory is ' + current_directory)
print(os.listdir()) #lists the directory in the folder - currently empty
try:
    os.mkdir('mdir_test') #creates a directory inside the directory/throws an error if the directory exist
except FileExistsError:
    print("Folder exists")
try:
    os.makedirs('makedir/makedir_test') #creates a directory and a nested directory/throws an error if the directory exist
except FileExistsError:
    print("Folder exists or nested folders exists")
try:
    os.makedirs('tobe_removed/tobe_removed_2') #creates a directory and a nested directory/throws an error if the directory exist
except FileExistsError:
    print("Folder exists or nested folders exists")
print(os.listdir())

os.removedirs('tobe_removed/tobe_removed_2') # removes directories
print("tobe_removed directories removed, Current directories " + str(os.listdir()))



print(os.path.join(current_directory, "file_playground","mdir_test")) #joins all to a file path format with (/)
