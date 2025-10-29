import os

os.chdir("file_playground")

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


# st_mode
# File mode: file type and file mode bits (permissions).

# st_ino
# Platform dependent, but if non-zero, uniquely identifies the file for a given value of st_dev. Typically:

# the inode number on Unix,

# the file index on Windows

# st_dev
# Identifier of the device on which this file resides.

# st_nlink
# Number of hard links.

# st_uid
# User identifier of the file owner.

# st_gid
# Group identifier of the file owner.

# st_size
# Size of the file in bytes, if it is a regular file or a symbolic link. The size of a symbolic link is the length of the pathname it contains, without a terminating null byte.

# Timestamps:

# st_atime
# Time of most recent access expressed in seconds.

# st_mtime
# Time of most recent content modification expressed in seconds.

# st_ctime
# Time of most recent metadata change expressed in seconds.