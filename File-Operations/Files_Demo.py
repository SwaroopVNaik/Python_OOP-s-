import os # importing to perform delete File_Operation

# File_Operation to read file..! 
def create_file(file_name):
    # Creates The File
    # To append we use "w"
    with open(file_name, "w")as file_Handle:
        file_Handle.write

# File_Operation to append..! 
def append_contents(file_name, content):
    # Appends The Content
    # To append we use "a"
    with open(file_name, "a")as file_Handle:
        file_Handle.write(content)
        file_Handle.write(content)
        file_Handle.write(content)
        file_Handle.write(content)
        file_Handle.close()

# File_Operation to Read the file..! 
def read_print_content(file_name):
    with open(file_name, "r")as file_Handle:
        content = file_Handle.read()
        print(content)
        file_Handle.close()


# File_operation to delete the file..!  
def delete_file(file_name):
    if os.path.exists(file_name):
        os.remove(file_name) # OS uses the atrribute ("remove") the File..! 
        print("file got deleted..!")
    else:
        print("File Doesn't Exists...!")

file_name = "mynotes.txt"
content = "Namaskara Karnataka..!\n"

create_file(file_name)
append_contents(file_name, content)
read_print_content(file_name)
delete_file(file_name)