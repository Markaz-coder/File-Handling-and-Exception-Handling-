def modify_file(input_file, output_file):
    try:
        # Open input file and read contents
        with open(input_file, 'r') as infile:
            content = infile.read()

        # Modify content (example: convert to uppercase)
        modified_content = content.upper()

        # Write modified content to output file
        with open(output_file, 'w') as outfile:
            outfile.write(modified_content)

        print(f"✅ File successfully modified and saved as '{output_file}'")

    except FileNotFoundError:
        print(f"❌ Error: The file '{input_file}' was not found.")
    except Exception as e:
        print(f"⚠️ An unexpected error occurred: {e}")


# Example usage
modify_file("input.txt", "output.txt")
