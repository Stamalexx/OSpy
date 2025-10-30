import os

home = os.environ.get('HOME') or os.environ.get('HOMEPATH') #checks if it is linux MAC a windows machine

for dirpath, dirnames, filenames in os.walk(home): #os.walk scanns and gets info about the path the folders and the files within the directory
    print('Current Path: ', dirpath)
    print('Directories:', dirnames)
    print('Files:', filenames)
    print()

print(home)
print(os.path.basename(home)) # gets the base name - gets the last name in the path
print(os.path.dirname(home)) # gets the directory name from the path
print(os.path.split(home)) # gets both - directory and name
print(os.path.exists(home)) # checks if the path exists 
print(os.path.isfile(home)) # checks if this is a file