import os

def create_file(filepath, content=""):
    """
    (C)reates a new file with content.
    This is the "crude" way using os.open, os.write, and os.close.
    """
    print(f"CREATE File:   '{filepath}'")
    try:
        # Convert the string content to bytes for os.write
        content_bytes = content.encode('utf-8')
        
        # Get file mode flags. os.O_CREAT (create) | os.O_WRONLY (write-only)
        flags = os.O_CREAT | os.O_WRONLY | os.O_TRUNC
        # os.O_TRUNC = Truncate (empty) the file if it already exists.
        
        # os.open() returns a low-level file descriptor (an integer)
        file_descriptor = os.open(filepath, flags, 0o666) # 0o666 = permissions
        
        # Write the bytes to the file descriptor
        bytes_written = os.write(file_descriptor, content_bytes)
        
        # Always close the file descriptor!
        os.close(file_descriptor)
        
        print(f" -> Success. Wrote {bytes_written} bytes.")
        
    except OSError as e:
        print(f" -> ERROR creating file: {e}")
    except Exception as e:
        print(f" -> An unexpected error occurred: {e}")


def create_directory(dir_path):
    """
    (C)reates a new directory.
    """
    print(f"CREATE Dir:    '{dir_path}'")
    if os.path.exists(dir_path):
        print(" -> ERROR: Directory already exists.")
        return
        
    try:
        os.mkdir(dir_path)
        print(" -> Success.")
    except OSError as e:
        print(f" -> ERROR creating directory: {e}")

# --- 2. READ Operation ---

def read_file(filepath):
    """
    (R)eads all content from a file.
    This is the "crude" way.
    """
    print(f"READ File:     '{filepath}'")
    try:
        # os.O_RDONLY (read-only)
        file_descriptor = os.open(filepath, os.O_RDONLY)
        
        # Get file stats to know how many bytes to read
        file_stats = os.fstat(file_descriptor)
        file_size = file_stats.st_size
        
        # Read the exact number of bytes
        content_bytes = os.read(file_descriptor, file_size)
        
        # Always close the file descriptor!
        os.close(file_descriptor)
        
        # Decode the bytes back into a string
        content_string = content_bytes.decode('utf-8')
        
        print(" -> Success. Content:")
        print(f"--------------------\n{content_string}\n--------------------")
        return content_string
        
    except FileNotFoundError:
        print(" -> ERROR: File not found.")
    except OSError as e:
        print(f" -> ERROR reading file: {e}")



# --- 4. DELETE Operations ---

def delete_file(filepath):
    """
    (D)eletes a file.
    """
    print(f"DELETE File:   '{filepath}'")
    try:
        os.remove(filepath)
        print(" -> Success.")
    except FileNotFoundError:
        print(" -> ERROR: File not found.")
    except OSError as e:
        print(f" -> ERROR deleting file: {e}")

def delete_directory(dir_path):
    """
    (D)eletes an *empty* directory.
    """
    print(f"DELETE Dir:    '{dir_path}'")
    try:
        os.rmdir(dir_path)
        print(" -> Success.")
    except FileNotFoundError:
        print(" -> ERROR: Directory not found.")
    except OSError as e:
        # Most common error: "Directory not empty"
        print(f" -> ERROR deleting directory: {e}")