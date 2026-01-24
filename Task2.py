def manage_file_output():
    filename = "output.txt"
    
    # 1. Take user input and write it to the file
    user_input = input("Enter text to write to the file: ")
    with open(filename, 'w') as file:
        file.write(user_input + "\n")
    print(f"Data successfully written to {filename}.\n")
    
    # 2. Append additional data to the same file
    additional_input = input("Enter additional text to append: ")
    with open(filename, 'a') as file:
        file.write(additional_input + "\n")
    print("Data successfully appended.\n")
    
    # 3. Read and display the final content of the file
    print(f"Final content of {filename}:")
    with open(filename, 'r') as file:
        content = file.read()
        print(content)

if __name__ == "__main__":
    manage_file_output()
