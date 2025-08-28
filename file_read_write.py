# File Read & Write Challenge + Error Handling Lab

# Ask the user for the input filename
filename = input("Enter the filename to read: ")

try:
    # Try opening the file for reading
    with open(filename, "r") as file:
        content = file.read()
    
    # Modify the content (example: convert to uppercase)
    modified_content = content.upper()

    # Write the modified content to a new file
    with open("modified_" + filename, "w") as new_file:
        new_file.write(modified_content)

    print(f"Modified content written to 'modified_{filename}' successfully!")

except FileNotFoundError:
    print(f"Error: The file '{filename}' does not exist.")
except IOError:
    print(f"Error: Could not read or write the file '{filename}'.")
