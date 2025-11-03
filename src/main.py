from ospy_src_code import logo, scanner, crude, handler

COMMAND_DISPATCH = {
    "!help": handler.handle_help,
    "osinfo": handler.handle_osinfo,
    "find_user_directories": handler.handle_find_user_dirs,
    "cmd": handler.handle_cmd,
    "find_interesting_files": handler.handle_find_interesting,
    "spy_on_file_metadata": handler.handle_spy_metadata,
    "create_f": handler.handle_create_file,
    "create_d": handler.handle_create_dir,
    "delete_f": handler.handle_delete_file,
    "delete_d": handler.handle_delete_dir,
    "read_f": handler.handle_read_file,
}

def main():
    logo.printLogo()
    print("Use it with your own risk!!")
    print("Enter !help for help")

    is_on = True
    while is_on:
        try:
            user_input = input("Enter your command: ").strip()
            if not user_input:
                continue  

            parts = user_input.lower().split()
            command = parts[0]
            args = parts[1:] 

            if command == "stop":
                is_on = False
                print("Exiting...")
                continue
            handler = COMMAND_DISPATCH.get(command)
            if handler:
                handler(args)
            else:
                print("Invalid command, type !help for help")
        except Exception as e:
            print(f" -> An unexpected error occurred: {e}")
main()