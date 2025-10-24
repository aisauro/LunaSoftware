'''
IGNORE THIS
import os

    # Example: Joining path components
    file_path = os.path.join("Users", "user", "documents", "my_file.txt")
    # On Windows: 'Users\\user\\documents\\my_file.txt'
    # On macOS/Linux: 'Users/user/documents/my_file.txt'

    # Example: Getting the home directory
    home_dir = os.path.expanduser("~")
    # On Windows: 'C:\\Users\\user'
    # On macOS/Linux: '/Users/user'
'''
# main.py

def main():
    # Open and read the contents of example.txt
    with open("example.txt", "r") as file:
        contents = file.read()

    # Print the contents to the terminal
    print("File contents:")
    print("----------------")
    print(contents)

if __name__ == "__main__":
    main()