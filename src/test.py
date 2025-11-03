import os
from ospy_src_code import logo, scanner, crude

crude.create_directory("test")
crude.create_file("test/test.py","testing")
crude.read_file("test/test.py")

