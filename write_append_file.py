
file = open("output.txt","r+")
text = input("Enter Text to write to the file : ")
if text :
    print("Data successfully written to output.txt file")
write_file = file.writelines(text + '\n')
file.close()

file = open("output.txt","a")
append_text = input("\nEnter additional text to append: ")
if append_text :
    print("Data successfully appended ")
append_file = file.writelines(append_text + '\n')
file.close()

file = open("output.txt","r")
read_file = file.read()
print(f"\nFinal content of output.txt \n{read_file}")
file.close()