def read_user_file():
    filename = input("Enter the filename: ")

    try:
        with open(filename, 'r') as file:
            print("\n📄 File contents:\n")
            print(file.read())

    except FileNotFoundError:
        print(f"❌ Error: The file '{filename}' does not exist.")
    except PermissionError:
        print(f"❌ Error: You don’t have permission to read '{filename}'.")
    except Exception as e:
        print(f"⚠️ An unexpected error occurred: {e}")


# Example usage
read_user_file()
