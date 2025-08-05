try:

    file = open("sample.txt" , "r")
    read_file = file.readlines()
    for line_number , line in enumerate(read_file):
        print(f"Line {line_number + 1} : {line} ")
    file.close()
except FileNotFoundError:
    print(f"file sample.txt was not found")