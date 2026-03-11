from functions.get_file_contents import *

print(get_file_content("calculator","lorem.txt"))
print("---------------------------------------------------------------------------------------------")
print(get_file_content("calculator", "main.py"))
print("---------------------------------------------------------------------------------------------")
print(get_file_content("calculator", "pkg/calculator.py"))
print("---------------------------------------------------------------------------------------------")
print(get_file_content("calculator", "/bin/cat"))
print("---------------------------------------------------------------------------------------------")
print(get_file_content("calculator", "pkg/does_not_exist.py"))
print("---------------------------------------------------------------------------------------------")