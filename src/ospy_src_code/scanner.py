import os
from datetime import datetime

#Warning - Most of the code below is AI generated 

def getOSInfo():
    print(f"--- General OS Identifier ---")
    # os.name provides a simple identifier for the OS
    # 'posix' (for Linux/macOS), 'nt' (for Windows), 'java'
    print(f"os.name: {os.name}")
    print("-" * 30)


    # os.uname() provides more detailed system info, but only on Unix-like systems.
    # We must check if the function exists before calling it.
    if hasattr(os, 'uname'):
        print("--- Detailed System Info (os.uname) ---")
        # os.uname() returns an object with attributes:
        # sysname, nodename, release, version, machine
        info = os.uname()
        
        print(f"  System Name: {info.sysname}")
        print(f"  Release (Kernel): {info.release}")
        print(f"  Version:     {info.version}")
        print(f"  Node Name:   {info.nodename}")
        print(f"  Machine:     {info.machine}")

    else:
        # This block will likely run on Windows (where os.name is 'nt')
        print("--- System Info (from os.environ) ---")
        print("os.uname() is not available on this system.")
        print("Falling back to environment variables:")
        
        # Get OS info from the 'OS' environment variable (common on Windows)
        os_env = os.environ.get('OS')
        if os_env:
            print(f"  OS (from env): {os_env}")
        
        # Other potentially useful env vars
        print(f"  Processor Arch: {os.environ.get('PROCESSOR_ARCHITECTURE')}")
        print(f"  Computer Name:  {os.environ.get('COMPUTERNAME')}")



def find_user_directories():
    """
    Finds and lists all main directories within the user's home folder
    using only the 'os' module.
    """
    
    try:
        # 1. Get the user's home directory in a cross-platform way.
        # os.path.expanduser('~') resolves the '~' character to the user's home path.
        home_dir = os.path.expanduser('~')
        
        if not os.path.isdir(home_dir):
            print(f"Error: Could not find home directory at '{home_dir}'")
            return

        print(f"User's Home Directory:\n{home_dir}")
        print("-" * 30)
        print("📁 Subdirectories found inside:")

        # 2. Get all entries (files and dirs) in the home directory
        all_entries = os.listdir(home_dir)
        
        user_dirs = []
        
        # 3. Loop through all entries and filter for directories
        for entry in all_entries:
            # Create the full path (e.g., /home/username/Documents)
            full_path = os.path.join(home_dir, entry)
            
            # Check if the full path is a directory
            if os.path.isdir(full_path):
                user_dirs.append(entry)
        
        # 4. Print the results
        if user_dirs:
            for dir_name in sorted(user_dirs):
                print(f"  - {dir_name}")
        else:
            print("  No subdirectories found.")

    except OSError as e:
        print(f"An error occurred while accessing directories: {e}")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
def get_environment_secrets():
    """
    Spies on environment variables, which often contain user names, 
    paths, and sometimes even API keys or passwords.
    """
    print("\n--- Environment Secrets (os.environ) ---")
    
    # os.environ is a dictionary of all environment variables
    env_vars = os.environ
    
    # Print some key "spy" variables
    print(f"  [USER]        {env_vars.get('USER') or env_vars.get('USERNAME')}")
    print(f"  [COMPUTER]    {env_vars.get('COMPUTERNAME') or env_vars.get('HOSTNAME')}")
    print(f"  [TEMP DIR]    {env_vars.get('TEMP') or env_vars.get('TMPDIR')}")
    print(f"  [SYSTEM PATH] {env_vars.get('PATH')[:70]}...")
    
    # Uncomment the block below to print ALL variables
    # print("\n  [Full Environment Dump]")
    # for key, value in env_vars.items():
    #     print(f"    {key} = {value}")

def find_interesting_files(start_dir, keywords):
    """
    Recursively scans a directory (like the user's home)
    for files matching a list of "interesting" extensions or names.
    
    :param start_dir: The directory to start scanning from (e.g. ./OSpy, os.path.expanduser('~'))
    :param keywords: A list of strings to look for in filenames (e.g., ['.key', '.db', '.log', 'pass'])
    """
    print(f"\n--- 🔎 Scanning for 'interesting' files in {start_dir} ---")
    print(f"Keywords: {keywords}")
    
    found_files = []
    
    # os.walk is the most powerful tool for "spying" on a file system.
    # It walks through a directory tree, top-down.
    for root, dirs, files in os.walk(start_dir, topdown=True):
        # To avoid scanning system/permission-heavy folders, we can skip them
        # This is a simple way to avoid 'Permission denied' errors
        dirs[:] = [d for d in dirs if not d.startswith('.')] # Skip hidden dirs
        
        for filename in files:
            try:
                # Check if any keyword is in the filename
                if any(kw.lower() in filename.lower() for kw in keywords):
                    full_path = os.path.join(root, filename)
                    found_files.append(full_path)
            except Exception:
                # Ignore files we can't access
                pass
                
    if found_files:
        print("  [Found Files]")
        for f in found_files:
            print(f"    - {f}")
    else:
        print("  No matching files found.")
    
    return found_files

def spy_on_file_metadata(filepath):
    """
    Gets the "metadata" for a single file, like size,
    creation time, and last modified time.
    """
    print(f"\n--- 🔬 File Metadata for: {filepath} ---")
    try:
        # os.stat gets all metadata for a file
        stats = os.stat(filepath)
        
        print(f"  Size:          {stats.st_size} bytes")
        # Note: We can't use the 'datetime' module (per constraint),
        # so we print the raw "epoch" timestamps.
        print(f"  Last Accessed: {datetime.fromtimestamp(stats.st_atime)} (timestamp)")
        print(f"  Last Modified: {datetime.fromtimestamp(stats.st_mtime)} (timestamp)")
        print(f"  Created (or metadata change): {stats.st_ctime} (timestamp)")
        
    except FileNotFoundError:
        print("  ERROR: File not found.")
    except OSError as e:
        print(f"  ERROR: Cannot access file. {e}")

def run_system_command():
    """
    Uses os.system to run a shell command.
    This is the most powerful "spy" tool, as it can run
    ANY command-line tool (like 'netstat', 'tasklist', 'ps').
    
    WARNING: Never run this with input from an untrusted user.
             It's a major security risk (command injection).
    """
    print("Entering cmd mode")
    print("Enter exit to exit")
    cmd_is_on = True
    while(cmd_is_on):
        cmd_user_input = input("Enter your command: ").lower()
        if cmd_user_input == "exit":
            print("Exiting cmd")
            cmd_is_on = False
        else:
            os.system(cmd_user_input) # os.system executes the command in a subshell
    

    
