# Open the original file for reading
with open("input.txt", "r") as infile:
    content = infile.read()  # Read the entire file

# Modify the content (example: convert to uppercase)
modified_content = content.upper()

# Write the modified content to a new file
with open("output.txt", "w") as outfile:
    outfile.write(modified_content)

print("File has been read, modified, and saved as 'output.txt'")





def read_file_safely():
    while True:
        filename = input("Enter filename: ")
        try:
            with open(filename, 'r') as file:
                content = file.read()
            print(f"Read: {filename}")
            return content
        except FileNotFoundError:
            print(f"File '{filename}' not found. Try again.")
        except PermissionError:
            print(f"No permission to read '{filename}'. Try another file.")
        except IsADirectoryError:
            print(f"'{filename}' is a directory. Need a file.")
        except Exception as e:
            print(f"Error: {e}. Try again.")

def main():
    content = read_file_safely()
    if content:
        print("\nFile content:")
        print(content)

if __name__ == "__main__":
    main()