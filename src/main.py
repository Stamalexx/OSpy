import os
from ospy_src_code import logo, scanner

is_on = True


# scanner.find_interesting_files("/home/alexios/Desktop/github/OSpy","logo")
# scanner.spy_on_file_metadata("/home/alexios/Desktop/github/OSpy")
# scanner.run_system_command()

logo.printLogo()
print("Use it with your own risk!!")
print("Enter !help for help")

while (is_on):
    user_input = input("Enter your command: ").lower()
    
    if user_input == "stop":
        is_on = False
    elif user_input == "osinfo":
        scanner.getOSInfo()
    elif user_input == "!help":
        print("help")
    elif user_input == "find_user_directories":
        scanner.find_user_directories()
    else:
        print("Invalid command, type !help for help")
        