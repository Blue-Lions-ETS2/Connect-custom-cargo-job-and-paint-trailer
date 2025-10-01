import os
import re

def remove_lines_and_insert_content(directory_path, insert_file_path):
    # Get all .sui files in the provided directory
    sui_files = [f for f in os.listdir(directory_path) if f.endswith('.sui')]

    # Read the content to be inserted
    with open(insert_file_path, 'r') as insert_file:
        insert_content = insert_file.read()

    # Iterate over the .sui files
    for sui_file in sui_files:
        # Skip files ending with _cg.sui
        if sui_file.endswith('_cg.sui'):
            continue

        file_path = os.path.join(directory_path, sui_file)

        # Read the content of the .sui file
        with open(file_path, 'r') as file:
            modified_content = file.read()

        # Split the content into lines
        lines = modified_content.splitlines()
        
        # Insert the new content at the specified lines (5 to 7)
        lines[4:4] = insert_content.splitlines()
        
        # Join the lines back into a single string
        final_content = '\n'.join(lines)
        
        # Replace the string after "body_types[]:" with the string after "cargo_data: cargo."
        cargo_data_match = re.search(r'cargo_data: cargo\.(\S+)', final_content)
        if cargo_data_match:
            cargo_data_value = cargo_data_match.group(1)
            final_content = re.sub(r'(body_types\[\]: )\S+', r'\1' + "_" + cargo_data_value, final_content)
        
        # Write the modified content back to the file
        with open(file_path, 'w') as file:
            file.write(final_content)

# Example usage
remove_lines_and_insert_content(
    "./MOD/ms2_content/def/cargo",
    "./B_add_cargo_item.txt"
)