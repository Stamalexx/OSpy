import os
from ospy_src_code import logo, scanner, crude

# --- 1. Handler Functions ---
# Each command gets its own function.
# These functions handle their own argument checking.

def handle_help(args):
    """Prints a helpful list of commands."""
    print("""
    --- OSPy Help ---
    osinfo                 : Get OS and user information.
    find_user_directories  : List all directories in your home folder.
    cmd                    : Entering command mode. Write a cmd command e.g dir or ls
    find_interesting_files <dir> <keyword> : Search for files with a keyword.
    spy_on_file_metadata <filepath>  : Get a file's metadata.
    create_f <filepath> [content]    : Create a new file with optional content.
    create_d <dir_path>    : Create a new directory.
    read_f <filepath>      : Read the content of a file.
    delete_f <filepath>    : Delete a file.
    delete_d <dir_path>    : Delete an empty directory.
    stop                   : Exit the program.
    """)

def handle_osinfo(args):
    scanner.getOSInfo()

def handle_find_user_dirs(args):
    scanner.find_user_directories()

def handle_cmd(args):
    scanner.run_system_command()

def handle_find_interesting(args):
    try:
        directory = args[0]
        keyword = args[1]
        scanner.find_interesting_files(directory, keyword)
    except IndexError:
        print("Usage: find_interesting_files <Directory> <Keyword>")

def handle_spy_metadata(args):
    try:
        filepath = args[0]
        scanner.spy_on_file_metadata(filepath)
    except IndexError:
        print("Usage: spy_on_file_metadata <File Path>")

def handle_create_file(args):
    try:
        filepath = args[0]
        # Join all remaining args to form the content string
        # This allows content with spaces, e.g., "create_f hi.txt this is my content"
        content = " ".join(args[1:])
        crude.create_file(filepath, content=content)
    except IndexError:
        print("Usage: create_f <File Path> [content]")

def handle_create_dir(args):
    try:
        dir_path = args[0]
        crude.create_directory(dir_path)
    except IndexError:
        print("Usage: create_d <Directory Path>")

def handle_delete_file(args):
    try:
        filepath = args[0]
        crude.delete_file(filepath)
    except IndexError:
        print("Usage: delete_f <File Path>")

def handle_delete_dir(args):
    try:
        dir_path = args[0]
        crude.delete_directory(dir_path)
    except IndexError:
        print("Usage: delete_d <Directory Path>")

def handle_read_file(args):
    try:
        filepath = args[0]
        crude.read_file(filepath)
    except IndexError:
        print("Usage: read_f <File Path>")